from film import *
from scipy.stats import norm
phi=norm.pdf; C=24+norm.ppf(.95)
pw=lambda m,n: 1-norm.cdf(norm.ppf(.95)-(m-24)*np.sqrt(n)/6)
class Film(Base):
    def construct(self): self.flat(); self.run()
    # flat stage: the two bells
    def bell(self,m,c,w=6):
        return self.ax.plot(lambda x:phi(x-m),x_range=[20,30,.05],color=c,stroke_width=w)
    def area(self,m,a,b,c,op=.75):
        xs=np.linspace(a,b,60); p=[self.ax.c2p(x,phi(x-m)) for x in xs]
        return Polygon(*p,self.ax.c2p(b,0),self.ax.c2p(a,0),fill_color=c,fill_opacity=op,stroke_width=0)
    def stage(self):
        self.ax=Axes(x_range=[20,30,1],y_range=[0,.42,1],x_length=13,y_length=3.9,axis_config=dict(color=G,include_tip=False,stroke_width=3))
        self.ax.y_axis.set_opacity(0); self.ax.move_to([0,-.75,0])
        self.tk=VGroup(*[M(str(k),30,G).next_to(self.ax.c2p(k,0),DOWN,buff=.2) for k in (22,23,24,25,26,27,28)])
        self.hl=T("mean of 36 repairs, hours",28,G).move_to([0,-3.45,0])
        self.b0=self.bell(24,BL); self.b1=self.bell(26,R)
        self.l0=T("promise holds",30,BL).next_to(self.ax.c2p(23.2,.36),LEFT,buff=.2)
        self.l1=T("truth is 26",30,R).next_to(self.ax.c2p(26.8,.36),RIGHT,buff=.2)
    def need(self):
        if not hasattr(self,'ax'): self.stage(); self.add(self.ax,self.tk,self.hl,self.b0,self.b1,self.l0,self.l1)
    def c0(self):
        rng=np.random.default_rng(12); s=rng.normal(26,6,36); s=np.clip(s,11,42)
        ax=NumberLine(x_range=[8,44,4],length=12.6,color=G,stroke_width=3,include_ticks=True).move_to([0,-2.2,0])
        tk=VGroup(*[M(str(k),30,G).next_to(ax.n2p(k),DOWN,buff=.2) for k in range(12,44,4)]); lab=T("hours to repair",30,G).move_to([0,-3.3,0])
        pro=DashedLine(ax.n2p(24),ax.n2p(24)+UP*4.3,color=BL,stroke_width=5); pl=T("promise: 24",36,BL).next_to(pro,UP,buff=.12).shift(LEFT*1.4)
        self.at(.2); self.play(Create(ax),FadeIn(tk),FadeIn(lab),run_time=1)
        self.on('twenty four'); self.play(Create(pro),FadeIn(pl),run_time=.8)
        w=1.2; cnt={}; dots=VGroup()
        for v in s:
            b=round(v/w); cnt[b]=cnt.get(b,0)+1; dots.add(Dot(ax.n2p(b*w)+UP*(.27*cnt[b]),radius=.12,color=W))
        self.on('A regulator'); self.play(LaggedStart(*[FadeIn(d,shift=DOWN*1.2) for d in dots],lag_ratio=.06),run_time=2.3)
        tr=Line(ax.n2p(24),ax.n2p(24)+UP*3.3,color=R,stroke_width=7)
        self.on('Suppose'); self.play(FadeIn(tr),run_time=.4); self.play(tr.animate.move_to(ax.n2p(26)+UP*1.65),run_time=1.1)
        tl=T("truth: 26",36,R).next_to(tr,UP,buff=.12).shift(RIGHT*1.5); self.on('twenty six',-.3); self.play(FadeIn(tl),run_time=.5)
        q=T("Will the test notice?",42,Y).move_to([3.9,2.75,0]); self.on('Will the'); self.play(FadeIn(q),run_time=.35)
        self.old=VGroup(ax,tk,lab,pro,pl,tr,tl,q); self.dots=dots; self.end()
    def c1(self):
        self.stage(); d=Dot(self.ax.c2p(25,0),radius=.17,color=Y)
        if hasattr(self,'old'):
            self.play(FadeOut(self.old),*[x.animate.move_to(d.get_center()).set_color(Y) for x in self.dots],run_time=1.1); self.remove(*self.dots)
        self.add(d); self.play(FadeIn(self.ax),FadeIn(self.tk),FadeIn(self.hl),run_time=.5)
        self.on('If the promise'); self.play(d.animate.move_to(self.ax.c2p(23.4,0)),run_time=.6); self.play(Create(self.b0),FadeIn(self.l0),run_time=1.5)
        self.on('twenty four'); a=DashedLine(self.ax.c2p(24,0),self.ax.c2p(24,phi(0)),color=BL); self.play(Create(a),run_time=.6)
        self.on('If the truth'); self.play(d.animate.move_to(self.ax.c2p(26.3,0)),run_time=.6); self.play(Create(self.b1),FadeIn(self.l1),run_time=1.2)
        b=DashedLine(self.ax.c2p(26,0),self.ax.c2p(26,phi(0)),color=R); self.play(Create(b),run_time=.35)
        self.end(); self.play(FadeOut(VGroup(a,b,d)),run_time=.3)
    def patch(self,m=24,c=Y):
        p=self.p.get_value(); a,b=24+norm.ppf(p),24+norm.ppf(min(p+.05,.99995)); return self.area(m,a,b,c,.9)
    def c2(self):
        self.need(); self.play(self.b1.animate.set_stroke(opacity=.25),self.l1.animate.set_opacity(.25),run_time=.5)
        t=T("false alarms to spend: 5%",42,Y).move_to([0,3.2,0]); self.on('five percent'); self.play(FadeIn(t),run_time=.5)
        self.p=ValueTracker(.02); pa=always_redraw(self.patch); self.on('So we may'); self.play(FadeIn(pa),run_time=.5)
        self.play(self.p.animate.set_value(.85),run_time=2.3); self.play(self.p.animate.set_value(.2),run_time=1.4)
        self.play(self.p.animate.set_value(.475),run_time=1.0); self.pa=pa; self.t2=t; self.end()
    def c3(self):
        self.need()
        if not hasattr(self,'pa'): self.p=ValueTracker(.475); self.pa=self.patch(); self.t2=VGroup(); self.add(self.pa)
        self.play(self.b1.animate.set_stroke(opacity=1),self.l1.animate.set_opacity(1),FadeOut(self.t2),run_time=.5)
        self.on('narrow strip'); self.play(Indicate(self.pa,color=Y,scale_factor=1.1),run_time=.8)
        a=T("cost 5%",42,Y).move_to([-1.7,3.2,0]); self.on('It costs'); self.play(FadeIn(a),run_time=.4)
        s=self.area(26,24-.0627,24+.0627,R,1).set_stroke(R,3); self.on('red bell'); self.play(FadeIn(s),run_time=.4)
        ar=Arrow(self.ax.c2p(24.0,.05)+RIGHT*1.5+UP*.9,self.ax.c2p(24.12,.055),color=R,buff=.05,stroke_width=6); self.play(GrowArrow(ar),run_time=.6)
        b=T("gain 0.7%",42,R).move_to([1.7,3.2,0]); self.on('less than once',-.4); self.play(FadeIn(b),run_time=.4)
        self.end(); self.pa.clear_updaters(); self.play(FadeOut(VGroup(a,b,s,ar)),FadeOut(self.pa),run_time=.3)
    def c4(self):
        self.need(); x=ValueTracker(23.2); ax=self.ax
        l=always_redraw(lambda:Line(ax.c2p(x.get_value(),0)+LEFT*.07,ax.c2p(x.get_value(),phi(x.get_value()-24))+LEFT*.07,color=BL,stroke_width=11))
        r=always_redraw(lambda:Line(ax.c2p(x.get_value(),0)+RIGHT*.07,ax.c2p(x.get_value(),phi(x.get_value()-26))+RIGHT*.07,color=R,stroke_width=11))
        co=T("cost",40,BL); ga=T("gain",40,R); sl=T("/",40); eq=T("price",40,Y); g=VGroup(eq,co,sl,ga).arrange(RIGHT,buff=.25).move_to([-1.2,3.2,0])
        co.align_to(ga,UP); num=DecimalNumber(1,num_decimal_places=2,font_size=48,color=Y).move_to([2.5,3.2,0])
        x.set_value(24.7); num.add_updater(lambda m:m.set_value(np.exp(2*(25-x.get_value()))).move_to([2.0,3.2,0],aligned_edge=LEFT))
        self.on('blue height'); self.play(FadeIn(l),FadeIn(co),run_time=.5); self.on('red height'); self.play(FadeIn(r),FadeIn(ga),run_time=.5)
        self.on('Cost over'); self.play(FadeIn(sl),FadeIn(eq),FadeIn(num),run_time=.4); self.play(x.animate.set_value(24),run_time=.9)
        self.on('it falls'); self.play(x.animate.set_value(27.6),run_time=2)
        self.on('So buy'); u=ValueTracker(28.6)
        f=always_redraw(lambda:self.area(24,u.get_value(),29.95,Y,.95)); g2=always_redraw(lambda:self.area(26,u.get_value(),29.95,R,.35)); num.clear_updaters()
        self.play(FadeOut(VGroup(l,r,g,num)),run_time=.3); self.add(g2,f); self.bring_to_front(self.b0,self.b1)
        sp=T("spent",42,Y).move_to([-1.1,3.2,0]); pc=DecimalNumber(0,num_decimal_places=1,font_size=48,color=Y,unit=r"\%"); pc.add_updater(lambda m:m.set_value(100*(1-norm.cdf(u.get_value()-24))).move_to([.2,3.2,0],aligned_edge=LEFT))
        self.play(FadeIn(sp),FadeIn(pc),run_time=.3); self.play(u.animate.set_value(C),run_time=max(1,self.cue('is spent',end=True)-(self.renderer.time-self.t0)),rate_func=linear)
        self.play(Indicate(pc,color=W),run_time=.4); pc.clear_updaters(); f.clear_updaters(); g2.clear_updaters(); self.f=f; self.g2=g2; self.sp=VGroup(sp,pc); self.end()
    def reg(self):
        if not hasattr(self,'f'): self.f=self.area(24,C,29.95,Y,.95); self.g2=self.area(26,C,29.95,R,.35); self.sp=VGroup(); self.add(self.g2,self.f)
    def c5(self):
        self.need(); self.reg(); ax=self.ax; ln=Line(ax.c2p(C,0),ax.c2p(C,.46),color=W,stroke_width=5); t=T("25.6",38).next_to(ln,UP,buff=.1)
        self.play(FadeOut(self.sp),Create(ln),run_time=.7); self.on('twenty five point'); self.play(FadeIn(t),run_time=.4)
        self.on('The red area'); self.play(self.g2.animate.set_fill(opacity=.8),run_time=.8)
        p=T("power 0.64",44,R).move_to([4.7,2.9,0]); self.on('zero point six'); self.play(FadeIn(p,scale=1.2),run_time=.5)
        self.on('No other'); self.play(Circumscribe(p,color=R,buff=.15),run_time=1.4)
        ms=self.area(26,21.5,C,G,.75); mt=T("missed 0.36",44,W).move_to([-4.4,2.9,0]); self.on('Yet the'); self.add(ms); self.bring_to_back(ms); self.play(FadeIn(ms),run_time=.7)
        self.on('more than one'); self.play(FadeIn(mt,scale=1.2),run_time=.5); self.end(); self.junk=VGroup(ln,t,p,ms,mt)
    def c6(self):
        self.need(); self.reg(); mu=ValueTracker(26.0)
        if hasattr(self,'junk'): self.play(FadeOut(self.junk),run_time=.3)
        self.remove(self.b1,self.g2,self.f)
        b1=always_redraw(lambda:self.bell(mu.get_value(),R,5)); g2=always_redraw(lambda:self.area(mu.get_value(),C,29.95,R,.75)); f=self.f
        ax=self.ax; self.add(g2,f,b1); grp=VGroup(ax,self.b0,f); 
        self.play(FadeOut(self.tk),FadeOut(self.hl),FadeOut(self.l0),FadeOut(self.l1),grp.animate.scale(.5).move_to([-3.5,-.6,0]),mu.animate.set_value(24),run_time=1)
        p=Axes(x_range=[24,28,1],y_range=[0,1,.5],x_length=4.8,y_length=3.6,axis_config=dict(color=G,include_tip=False,stroke_width=3)); p.move_to([3.7,-.1,0])
        pl=VGroup(*[M(str(k),28,G).next_to(p.c2p(k,0),DOWN,buff=.15) for k in (24,26,28)],M("1",28,G).next_to(p.c2p(24,1),LEFT,buff=.15),T("true mean",28,G).next_to(p.c2p(26,0),DOWN,buff=.6),T("power",30,R).next_to(p.c2p(24,1),UP,buff=.25))
        self.play(FadeIn(p),FadeIn(pl),run_time=.4)
        d=always_redraw(lambda:Dot(p.c2p(mu.get_value(),pw(mu.get_value(),36)),radius=.11,color=Y))
        tr=always_redraw(lambda:p.plot(lambda t:pw(t,36),x_range=[24,max(24.02,mu.get_value()),.02],color=R,stroke_width=6)); self.add(tr,d)
        self.on('Slide the',.0); self.play(mu.animate.set_value(28),run_time=max(.8,self.cue('The curve starts')-.3-(self.renderer.time-self.t0)))
        z=Dot(p.c2p(24,.05),radius=.13,color=Y); zl=T("0.05",30,Y).next_to(z,LEFT,buff=.15).shift(UP*.1); self.on('The curve starts'); self.play(FadeIn(z,scale=2.5),FadeIn(zl),run_time=.6)
        self.on('climbs',-.3); self.play(MoveAlongPath(z,tr.copy()),run_time=max(.6,self.cue('Let the sample')-.5-(self.renderer.time-self.t0)))
        for m in (b1,g2,d,tr): m.clear_updaters()
        self.play(*[FadeOut(m) for m in (grp,b1,g2,p,pl,d,tr,z,zl)],run_time=.4); self.space(); sx=self.sx
        self.add(sx,*self.sl); self.play(Create(self.cv[2]),run_time=.6)
        self.on('The curves join',-.6); self.play(LaggedStart(*[Create(c) for i,c in enumerate(self.cv) if i!=2],lag_ratio=.25),run_time=1.3)
        self.play(FadeIn(self.sf),run_time=.8); self.begin_ambient_camera_rotation(rate=.03); self.end()
    def space(self):
        self.clear(); self.solid(); self.set_camera_orientation(zoom=.9); sx=ThreeDAxes(x_range=[24,28,1],y_range=[0,120,40],z_range=[0,1,.5],x_length=6,y_length=6,z_length=3.6,axis_config=dict(color=G,include_tip=False)); sx.shift(DOWN*.3+LEFT*1.4-sx.c2p(26,60,.5)+OUT*.25); self.sx=sx
        self.sf=surf(sx,pw,[24,28],[4,120],18,.6)
        self.cv=[ParametricFunction(lambda t,n=n:sx.c2p(t,n,pw(t,n)),t_range=[24,28,.1],color=R if n==36 else W,stroke_width=6 if n==36 else 3) for n in (4,16,36,78,120)]
        P=[("true mean",30,W,(26,-24,0)),("24",26,G,(24,-8,0)),("28",26,G,(28,-8,0)),("sample size",30,W,(29.1,66,0)),("36",26,G,(28.38,34,0)),("120",26,G,(28.45,118,0)),("power",30,R,(24,0,1.12)),("1",26,G,(23.85,0,1))]
        self.sx.add(Line(sx.c2p(28,0,0),sx.c2p(28,120,0),color=G,stroke_width=2),*[Line(sx.c2p(28,k,0),sx.c2p(28.12,k,0),color=G,stroke_width=3) for k in (36,120)])
        self.sl=[T(s,z,c).move_to(sx.c2p(*q)) for s,z,c,q in P]; self.add_fixed_orientation_mobjects(*self.sl)
    def full(self):
        if not hasattr(self,'sx'): self.space(); self.add(self.sx,*self.sl,*self.cv,self.sf); self.begin_ambient_camera_rotation(rate=.03)
    def c7(self):
        self.full(); sx=self.sx; ns=np.linspace(4,120,40)
        w=wall(sx,[(26,n,pw(26,n)) for n in ns],Y,.45); self.sf.set_fill(opacity=.35); self.play(FadeIn(w),run_time=.9)
        n=ValueTracker(36); d=always_redraw(lambda:Sphere(radius=.17,resolution=(10,10)).set_color(R).move_to(sx.c2p(26,n.get_value(),pw(26,n.get_value())+.03)))
        a=self.fix(VGroup(T("36 repairs",36),T("power 0.64",40,R)).arrange(DOWN,buff=.2).move_to([5,2.4,0])); b=self.fix(VGroup(T("78 repairs",36),T("power 0.90",40,R)).arrange(DOWN,buff=.2).move_to([5,.4,0]))
        self.on('Thirty six'); self.play(FadeIn(d),FadeIn(a[0]),run_time=.5); self.on('zero point six'); self.play(FadeIn(a[1]),run_time=.4)
        self.on('Seventy eight'); self.play(n.animate.set_value(78),FadeIn(b[0]),run_time=1.1); self.on('zero point nine'); self.play(FadeIn(b[1]),run_time=.4); self.end()
        d.clear_updaters(); self.play(*[FadeOut(m) for m in (a,b,w,d)],run_time=.3)
    def c8(self):
        self.full(); sx=self.sx; e=Line(sx.c2p(24,4,.05),sx.c2p(24,120,.05),color=Y,stroke_width=12)
        a=self.fix(T("Level: false alarms",38,Y).move_to([.6,3.45,0])); b=self.fix(T("Power: true alarms",38,R).move_to([.6,2.9,0]))
        self.play(Create(e),FadeIn(a),run_time=.8); self.on('The power'); self.play(self.sf.animate.set_fill(R,opacity=.6),FadeIn(b),run_time=.7)
        self.play(*[c.animate.set_stroke(Y,6) for c in self.cv[2:]],run_time=.8); self.end(); self.wait(1)
