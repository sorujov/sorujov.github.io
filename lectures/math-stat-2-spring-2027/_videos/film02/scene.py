from film import *
L=4.3
class Stage(Base):
    """3D picture centred on the world origin, drawn at screen offset off; flat things through fix()."""
    def stage(self,sx=-3.2,sy=-.3,phi=66,theta=-40):
        cam=self.camera; self.ox=ValueTracker(sx); self.oy=ValueTracker(sy); pp=type(cam).project_points; vt=type(cam).get_value_trackers
        cam.project_points=lambda p: pp(cam,p)+np.array([self.ox.get_value(),self.oy.get_value(),0.])
        cam.get_value_trackers=lambda: vt(cam)+[self.ox,self.oy]
        self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES)
    def ori(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else VGroup(*m)
    def hud(self,fn): m=always_redraw(fn); self.add_fixed_in_frame_mobjects(m); self.remove(m); return m
    def live(self,m,fn):
        def u(x):
            v=fn()
            if abs(v-x.get_value())>1e-9: x.set_value(v); self.camera.add_fixed_in_frame_mobjects(x)
        m.add_updater(u); return m
    def ball(self,fn):
        m=always_redraw(fn); self.camera.add_fixed_orientation_mobjects(m); return m
    def drop(self,*ms,rt=.5,also=()):
        for m in ms: m.clear_updaters()
        self.play(*[FadeOut(m) for m in ms],*also,run_time=rt)
def frame2(x0,y0,w,h,xr,yr):
    """flat axes: returns group and map (x,y)->screen"""
    c=lambda x,y: np.array([x0+w*(x-xr[0])/(xr[1]-xr[0]),y0+h*(y-yr[0])/(yr[1]-yr[0]),0])
    return VGroup(Line(c(xr[0],yr[0]),c(xr[1],yr[0]),color=G,stroke_width=3),Line(c(xr[0],yr[0]),c(xr[0],yr[1]),color=G,stroke_width=3)),c
F1=lambda a:3*a*a-2*a**3
f1=lambda a:6*a*(1-a)
kk=lambda a,t:t*(2*F1(a)-1)
cond=lambda b,a,t:2*b*(1+kk(a,t)*(2*b*b-1))
mean=lambda a:2/3+2/15*kk(a,1)
nn=lambda v,m,s:np.exp(-(v-m)**2/(2*s*s))/(s*np.sqrt(2*np.pi))
B=np.linspace(0,1,41)
HZ=.68
P=lambda a,b,z=0: np.array([L*(a-.5),L*(b-.5),HZ*z-1.2])
QX=lambda a:a/2.2*L/2; QY=lambda b:(b-2.1)*L/7.4
Q=lambda a,b,z=0: np.array([QX(a),QY(b),z*8.2-1.2])
class Film(Stage):
    def construct(self):
        self.stage(0,.1); self.t=ValueTracker(.3); self.dep=0; self.run()
    # ---- pieces
    def roof(self,t): return Surface(lambda u,v:P(u,v,f1(u)*cond(v,u,t)),u_range=[0,1],v_range=[0,1],resolution=(18,14),fill_opacity=.5,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
    def slice(self,a,t,c=R,op=.8,sw=4): return Polygon(*[P(a,b,f1(a)*cond(b,a,t)) for b in B],P(a,1),P(a,0),fill_color=c,fill_opacity=op,stroke_color=c,stroke_width=sw)
    def floor(self):
        e=[(0,0),(1,0),(1,1),(0,1),(0,0)]
        self.edges=[Line(P(*e[i]),P(*e[i+1]),color=W if i in(0,1) else G,stroke_width=4 if i in (0,1) else 2) for i in range(4)]
        self.labs=self.ori(T("motor",30).move_to(P(.45,-.17)),T("property",30).move_to(P(1.27,.5)))
        self.nums=self.ori(M("0",28,G).move_to(P(-.02,-.1)),M("1",28,G).move_to(P(1.03,-.1)),M("1",28,G).move_to(P(1.1,1.0)))
    def panel(self):
        self.fr,self.c=frame2(1.5,-2.35,4.6,4.1,(0,1),(0,3.7)); c=self.c
        self.frl=VGroup(T("property",28).next_to(c(.5,0),DOWN,buff=.42),M("0",28,G).next_to(c(0,0),DOWN,buff=.12),M("1",28,G).next_to(c(1,0),DOWN,buff=.12),
            M(r"\tfrac12",28,G).next_to(c(.5,0),DOWN,buff=.08)); self.frl[0].shift(DOWN*.22)
        self.fix(self.fr,self.frl)
    def flat2(self,a,t,s=1,c=Y,op=.3,sw=5): return Polygon(*[self.c(b,s*cond(b,a,t)) for b in B],self.c(1,0),self.c(0,0),color=c,fill_opacity=op,stroke_width=sw)
    def tail(self,a,t): return Polygon(self.c(.5,0),*[self.c(b,cond(b,a,t)) for b in np.linspace(.5,1,25)],self.c(1,0),stroke_width=0,fill_color=Y,fill_opacity=.55)
    # ---- clips
    def c0(self):
        x0,wd,h=-4.2,7.2,.8
        o=[Rectangle(width=wd,height=h,color=G,stroke_width=3).move_to([x0+wd/2,y,0]) for y in (1.0,-1.6)]
        n=[T(s,40).next_to(r,UP,buff=.25).align_to(r,LEFT) for s,r in zip(("Motor claims","Property claims"),o)]
        sub=T("share of the budget",30,G).next_to(o[0],UP,buff=.28).align_to(o[0],RIGHT)
        m=ValueTracker(.02); p=ValueTracker(.02)
        bar=lambda tr,r,c,op:self.hud(lambda:Rectangle(width=wd*tr.get_value(),height=h,stroke_width=0,fill_color=c,fill_opacity=op).move_to([x0+wd*tr.get_value()/2,r.get_y(),0]))
        b1,b2=bar(m,o[0],BL,.9),bar(p,o[1],Y,.45)
        pc=T("80%",48,BL).next_to(o[0],RIGHT,buff=.35); q=T("?",72,Y).next_to(o[1],RIGHT,buff=.5)
        self.fix(*o,*n,sub,pc,q)
        self.play(FadeIn(n[0]),Create(o[0]),FadeIn(sub),run_time=.8)
        self.on('property'); self.play(FadeIn(n[1]),Create(o[1]),run_time=.7)
        self.on('Motor claims',.2); self.add(b1); self.play(m.animate.set_value(.8),run_time=2.2)
        self.on('eighty'); self.play(FadeIn(pc,scale=1.3),run_time=.5)
        self.on('Should'); self.add(b2); self.play(FadeIn(q),p.animate.set_value(.5),run_time=.9)
        self.play(p.animate.set_value(.85),run_time=.8); self.play(p.animate.set_value(.35),run_time=.8); self.play(p.animate.set_value(.6),run_time=.7)
        self.k0=[*o,*n,sub,pc,q,b1,b2]
    def c1(self):
        self.floor(); e=self.edges; self.drop(*self.k0,rt=.5); self.play(Create(e[0]),FadeIn(self.labs[0]),FadeIn(self.nums[:2]),run_time=.9)
        self.on('property'); self.play(Create(e[1]),FadeIn(self.labs[1]),FadeIn(self.nums[2]),run_time=.7); self.play(Create(e[2]),Create(e[3]),run_time=.6)
        self.sf=self.roof(0); fl=self.sf.copy().stretch(.01,2,about_point=P(0,0)); 
        self.on('joint density'); self.play(ReplacementTransform(fl,self.sf),run_time=1.5)
        self.on('we cut'); s=self.slice(.3,0); self.play(FadeIn(s),run_time=.6)
        self.on('compare'); self.fan=VGroup(*[self.slice(a,0,R,.25,2.5) for a in np.arange(.1,.95,.1)])
        self.play(LaggedStart(*[FadeIn(x) for x in self.fan],lag_ratio=.25),FadeOut(s),run_time=1.7)
    def c2(self):
        self.panel(); t=self.t; t.set_value(.1)
        self.cut=always_redraw(lambda:self.slice(t.get_value(),self.dep)); self.play(FadeOut(self.fan),FadeIn(self.fr),FadeIn(self.frl),FadeIn(self.cut),self.ox.animate.set_value(-3.2),run_time=1)
        raw=self.hud(lambda:self.flat2(t.get_value(),0,f1(t.get_value()),R,.45)); self.add(raw)
        al=T("area",36,R).move_to([2.9,2.5,0]); an=DecimalNumber(f1(.1),2,font_size=46,color=R).next_to(al,RIGHT,buff=.3); self.fix(al,an); self.live(an,lambda:round(f1(t.get_value()),2))
        self.play(FadeIn(al),FadeIn(an),run_time=.3)
        self.on('The slice grows'); self.play(t.animate.set_value(.5),run_time=1.1); self.play(t.animate.set_value(.9),run_time=1.3)
        self.on('Rescale each'); an.clear_updaters()
        g=[self.fix(self.flat2(a,0,f1(a),R,.12,3)) for a in (.1,.2,.3,.5)]
        self.play(*[FadeIn(x) for x in g],run_time=.7)
        one=T("area 1",36,Y).move_to([3.4,2.5,0]); self.fix(one); raw.clear_updaters()
        self.on('area one'); self.play(*[Transform(x,self.flat2(.5,0,1,Y,.05,5)) for x in g],Transform(raw,self.flat2(.5,0)),FadeOut(al),FadeOut(an),FadeIn(one),run_time=1.4)
        self.remove(*g); self.on('same curve'); self.fc=raw; self.one=one
        self.play(t.animate.set_value(.15),raw.animate(rate_func=there_and_back).set_stroke(width=11),run_time=1.7)
    def c3(self):
        t=self.t; tl=self.fix(self.tail(.5,0)); ch=M(r"P(Y_2>\tfrac12)=",40).move_to([3.1,1.4,0]); n=M("0.75",50,Y).next_to(ch,RIGHT,buff=.3); self.fix(ch,n)
        self.play(t.animate.set_value(.35),run_time=1.6)
        self.on('more than half'); self.play(FadeIn(tl),run_time=.7)
        self.on('zero point'); self.play(FadeIn(ch),FadeIn(n,scale=1.3),t.animate.set_value(.5),run_time=1)
        self.on('wherever'); self.play(t.animate.set_value(.9),run_time=.75); self.play(t.animate.set_value(.2),run_time=.7)
        w=T("one shape for every slice",38,Y).move_to([3.7,3.25,0]); self.fix(w)
        self.on('This is'); self.play(FadeOut(self.one),FadeIn(w),run_time=.5); self.on('one shape'); self.play(Indicate(self.fc,color=W,scale_factor=1.03),t.animate.set_value(.7),run_time=1.1)
        self.k3=[tl,ch,n,w]
    def c4(self):
        t=self.t; tl,ch,n,w=self.k3; new=self.roof(1)
        gh=DashedLine(self.c(0,0),self.c(1,2),color=G,stroke_width=4); self.fix(gh)
        self.play(FadeOut(w),FadeOut(self.cut),FadeOut(tl),FadeOut(ch),FadeOut(n),FadeOut(self.fc),FadeIn(gh),run_time=.4)
        self.play(ReplacementTransform(self.sf,new),run_time=1.2); self.sf=new; self.dep=1; t.set_value(.2)
        lm=T("same marginals",34,G).move_to([3.8,2.9,0]); self.fix(lm)
        self.on('keep both'); self.play(FadeIn(lm),run_time=.5)
        self.on('Cut at zero'); self.cut.update(); self.play(FadeOut(lm),FadeIn(self.cut),run_time=.6)
        self.fc=self.hud(lambda:self.flat2(t.get_value(),1)); self.tl=self.hud(lambda:self.tail(t.get_value(),1))
        self.on('rescaled'); self.play(FadeIn(self.fc),run_time=.7)
        ch=M(r"P(Y_2>\tfrac12)=",40).move_to([3.1,2.7,0]); n=DecimalNumber(.6,2,font_size=50,color=Y).next_to(ch,RIGHT,buff=.3); self.fix(ch,n); self.live(n,lambda:round(.75+.1875*kk(t.get_value(),1),2))
        self.on('The chance'); self.play(FadeIn(self.tl),FadeIn(ch),FadeIn(n),run_time=.7)
        self.on('Cut at zero',n=2); self.play(t.animate.set_value(.8),run_time=2)
        self.on('zero point nine'); self.play(Indicate(ch,color=Y),run_time=.7); self.ch=[ch,n]
    def c5(self):
        t=self.t; n=self.ch
        cu=VMobject(color=Y,stroke_width=6).set_points_as_corners([P(a,mean(a),0) for a in np.linspace(.03,.97,40)])
        tri=self.hud(lambda:Triangle(color=W,fill_opacity=1,stroke_width=0).scale(.17).next_to(self.c(mean(t.get_value()),0),DOWN,buff=.02))
        dot=self.ball(lambda:Dot(P(t.get_value(),mean(t.get_value()),0),radius=.11,color=W))
        self.drop(self.tl,*n,rt=.4,also=[t.animate.set_value(.1)]); tri.update(); dot.update(); self.play(FadeIn(tri),FadeOut(self.frl[3]),FadeIn(dot),run_time=.5); self.frl.remove(self.frl[3])
        self.on('moves up',-.4); self.play(t.animate.set_value(.92),Create(cu),run_time=2.6)
        w=M(r"\mathrm{Cov}(Y_1,Y_2)>0",46,Y).move_to([3.8,2.7,0]); self.fix(w)
        self.on('Covariance'); self.play(FadeIn(w[0][:-2]),run_time=.6); self.on('positive'); self.play(FadeIn(w[0][-2:],scale=1.4),run_time=.5)
        ar=VGroup(T("reserve",38,R),Arrow(DOWN*.4,UP*.4,color=R,buff=0,stroke_width=7)).arrange(RIGHT,buff=.25).move_to([-3.2,3.2,0]); self.fix(ar)
        self.on('the reserve'); self.play(FadeIn(ar,shift=UP*.3),run_time=.7); self.k5=[tri,dot,cu,w,ar,self.fc,self.cut,self.sf,self.fr,self.frl,*self.edges,self.labs,self.nums,*[m for m in self.mobjects if isinstance(m,DashedLine)]]; self.w5=w
    def hedge(self):
        self.hs=Surface(lambda u,v:Q(u,u*u+v,nn(u,0,1)*nn(v,0,.5)),u_range=[-2,2],v_range=[-1.35,1.35],resolution=(20,14),fill_opacity=.55,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
        e=[(-2.2,-1.6),(2.2,-1.6),(2.2,5.8),(-2.2,5.8),(-2.2,-1.6)]
        self.hf=VGroup(*[Line(Q(*e[i]),Q(*e[i+1]),color=W if i<2 else G,stroke_width=4 if i<2 else 2) for i in range(4)])
        self.hl=self.ori(T("rate move",30).move_to(Q(0,-2.6)),T("hedging\ncost",30).move_to(Q(3.55,1.6)))
        self.rg=VMobject(color=Y,stroke_width=7).set_points_as_corners([Q(a,a*a,nn(a,0,1)*nn(0,0,.5)+.004) for a in np.linspace(-2,2,60)])
    def c6(self):
        self.play(Indicate(self.w5,color=W,scale_factor=1.15),run_time=1.2); self.on('Suppose',-.6); self.drop(*self.k5,rt=.5); self.hedge(); self.set_camera_orientation(theta=-102*DEGREES,phi=44*DEGREES); self.oy.set_value(0)
        self.on('Suppose'); self.play(Create(self.hf),FadeIn(self.hl),run_time=1)
        self.on('whenever',.2); self.play(FadeIn(self.hs),run_time=1)
        fr,c=frame2(1.5,-2.2,4.6,4.3,(-2.2,2.2),(-.3,4.8)); fr[1].move_to(c(0,2.25)); self.fix(fr)
        lb=self.fix(VGroup(T("rate move",28).next_to(c(0,-.3),DOWN,buff=.2)))
        cv=lambda a,b,col:VMobject(color=col,stroke_width=8).set_points_as_corners([c(x,x*x) for x in np.linspace(a,b,40)])
        le,ri=cv(-2.1,0,R),cv(0,2.1,BL); mi=M("-",90,R).move_to(c(-1.7,.75)); pl=M("+",80,BL).move_to(c(1.7,.75)); self.fix(le,ri,mi,pl)
        self.on('The ridge'); self.play(Create(self.rg),run_time=1.9)
        self.on('The left',-.6); self.play(FadeIn(fr),FadeIn(lb),run_time=.5); self.play(Create(le),FadeIn(mi),run_time=.6)
        self.on('the right'); self.play(Create(ri),FadeIn(pl),run_time=.6)
        w=M(r"\mathrm{Cov}=0",48,Y).move_to([3.8,2.75,0]); self.fix(w)
        self.on('the covariance'); self.play(FadeIn(w[0][:-2]),run_time=.5); self.on('exactly zero',.3); self.play(FadeIn(w[0][-2:],scale=1.4),run_time=.5)
        self.k6=[fr,lb,le,ri,mi,pl,w]
    def c7(self):
        a=ValueTracker(0); V=np.linspace(-1.35,1.35,41)
        fr,c=frame2(1.5,-2.2,4.7,4.0,(-1.5,4.2),(0,1)); lb=T("hedging cost",28).next_to(c(1.35,0),DOWN,buff=.6); nu=VGroup(M("0",28,G).next_to(c(0,0),DOWN,buff=.14),M("2.25",28,G).next_to(c(2.25,0),DOWN,buff=.14)); self.fix(fr,lb,nu)
        A=a.get_value
        cut=always_redraw(lambda:Polygon(*[Q(A(),A()**2+v,nn(A(),0,1)*nn(v,0,.5)) for v in V],Q(A(),A()**2+1.35),Q(A(),A()**2-1.35),color=R,fill_opacity=.85,stroke_width=4))
        fl=self.hud(lambda:Polygon(*[c(A()**2+v,nn(v,0,.5)) for v in V],c(A()**2+1.35,0),c(A()**2-1.35,0),color=Y,fill_opacity=.35,stroke_width=5))
        self.play(*[FadeOut(x) for x in self.k6],FadeIn(fr),FadeIn(lb),FadeIn(nu),FadeIn(cut),FadeIn(fl),run_time=.6)
        self.on('Cut at one'); self.play(a.animate.set_value(1.5),run_time=1)
        self.on('either side',-.3); self.play(a.animate.set_value(-1.5),run_time=1.1); self.k7=[cut,fl,fr,lb,nu,self.hs,self.hf,self.hl,self.rg]
    def c8(self):
        self.drop(*self.k7,rt=.4)
        fr,c=frame2(-5.9,-1.6,4.6,4.0,(-2.2,2.2),(-.3,4.8)); fr[1].move_to(c(0,2.25))
        pa=VMobject(color=BL,stroke_width=8).set_points_as_corners([c(x,x*x) for x in np.linspace(-2.1,2.1,60)]); ln=Line(c(-2.2,1),c(2.2,1),color=R,stroke_width=6)
        h1=T("covariance: a straight line",32,R).move_to([-3.6,3.0,0]); self.fix(fr,pa,ln,h1)
        self.fr,self.c=frame2(1.3,-1.6,4.6,4.0,(0,1),(0,3.2)); g=[self.flat2(a,0,f1(a),BL,.08,4) for a in (.1,.2,.3,.5)]; h2=T("independence: every slice",32,Y).move_to([3.6,3.0,0]); self.fix(self.fr,h2,*g)
        self.play(FadeIn(fr),FadeIn(pa),run_time=.4); self.on('a drift'); self.play(Create(ln),FadeIn(h1),run_time=.8)
        self.on('Independence'); self.play(FadeIn(self.fr),*[FadeIn(x) for x in g],FadeIn(h2),run_time=.5); self.on('every slice',-.3)
        self.play(*[Transform(x,self.flat2(.5,0,1,Y,.12,6)) for x in g],run_time=.9)
        w=T("One shape for every slice.",44).move_to([0,-2.9,0]); self.fix(w); self.on('is the same',-.4); self.play(FadeIn(w),run_time=.5); self.end(); self.wait(.8)
