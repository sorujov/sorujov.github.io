from film import *
from scipy.stats import norm,t as tt
X=np.array([2,3,3,4,5,5,6,7,7,8.]); Y0=np.array([6,9.5,8,12.5,11,14.5,13,16,14,15.5]); HS=6.2; Q8=tt.ppf(.975,8)
rng=np.random.default_rng(3); FT=[np.polyfit(X,4.5+1.5*X+rng.normal(0,1.5,10),1)[::-1] for _ in range(30)]
P=lambda x,y,z=0.: np.array([(x-4.6)*1.2,(y-11)*.245,z*HS])
mu=lambda x:4.5+1.5*x
FC=P(6.0,10.8,.12)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def base(self):
        self.ax=VGroup(Line(P(0,0),P(9,0),color=G,stroke_width=3),Line(P(0,0),P(0,22),color=G,stroke_width=3))
        self.tk=VGroup(*[M(str(x),28,G).next_to(P(x,0),DOWN,buff=.14) for x in (2,4,6,8)],*[M(str(y),28,G).next_to(P(0,y),LEFT,buff=.14) for y in (10,20)],T("advisers",28,G).move_to(P(5,0)+DOWN*.62),T("mortgages a week",28,G).next_to(P(0,22),UP,buff=.15).align_to(P(-.2,22),LEFT))
        self.L=Line(P(0,4.5),P(9,18),color=BL,stroke_width=6); self.pt=[Dot(P(x,y),radius=.11,color=W) for x,y in zip(X,Y0)]
    def bell(self,x,m,sd,c,f=norm.pdf,op=.6,cut=.95,w=3.6):
        s=np.linspace(-w,w,61); p=[P(x,m+sd*u,min(f(u)/sd,cut)) for u in s]
        return Polygon(*p,P(x,m+w*sd),P(x,m-w*sd),fill_color=c,fill_opacity=op,stroke_color=c,stroke_width=4)
    t8=staticmethod(lambda u:tt.pdf(u,8))
    def bar(self,x,h,c,w=11,m=16.5): return VGroup(Line(P(x,m-h),P(x,m+h),color=c,stroke_width=w),*[Line(P(x-.1,m+k),P(x+.1,m+k),color=c,stroke_width=6) for k in (-h,h)])
    def tilt(self,rt=1.5,extra=[]):
        self.move_camera(phi=64*DEGREES,theta=-28*DEGREES,zoom=1.06,frame_center=FC,run_time=rt,added_anims=extra)
        if not hasattr(self,'xl'): self.xl=[T("advisers",30).move_to(P(4.5,-3.2)),T("mortgages",30).move_to(P(-.3,27.5)),T("8",30,G).move_to(P(8,-1.4))]
        self.add_fixed_orientation_mobjects(*self.xl); self.remove(*self.xl)
    def need3(self):
        """rebuilds the tilted stage when a single clip is drafted"""
        if not hasattr(self,'xl'):
            self.base(); self.tilt(.2); self.add(self.ax,self.L,*self.pt,*self.xl); self.blue=self.bell(8,16.5,.887,BL,self.t8); self.bb=self.bar(8.0,Q8*.887,BL); self.b2=self.fix(M(r"16.5\pm 2",50,BL).move_to([-4.6,2.6,0])); self.add(self.blue,self.bb,self.b2)
    def c0(self):
        self.base(); v=DashedLine(P(8,0),P(8,16.5),color=Y,stroke_width=5); d=Dot(P(8,0),radius=.16,color=Y); self.play(Create(self.ax),FadeIn(self.tk),run_time=.9)
        self.on('eight'); self.play(Indicate(self.tk[3],color=Y,scale_factor=1.8),FadeIn(d,scale=3),run_time=.8)
        q=T("?",64,Y).move_to(P(8.6,13)); self.on('How many'); self.play(FadeIn(q,scale=1.4),run_time=.5); self.play(Wiggle(q),run_time=.8)
        self.on('Ten older'); self.play(LaggedStart(*[FadeIn(p,scale=2.5) for p in self.pt],lag_ratio=.1),run_time=1.1); self.on('a line'); self.play(Create(self.L),run_time=.7)
        self.on('at eight'); self.play(FadeOut(q),Create(v),d.animate.move_to(P(8,16.5)),run_time=1.2); n=T("16.5",44,Y).next_to(d,UL,buff=.12); self.on('sixteen'); self.play(FadeIn(n,scale=1.3),run_time=.4); self.end(); self.tmp=VGroup(v,d,n)
    def c1(self):
        if not hasattr(self,'ax'): self.base(); self.tmp=VGroup(); self.add(self.ax,self.tk,self.L,*self.pt)
        a=T("1  the line",38,BL).move_to([-.4,3.3,0]); b=T("2  the branch",38,R).move_to([3.6,3.3,0]); self.on('There are'); self.play(FadeOut(self.tmp),run_time=.4); self.play(LaggedStart(FadeIn(a),FadeIn(b),lag_ratio=.5),run_time=.8)
        self.on('First'); self.play(b.animate.set_opacity(.3),Indicate(a,color=W),run_time=.8)
        self.ls=[Line(P(0,f[0]),P(9,f[0]+9*f[1]),color=BL,stroke_width=2.5,stroke_opacity=.5) for f in FT]; self.ms=[Dot(P(8,f[0]+8*f[1]),radius=.07,color=Y) for f in FT]
        self.on('we do not'); self.play(Rotate(self.L.copy(),.05,about_point=P(5,12),rate_func=wiggle),run_time=1.2)
        self.on('Ten other'); self.play(LaggedStart(*[AnimationGroup(Create(l),FadeIn(m)) for l,m in zip(self.ls,self.ms)],lag_ratio=.06),run_time=2.4); self.end(); self.lab=VGroup(a,b)
    def c2(self):
        if not hasattr(self,'ls'): self.base(); self.ls=[];self.ms=[]; self.lab=VGroup(); self.add(self.ax,self.tk,self.L,*self.pt)
        self.tilt(1.5,[FadeOut(self.tk),FadeOut(self.lab),*[p.animate.set_opacity(.35) for p in self.pt]]); self.play(*[FadeIn(m) for m in self.xl],run_time=.3)
        self.blue=self.bell(8,16.5,.887,BL,self.t8); f=self.blue.copy().stretch(.01,2,about_point=P(8,16.5)); self.add(f); self.play(Transform(f,self.blue),run_time=1.1); self.remove(f); self.add(self.blue)
        self.on('uncertainty'); self.play(*[FadeOut(x) for x in self.ls+self.ms],run_time=.8); a=self.fix(T("the mean",36,BL).move_to([-4.6,3.3,0])); self.on('about the mean'); self.play(FadeIn(a),run_time=.4)
        self.bb=self.bar(8.0,Q8*.887,BL); self.on('With ninety'); self.play(Create(self.bb),run_time=1); self.b2=self.fix(M(r"16.5\pm 2",50,BL).move_to([-4.6,2.6,0])); self.on('sixteen'); self.play(FadeIn(self.b2[0][:4]),run_time=.4); self.on('plus or'); self.play(FadeIn(self.b2[0][4:]),Indicate(self.bb,color=W,scale_factor=1.05),run_time=.8); self.add(self.b2); self.lb=a; self.end()
    def c3(self):
        self.need3(); self.play(self.blue.animate.set_fill(opacity=.2).set_stroke(opacity=.4),*[p.animate.set_opacity(1) for p in self.pt],run_time=.8)
        d=Dot(P(8,16.5),radius=.15,color=Y); d2=Dot(P(8,19.1),radius=.17,color=R); self.on('one branch',-.2); self.play(FadeIn(d2,scale=3),run_time=.5)
        g=[Line(P(x,mu(x)),P(x,y),color=R,stroke_width=6) for x,y in zip(X,Y0)]; self.on('single branches'); self.play(LaggedStart(*[Create(l) for l in g],lag_ratio=.12),run_time=1.4)
        self.on('even around'); self.play(self.L.animate(rate_func=there_and_back).set_stroke(W,11),run_time=1); self.end(); self.play(*[FadeOut(l) for l in g],FadeOut(d2),run_time=.3)
    def c4(self):
        self.need3(); bs=[self.bell(x,mu(x),1.5,W,op=.22) for x in range(2,9)]; fs=[b.copy().stretch(.01,2,about_point=P(x,mu(x))) for b,x in zip(bs,range(2,9))]
        self.play(LaggedStart(*[Transform(f,b) for f,b in zip(fs,bs)],lag_ratio=.25),*[p.animate.set_opacity(.25) for p in self.pt],run_time=2.6)
        self.red=self.bell(8,16.5,1.5*1.35**.5,R,self.t8); self.on('Add this'); self.play(*[f.animate.set_opacity(.12) for f in fs[:-1]],Indicate(fs[-1],color=W,scale_factor=1.05),run_time=.8)
        self.on('uncertainty'); self.play(self.blue.animate.set_fill(opacity=.6).set_stroke(opacity=1),run_time=.7); self.on('we get'); bc=self.blue.copy(); self.play(Transform(bc,self.red),Transform(fs[-1],self.red.copy()),run_time=1.1); self.remove(bc,fs[-1]); self.add(self.red)
        self.rb=self.bar(8.35,Q8*1.5*1.35**.5,R); self.on('The interval'); self.r2=self.fix(M(r"16.5\pm 4",50,R).move_to([-4.7,-3.0,0])); self.lr=self.fix(T("the new branch",36,R).move_to([-4.7,-2.3,0])); self.play(Create(self.rb),FadeIn(self.lr),run_time=.8); self.on('doubles'); self.play(FadeIn(self.r2,scale=1.2),run_time=.5); self.on('plus or'); self.play(Indicate(self.r2,color=W),run_time=.8); self.end()
    def fade(self,rt=.4):
        for m in self.mobjects: m.clear_updaters()
        ms=[m for m in self.mobjects if not isinstance(m,ValueTracker)]
        if ms: self.play(*[FadeOut(m) for m in ms],run_time=rt)
        self.clear()
    def c5(self):
        self.fade(); self.flat(); self.set_camera_orientation(frame_center=ORIGIN)
        for sd in range(4000):   # a typical set of 40 repeated studies: 29 and 38 hits, as 73% and 95% lead us to expect
            r=np.random.default_rng(sd); e=16.5+r.normal(0,1.5*.35**.5,40); S=1.5*np.sqrt(r.chisquare(8,40)/8); y=16.5+r.normal(0,1.5,40); h1=Q8*S*.35**.5; h2=Q8*S*1.35**.5; a=abs(y-e)<h1; b=abs(y-e)<h2
            if a.sum()==29 and b.sum()==38 and (e-h2).min()>9.6 and (e+h2).max()<23.8: break
        K=lambda i,v:np.array([-5.75+.295*i,(v-16.5)*.42-.45,0]); wd=[Line(K(i,e[i]-h2[i]),K(i,e[i]+h2[i]),color=R,stroke_width=3,stroke_opacity=.75) for i in range(40)]; nr=[Line(K(i,e[i]-h1[i]),K(i,e[i]+h1[i]),color=BL,stroke_width=9) for i in range(40)]; ds=[Dot(K(i,y[i]),radius=.085,color=W) for i in range(40)]
        cap=T("40 studies, 40 new branches",32,G).move_to([0,-3.45,0]); self.on('matters'); self.play(FadeIn(cap),LaggedStart(*[AnimationGroup(FadeIn(wd[i]),FadeIn(nr[i]),FadeIn(ds[i],scale=2.5)) for i in range(40)],lag_ratio=.08),run_time=4.1)
        t1=T("narrow catches 73%",40,BL).move_to([-3.2,3.2,0]); t2=T("wide catches 95%",40,R).move_to([3.4,3.2,0])
        self.on('The narrow'); self.play(*[l.animate.set_stroke(opacity=.2) for l in wd],run_time=.6); self.on('catches'); self.play(LaggedStart(*[ds[i].animate.set_color(Y).scale(1.5) for i in range(40) if not a[i]],lag_ratio=.12),run_time=1.4); self.on('seventy'); self.play(FadeIn(t1),run_time=.5)
        self.on('The wide'); self.play(*[l.animate.set_stroke(opacity=1,width=4) for l in wd],*[l.animate.set_stroke(opacity=.3) for l in nr],run_time=.5); self.play(*[ds[i].animate.set_color(W).scale(1/1.5) for i in range(40) if b[i] and not a[i]],run_time=.5); self.on('ninety'); self.play(FadeIn(t2),run_time=.5); self.end()
    def stage(self):
        self.fade(.3); self.base(); self.set_camera_orientation(phi=64*DEGREES,theta=-28*DEGREES,zoom=1.06,frame_center=FC); self.xl=[T("advisers",30).move_to(P(4.5,-3.2)),T("mortgages",30).move_to(P(-.3,27.5)),T("8",30,G).move_to(P(8,-1.4))]; self.add_fixed_orientation_mobjects(*self.xl); self.n=ValueTracker(1); N=lambda:10**self.n.get_value()
        self.B=always_redraw(lambda:self.bell(8,16.5,1.5*np.sqrt(3.5/N()),BL,op=.7)); self.R=always_redraw(lambda:self.bell(8,16.5,1.5*np.sqrt(1+3.5/N()),R,op=.45)); self.RB=always_redraw(lambda:self.bar(8.4,1.96*1.5*np.sqrt(1+3.5/N()),R)); self.BB=always_redraw(lambda:self.bar(8.0,1.96*1.5*np.sqrt(3.5/N()),BL))
        self.cl=self.fix(T("branches",36).move_to([-5.0,3.2,0])); c=Integer(10,font_size=50,group_with_commas=False).move_to([-3.7,3.2,0],aligned_edge=LEFT); self.fix(c); self.st=True
        def u(m):
            v=int(round(N())); v=v if v<100 else int(round(v,-1))
            if v!=m.get_value(): m.set_value(v).move_to([-3.7,3.2,0],aligned_edge=LEFT); self.camera.add_fixed_in_frame_mobjects(m)
        c.add_updater(u); self.c=c; return [self.ax,self.L,self.R,self.B,self.RB,self.BB,*self.xl,self.cl,c]
    def c6(self):
        ms=self.stage(); self.play(*[FadeIn(m) for m in ms],run_time=.6); self.on('a thousand'); self.play(self.n.animate.set_value(3),run_time=4.6)
        a=self.fix(T("the line: known",36,BL).move_to([-4.3,2.4,0])); self.on('needle',-.1); self.play(FadeIn(a),run_time=.4); self.rt=self.fix(M(r"\pm 2.9",56,R).move_to([-4.7,-2.7,0])); self.on('The red'); self.play(Indicate(self.R,color=R,scale_factor=1.03),run_time=.9); self.on('plus or'); self.play(FadeIn(self.rt,scale=1.3),run_time=.5); self.a6=a; self.end()
    def c7(self):
        if not hasattr(self,'st'): self.add(*self.stage()); self.n.set_value(3); self.a6=self.rt=VGroup()
        self.play(self.n.animate.set_value(5),run_time=2.9,rate_func=linear); self.play(Indicate(self.RB,color=W,scale_factor=1.04),run_time=.8); self.end()
    def c8(self):
        if not hasattr(self,'st'): self.add(*self.stage())
        for m in self.mobjects: m.clear_updaters()
        out=[m for m in self.mobjects if m not in (self.ax,self.L) and not isinstance(m,ValueTracker)]
        self.move_camera(phi=0,theta=-90*DEGREES,zoom=1,frame_center=ORIGIN,run_time=1.1,added_anims=[FadeOut(m) for m in out]+[self.L.animate.set_stroke(width=9)]); t=T("You learn the line.",38,BL).move_to([-2.9,3.3,0]); self.play(FadeIn(t),run_time=.4)
        r=np.random.default_rng(11); xs=r.uniform(1.5,8.5,26); ys=mu(xs)+r.normal(0,1.5,26); d=[Dot(P(x,y),radius=.12,color=R) for x,y in zip(xs,ys)]; u=T("The scatter stays.",38,R).move_to([3.0,3.3,0]); self.on('The next'); self.play(FadeIn(u),LaggedStart(*[FadeIn(q,scale=3) for q in d],lag_ratio=.1),run_time=2.2); self.end(); self.wait(1.2)
