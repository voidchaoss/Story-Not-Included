"""How well does a sound fit a description? Shared by sfx.py (rank) and compose.py (judge). Uses the CLAP model from setup.sh --rank."""
import os, sys
import numpy as np
class Likeness:
    def __init__(s, d=None):
        import librosa, onnxruntime as ort; from tokenizers import Tokenizer
        d = d or os.environ.get("CLAP_DIR") or os.path.join(os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")), "models", "clap"); os.path.exists(d + "/tokenizer.json") or sys.exit("The ranking model is missing. Run: bash setup.sh --rank")
        o = ort.SessionOptions(); o.intra_op_num_threads = 4; s.ses = lambda n: ort.InferenceSession(f"{d}/onnx/{n}_model.onnx", o, providers=["CPUExecutionProvider"]); s.tk = Tokenizer.from_file(d + "/tokenizer.json"); s.tk.no_padding(); s.A = s.ses("audio"); s.lib = librosa; s.mel = librosa.filters.mel(sr=48000, n_fft=1024, n_mels=64, fmin=50, fmax=14000, htk=False, norm="slaney")
    unit = staticmethod(lambda e: e / np.linalg.norm(e))
    def text(s, words): return s.unit(s.ses("text").run(None, {"input_ids": np.array([s.tk.encode(words).ids], "i8")})[0][0])
    def audio(s, x):
        """x: mono, 48 kHz. Ten seconds are judged: shorter clips are repeated, of longer ones the loudest part."""
        n = 480000
        if len(x) > n: e = np.convolve(x ** 2, np.ones(4800), "valid")[::4800]; i = int(np.convolve(e, np.ones(100), "valid").argmax()) * 4800; x = x[i:i + n]
        x = np.tile(x, max(1, n // len(x))); x = np.pad(x, (0, n - len(x))); m = 10 * np.log10(np.maximum(s.mel @ np.abs(s.lib.stft(x, n_fft=1024, hop_length=480, pad_mode="reflect")) ** 2, 1e-10)); return s.unit(s.A.run(None, {"input_features": m.T[None, None].astype("f4")})[0][0])
