from film import *
L=4.0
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
    def drop(self,*ms,rt=.5,also=()):
        for m in ms: m.clear_updaters()
        self.play(*[FadeOut(m) for m in ms],*also,run_time=rt)
def frame2(x0,y0,w,h,xr,yr):
    """flat axes: returns group and map (x,y)->screen"""
    c=lambda x,y: np.array([x0+w*(x-xr[0])/(xr[1]-xr[0]),y0+h*(y-yr[0])/(yr[1]-yr[0]),0])
    return VGroup(Line(c(xr[0],yr[0]),c(xr[1],yr[0]),color=G,stroke_width=3),Line(c(xr[0],yr[0]),c(xr[0],yr[1]),color=G,stroke_width=3)),c

HZ=1.45
P=lambda a,b,z=0: np.array([L*(a-.5),L*(b-.5),HZ*z-.7])
F=lambda u:u*u/2 if u<=1 else 1-(2-u)**2/2
f=lambda u:u if u<=1 else 2-u
def ends(u): lo,hi=max(u-1,0),min(u,1); return (hi,lo),(lo,hi)
def poly(pts,z,c,o,s=2): return Polygon(*[P(a,b,z) for a,b in pts],color=c,fill_opacity=o,stroke_width=s)
def side(p,q,z,c,o,s=2): return Polygon(P(*p),P(*q),P(*q,z),P(*p,z),color=c,fill_opacity=o,stroke_width=s)
def prism(u,z=1,c=R,o=.6):
    A,B=ends(u); lo=max(u-1,0); hi=min(u,1)
    return VGroup(side((1 if u>1 else hi,0),A,z,c,o),side((0,1 if u>1 else hi),B,z,c,o),side(A,B,z,c,.9),poly([(0,0),(hi,0),A,B,(0,hi)],z,c,o))
def strip(u,v,c=Y):
    """volume between the lines u<v"""
    a,b=ends(u); p,q=ends(v); m1=[(1,0)] if u<1<v else []; m2=[(0,1)] if u<1<v else []
    return VGroup(side((m1 or [a])[0],p,1,c,.8,1),side((m2 or [b])[0],q,1,c,.8,1),side(p,q,1,c,.85,1),poly([a]+m1+[p,q]+m2+[b],1,c,.9,1))
class Film(Stage):
    def construct(self): self.stage(0,-.1,phi=60,theta=38); self.u=ValueTracker(.5); self.run()
    def c0(self):
        X=lambda d:-5.0+5*d; c=ValueTracker(.01); r=ValueTracker(.01); C,Ro=c.get_value,r.get_value; y=0
        ax=VGroup(Line([X(0),-1,0],[X(2)+.3,-1,0],color=G,stroke_width=3),*[Line([X(d),-1.12,0],[X(d),-.88,0],color=G,stroke_width=3) for d in (0,1,2)]); nu=VGroup(*[M(str(d),34,G).move_to([X(d),-1.5,0]) for d in (0,1,2)]); da=T("days",30,G).move_to([X(2)+.95,-1.5,0])
        rc=lambda a,b,col:Rectangle(width=max(b-a,.01)*5,height=1.1,stroke_width=0,fill_color=col,fill_opacity=.9).move_to([(X(a)+X(b))/2,y,0])
        b1=self.hud(lambda:rc(0,C(),BL)); b2=self.hud(lambda:rc(C(),C()+Ro(),Y)); b3=self.hud(lambda:rc(max(1.5,C()),max(1.5,C())+max(C()+Ro()-1.5,.0),R))
        l1=T("customs",38,BL); l2=T("road",38,Y); l1.add_updater(lambda m:m.move_to([X(C()/2),1.0,0])); l2.add_updater(lambda m:m.move_to([X(C()+Ro()/2),1.0,0])); self.fix(ax,nu,da,l1,l2)
        self.play(Create(ax),FadeIn(nu),FadeIn(da),run_time=1.2)
        self.on('Customs'); self.add(b1); self.play(c.animate.set_value(.7),FadeIn(l1),run_time=1.4)
        self.on('the road'); self.add(b2); self.play(r.animate.set_value(.5),FadeIn(l2),run_time=1.4)
        dl=DashedLine([X(1.5),-1.2,0],[X(1.5),2.0,0],color=R,stroke_width=5); dt=T("1.5 days",38,R).next_to(dl,UP,buff=.15); pe=T("penalty",46,R).move_to([X(1.5)+1.9,1.75,0]); q=T("how often?",48).move_to([0,-2.7,0]); self.fix(dl,dt,pe,q)
        self.on('If the total'); self.add(b3); self.play(Create(dl),FadeIn(dt),run_time=.6); self.play(c.animate.set_value(.9),r.animate.set_value(.85),run_time=1.5)
        self.on('penalty',-.2); self.play(FadeIn(pe,scale=1.3),run_time=.4)
        self.on('How often'); self.play(FadeIn(q),FadeOut(pe),c.animate.set_value(.4),r.animate.set_value(.6),run_time=.8); self.play(c.animate.set_value(.8),r.animate.set_value(.9),run_time=.7); self.gone=[ax,nu,da,b1,b2,b3,l1,l2,dl,dt,q]
    def c1(self):
        E=lambda p,q,c=W,w=3:Line(P(*p),P(*q),color=c,stroke_width=w)
        self.drop(*self.gone,rt=.4); sq=[E((0,1),(1,1),W,4),E((1,0),(1,1),W,4),E((0,0),(1,0),G),E((0,0),(0,1),G)]
        self.lb=self.ori(T("customs",32,BL).move_to(P(.5,1.2)),T("road",32,Y).move_to(P(1.2,.5))); self.nu=self.ori(M("0",28,G).move_to(P(-.0,1.12)),M("0",28,G).move_to(P(1.12,0)),M("1",28,G).move_to(P(1.09,1.09)))
        self.play(Create(sq[0]),FadeIn(self.lb[0]),run_time=.7); self.play(Create(sq[1]),FadeIn(self.lb[1]),FadeIn(self.nu),run_time=.7); self.play(Create(sq[2]),Create(sq[3]),run_time=.5)
        rg=np.random.default_rng(3); q=rg.uniform(size=(90,2)); d=VGroup(*[Dot(P(a,b),radius=.06,color=W) for a,b in q]); p0=(.7,.45)
        g=VGroup(DashedLine(P(.7,1),P(.7,.45),color=BL,stroke_width=4),DashedLine(P(1,.45),P(.7,.45),color=Y,stroke_width=4)); d0=Dot(P(*p0),radius=.11,color=R)
        self.on('every container'); self.play(Create(g),run_time=.7); self.play(FadeIn(d0,scale=2),run_time=.4); self.play(LaggedStart(*[FadeIn(x,scale=2) for x in d],lag_ratio=.02),run_time=1.5)
        o=.16; self.box=VGroup(side((0,1),(1,1),1,BL,o),side((1,0),(1,1),1,BL,o),poly([(0,0),(1,0),(1,1),(0,1)],1,BL,.3))
        fl=VGroup(side((0,1),(1,1),.01,BL,o),side((1,0),(1,1),.01,BL,o),poly([(0,0),(1,0),(1,1),(0,1)],.01,BL,.3))
        self.on('flat roof',-.3); self.play(FadeOut(g),FadeOut(d0),ReplacementTransform(fl,self.box),run_time=1.4)
        h=self.ori(M("1",36,BL).move_to(P(1.0,-.12,.5))); self.play(FadeIn(h),run_time=.3); self.h=h
        v=T("probability = volume",40,BL).move_to([0,3.2,0]); self.fix(v); self.on('Probability is'); self.play(FadeOut(d),FadeIn(v),run_time=.7); self.play(Indicate(self.box,color=W,scale_factor=1.03),run_time=1); self.v=v; self.sq=sq
    def c2(self):
        t=M(r"y_1+y_2=\tfrac12",48,Y).move_to([0,3.1,0]); self.fix(t); A,B=ends(.5)
        self.on('exactly one half',-.3); self.play(FadeOut(self.v),FadeIn(t),FadeOut(self.box),FadeOut(self.h),run_time=.6)
        pt=VGroup(*[Dot(P(a,.5-a),radius=.09,color=Y) for a in (.05,.15,.25,.35,.45)]); self.play(LaggedStart(*[FadeIn(x,scale=2.5) for x in pt],lag_ratio=.25),run_time=1)
        ln=Line(P(*A),P(*B),color=Y,stroke_width=8); self.on('slanted'); self.play(Create(ln),run_time=.7)
        fl=poly([(0,0),A,B],0,R,.6); self.on('Behind the'); self.play(FadeIn(fl),FadeOut(pt),run_time=.8)
        self.on('the total is smaller'); self.play(Indicate(fl,color=W,scale_factor=1.02),run_time=.9)
        z=ValueTracker(.01); pr=always_redraw(lambda:prism(.5,z.get_value())); self.on('So the volume'); self.add(pr); self.play(z.animate.set_value(1),FadeIn(self.box),FadeOut(fl),run_time=1.5)
        w=M(r"P(U\le \tfrac12)=\tfrac18",48,R).move_to([0,3.1,0]); self.fix(w); self.on('the probability'); self.play(FadeOut(t),FadeIn(w),run_time=.7)
        self.on('at most'); self.play(Indicate(w,color=W),run_time=.9); pr.clear_updaters(); self.pr=pr; self.ln=ln; self.w=w
    def panel(self,h=3.6):
        self.fr,self.c=frame2(1.6,-2.1,4.5,h,(0,2),(0,1)); c=self.c
        self.tk=VGroup(*[M(str(i),30,G).next_to(c(i,0),DOWN,buff=.15) for i in (0,1,2)],M("1",30,G).next_to(c(0,1),LEFT,buff=.15),T("total, days",28).next_to(c(1,0),DOWN,buff=.6)); self.fix(self.fr,self.tk)
    def Fc(self,u,c=R): return VMobject(color=c,stroke_width=6).set_points_as_corners([self.c(x,F(x)) for x in np.linspace(0,max(u,.002),60)])
    def c3(self):
        U=self.u.get_value; self.remove(self.pr); pr=always_redraw(lambda:prism(max(U(),.002))); self.add(pr); self.pr=pr
        ln=always_redraw(lambda:Line(P(*ends(max(U(),.002))[0]),P(*ends(max(U(),.002))[1]),color=Y,stroke_width=8)); self.remove(self.ln); self.add(ln); self.ln=ln
        self.panel(); ti=M("F_U(u)",44,R).move_to([3.85,2.7,0]); self.fix(ti); self.play(self.ox.animate.set_value(-3.35),FadeOut(self.w),FadeIn(self.fr),FadeIn(self.tk),self.u.animate.set_value(0),run_time=1.1)
        cu=self.hud(lambda:self.Fc(U())); d=self.hud(lambda:Dot(self.c(U(),F(U())),radius=.13,color=W)); self.add(cu,d); self.cu=cu; self.d=d
        self.on('The volume',-.6); self.play(self.u.animate.set_value(2),run_time=4.2,rate_func=linear)
        self.on('distribution function',-.2); self.play(FadeIn(ti),run_time=.6); self.ti=ti
    def c4(self):
        self.play(self.u.animate.set_value(1.5),run_time=1.1); K=strip(1.5,2)
        co=VGroup(poly([(1,.5),(1,1),(.5,1)],1,Y,.75),side((1,.5),(1,1),1,Y,.75),side((.5,1),(1,1),1,Y,.75))
        self.on('Only a corner'); self.play(FadeIn(co),run_time=.7)
        hs=self.ori(M(r"\tfrac12",40,Y).move_to(P(1.13,.8)),M(r"\tfrac12",40,Y).move_to(P(.8,1.13))); self.on('two sides'); self.play(FadeIn(hs),FadeOut(self.nu[2]),run_time=.6)
        self.on('one half'); self.play(Indicate(hs,color=W),run_time=.7)
        gap=self.fix(Line(self.c(1.5,.875),self.c(1.5,1),color=Y,stroke_width=8)); e=M(r"\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac18",46,Y).move_to([-3.35,3.0,0]); self.fix(e)
        self.on('Its volume'); self.play(FadeIn(e),Create(gap),run_time=.7)
        bx=VGroup(*[Rectangle(width=.45,height=.3,color=BL,fill_opacity=.8,stroke_width=1) for _ in range(8)]).arrange(RIGHT,buff=.12).move_to([3.85,2.6,0]); self.fix(bx)
        self.on('One container',-.2); self.play(FadeOut(self.ti),LaggedStart(*[FadeIn(b) for b in bx],lag_ratio=.1),run_time=.8); self.play(bx[5].animate.set_color(R).scale(1.25),run_time=.5); self.x=[co,hs,gap,e,bx]
    def c5(self):
        self.drop(self.cu,self.d,*self.x,rt=.4,also=[self.u.animate.set_value(0),FadeIn(self.nu[2])]); self.cu.clear_updaters()
        sp=VGroup(Square(.01,stroke_width=0)); bars=VGroup(); s=.2
        steps=[('Slowly at first',3),('Fastest in the',4),('Then slowly',3)]; k=0
        for ph,n in steps:
            self.on(ph,-.35)
            for _ in range(n):
                a,b=k*s,(k+1)*s; h=(F(b)-F(a))/s; A,B=self.c(a,0),self.c(b,h); bar=Rectangle(width=B[0]-A[0],height=B[1]-A[1],color=Y,fill_opacity=.55,stroke_width=2).move_to((A+B)/2); self.fix(bar)
                st=strip(a+1e-6,b-1e-6); self.play(FadeIn(st),FadeIn(bar,shift=UP*.15),*( [FadeOut(sp)] if k else []),run_time=.5); self.u.set_value(b); sp=st; bars.add(bar); k+=1
        ti=M("f_U(u)",44,Y).move_to([3.85,2.7,0]); self.fix(ti); self.on('the density',-.2); self.play(FadeIn(ti),FadeOut(sp),run_time=.6); self.bars=bars; self.ti=ti
    def c6(self):
        tr=VMobject(color=BL,stroke_width=8).set_points_as_corners([self.c(0,0),self.c(1,1),self.c(2,0)]); self.fix(tr); self.play(Create(tr),run_time=1); self.play(self.bars.animate.set_opacity(.18),run_time=.4)
        S=lambda x,n,c:VGroup(Line([x,2.55,0],[x+1.5,2.55,0],color=G,stroke_width=3),Rectangle(width=1.5,height=.6,color=c,fill_opacity=.4,stroke_width=4).move_to([x+.75,2.85,0]),T(n,28,c).move_to([x+.75,3.42,0]))
        i1,i2=S(-5.2,"customs",BL),S(-2.9,"road",Y); self.fix(i1,i2); self.on('Each time'); self.play(FadeIn(i1),FadeIn(i2),FadeOut(self.pr.clear_updaters()),FadeOut(self.ln.clear_updaters()),run_time=.9)
        ls=self.fix(DashedLine(self.c(1,0),self.c(1,1),color=Y,stroke_width=5)); st=strip(.9,1.1); s2=strip(1.8,2-1e-6)
        self.on('one day'); self.play(Create(ls),run_time=.6); self.on('many pairs'); self.play(FadeIn(st),run_time=.7); self.play(Indicate(st,color=W,scale_factor=1.02),run_time=.8)
        self.on('few come'); self.play(FadeOut(st),FadeIn(s2),run_time=.7); self.play(Indicate(s2,color=W,scale_factor=1.05),run_time=.7); self.x=[i1,i2,ls,s2]; self.tr=tr
    def c7(self):
        self.drop(*self.x,rt=.35); u=.5; m=VGroup(side((.5,0),(.5,.5),1,R,.8),side((0,.5),(.5,.5),1,R,.8),poly([(0,0),(.5,0),(.5,.5),(0,.5)],1,R,.6)); hy=[(1,.3)]+[(a,.3/a) for a in np.linspace(1,.3,14)][1:]
        p=VGroup(side((1,0),(1,.3),1,R,.7,1),side((0,1),(.3,1),1,R,.7,1),*[side(hy[i],hy[i+1],1,R,.85,0) for i in range(13)],poly([(0,0),(1,0)]+hy+[(0,1)],1,R,.6))
        a=M(r"\max(Y_1,Y_2)",46,R).move_to([-3.35,3.0,0]); b=M(r"Y_1Y_2",46,R).move_to([-3.35,3.0,0]); s=M(r"Y_1+Y_2",46,R).move_to([-3.35,3.0,0]); self.fix(a,b,s)
        self.play(FadeIn(m),FadeIn(a),run_time=.6); self.on('other regions'); self.play(FadeOut(m),FadeOut(a),FadeIn(p),FadeIn(b),run_time=.6)
        U=self.u.get_value; self.u.set_value(.6); pr=always_redraw(lambda:prism(max(U(),.002))); ln=always_redraw(lambda:Line(P(*ends(max(U(),.002))[0]),P(*ends(max(U(),.002))[1]),color=Y,stroke_width=8))
        self.on('Find the'); self.play(FadeOut(p),FadeOut(b),FadeIn(s),FadeOut(self.tr),FadeOut(self.bars),FadeOut(self.ti),FadeIn(ln),FadeIn(pr),run_time=.7)
        cu=self.hud(lambda:self.Fc(U())); de=self.hud(lambda:VMobject(color=BL,stroke_width=6).set_points_as_corners([self.c(x,f(x)) for x in np.linspace(0,max(U(),.002),61)])); lF=M("F_U",42,R).move_to([5.95,1.95,0]); lf=M("f_U",42,BL).move_to([6.05,-.8,0]); self.fix(lF,lf)
        self.on('measure'); self.add(cu); self.play(self.u.animate.set_value(2),FadeIn(lF),run_time=1.4)
        self.on('differentiate'); fd=self.fix(VMobject(color=BL,stroke_width=6).set_points_as_corners([self.c(0,0),self.c(1,1),self.c(2,0)])); self.play(Create(fd),FadeIn(lf),run_time=.9)
        w=T("Density: how fast probability is swept up.",38,Y).move_to([0,-3.62,0]); self.fix(w); self.on('A density'); cu.clear_updaters(); self.play(FadeIn(w),FadeOut(s),self.tk[4].animate.set_opacity(0),run_time=.6)
        self.u.set_value(.002); d=self.hud(lambda:Dot(self.c(U(),f(U())),radius=.14,color=Y)); self.add(d); self.play(self.u.animate.set_value(1.35),run_time=2.1,rate_func=linear); self.end(); self.wait(.8)
