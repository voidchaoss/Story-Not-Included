"""Photo to cutout with BiRefNet (MIT licence, ONNX). Source photos go in assets/raw/, cutouts land in assets/cut/."""
import cv2,numpy as np,onnxruntime as ort,sys
so=ort.SessionOptions(); so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False; so.intra_op_num_threads=2
s=ort.InferenceSession('models/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx',so,providers=['CPUExecutionProvider']); inn=s.get_inputs()[0].name
def cut(src,out,box=None,mx=2600,rot=0):
    im=cv2.imread(f'assets/raw/{src}.jpg'); 
    if box: h,w=im.shape[:2]; x0,y0,x1,y1=box; im=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    k=min(1,mx/max(im.shape[:2])); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); x=cv2.resize(cv2.cvtColor(im,4),(1024,1024),interpolation=cv2.INTER_AREA).astype('f')/255; x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f')
    y=s.run(None,{inn:x})[-1][0,0]; a=1/(1+np.exp(-y)); a=cv2.resize(a,im.shape[1::-1],interpolation=cv2.INTER_CUBIC).clip(0,1); cv2.imwrite(f'assets/cut/{out}.png',np.dstack([im,(a*255).astype('u1')])); print(out,im.shape,flush=True)
J=dict(lander=('NASM-NASM2016-03148','lander',(.18,0,.80,.80),3400),lm=('NASM-SI-99-15231-2','lm'),lm2=('NASM-NASM2016-03148','lm2'),lm3=('NASM-NASM2016-03147','lm3',(.18,0,.75,.72)),pad=('NASM-NASM2016-03152','pad'),spool=('NMAH-RWS2025-00054','spool',(.25,.15,.75,.85)),w1=('SAAM-1972.84.1_1','woman1',(.03,.03,.97,.96)),w2=('SAAM-1972.84.7_1','woman2',(.03,.03,.97,.97)),hands=('SAAM-1983.95.45_1','hands',None,3000))
for n in sys.argv[1:]: cut(*J[n])
