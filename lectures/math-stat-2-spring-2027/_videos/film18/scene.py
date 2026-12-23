from film import *
from math import comb
H=7.5
def pm(p,y,n=10): return comb(n,y)*p**y*(1-p)**(n-y)
def P(p,y,h=0.): return np.array([(p-.5)*6.8,(y-5)*.66,h*H-1.5])
TH,PH=-57*DEGREES,66*DEGREES
RV=np.array([-np.sin(TH),np.cos(TH),0])
PA=.05
def sheet(y,p1=.95,c=BL,op=.3,sw=3):
    xs=np.linspace(PA,max(p1,PA+.002),max(3,int(50*(p1-PA))+2)); pts=[P(p,y,pm(p,y)) for p in xs]
    return VGroup(Polygon(*pts,P(xs[-1],y),P(xs[0],y),fill_color=c,fill_opacity=op,stroke_width=0),VMobject(stroke_color=c,stroke_width=sw).set_points_as_corners(pts))
def bar(p,y,c=Y): h=pm(p,y); return Polygon(P(p,y-.3),P(p,y+.3),P(p,y+.3,h),P(p,y-.3,h),fill_color=c,fill_opacity=.9,stroke_color=c,stroke_width=1.5)
# flat plot
X0,Y0=-5.4,-2.5
def F(p,r): return np.array([X0+10.8*p,Y0+5.0*r,0])      # r: height relative to the peak
PK=pm(.3,3)
def rel(p,n): 
    if p<=0 or p>=1: return 0.
    return float(np.exp(n*(.3*np.log(p/.3)+.7*np.log((1-p)/.7))))
def fcurve(n,c=Y,op=.3,sw=6):
    xs=np.linspace(0,1,161); pts=[F(x,rel(x,n)) for x in xs]
    return VGroup(Polygon(*pts,fill_color=c,fill_opacity=op,stroke_width=0),VMobject(stroke_color=c,stroke_width=sw).set_points_as_corners(pts))
class Film(Base):
    def construct(self): self.flat(); self.run()
    def ori(self,*m):
        self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    # 0: ten loans
    def c0(self):
        sq=VGroup(*[RoundedRectangle(width=.85,height=.85,corner_radius=.12,fill_color=BL,fill_opacity=.8,stroke_width=0) for _ in range(10)]).arrange(RIGHT,buff=.25).move_to([0,1.7,0])
        self.play(LaggedStart(*[FadeIn(s,shift=UP*.3) for s in sq],lag_ratio=.12),run_time=1.4)
        self.on('three of them'); self.play(LaggedStart(*[sq[i].animate.set_fill(R,1) for i in(2,5,6)],lag_ratio=.4),run_time=1.0)
        q=lambda p:np.array([-4.5+9*p,-1.6,0]); ln=Line(q(0),q(1),color=G,stroke_width=5); e=VGroup(M('0',34,G).next_to(q(0),DOWN,buff=.25),M('1',34,G).next_to(q(1),DOWN,buff=.25)); t=T('chance of default',34,G).move_to([0,-2.9,0])
        self.on('What is the chance'); self.play(Create(ln),FadeIn(e),FadeIn(t),run_time=.8)
        def mk(p,c,s): d=Dot(q(p),radius=.16,color=c); return VGroup(d,M(s,42,c).next_to(d,UP,buff=.25))
        a=mk(.3,Y,'0.3'); self.on('Three in ten'); self.play(FadeIn(a,scale=1.6),run_time=.5)
        b,c=mk(.2,W,'0.2'),mk(.4,W,'0.4'); self.on('why is that'); self.play(Indicate(a,color=W),run_time=.8)
        self.on('two in ten'); self.play(FadeIn(b,scale=1.6),run_time=.4); self.on('or four'); self.play(FadeIn(c,scale=1.6),run_time=.4); self.end(); self.clear_all(.35)
    # 1: bars at p=0.3
    def c1(self):
        self.set_camera_orientation(phi=PH,theta=TH,zoom=.84,frame_center=RV*.5+np.array([0,0,-.35]))
        fl=Polygon(P(0,-.5),P(1,-.5),P(1,10.5),P(0,10.5),stroke_color=G,stroke_width=3,fill_color=W,fill_opacity=.04)
        self.yn=self.ori(*[M(str(y),32,G).move_to(P(1.07,y)) for y in(0,3,6,10)]); self.pn=self.ori(*[M(s,32,G).move_to(P(v,-1.2)) for s,v in(('0',0),('0.5',.5),('1',1))])
        self.yl=self.ori(T('defaults',36).move_to(P(1.27,5.2))); self.pl=self.ori(M('p',50).move_to(P(.72,-1.7)))
        self.fl=fl; self.play(Create(fl),run_time=.9)
        self.on('chance of default p'); self.play(FadeIn(self.pl),*[FadeIn(m) for m in self.pn],run_time=.6)
        tk=Line(P(.3,-.5),P(.3,10.5),color=Y,stroke_width=5); self.pv=self.fix(M('p=0.3',46,Y).move_to([-5.2,3.0,0]))
        self.on('If p is'); self.play(Create(tk),FadeIn(self.pv),run_time=.8); self.tk=tk
        self.bs=[bar(.3,y) for y in range(11)]
        self.on('these bars'); self.play(FadeIn(self.yl),*[FadeIn(m) for m in self.yn],LaggedStart(*[GrowFromPoint(b,P(.3,y)) for y,b in enumerate(self.bs)],lag_ratio=.12),run_time=2.0)
        self.on('number of defaults'); self.play(Indicate(self.yl,color=Y),run_time=.8)
        s=self.fix(M(r'\text{sum}=1',46,W).move_to([-5.2,2.2,0]))
        self.on('Together'); self.play(FadeIn(s),*[b.animate(rate_func=there_and_back).set_fill(W) for b in self.bs],run_time=1.1); self.end(); self.sm=s
    # 2: sweep
    def c2(self):
        t=ValueTracker(.3); g=VGroup(*self.bs)
        g.add_updater(lambda m:[b.become(bar(t.get_value(),y)) for y,b in enumerate(m)]); self.tk.add_updater(lambda m:m.put_start_and_end_on(P(t.get_value(),-.5),P(t.get_value(),10.5)))
        self.remove(*self.bs); self.add(g)
        self.play(t.animate.set_value(PA),FadeOut(self.pv),FadeOut(self.sm),run_time=.9)
        sh=VGroup(*[sheet(y,PA) for y in range(11)]); sh.add_updater(lambda m:[s.become(sheet(y,t.get_value())) for y,s in enumerate(m)]); self.add(sh)
        self.play(t.animate.set_value(.95),run_time=max(2.,self.cue('One direction')-(self.renderer.time-self.t0)-.2),rate_func=linear)
        sh.clear_updaters(); g.clear_updaters(); self.tk.clear_updaters(); self.sh=sh
        self.play(FadeOut(g),FadeOut(self.tk),run_time=.3)
        self.on('is p',-.1); self.play(Indicate(self.pl,color=Y,scale_factor=1.5),run_time=.8)
        self.on('number of defaults'); self.play(Indicate(self.yl,color=Y,scale_factor=1.25),run_time=.8)
        ht=self.fix(T('height = probability',38).move_to([-4.0,3.2,0])); self.on('the height'); self.play(FadeIn(ht),run_time=.5); self.end(); self.ht=ht
    # 3: keep one curve
    def c3(self):
        k=sheet(3,.95,Y,.55,7)
        self.on('Three loans defaulted'); self.play(FadeOut(self.sh[3]),FadeIn(k),run_time=.7)
        o=[self.sh[i] for i in range(11) if i!=3]
        self.on('let the others'); self.play(LaggedStart(*[FadeOut(s,shift=IN*.6) for s in o],lag_ratio=.12),FadeOut(self.ht),run_time=1.0)
        self.on('The data are',-.6); self.move_camera(phi=90*DEGREES,theta=-90*DEGREES,zoom=1.1,frame_center=[0,0,0],run_time=1.3,added_anims=[FadeOut(m) for m in(*self.yn,self.yl,*self.pn,self.pl)])
        xs=np.linspace(PA,.95,161); pr=[self.camera.project_point(P(p,3,pm(p,3)))*np.array([1,1,0]) for p in xs]
        z0=self.camera.project_point(P(.5,3))[1]
        self.clear(); self.flat(); self.set_camera_orientation(phi=0,theta=-90*DEGREES,zoom=1,frame_center=ORIGIN)
        g=VGroup(Polygon(*pr,[pr[-1][0],z0,0],[pr[0][0],z0,0],fill_color=Y,fill_opacity=.45,stroke_width=0),VMobject(stroke_color=Y,stroke_width=7).set_points_as_corners(pr)); self.add(g)
        self.cv=fcurve(10); self.ax=VGroup(Line(F(0,0),F(1,0),color=G,stroke_width=4),*[M(f'{v:g}',34,G).move_to(F(v,0)+DOWN*.4) for v in(0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1)]); self.xl=M('p',46).move_to(F(1,0)+[.55,0,0])
        self.play(ReplacementTransform(g,self.cv),FadeIn(self.ax),FadeIn(self.xl),run_time=.6)
        d=Dot(F(.15,rel(.15,10)),radius=.14,color=W); u=ValueTracker(.15); d.add_updater(lambda m:m.move_to(F(u.get_value(),rel(u.get_value(),10))))
        lk=T('likelihood, given 3 defaults in 10',38,Y).move_to([2.7,3.2,0])
        self.on('only p moves'); self.play(FadeIn(d),run_time=.15); self.play(u.animate.set_value(.6),run_time=.7)
        self.on('This curve is'); self.play(FadeIn(lk),run_time=.5); self.end(); self.d,self.u,self.lk=d,u,lk
    # 4: climb
    def c4(self):
        def st(p,s,c,sd): 
            l=DashedLine(F(p,0),F(p,rel(p,10)),color=c,stroke_width=5); return l,M(s,42,c).next_to(F(p,rel(p,10)),sd,buff=.28)
        self.play(self.u.animate.set_value(.35),run_time=.9)
        self.on('were zero',-.3); self.play(self.u.animate.set_value(.1),run_time=.9); a,at=st(.1,r'0.057',W,UL); self.on('six percent',-.4); self.play(Create(a),FadeIn(at),run_time=.5)
        self.on('At zero point six'); self.play(self.u.animate.set_value(.6),run_time=.9); b,bt=st(.6,r'0.042',W,UR); self.on('four percent',-.4); self.play(Create(b),FadeIn(bt),run_time=.5)
        self.on('At zero point three'); self.play(self.u.animate.set_value(.3),run_time=.9); c,ct=st(.3,r'0.267',R,UL); self.on('twenty seven',-.2); self.play(Create(c),FadeIn(ct),run_time=.5)
        self.on('The top is'); self.play(Flash(F(.3,1),color=R,line_length=.35,flash_radius=.35),self.d.animate.set_color(R),run_time=.8)
        self.on('what happened'); self.play(Indicate(self.lk,color=W,scale_factor=1.06),run_time=.9)
        h=M(r'\hat p=0.3',56,R).move_to([3.5,1.5,0]); ml=T('maximum likelihood estimate',34,R).move_to([3.5,.6,0])
        self.on('maximum likelihood'); self.play(FadeIn(h),FadeIn(ml),run_time=.6); self.end(); self.d.clear_updaters()
        self.old=[a,at,b,bt,ct,h,ml]; self.top=c
    # 5: not a distribution
    def c5(self):
        self.play(*[FadeOut(m) for m in self.old],run_time=.5)
        self.on('no distribution',-.2); self.play(self.cv[0].animate.set_fill(opacity=.75),run_time=1.0)
        s=M(r'\text{area}=\tfrac{1}{11}',56,Y).move_to([2.6,1.4,0]); self.on('The area'); self.play(FadeIn(s),run_time=.5); self.on('one eleventh'); self.play(Indicate(s,color=W),run_time=.8)
        self.on('It only ranks'); self.play(self.cv[0].animate.set_fill(opacity=.12),FadeOut(s),run_time=.4)
        ls=VGroup(*[Line(F(p,0),F(p,rel(p,10)),color=interpolate_color(ManimColor(G),ManimColor(R),rel(p,10)),stroke_width=16) for p in(.6,.1,.5,.2,.4,.3)])
        self.play(LaggedStart(*[Create(l) for l in ls],lag_ratio=.35),FadeOut(self.top),run_time=2.2); self.end(); self.old=[ls,self.d]
    # 6: more data
    def c6(self):
        self.play(*[FadeOut(m) for m in self.old],FadeOut(self.lk),self.cv[0].animate.set_fill(opacity=.2),run_time=.5)
        r=T('height relative to the peak',30,G).move_to([3.6,3.4,0]); l1=T('3 of 10',38,Y).move_to(F(.5,.75)+[.55,0,0]); self.play(FadeIn(r),FadeIn(l1),run_time=.4)
        n=ValueTracker(10); g=fcurve(10,R,.3); g.add_updater(lambda m:m.become(fcurve(n.get_value(),R,.3)))
        l2=T('30 of 100',38,R).move_to(F(.12,.75)+[-.75,0,0]); self.on('one hundred loans'); self.play(FadeIn(l2),run_time=.4)
        ln=DashedLine(F(.3,0),F(.3,1.08),color=W,stroke_width=4); self.on('The peak stays'); self.play(Create(ln),run_time=.7)
        self.on('but the hill'); self.add(g); self.play(n.animate.set_value(100),run_time=2.2); g.clear_updaters()
        def br(se,y,c): return VGroup(Line(F(.3-se,y),F(.3+se,y),color=c,stroke_width=8),*[Line(F(.3+s*se,y)+DOWN*.14,F(.3+s*se,y)+UP*.14,color=c,stroke_width=6) for s in(-1,1)])
        b1,b2=br(.1449,.4,Y),br(.0458,.18,W); s1=M(r'\pm\,0.14',42,Y).move_to([1.55,F(0,.4)[1],0]); s2=M(r'\pm\,0.046',42,W).move_to([-.2,F(0,.18)[1],0])
        self.on('The standard error',-.2); self.play(GrowFromCenter(b1),run_time=.7); self.on('one four',-.4); self.play(FadeIn(s1),run_time=.4)
        self.on('to below'); self.play(ReplacementTransform(b1.copy(),b2),run_time=.8); self.play(FadeIn(s2),run_time=.4); self.end(); self.old=[r,b1,b2,s1,s2,l1,l2]; self.g,self.ln=g,ln
    # 7: closing
    def c7(self):
        a=T('Peak: the estimate.',44,R).move_to([3.45,2.2,0]); b=T('Sharpness: how far to trust it.',34,W).move_to([3.45,1.35,0])
        self.play(*[FadeOut(m) for m in self.old],FadeIn(a),Flash(F(.3,1),color=R,line_length=.35,flash_radius=.35),run_time=.8)
        self.on('Its sharpness'); self.play(FadeIn(b),self.g[0].animate.set_fill(opacity=.65),run_time=.8); self.end(); self.wait(1.3)
