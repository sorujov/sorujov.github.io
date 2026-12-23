from film import *
from scipy.stats import norm,t as tt
X=np.array([2,3,3,4,5,5,6,7,7,8.]); Y0=np.array([6,9.5,8,12.5,11,14.5,13,16,14,15.5])
rng=np.random.default_rng(5); DR=4.5+1.5*X+rng.normal(0,1.5,(44,10)); FT=[np.polyfit(X,y,1)[::-1] for y in DR]
SA,SB,RH=1.5*np.sqrt(286/360),.25,-5/np.sqrt(28.6)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def fade(self,rt=.35):
        for m in self.mobjects: m.clear_updaters()
        ms=[m for m in self.mobjects if not isinstance(m,ValueTracker)]
        if ms: self.play(*[FadeOut(m) for m in ms],run_time=rt)
        self.clear()
    def plot(self,k,O,big=True):
        self.k=k; O=np.array([*O,0.]); P=self.P=lambda x,y:O+k*np.array([.9*x,.27*y,0])
        f=VGroup(Line(P(0,0),P(9,0),color=G,stroke_width=3),Line(P(0,0),P(0,20),color=G,stroke_width=3))
        if big:
            f.add(*[M(str(x),28,G).next_to(P(x,0),DOWN,buff=.14) for x in (0,2,5,8)],*[M(str(y),28,G).next_to(P(0,y),LEFT,buff=.14) for y in (10,20)])
            f.add(T("advisers",28,G).move_to(P(6.5,0)+DOWN*.65),T("mortgages a week",28,G).next_to(P(0,20),UP,buff=.18).align_to(P(-.3,20),LEFT))
        self.fur=f
    def ln(self,a,b,c=BL,w=6,op=1): return Line(self.P(0,a),self.P(9,a+9*b),color=c,stroke_width=w,stroke_opacity=op)
    def pts(self,ys,c=W): return VGroup(*[Dot(self.P(x,y),radius=.12,color=c) for x,y in zip(X,ys)])
    def c0(self):
        self.plot(1,(-6,-2.7)); d=self.pts(Y0); L=self.ln(4.5,1.5,Y); self.play(Create(self.fur[0]),Create(self.fur[1]),FadeIn(self.fur[2:]),run_time=.8)
        self.on('ten branches'); self.play(LaggedStart(*[FadeIn(q,scale=2.5) for q in d],lag_ratio=.12),run_time=1.2); self.on('fitted line'); self.play(Create(L),run_time=.8)
        P=self.P; b=Line([3.6,-1.5,0],[6.4,-1.5,0],color=G,stroke_width=3); u=1.9
        g=Rectangle(width=.9,height=1.5*u,fill_color=Y,fill_opacity=.85,stroke_width=0).move_to([4.3,-1.5,0],aligned_edge=DOWN); s=Rectangle(width=.9,height=u,fill_color=R,fill_opacity=.85,stroke_width=0).move_to([5.7,-1.5,0],aligned_edge=DOWN)
        gl=VGroup(T("one more",28),T("adviser",28)).arrange(DOWN,buff=.1).next_to(b,DOWN,buff=.2).set_x(4.25); sl=T("salary",28).next_to(b,DOWN,buff=.2).set_x(5.75)
        gv=T("+1.5",38,Y).next_to(g,UP,buff=.15); sv=T("1",38,R).next_to(s,UP,buff=.15)
        h=VGroup(Line(P(5,12),P(6,12),color=W,stroke_width=6),Line(P(6,12),P(6,13.5),color=R,stroke_width=8))
        self.on('one more'); self.play(Create(h[0]),run_time=.5); self.on('goes with'); self.play(Create(h[1]),run_time=.4); self.play(FadeIn(b),FadeIn(gl),GrowFromEdge(g,DOWN),run_time=.8); self.play(FadeIn(gv),run_time=.3)
        self.on("An adviser's"); self.play(FadeIn(sl),run_time=.4); self.on('eats'); self.play(GrowFromEdge(s,DOWN),run_time=.7); self.play(FadeIn(sv),run_time=.3)
        q=T("Hire?",48).move_to([5,3.1,0]); self.on('Should the'); self.play(FadeIn(q,scale=1.3),run_time=.5); self.side=VGroup(b,g,s,gl,sl,gv,sv,h,q); self.d=d; self.L=L; self.end()
    def c1(self):
        if not hasattr(self,'d'): self.plot(1,(-6,-2.7)); self.d=self.pts(Y0); self.L=self.ln(4.5,1.5,Y); self.add(self.fur,self.L,self.d)
        else: self.play(FadeOut(self.side),run_time=.4)
        d=self.d
        def new(i,rt):
            y=DR[i]; self.play(*[p.animate.move_to(self.P(x,v)) for p,x,v in zip(d,X,y)],run_time=rt*.5); l=self.ln(*FT[i],BL,4); self.play(Create(l),run_time=rt*.5); return l
        self.on('ten other'); ls=[new(0,1.7)]
        t=T("suppose: the truth",34,Y).move_to([4.7,2.9,0]); self.on('Suppose'); self.play(FadeIn(t),Indicate(self.L,color=W,scale_factor=1),self.L.animate.set_stroke(width=9),run_time=1)
        self.on('let chance'); ls.append(new(1,1.3)); self.on('And again'); ls.append(new(2,.9)); self.ls=ls; self.tr=t; self.end()
    def bundle(self):
        if not hasattr(self,'ls'): self.plot(1,(-6,-2.7)); self.L=self.ln(4.5,1.5,Y,9); self.d=self.pts(DR[2]); self.ls=[self.ln(*FT[i],BL,4) for i in range(3)]; self.tr=VGroup(); self.add(self.fur,*self.ls,self.L,self.d)
    def c2(self):
        self.bundle(); mo=[self.ln(*FT[i],BL,3,.55) for i in range(3,40)]
        self.play(FadeOut(self.d),FadeOut(self.tr),*[l.animate.set_stroke(width=3,opacity=.55) for l in self.ls],LaggedStart(*[Create(l) for l in mo],lag_ratio=.05),run_time=1.7); self.bring_to_front(self.L)
        p=Dot(self.P(5,12),radius=.16,color=R); v=DashedLine(self.P(5,0),self.P(5,12),color=R,stroke_width=4); self.on('at five'); self.play(FadeIn(p,scale=3),Create(v),run_time=.8)
        q=VGroup(self.L.copy().set_color(R)); self.on('shift a',-.1); self.play(q.animate.shift(UP*.3),run_time=.45); self.play(q.animate.shift(DOWN*.6),run_time=.6); self.play(FadeOut(q),run_time=.25)
        i=int(np.argmax([f[1] for f in FT[:40]])); a,b=FT[i]; s=self.ln(a,b,R,8); self.on('A line that'); self.play(Create(s),run_time=1.1)
        e=Dot(self.P(0,a),radius=.16,color=R); z=T("too low",34,R).next_to(e,RIGHT,buff=.75).shift(DOWN*.25); self.on('starts'); self.play(FadeIn(e,scale=3),FadeIn(z),run_time=.6); self.end()
    def hill(self,flat=1.):
        c=self.ax.c2p
        def f(r,t):
            u,v=r*np.cos(t),r*np.sin(t); b1=1.5+SB*u; b0=4.5+SA*(RH*u+np.sqrt(1-RH**2)*v); return c(.02+(b0-.02)*flat,b1,np.exp(-r*r/2))
        return Surface(f,u_range=[0,3.1],v_range=[0,TAU],resolution=(12,28),fill_opacity=.6,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
    def space(self):
        self.clear(); self.set_camera_orientation(phi=60*DEGREES,theta=-58*DEGREES,zoom=1); rt=np.array([.848,.53,0]); self.ax=ax=ThreeDAxes(x_range=[0,9.2,2],y_range=[.6,2.4,.5],z_range=[0,1,1],x_length=5.6,y_length=5,z_length=2.9,axis_config=dict(color=G,include_tip=False,include_ticks=False))
        ax.shift(rt*2.6-ax.c2p(4.5,1.5,.42)); c=ax.c2p; self.floor=Polygon(c(0,.6,0),c(9.2,.6,0),c(9.2,2.4,0),c(0,2.4,0),fill_color=DB,fill_opacity=.16,stroke_color=G,stroke_width=2)
        self.wl=Polygon(c(0,.6,0),c(0,2.4,0),c(0,2.4,1.08),c(0,.6,1.08),fill_color=W,fill_opacity=.07,stroke_color=G,stroke_width=2)
        self.xl=[T("intercept",30).move_to(c(4.5,.33,0)),T("slope",30).move_to(c(10.5,1.5,0))]; self.add_fixed_orientation_mobjects(*self.xl); self.remove(*self.xl)
        self.dots=[Sphere(radius=.055,resolution=(6,6)).set_color(Y).move_to(c(a,b,.0)) for a,b in FT[:40]]
        self.plot(.5,(-6.4,-1.5),False); self.fix(self.fur)
    def c3(self):
        self.fade(); self.space(); ls=[self.ln(*f,BL,2.5,.6) for f in FT[:40]]; self.fix(*ls); self.play(FadeIn(self.fur),*[FadeIn(l) for l in ls],FadeIn(self.floor),*[FadeIn(m) for m in self.xl],run_time=.7)
        for i,(a,b) in enumerate(FT[:2]):
            if i==0: self.on('its intercept',-.3)
            h=self.fix(self.ln(a,b,Y,7)); z=self.fix(Dot(self.P(0,a),radius=.12,color=Y)); self.play(FadeIn(h),FadeIn(z),run_time=.35); self.play(FadeIn(self.dots[i],scale=4),run_time=.45); self.play(FadeOut(h),FadeOut(z),run_time=.2)
        self.on('The points',-.1); self.play(LaggedStart(*[FadeIn(d,scale=3) for d in self.dots[2:]],lag_ratio=.04),run_time=1.5)
        self.on('stands a'); H=self.hill(); H0=H.copy().stretch(.001,2,about_point=self.ax.c2p(4.5,1.5,0)); self.add(H0); self.play(Transform(H0,H),run_time=1.6); self.remove(H0); self.add(H); self.H=H
        a=self.fix(T("steep, low",34,R).move_to([-4.6,2.4,0])); self.begin_ambient_camera_rotation(rate=-.08); c=self.ax.c2p
        r=ParametricFunction(lambda s:c(4.5+RH*SA*s,1.5+SB*s,np.exp(-s*s/2)+.03),t_range=[-2.6,2.6,.1],color=R,stroke_width=8); self.on('tilted',-.4); self.play(Create(r),FadeIn(a),run_time=1); self.on('steep goes',-.2); self.play(Indicate(a,color=W),run_time=.7)
        self.end(); self.stop_ambient_camera_rotation(); self.play(FadeOut(r),FadeOut(a),run_time=.3); self.ls3=ls
    def c4(self):
        if not hasattr(self,'H'): self.fade(); self.space(); self.H=self.hill(); self.ls3=[]; self.add(self.fur,self.floor,*self.xl,*self.dots,self.H)
        c=self.ax.c2p; self.play(FadeIn(self.wl),*[FadeOut(l) for l in self.ls3],FadeOut(self.fur),*[FadeOut(d) for d in self.dots],run_time=.6)
        self.move_camera(theta=-24*DEGREES,zoom=.95,run_time=1.5,added_anims=[Transform(self.H,self.hill(.004)),*[FadeOut(m) for m in self.xl],self.floor.animate.set_fill(opacity=.05).set_stroke(opacity=.0)])
        sl=T("slope",32).move_to(c(1.9,1.5,0)); self.add_fixed_orientation_mobjects(sl); self.remove(sl); self.play(FadeIn(sl),run_time=.3); self.on('one bell'); g=lambda s:np.exp(-s*s/2)
        b=ParametricFunction(lambda s:c(.06,1.5+SB*s,g(s)),t_range=[-3.1,3.1,.1],color=BL,stroke_width=8); self.play(Create(b),run_time=1)
        dc=[c(.1,1.5,0),c(.1,1.5,1)]; m=DashedLine(*dc,color=W,stroke_width=3); sb=Line(c(.15,1.5,g(1)),c(.15,1.75,g(1)),color=Y,stroke_width=11); self.on('Its spread'); self.play(Create(m),run_time=.4); self.play(Create(sb),run_time=.7)
        n=self.fix(T("0.25",48,Y).move_to([-4.2,1.6,0])); self.on('one quarter'); self.play(FadeIn(n,scale=1.4),run_time=.5); s=self.fix(T("standard error",40,Y).move_to([-4.2,.8,0])); self.on('standard error'); self.play(FadeIn(s),run_time=.5); self.end()
    # ---- the ruler
    def rul(self):
        self.fade(.3); self.flat(); self.Q=lambda x,h=0:np.array([-5.4+3.7*(x+.45)*1.15,-2.2+4*h,0]); Q=self.Q; self.m=ValueTracker(1.5)
        self.axl=VGroup(Line(Q(-.75),Q(2.35),color=G,stroke_width=3),*[Line(Q(k)+DOWN*.1,Q(k)+UP*.1,color=G,stroke_width=3) for k in (0,1,1.5,2)],*[M(s,32,c).next_to(Q(k),DOWN,buff=.2) for k,s,c in ((0,'0',W),(1,'1',W),(1.5,'1.5',Y),(2,'2',G))])
        self.pdf=lambda s,h:(1-h)*norm.pdf(s)/norm.pdf(0)+h*tt.pdf(s,8)/tt.pdf(0,8)*tt.pdf(0,8)/norm.pdf(0); self.h=ValueTracker(0)
        self.bl=always_redraw(lambda:self.cv(-.75,2.35)); self.mk=Line(Q(1.5),Q(1.5,1.32),color=Y,stroke_width=6); self.ml=T("our slope",32,Y).next_to(self.mk,UP,buff=.12)
        self.zl=T("no effect",28,G).move_to(Q(0)+DOWN*.95); self.ol=T("salary covered",28,G).move_to(Q(1)+DOWN*.95+LEFT*.2)
    def cv(self,a,b):
        xs=np.linspace(max(a,self.m.get_value()-.98),min(b,self.m.get_value()+.98),70); h=self.h.get_value(); p=[self.Q(x,self.pdf((x-self.m.get_value())/.25,h)) for x in xs]
        return VMobject(color=BL,stroke_width=6).set_points_as_corners(p)
    def steps(self,a,n,c,y): return VGroup(*[DoubleArrow(self.Q(a+.25*i,y),self.Q(a+.25*(i+1),y),buff=0,color=c,stroke_width=6,tip_length=.17,max_stroke_width_to_length_ratio=20) for i in range(n)])
    def c5(self):
        self.rul(); self.play(FadeIn(self.axl),FadeIn(self.bl),Create(self.mk),FadeIn(self.ml),run_time=.7)
        self.on('Put the bell'); self.play(self.m.animate.set_value(0),run_time=1.2); self.on('where advisers'); self.play(FadeIn(self.zl),run_time=.4)
        s=self.steps(0,6,W,1.1); n=VGroup(*[M(str(i+1),32).next_to(s[i],UP,buff=.08) for i in range(6)]); self.on('Our slope'); self.play(LaggedStart(*[AnimationGroup(FadeIn(s[i],shift=RIGHT*.3),FadeIn(n[i])) for i in range(6)],lag_ratio=.55),run_time=2)
        t=T("almost never",38,R).move_to(self.Q(1.95,.45)+RIGHT*.2); self.on('almost never'); self.play(FadeIn(t),run_time=.4); self.play(Indicate(self.mk,color=R,scale_factor=1.1),run_time=.7); self.end(); self.s6=VGroup(s,n); self.play(FadeOut(t),FadeOut(self.s6),run_time=.3)
    def c6(self):
        if not hasattr(self,'bl'): self.rul(); self.m.set_value(0); self.add(self.axl,self.bl,self.mk,self.ml,self.zl)
        self.on('about one'); self.play(Flash(self.Q(1),color=W,line_length=.3),FadeIn(self.ol),run_time=.6); r=Dot(self.Q(1),radius=.13,color=R); self.on('covers'); self.play(FadeIn(r,scale=3),run_time=.5)
        self.on('Put the bell'); self.play(self.m.animate.set_value(1),run_time=1.1); s=self.steps(1,2,W,1.08); n=VGroup(*[M(str(i+1),32).next_to(s[i],UP,buff=.08) for i in range(2)]); self.on('only two'); self.play(LaggedStart(*[AnimationGroup(FadeIn(s[i],shift=RIGHT*.3),FadeIn(n[i])) for i in range(2)],lag_ratio=.6),run_time=1.1)
        g=self.cv(-.75,2.35).set_stroke(G,3); self.on('The spread'); self.play(FadeIn(g),FadeOut(s),FadeOut(n),run_time=.5); self.on('estimated'); self.play(self.h.animate.set_value(1),run_time=1.5)
        xs=np.linspace(1.5,2.0,40); a=Polygon(*[self.Q(x,self.pdf((x-1)/.25,1)) for x in xs],self.Q(2.0),self.Q(1.5),fill_color=R,fill_opacity=.9,stroke_width=0); self.on('chance goes'); self.play(FadeIn(a),run_time=.6); self.bring_to_front(self.bl,self.mk)
        t=T("4 in 100",44,R).move_to(self.Q(1.98,.42)); self.on('four times'); self.play(FadeIn(t,scale=1.3),run_time=.5); self.play(Indicate(a,color=R,scale_factor=1.2),run_time=.7); self.end(); self.extra=VGroup(g,a,t,r); self.play(FadeOut(VGroup(t,g)),run_time=.3); self.a=a
    def c7(self):
        if not hasattr(self,'a'):
            if not hasattr(self,'bl'): self.rul(); self.m.set_value(1); self.h.set_value(1); self.add(self.axl,self.bl,self.mk,self.ml,self.zl,self.ol); self.a=VGroup()
        s=self.steps(0,6,G,1.22); self.s2=self.steps(1,2,Y,1.07); self.play(FadeIn(s),run_time=.5); self.on('but it',-.2); self.play(FadeIn(self.s2),run_time=.4); self.on('closer'); self.play(Indicate(self.s2,color=W,scale_factor=1.15),run_time=.7); self.end(); self.play(FadeOut(s),run_time=.3)
    def c8(self):
        if not hasattr(self,'s2'): self.c7()
        d=Dot(self.Q(1.5,self.pdf(2,1)),radius=.17,color=Y); self.play(FadeOut(self.s2),FadeOut(self.a),self.mk.animate.set_stroke(opacity=.3),run_time=.5); self.on('one draw'); self.play(FadeIn(d,scale=3),run_time=.4); self.play(d.animate.move_to(self.Q(1.5)),run_time=.6)
        l=DashedLine(self.Q(1),self.Q(1,1.0),color=R,stroke_width=5); self.on('from the value'); self.play(Create(l),self.ol.animate.set_color(R),run_time=.8); self.on('and measure',-.3); self.play(FadeIn(self.s2),run_time=.6); t=T("2 standard errors",38,Y).next_to(self.Q(.96,1.07),LEFT,buff=.1); self.on('standard errors'); self.play(FadeIn(t),run_time=.5); self.end(); self.wait(1)
