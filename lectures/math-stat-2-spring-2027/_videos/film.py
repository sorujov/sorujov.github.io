"""Shared film kit. Scene files: from film import *; class Film(Base): def construct(self): ...
Narration: DIR/narr.json (list of clips); audio and word times: DIR/tts/<md5>.mp3, .json"""
from manim import *
import numpy as np, json, hashlib, os, re, sys, inspect
BG="#111111"; W="#ECECEC"; BL="#58C4DD"; Y="#F4D345"; R="#FC6255"; G="#8A8A8A"; DB="#2F7F96"; GR="#83C167"
config.background_color=BG
FONT="Latin Modern Roman"
def T(s,z=36,c=W,w=None):
    m=Text(s,font_size=z,color=c,font=FONT)
    if w and m.width>w: m.scale_to_fit_width(w)
    return m
def M(s,z=40,c=W): return MathTex(s,font_size=z,color=c)
def para(lines,z=34,c=W,buff=.22): return VGroup(*[T(l,z,c) for l in lines]).arrange(DOWN,buff=buff,aligned_edge=LEFT)
class Base(ThreeDScene):
    PAD=.45
    def setup(self):
        super().setup(); d=os.path.dirname(os.path.abspath(inspect.getfile(type(self)))); self.dir=d
        self.narr=json.load(open(d+'/narr.json')); h=[hashlib.md5(t.encode()).hexdigest() for t in self.narr]
        self.mp3=[f'{d}/tts/{x}.mp3' for x in h]; self.al=[json.load(open(f'{d}/tts/{x}.json')) for x in h]
        self.dur=[a['dur'] for a in self.al]; self.starts=[]
        o=os.environ.get('CLIPS'); self.sel=[int(x) for x in o.split(',')] if o else list(range(len(h)))
    def run(self):
        """plays methods c0, c1, ... one per clip"""
        for i in self.sel:
            self.blk(i); getattr(self,f'c{i}')()
            if self.cur==i: self.end()
        if len(self.sel)==len(self.narr): json.dump(self.starts,open(self.dir+'/starts.json','w'))
    def blk(self,i): self.cur=i; self.t0=self.renderer.time; self.starts.append(self.t0); self.add_sound(self.mp3[i])
    def cue(self,phrase,n=1,end=False):
        """second (from the clip's start) at which the n-th occurrence of phrase begins (or ends) in the voice"""
        a=self.al[self.cur]; t=self.narr[self.cur]; p=-1
        for _ in range(n):
            p=t.lower().find(phrase.lower(),p+1)
            if p<0: raise ValueError(f'clip {self.cur}: phrase not found: {phrase!r}')
        return a['e'][p+len(phrase)-1] if end else a['s'][p]
    def at(self,t):
        """wait until second t of the clip, or until a phrase is spoken: self.at('the bowl') or self.at('the bowl',-.3)"""
        d=self.t0+t-self.renderer.time
        if d>1/config.frame_rate: self.wait(d)
        elif d<-.15: print(f'LATE clip {self.cur} target {t:.2f} by {-d:.2f}s')
    def on(self,phrase,shift=-.15,n=1): self.at(max(0,self.cue(phrase,n)+shift))
    def end(self): self.at(self.dur[self.cur]+self.PAD)
    def fix(self,*m): self.add_fixed_in_frame_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    def clear_all(self,rt=.4):
        ms=[m for m in self.mobjects if not isinstance(m,ValueTracker)]
        for m in ms: m.clear_updaters()
        if ms: self.play(*[FadeOut(m) for m in ms],run_time=rt)
        self.clear()
    def flat(self): self.stop_ambient_camera_rotation(); self.set_camera_orientation(phi=0,theta=-90*DEGREES,zoom=1)
    def solid(self): self.set_camera_orientation(phi=66*DEGREES,theta=-60*DEGREES)
def surf(ax,f,x,y,res=16,op=.75,c=(BL,DB)):
    return Surface(lambda u,v: ax.c2p(u,v,f(u,v)),u_range=x,v_range=y,resolution=(res,res),fill_opacity=op,checkerboard_colors=list(c),stroke_width=.4,stroke_color=G)
def wall(ax,pts,c=R,op=.85):
    """vertical slice: pts=[(x,y,z),...] along the cut; filled down to the floor"""
    a=[ax.c2p(*p) for p in pts]; return Polygon(*a,ax.c2p(pts[-1][0],pts[-1][1],0),ax.c2p(pts[0][0],pts[0][1],0),fill_color=c,fill_opacity=op,stroke_color=c,stroke_width=2)
