"""Cut the reel's sounds out of the downloaded originals: python cut_sounds.py RAW_DIR OUT_DIR
RAW_DIR holds <freesound id>.flac files, fetched with `python engine/sfx.py get ID ... --out RAW_DIR`. All are CC0."""
import os, sys
import librosa, numpy as np, soundfile as sf
from scipy.signal import butter, resample_poly, sosfiltfilt
SR = 48000
CLIPS = dict(  # name: (freesound id, start, end[, noise reduction in dB])
    # needle and thread
    ring=(439616, .10, 9, 14), needle_slide=(489613, .40, .95, 12), crotale=(434745, 4.2, 9.5, 8), pin1=(456772, 1.36, 1.95), pin2=(456772, 3.38, 4.02), pin3=(456772, 5.98, 6.6), pin4=(456772, 8.44, 8.95), pin5=(456772, 10.32, 10.9),
    pop=(472447, .55, .95, 14), stitch1=(514797, .14, .42, 14), stitch2=(514797, 1.98, 2.24, 14), stitch3=(514797, 4.54, 4.85, 14), stitch4=(514797, 6.30, 6.60, 14), stitch5=(514797, 9.96, 10.4, 14),
    reel_slow=(507084, .50, 6.7), rope1=(534934, .85, 2.05), rope2=(534934, 2.15, 3.45), rope3=(534934, 5.55, 6.25), rope4=(534935, 36.70, 37.45), rope5=(534935, 37.72, 38.40), rope6=(534935, 38.42, 39.02), pull_a=(409164, .50, .95, 16), pull_b=(390341, .20, 1.05), pull_c=(390341, 3.28, 4.05), wire_a=(459689, .48, .98, 10), wire_b=(534362, 9.95, 10.75, 10), wire_c=(390341, 6.48, 6.92),
    # cloth, paper, pencil
    cloth_hands=(435291, 7.9, 10.6, 10), blanket=(489067, 2.35, 3.25, 6), tear=(455680, 3.43, 5.40), paper_flap=(465053, 15.0, 15.7), paper_a=(367075, 2.70, 3.20, 12), paper_b=(367075, 3.50, 4.00, 12), card=(108395, 9.18, 9.9, 14), card2=(108395, 6.33, 6.9, 14), sticker=(590325, .15, .50), pencil=(463848, 7.30, 8.20, 16),
    stamp_a=(213003, 1.46, 2.2, 10), stamp_b=(362624, .0, .30), stamp_c=(514486, 1.10, 1.48), stamp_d=(362623, .0, .27),
    # machines, computers, switches
    projector=(447884, .95, 8), typewriter_roll=(483336, 2.0, 8), servers=(536529, .5, 12.5), breaker_big=(139970, 1.34, 4.5), kill_switch=(131599, .15, 2.2), breaker=(130153, .0, .73), light_on=(452624, .35, 3.5), light_switch=(383840, 11.02, 11.6, 16), rotary_a=(112844, 1.40, 2.1, 12), rotary_b=(113750, 3.74, 4.4, 12),
    relay_burst=(513665, .16, .46), relay_burst2=(513665, .60, .96), **{f"relay{i}": (513818, a - .03, a + .22) for i, a in enumerate((.49, .99, 1.50, 2.00, 2.52, 3.07))}, drive_up=(321502, 1.10, 9), crt=(415594, 1.86, 3.2), modem=(63551, .62, 6.1, 10), disk=(328683, 11.1, 24, 8), shutter=(431588, .0, .6), tap=(469297, 4.72, 5.0, 18), key_a=(609534, 8.08, 8.75), key_b=(627647, .0, .18), spool=(533476, 13.6, 18.2),
    # strings, springs, tones
    gliss=(321141, .0, 6), spring_pull=(438627, 17.35, 24, 8), spring_pluck=(540213, .0, 4.7), string=(513681, 10.30, 13.4, 8), bowed=(372207, .3, 5.4, 8), grate=(432819, .14, 1.6), glass=(390330, .0, 3.2), tock=(406277, .0, .41), marbles=(238887, 6.58, 7.15), marbles2=(238887, 2.8, 3.25),
    # places
    space=(555384, 1.5, 17), chatter=(438896, 24, 42), library=(263502, 10, 20), office=(269374, 2, 10), textile=(438655, 1.6, 11.8), loom=(582994, 1.24, 9), women=(438417, 14, 31.5, 12), steps=(553225, 6.85, 11.8, 14), clock=(438316, 2.4, 9.8, 12), creak=(452105, .36, 3.40), sewing=(72674, .5, 13),
    cabin=(172547, .6, 14), rocket=(455042, .5, 14), launch=(220127, .0, 9), static=(338160, .5, 8), panel=(583303, 3.4, 7.2), scrape=(337835, .1, 4.6), latch=(383800, .85, 2.2, 10), metal_slam=(438160, 6.85, 10, 10), alarm=(96063, .20, 5, 14), buzz=(438501, 1.9, 5.2), spark_a=(524581, .42, .80), spark_b=(524581, 1.02, 1.7), shutdown=(630033, .0, 2.6),
    cave=(610538, 6, 24), boom=(165109, 6.10, 10), boom2=(255111, .0, 6), sandbag=(623691, 1.90, 2.7), brick=(584881, .28, .75), dust=(199325, .3, 6.3), gravel=(199329, 4.6, 8.2), metal_ticks=(613135, .02, 2.45), snow_step=(420549, 10.15, 10.95, 8), breath=(426297, 6.6, 19.2, 16), drag=(464121, 4.55, 5.55),
    ir_garage=(568080, 0, 7), ir_cave=(537630, 0, 12))
def denoise(x, amount, sec=30):
    """Spectral gate: learn the steady noise from the quietest moments and turn only that down."""
    o = []
    for c in range(x.shape[1]):
        S = librosa.stft(x[:, c], n_fft=2048, hop_length=512); M = np.abs(S); N = np.percentile(M, 20, axis=1, keepdims=True) * 1.9; G = np.clip((M - N) / (M + 1e-9), 0, 1); G = np.maximum(G, 10 ** (-amount / 20)); G = librosa.decompose.nn_filter(G, aggregate=np.median, k=3, width=1) if G.shape[1] < 0 else G
        k = np.ones(3) / 3; G = np.apply_along_axis(lambda r: np.convolve(r, k, "same"), 0, G); o.append(librosa.istft(S * G, hop_length=512, length=len(x)))
    return np.stack(o, 1)
if __name__ == "__main__":
    raw, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); only = set(sys.argv[3:]); tot = 0
    for name, (i, a, b, *dn) in CLIPS.items():
        if only and name not in only: continue
        x, sr = sf.read(f"{raw}/{i}.flac", dtype="f8", always_2d=True); p = max(0, a - 8); x = x[int(p * sr):int((b + 8) * sr)]
        x = resample_poly(x, SR, sr) if sr != SR else x; x = x[:, :1] if x.shape[1] == 1 or np.abs(x[:, 0] - x[:, 1]).mean() < .02 * np.abs(x).mean() else x[:, :2]
        if dn: x = denoise(x, dn[0])
        x = x[int((a - p) * SR):int((b - p) * SR)]; x = x - x.mean(0) if name.startswith("ir_") else sosfiltfilt(butter(2, 18, "hp", fs=SR, output="sos"), x, axis=0); x *= .7 / np.abs(x).max(); f = min(len(x) // 4, 240); x[-f:] *= np.linspace(1, 0, f)[:, None]
        sf.write(f"{out}/{name}.flac", x, SR, subtype="PCM_16"); tot += os.path.getsize(f"{out}/{name}.flac")
    print(len(CLIPS), "clips", round(tot / 1e6, 1), "MB")
