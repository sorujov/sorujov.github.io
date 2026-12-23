from film import *
s3,s2,s6=np.sqrt([3,2,6]); E=np.array([[1/s3]*3,[-1/s2,0,1/s2],[-1/s6,2/s6,-1/s6]])
one,xv,Yv=np.array([1.,1,1]),np.array([-1.,0,1]),np.array([1.,5,3]); S=.87
TH=-62*DEGREES; RT=np.array([-np.sin(TH),np.cos(TH),0])
O0=np.array([-.3,-1.2,-2.35])-1.2*RT; O1=-np.array([3.5,.1,.9])*S-1.55*RT
A0=np.array([[1,0,0],[0,0,1],[0,1,0.]])         # months 1, 3, 2 on the world's x, y, z
Rm=E@A0.T; ANG=np.arccos((np.trace(Rm)-1)/2); AXI=np.array([Rm[2,1]-Rm[1,2],Rm[0,2]-Rm[2,0],Rm[1,0]-Rm[0,1]]); AXI/=np.linalg.norm(AXI)
w0=lambda v:O0+S*(A0@np.asarray(v,float)); w1=lambda v:O1+S*(E@np.asarray(v,float))
class Film(Base):
    def construct(self): self.flat(); self.b0=ValueTracker(4); self.b1=ValueTracker(-1.5); self.run()
    def fade(self,rt=.35):
        for m in self.mobjects: m.clear_updaters()
        ms=[m for m in self.mobjects if not isinstance(m,ValueTracker)]
        if ms: self.play(*[FadeOut(m) for m in ms],run_time=rt)
        self.clear()
    def ar(self,w,a,b,c,t=.035): return Arrow3D(w(a),w(b),thickness=t,height=.24,base_radius=.1,color=c,resolution=8)
    def lb(self,m,p): m.move_to(p); self.add_fixed_orientation_mobjects(m); self.remove(m); return m
    # small plot on the right: months against sales
    def inset(self):
        I=self.I=lambda m,v:np.array([4.75+1.05*m,-1.3+.55*v,0]); f=VGroup(Line(I(-1.45,0),I(1.45,0),color=G,stroke_width=3),Line(I(-1.45,-1.3),I(-1.45,5.6),color=G,stroke_width=3))
        f.add(*[T(str(k+2),28,G).move_to(I(k,-1.75)) for k in (-1,0,1)],T("month",28,G).move_to(I(0,-2.75)),T("sales",28,G).next_to(I(-1.45,5.6),UP,buff=.12)); self.inf=self.fix(f)
        self.sd=self.fix(VGroup(*[Dot(I(m,v),radius=.12,color=W) for m,v in zip((-1,0,1),(1,5,3))])); return f
    def il(self,a,b,c=Y,w=6):
        u,v=-1.4,1.4
        if abs(b)>1e-6: p,q=sorted(((-1.3-a)/b,(5.55-a)/b)); u,v=max(u,p),min(v,q)
        return Line(self.I(u,a+u*b),self.I(v,a+v*b),color=c,stroke_width=w)
    def id(self,v,c=BL): return VGroup(*[Dot(self.I(m,q),radius=.12,color=c) for m,q in zip((-1,0,1),v)])
    def c0(self):
        xs=(-3,0,3); b=-1.35; u=.78; g=Line([-4.6,b,0],[4.6,b,0],color=G,stroke_width=3)
        st=VGroup(*[Rectangle(width=1.2,height=.35*(i+1),fill_color=G,fill_opacity=.7,stroke_width=0).move_to([x,-3.1,0],aligned_edge=DOWN) for i,x in enumerate(xs)]); al=T("advertising",30,G).move_to([-5.35,-2.9,0]); sl=T("sales",30,BL).move_to([-5.35,.6,0]); ml=VGroup(*[T(f"month {i+1}",28,G).move_to([x,-3.45,0]) for i,x in enumerate(xs)])
        self.play(Create(g),FadeIn(ml),run_time=.7); self.on('its advertising'); self.play(FadeIn(al),LaggedStart(*[GrowFromEdge(r,DOWN) for r in st],lag_ratio=.6),run_time=1.8)
        bs=[Rectangle(width=1.2,height=u*v,fill_color=BL,fill_opacity=.85,stroke_width=0).move_to([x,b,0],aligned_edge=DOWN) for x,v in zip(xs,(1,5,3))]; ns=[T(str(v),40).next_to(r,UP,buff=.15) for r,v in zip(bs,(1,5,3))]
        self.on('sales over'); self.play(FadeIn(sl),run_time=.4)
        for w,r,n in zip(('one,','five','three thousand'),bs,ns): self.on(w); self.play(GrowFromEdge(r,DOWN),FadeIn(n),run_time=.5)
        a=ValueTracker(-.4); l=always_redraw(lambda:Line([-4.2,b+u*3-1.4*u*a.get_value(),0],[4.2,b+u*3+1.4*u*a.get_value(),0],color=Y,stroke_width=7)); q=T("?",64,Y).move_to([5.3,1.6,0]); self.on('How much'); self.play(FadeIn(l),FadeIn(q),run_time=.4); self.play(a.animate.set_value(1.9),run_time=1); self.play(a.animate.set_value(1.0),run_time=.8); self.end()
    def solid3(self): self.set_camera_orientation(phi=68*DEGREES,theta=TH,zoom=1)
    def c1(self):
        self.fade(); self.solid3(); self.inset(); l=self.fix(self.il(3,1)); self.play(FadeIn(self.inf),run_time=.4); self.play(LaggedStart(*[FadeIn(d,scale=2.5) for d in self.sd],lag_ratio=.3),run_time=.8); self.on('fit a line',-.2); self.play(Create(l),run_time=.7)
        L=5.4; self.mx=[Line(w0((0,0,0)),w0(np.eye(3)[i]*L*(.62,1,.9)[i]),color=G,stroke_width=3) for i in range(3)]; self.on('another picture'); self.play(FadeOut(l),*[Create(m) for m in self.mx],run_time=1)
        self.ml=[self.lb(T(f"month {i+1}",28,G),p) for i,p in ((0,w0((4.2,0,-.0))),(1,w0((0,5.9,0))),(2,w0((0,0,5.35))))]; self.play(*[FadeIn(m) for m in self.ml],run_time=.3)
        pts=[(0,0,0),(1,0,0),(1,5,0),(1,5,3)]; self.on('three sales',-.1); self.ed=[]
        for i in range(3): e=Line(w0(pts[i]),w0(pts[i+1]),color=BL,stroke_width=7); self.ed.append(e); self.play(Create(e),self.sd[i].animate(rate_func=there_and_back).set_color(BL).scale(1.7),run_time=.65)
        self.Ya=self.ar(w0,(0,0,0),Yv,W); self.on('becomes'); self.play(Create(self.Ya),run_time=1.1); self.Yl=self.lb(T("Y",44),w0(Yv*1.09)); self.on('Call it'); self.play(FadeIn(self.Yl),*[e.animate.set_stroke(opacity=.3) for e in self.ed],run_time=.5); self.end()
    def s0(self):
        if hasattr(self,'Ya'): return
        self.clear(); self.solid3(); self.inset(); self.mx=[Line(w0((0,0,0)),w0(np.eye(3)[i]*5.4*(.62,1,.9)[i]),color=G,stroke_width=3) for i in range(3)]; self.ml=[]; self.ed=[]; self.Ya=self.ar(w0,(0,0,0),Yv,W); self.Yl=self.lb(T("Y",44),w0(Yv*1.09)); self.add(self.inf,self.sd,*self.mx,self.Ya,self.Yl)
    def c2(self):
        self.s0(); self.play(*[FadeOut(e) for e in self.ed],FadeOut(self.sd),run_time=.5); l1=self.fix(self.il(1,0,BL)); d1=self.fix(self.id((1,1,1))); self.on('Equal sales'); self.play(Create(l1),FadeIn(d1),run_time=.8)
        self.o1=self.ar(w0,(0,0,0),one,BL,.045); self.on('point along'); self.play(Create(self.o1),run_time=.8); self.ol=self.lb(T("ones",34,BL),w0((1.75,.75,1.45))); self.on('the column'); self.play(FadeIn(self.ol),run_time=.4)
        l2=self.fix(self.il(0,1,BL)); d2=self.fix(self.id((-1,0,1))); self.on('Steady'); self.play(FadeOut(l1),FadeOut(d1),run_time=.25); self.play(Create(l2),FadeIn(d2),run_time=.7); self.x1=self.ar(w0,(0,0,0),xv,BL,.045); self.on('points along'); self.play(Create(self.x1),run_time=.8); self.xl=self.lb(T("x",36,BL),w0((-1.25,0,1.4))); self.on('of x'); self.play(FadeIn(self.xl),run_time=.4); self.end(); self.play(FadeOut(l2),FadeOut(d2),run_time=.3)
    def grid(self):
        q=lambda a,b:w1(a*one+b*xv); a0,a1,c0,c1=-.5,4.6,-2.2,2.3
        self.fl=Polygon(q(a0,c0),q(a1,c0),q(a1,c1),q(a0,c1),fill_color=DB,fill_opacity=.28,stroke_color=G,stroke_width=2)
        self.gr=VGroup(*[Line(q(k,c0),q(k,c1),color=G,stroke_width=1.5) for k in range(5)],*[Line(q(a0,k),q(a1,k),color=G,stroke_width=1.5) for k in range(-2,3)])
        pj=self.pj=lambda p:self.camera.project_point(p)*np.array([1,1,0]); B=self.B=lambda:self.b0.get_value()*one+self.b1.get_value()*xv
        self.fp=self.fix(always_redraw(lambda:Dot(pj(w1(B())),radius=.13,color=Y))); self.il2=self.fix(always_redraw(lambda:self.il(self.b0.get_value(),self.b1.get_value())))
        self.gap=self.fix(always_redraw(lambda:Line(pj(w1(Yv)),pj(w1(B())+1e-3),color=R,stroke_width=8)))
        self.rs=self.fix(*[always_redraw(lambda m=m,v=v:Line(self.I(m,v),self.I(m,self.b0.get_value()+m*self.b1.get_value()+1e-3),color=R,stroke_width=6)) for m,v in zip((-1,0,1),(1,5,3))])
    def lab1(self): self.ol=self.lb(T("ones",32,BL),w1(1.0*one-.62*xv)); self.xl=self.lb(T("x",34,BL),w1(-.05*one+1.55*xv)); self.Yl=self.lb(T("Y",44),w1(Yv*1.02)+OUT*.33)
    def s1(self):
        if hasattr(self,'fl'): return
        self.clear(); self.solid3(); self.inset(); self.grid(); self.lab1(); self.Ya=self.ar(w1,(0,0,0),Yv,W); self.o1=self.ar(w1,(0,0,0),one,BL,.045); self.x1=self.ar(w1,(0,0,0),xv,BL,.045); self.add(self.inf,self.sd,self.fl,self.gr,self.Ya,self.o1,self.x1,self.ol,self.xl,self.Yl)
    def c3(self):
        if not hasattr(self,'x1'): self.s0(); self.o1=self.ar(w0,(0,0,0),one,BL,.045); self.x1=self.ar(w0,(0,0,0),xv,BL,.045); self.ol=self.xl=VGroup(); self.add(self.o1,self.x1)
        old=[self.Ya,self.o1,self.x1,*self.mx]; sv=[m.copy() for m in old]; self.play(*[FadeOut(m) for m in (self.ol,self.xl,self.Yl,*self.ml)],run_time=.25)
        def tn(i): return lambda m,a: m.become(sv[i].copy().rotate(smooth(a)*ANG,axis=AXI,about_point=O0).shift(smooth(a)*(O1-O0)))
        self.play(*[UpdateFromAlphaFunc(m,tn(i),rate_func=linear) for i,m in enumerate(old)],run_time=1.5); self.lab1(); self.grid(); self.play(*[FadeOut(m) for m in self.mx],*[FadeIn(m) for m in (self.ol,self.xl,self.Yl)],run_time=.3)
        self.on('every point',-.3); self.b0.set_value(0); self.b1.set_value(0); self.play(FadeIn(self.fp),run_time=.15); self.play(self.b0.animate.set_value(3),run_time=.5); self.play(self.b1.animate.set_value(-1.5),FadeIn(self.gr),run_time=.5); self.play(FadeIn(self.fl),run_time=.6)
        self.on('Each point'); self.play(FadeIn(self.il2),run_time=.3); self.play(self.b0.animate.set_value(1),self.b1.animate.set_value(1.5),run_time=1); self.play(self.b0.animate.set_value(4),self.b1.animate.set_value(-1.5),run_time=1); self.end()
    def c4(self):
        self.s1(); self.play(FadeOut(self.fp),FadeOut(self.il2),Indicate(self.Yl,color=Y,scale_factor=1.5),run_time=.8); f=w1(Yv-np.array([-1,2,-1])); h=DashedLine(w1(Yv),f,color=W,stroke_width=4); self.on('not on'); self.play(Create(h),run_time=.8)
        zz=self.fix(VMobject(color=W,stroke_width=5).set_points_as_corners([self.I(-1,1),self.I(0,5),self.I(1,3)])); self.on('Sales jumped'); self.play(FadeIn(self.sd),run_time=.4); self.play(Create(zz),run_time=1.2,rate_func=linear); self.on('no straight'); self.play(FadeIn(self.il2),FadeOut(zz),run_time=.4); self.play(self.b1.animate.set_value(1),run_time=.6)
        self.on('So we',-.1); self.play(FadeIn(self.fp),FadeOut(h),run_time=.3); 
        for a,b in ((2,-1),(3.6,1.6),(4,-1.5)): self.play(self.b0.animate.set_value(a),self.b1.animate.set_value(b),run_time=.75)
        self.end()
    def rang(self,d,c=W):
        f=w1((2,3,4)); d=E@d/np.linalg.norm(d)*.32; u=OUT*.32; return VMobject(color=c,stroke_width=5).set_points_as_corners([f+d,f+d+u,f+u])
    def ga(self): return self.fix(VGroup(T("gap",40,R)).move_to([-5.6,3.2,0]))
    def cnt(self):
        n=DecimalNumber(4.64,num_decimal_places=2,font_size=50,color=R).move_to([-5.0,3.25,0],aligned_edge=LEFT); self.fix(n)
        def u(m):
            v=round(float(np.linalg.norm(Yv-self.B())),2)
            if abs(v-m.get_value())>1e-6: m.set_value(v).move_to([-5.0,3.25,0],aligned_edge=LEFT); self.camera.add_fixed_in_frame_mobjects(m)
        n.add_updater(u); return n
    def c5(self):
        if not hasattr(self,'fl'): self.s1(); self.add(self.fp,self.il2)
        g,n=self.ga(),self.cnt(); self.play(Create(self.gap),*[FadeIn(r) for r in self.rs],run_time=.7); self.on('The gap'); self.play(FadeIn(g),FadeIn(n),run_time=.5); self.on('Move it'); self.play(self.b1.animate.set_value(1),run_time=1.8); self.on('It is',-.2); self.play(self.b0.animate.set_value(3),run_time=1.1); 
        self.on('straight below'); self.play(Indicate(n,color=W),run_time=.6); self.ra=self.rang(one); self.on('right angle',-.3); self.play(Create(self.ra),run_time=.8); self.end(); self.g=VGroup(g); self.n=n
    def s2(self):
        if not hasattr(self,'ra'): self.s1(); self.b0.set_value(3); self.b1.set_value(1); self.ra=self.rang(one); self.g=self.ga(); self.n=self.cnt(); self.add(self.fp,self.il2,self.gap,*self.rs,self.ra,self.g,self.n)
    def c6(self):
        self.s2(); p=self.fix(T("(2, 3, 4)",40,Y).move_to(self.pj(w1((2,3,4)))+np.array([.95,-.45,0]))); self.play(FadeIn(p),run_time=.5); f=self.fix(self.id((2,3,4),Y))
        for w,i in (('two',0),('three,',1),('four',2)): self.on(w); self.play(FadeIn(f[i],scale=2.5),run_time=.4)
        ss=[self.ar(w1,k*one,(k+1)*one,Y,.05) for k in range(3)]; self.on('three of'); self.play(LaggedStart(*[Create(a) for a in ss],lag_ratio=.4),run_time=1.1); t=self.ar(w1,3*one,3*one+xv,Y,.05); self.on('one of'); self.play(Create(t),run_time=.7)
        I=self.I; h=self.fix(Line(I(0,3),I(1,3),color=W,stroke_width=6)); v=self.fix(Line(I(1,3),I(1,4),color=W,stroke_width=8)); self.on('fitted line'); self.play(Indicate(self.il2,color=W,scale_factor=1.03),run_time=.7); self.on('one thousand'); self.play(Create(h),run_time=.5); self.play(Create(v),run_time=.4); k=self.fix(T("+1",40).move_to(I(1.42,3.2))); self.play(FadeIn(k),run_time=.3); self.on('each step'); self.play(Indicate(k,color=Y,scale_factor=1.4),run_time=.7); self.end(); self.play(*[FadeOut(m) for m in (p,f,h,v,k,t,*ss)],run_time=.3)
    def c7(self):
        self.s2(); f3=np.array([2.,3,4]); self.on('right angle',-.05); self.play(Indicate(self.ra,color=Y,scale_factor=1.6),run_time=.8); out=[self.inf,self.sd,self.il2,*self.rs]; self.play(*[FadeOut(m) for m in out],run_time=.4)
        ln=[Line(w1(f3-.9*d),w1(f3+.9*d),color=BL,stroke_width=6) for d in (one,xv)]; r2=self.rang(-xv)
        num=[[M(z,46,BL) for z in c] for c in (('1','1','1'),('-1','0','1'))]; cs=[VGroup(*c).arrange(DOWN,buff=.3) for c in num]; cs[0].move_to([4.0,1.4,0]); cs[1].move_to([4.9,1.4,0]); br=lambda a,b:VGroup(VMobject(color=W,stroke_width=4).set_points_as_corners([[a+.2,2.5,0],[a,2.5,0],[a,.3,0],[a+.2,.3,0]]),VMobject(color=W,stroke_width=4).set_points_as_corners([[b-.2,2.5,0],[b,2.5,0],[b,.3,0],[b-.2,.3,0]])); b1=br(3.45,5.45); X=T("X",40,BL).move_to([3.0,1.4,0]); self.fix(*cs,b1,X)
        self.on('perpendicular'); self.play(FadeIn(X),FadeIn(b1),FadeIn(cs[0]),Create(ln[0]),run_time=.7); self.play(FadeIn(cs[1]),Create(ln[1]),Create(r2),run_time=.8)
        q=self.fix(M(r"X^{\prime}(Y-X\hat\beta)=0",50,Y).move_to([4.1,-2.5,0])); self.on('Write that'); self.play(Write(q),run_time=1.5); self.on('least squares'); self.play(Indicate(q,color=W,scale_factor=1.1),run_time=.9)
        c3=self.fix(VGroup(*[M(r"\ast",46,Y) for _ in range(3)]).arrange(DOWN,buff=.42).move_to([5.85,1.4,0])); b2=self.fix(br(3.45,6.35)); self.on('another column'); self.play(FadeOut(b1),FadeIn(b2),FadeIn(c3,shift=LEFT*.3),run_time=.7); self.on('stays the'); self.play(Indicate(q,color=W,scale_factor=1.1),run_time=.8); self.end(); self.play(*[FadeOut(m) for m in (q,c3,b2,*cs,X,*ln,r2)],run_time=.25)
    def c8(self):
        self.s2(); f=w1((2,3,4)); self.play(FadeOut(self.g),FadeOut(self.n),FadeOut(self.gap),FadeOut(self.ra),FadeOut(self.fp),self.fl.animate.set_fill(BL,opacity=.5),run_time=.5); O=w1((0,0,0)); ds=[t*Yv for t in np.linspace(.15,1,9)]
        ry=[Line(w1(v)+OUT*(3.6-S*(E@v)[2]),w1(v),color=Y,stroke_width=2.5,stroke_opacity=.8) for v in ds]; r2=[Line(w1(v),w1((v@one)/3*one+(v@xv)/2*xv),color=Y,stroke_width=1.5,stroke_opacity=.35) for v in ds]; sh=Line(O,f,color="#050505",stroke_width=20); sh2=Line(O,f,color=R,stroke_width=6)
        self.on('The data',-.2); self.play(*[Create(r) for r in ry],run_time=.6); self.play(*[Create(r) for r in r2],Create(sh),run_time=.7); self.play(Create(sh2),run_time=.4); t=self.fix(T("fit = shadow of Y",44,R).move_to([4.0,1.2,0])) ; self.on('everything'); self.play(FadeIn(t),run_time=.5); self.begin_ambient_camera_rotation(rate=.04); self.end(); self.wait(1.5)
