"""The photo on the phone, composed with the same engine."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import reel; from reel import *; import cv2
reel.TS=1; S=Stage(1500,2000)
def sc(S,t):
    S.bg=hexc('#05070b'); S.camera(Cam(0,0,18)); S.quad(tex('stars'),0,0,-30,w=40); S.quad(tex('earth'),3.6,5.2,-20,w=7.5); S.quad(tex('land2'),0,-5.4,-15,w=36); S.quad(tex('land1'),0,-6.0,-8,w=28); S.quad(tex('blob'),.2,-4.9,-4,w=8,h=1.2,tint=(0,0,0),op=.7); S.quad(tex('lander'),-.3,-1.7,-3,w=8.2); S.quad(tex('land0'),0,-8.2,1,w=25); S.quad(tex('ground'),0,-19.6,1,w=16)
im,fx,n=render_frame(S,sc,0,30); o=(np.clip(srgb(im),0,1)*255).astype('u1'); cv2.imwrite(A+'tex/photo.png',o[...,::-1])
