from film import *
PX=[0,1,2,3,4]; PY=[118,128,160,164,190]
sse=lambda a,b: sum((y-a-b*x)**2 for x,y in zip(PX,PY))
class Film(Base):
    def construct(self): self.flat(); self.a=ValueTracker(152); self.b=ValueTracker(0); self.run()
    # ---- the scatter, full size (k=1) or inset (k=.5)
    def plot(self,k,O,big=True):
        self.k=k; self.O=np.array([*O,0.]); P=self.P=lambda x,y:self.O+k*np.array([1.9*x,.05*(y-100),0])
        f=VGroup(Line(P(-.5,100),P(4.7,100),color=G,stroke_width=3),Line(P(-.5,100),P(-.5,204),color=G,stroke_width=3))
        z=28 if big else 22
        for x in PX: f.add(M(str(50+10*x),z,G).next_to(P(x,100),DOWN,buff=.14))
        for y in (100,150,200): f.add(M(str(y),z,G).next_to(P(-.5,y),LEFT,buff=.12))
        if big: f.add(T("size, square metres",28,G).move_to(P(2,100)+DOWN*.75),T("price, thousand manat",28,G).next_to(P(-.5,204),UP,buff=.15).align_to(P(-.7,204),LEFT))
        self.fur=f; self.pts=[Dot(P(x,y),radius=.13 if big else .09,color=W) for x,y in zip(PX,PY)]
    def ln(self,a,b,c=BL,w=6):
        x0,x1=-.5,4.7
        if abs(b)>1e-6: u,v=sorted(((94-a)/b,(207-a)/b)); x0,x1=max(x0,u),min(x1,v)
        return Line(self.P(x0,a+x0*b),self.P(x1,a+x1*b),color=c,stroke_width=w*(1 if self.k==1 else .75))
    def sq(self,i,a,b):
        y0=a+b*PX[i]; p=self.P(PX[i],y0); q=self.P(PX[i],PY[i]); s=max(abs(q[1]-p[1]),1e-3)*RIGHT
        return Polygon(p,p+s,q+s,q,fill_color=R,fill_opacity=.3,stroke_color=R,stroke_width=3)
    def live(self):
        A=lambda:(self.a.get_value(),self.b.get_value())
        self.L=always_redraw(lambda:self.ln(*A())); self.S=[always_redraw(lambda i=i:self.sq(i,*A())) for i in range(5)]
    def num(self,f,z,c,pos):
        n=Integer(round(f()),font_size=z,color=c,group_with_commas=False).move_to(pos,aligned_edge=LEFT); fx=self.is3
        def u(m):
            v=round(f())
            if v!=m.get_value(): m.set_value(v).move_to(pos,aligned_edge=LEFT); fx and self.camera.add_fixed_in_frame_mobjects(m)
        n.add_updater(u); return n
    def c0(self):
        self.is3=False; self.plot(1,(-4.6,-2.5)); cl=DashedLine(self.P(2.5,100),self.P(2.5,196),color=Y,stroke_width=5)
        t=T("75",36,Y).next_to(self.P(2.5,100),DOWN,buff=.1); q=T("?",60,Y).next_to(cl,RIGHT,buff=.2).shift(UP*1.6)
        self.at(.2); self.play(Create(self.fur[0]),Create(self.fur[1]),FadeIn(self.fur[2:]),run_time=1)
        self.on('seventy five'); self.play(Create(cl),FadeIn(t),run_time=1)
        self.on('five recent'); self.play(LaggedStart(*[FadeIn(d,scale=3) for d in self.pts],lag_ratio=.35),run_time=2.4)
        self.on('from fifty'); self.play(*[Indicate(self.fur[i],color=W,scale_factor=1.4) for i in (2,6)],run_time=1)
        self.on('What price'); self.play(FadeIn(q,scale=1.5),run_time=.5); self.play(Wiggle(q),run_time=.9)
        self.end(); self.play(FadeOut(VGroup(cl,t,q)),run_time=.3)
    def need(self):
        if not hasattr(self,'L'):
            self.is3=False
            if not hasattr(self,'fur'): self.plot(1,(-4.6,-2.5)); self.add(self.fur)
            self.live(); return False
        return True
    def c1(self):
        self.need(); self.add(*self.pts); L=self.ln(152,0); lt=T("average 152",32,BL).next_to(self.P(-.5,152),UP,buff=.12).align_to(self.P(-.35,0),LEFT)
        self.on('level line'); self.play(Create(L),run_time=1); self.on('average'); self.play(FadeIn(lt),run_time=.4)
        self.remove(L); self.add(self.L); self.bring_to_front(*self.pts)
        rs=VGroup(*[Line(self.P(x,152),self.P(x,y),color=R,stroke_width=6) for x,y in zip(PX,PY)]); self.on('It misses'); self.play(LaggedStart(*[Create(r) for r in rs],lag_ratio=.25),run_time=1.4)
        ss=[self.sq(i,152,0) for i in range(5)]; self.on('Draw each'); self.play(LaggedStart(*[ReplacementTransform(rs[i],ss[i]) for i in range(5)],lag_ratio=.25),run_time=1.7)
        self.remove(*ss); self.add(*self.S); self.bring_to_front(*self.pts)
        self.tl=T("total area",38,R).move_to([3.8,3.35,0]); self.on('total area'); self.play(FadeIn(self.tl),run_time=.4)
        v=ValueTracker(0); n=Integer(0,font_size=50,color=R,group_with_commas=False).move_to([5.25,3.35,0],aligned_edge=LEFT); n.add_updater(lambda m:m.set_value(round(v.get_value())).move_to([5.25,3.35,0],aligned_edge=LEFT))
        self.add(n); self.play(v.animate.set_value(3384),run_time=2.2); n.clear_updaters(); self.remove(n); self.n=self.num(lambda:sse(self.a.get_value(),self.b.get_value()),50,R,[5.25,3.35,0]); self.add(self.n)
        self.end(); self.play(FadeOut(lt),run_time=.3)
    def tilt(self,b,rt): self.play(self.b.animate.set_value(b),self.a.animate.set_value(152-2*b),run_time=rt)
    def c2(self):
        if not self.need() or not hasattr(self,'n'):
            self.tl=T("total area",38,R).move_to([3.8,3.35,0]); self.n=self.num(lambda:sse(self.a.get_value(),self.b.get_value()),50,R,[5.25,3.35,0]); self.add(self.L,*self.S,*self.pts,self.tl,self.n)
        self.tilt(26,1.9); self.on('We want'); self.tilt(10,1.6); self.tilt(20,1)
        g=VGroup(*[self.ln(152-2*b+c,b,G,2.5) for b,c in ((-4,6),(4,-14),(9,10),(13,-20),(22,16),(26,-8),(32,4),(17,26))]); self.on('infinitely'); self.play(LaggedStart(*[Create(x) for x in g],lag_ratio=.12),run_time=1.6)
        self.end(); self.play(FadeOut(g),run_time=.3)
    # ---- the bowl
    def space(self,first=False):
        for m in list(self.mobjects): m.clear_updaters()
        self.clear(); self.is3=True; self.set_camera_orientation(phi=50*DEGREES,theta=-60*DEGREES,zoom=1)
        rt=np.array([.866,.5,0]); self.ax=ax=ThreeDAxes(x_range=[62,165,50],y_range=[-2,38.5,20],z_range=[0,4000,1000],x_length=5.43,y_length=4.68,z_length=2.7,axis_config=dict(color=G,include_tip=False,include_ticks=False))
        ax.shift(rt*2.9-ax.c2p(116,18,1500)); c=ax.c2p
        self.floor=Polygon(c(62,-2,0),c(165,-2,0),c(165,38.5,0),c(62,38.5,0),fill_color=DB,fill_opacity=.16,stroke_color=G,stroke_width=2)
        self.xl=[T("intercept",30).move_to(c(113,-8.5,0)),T("slope",30).move_to(c(181,17,0)),T("area",30,R).move_to(c(77,-2,4300))]; self.add_fixed_orientation_mobjects(*self.xl); self.remove(*self.xl)
        def bw(r,t):
            l=np.sqrt(3856)*r; d1=l*np.cos(t)/np.sqrt(10); d0=l*np.sin(t)/np.sqrt(5)-2*d1; return c(116+d0,18+d1,144+l*l)
        self.bw=bw; self.bowl=Surface(bw,u_range=[0,1],v_range=[0,TAU],resolution=(9,30),fill_opacity=.33,checkerboard_colors=[BL,DB],stroke_width=.5,stroke_color=G)
        self.rings=VGroup(*[ParametricFunction(lambda t,q=q:bw(q,t),t_range=[0,TAU,.1],color=W,stroke_width=2) for q in (.25,.5,.75,1)])
        A=lambda:(self.a.get_value(),self.b.get_value())
        pj=lambda p:self.camera.project_point(p)*np.array([1,1,0]); self.pr=ValueTracker(1); k=self.pr.get_value
        self.fd=always_redraw(lambda:Dot(pj(c(*A(),0)),radius=.09,color=Y)); self.td=always_redraw(lambda:Dot(pj(c(*A(),sse(*A()))),radius=.13*k(),color=R))
        self.st=always_redraw(lambda:Line(pj(c(*A(),0)),pj(c(*A(),sse(*A()))+OUT*.01),color=Y,stroke_width=5)); self.fix(self.fd,self.st,self.td); self.pj=pj
        self.plot(.5,(-6.0,-1.35),False); self.live(); self.fix(self.fur,*self.pts,self.L,*self.S)
        self.tl=self.fix(T("total area",34,R).move_to([-5.4,2.0,0])); self.ti=self.fix(T("intercept",34,Y).move_to([-5.4,-2.6,0]).align_to(self.tl,LEFT)); self.ts=self.fix(T("slope",34,Y).move_to([-5.4,-3.2,0]).align_to(self.tl,LEFT))
        self.n=self.num(lambda:sse(*A()),44,R,[-3.9,2.0,0]); self.ni=self.num(lambda:self.a.get_value(),44,Y,[-3.9,-2.57,0]); self.ns=self.num(lambda:self.b.get_value(),44,Y,[-3.9,-3.2,0]); self.fix(self.n,self.ni,self.ns)
        self.inset=[self.fur,*self.S,self.L,*self.pts]
    def pulse(self,rt=.7): self.play(self.pr.animate(rate_func=there_and_back).set_value(2),run_time=rt)
    def allin(self): self.space(); self.add(*self.inset,self.tl,self.ti,self.ts,self.n,self.ni,self.ns,self.ax,self.floor,*self.xl,self.fd,self.st,self.td,self.bowl,self.rings)
    def c3(self):
        self.a.set_value(152); self.b.set_value(0)
        if self.mobjects and hasattr(self,'n'):
            for m in self.mobjects: m.clear_updaters()
            self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m,ValueTracker)],run_time=.35)
        self.space(); self.play(*[FadeIn(m) for m in self.inset],run_time=.5); P=self.P
        z=self.fix(Dot(P(0,152),radius=.13,color=Y)); self.on('The intercept'); self.play(FadeIn(z,scale=3),FadeIn(self.ti),FadeIn(self.ni),Create(self.ax.x_axis),FadeIn(self.xl[0]),run_time=.8)
        s=self.fix(Line(P(0,152),P(1,152),color=Y,stroke_width=10)); self.on('The slope'); self.play(Create(s),FadeIn(self.ts),FadeIn(self.ns),Create(self.ax.y_axis),FadeIn(self.xl[1]),run_time=.8)
        self.on('So every'); self.play(FadeOut(z),FadeOut(s),FadeIn(self.floor),run_time=.9)
        self.on('one point'); self.play(FadeIn(self.fd,scale=3),run_time=.5); self.play(Indicate(self.L,color=Y,scale_factor=1),run_time=.6)
        self.on('Above the'); self.play(Create(self.ax.z_axis),FadeIn(self.xl[2]),FadeIn(self.tl),FadeIn(self.n),run_time=.6)
        h=ValueTracker(0); c=self.ax.c2p; g=always_redraw(lambda:Line(self.pj(c(152,0,0)),self.pj(c(152,0,h.get_value()+20)),color=Y,stroke_width=5)); self.fix(g); self.add(g); self.on('total area',-.3); self.play(h.animate.set_value(3384),run_time=1.3)
        g.clear_updaters(); self.remove(g); self.add(self.st); self.play(FadeIn(self.td,scale=2),run_time=.4); self.end()
    def c4(self):
        if not hasattr(self,'bowl'): self.allin(); self.remove(self.bowl,self.rings)
        self.play(FadeIn(self.bowl),run_time=1.2); self.play(LaggedStart(*[Create(r) for r in self.rings],lag_ratio=.2),run_time=.9)
        self.on('Our level'); self.play(Indicate(self.L,color=W,scale_factor=1.05),run_time=.9)
        self.on('high on'); self.pulse()
        self.on('Walk'); self.tilt(18,2.9); self.end()
    def c5(self):
        if not hasattr(self,'bowl'): self.a.set_value(116); self.b.set_value(18); self.allin()
        q=ValueTracker(1); rg=always_redraw(lambda:ParametricFunction(lambda t:self.bw(q.get_value(),t),t_range=[0,TAU,.12],color=Y,stroke_width=5)); self.add(rg); self.begin_ambient_camera_rotation(rate=.018)
        self.play(q.animate.set_value(.03),run_time=1.4,rate_func=smooth); rg.clear_updaters(); self.remove(rg)
        for w,m,n in (('intercept',self.ti,self.ni),('slope is',self.ts,self.ns),('the area',self.tl,self.n)):
            self.on(w); self.play(Indicate(m,color=W,scale_factor=1.15),run_time=.8); 
        self.on('shrunk'); self.play(*[Indicate(x,color=Y,scale_factor=1.3) for x in self.S],run_time=.6); self.on('one hundred forty'); self.play(Indicate(self.n,color=W,scale_factor=1.3),run_time=.8)
        self.end()
    def c6(self):
        if not hasattr(self,'bowl'): self.a.set_value(116); self.b.set_value(18); self.allin()
        c=self.ax.c2p; self.stop_ambient_camera_rotation(); self.move_camera(phi=38*DEGREES,zoom=.93,run_time=1.4)
        v=self.fix(ParametricFunction(lambda t:self.pj(c(116-2*t,18+t,sse(116-2*t,18+t))),t_range=[-18,18,.5],color=Y,stroke_width=8)); self.on('long, tilted',-.3); self.play(Create(v),run_time=1.2); self.play(FadeOut(v),run_time=.4)
        self.on('Raise the'); self.play(self.a.animate.set_value(122),run_time=1.4); self.on('lower the'); self.play(self.b.animate.set_value(15),run_time=1.2)
        self.on('two hundred'); self.play(Indicate(self.n,color=W,scale_factor=1.3),run_time=.8)
        self.on('Raise both'); self.play(self.b.animate.set_value(21),run_time=1.2); self.on('nine hundred'); self.play(Indicate(self.n,color=W,scale_factor=1.3),run_time=.8)
        self.on('One error'); self.play(self.a.animate.set_value(122),self.b.animate.set_value(15),run_time=.8); self.play(self.a.animate.set_value(116),self.b.animate.set_value(18),run_time=.8); self.end()
    def c7(self):
        for m in self.mobjects: m.clear_updaters()
        ms=[m for m in self.mobjects if not isinstance(m,ValueTracker)]
        if ms: self.play(*[FadeOut(m) for m in ms],run_time=.3)
        self.clear(); self.flat(); self.is3=False; self.plot(1,(-4.6,-2.5)); P=self.P; L=self.ln(116,18); self.play(FadeIn(self.fur),*[FadeIn(d) for d in self.pts],Create(L),run_time=.6)
        cl=DashedLine(P(2.5,100),P(2.5,161),color=Y,stroke_width=5); t=T("75",36,Y).next_to(P(2.5,100),DOWN,buff=.1); self.on('seventy five'); self.play(FadeIn(t),Create(cl),run_time=1.1)
        d=Dot(P(2.5,161),radius=.15,color=Y); self.on('the best'); self.play(FadeIn(d,scale=2.5),run_time=.5)
        h=DashedLine(P(2.5,161),P(-.5,161),color=Y,stroke_width=5); self.play(Create(h),run_time=.7)
        q=T("161 thousand",44,Y).move_to(P(.75,161)+UP*.4); self.on('one hundred'); self.play(FadeIn(q,shift=UP*.2),run_time=.5); self.play(Indicate(q,color=W),run_time=.8); self.end()
    def c8(self):
        ms=[m for m in self.mobjects if not isinstance(m,ValueTracker)]
        if ms: self.play(*[FadeOut(m) for m in ms],run_time=.3)
        self.a.set_value(136); self.b.set_value(8); self.allin(); self.remove(self.ti,self.ts,self.ni,self.ns,self.tl,self.n); self.begin_ambient_camera_rotation(rate=.02)
        self.play(Indicate(self.L,color=W,scale_factor=1.05),run_time=.7); self.on('its squared'); c=self.ax.c2p
        self.play(ShowPassingFlash(self.fix(Line(self.pj(c(136,8,0)),self.pj(c(136,8,sse(136,8))),color=W,stroke_width=12)),time_width=.6),FadeIn(self.tl),FadeIn(self.n),run_time=.9)
        self.on('and least'); self.tilt(18,1.4); self.pulse(); self.end(); self.wait(1)
