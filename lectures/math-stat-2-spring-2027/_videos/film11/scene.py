from film import *
from scipy import stats as st
rA=lambda p:(0,100*np.sqrt(p*(1-p)/20)); rB=lambda p:(100*(1-20*p)/40,100*np.sqrt(20*p*(1-p))/40)
U=.33; ZS=3.0/150            # one point on the floor = U units; height scale of the bowl
class Film(Base):
    def construct(self): self.flat(); self.run()
    def tiles(self,x,c=BL):
        g=VGroup(*[RoundedRectangle(width=.72,height=.72,corner_radius=.08,stroke_width=2,stroke_color=c,fill_color=c,fill_opacity=.25) for _ in range(20)]).arrange_in_grid(4,5,buff=.16).move_to([x,.75,0])
        ck=VGroup(*[VMobject(stroke_color=c,stroke_width=5).set_points_as_corners([t.get_center()+np.array(q) for q in((-.17,0,0),(-.04,-.14,0),(.19,.16,0))]) for t in g]); return g,ck
    def c0(self):
        g,ck=self.tiles(-3.4); t=T("20 loans, 0 defaults",42).move_to([-3.4,3.1,0]); hd=T("beauty salons",36,G).move_to([-3.4,-1.6,0])
        self.on("new loan"); self.play(LaggedStart(*[FadeIn(m,scale=.7) for m in g],lag_ratio=.04),FadeIn(hd),run_time=1.2)
        self.on("have matured") if 0 else None; self.at(self.cue("have matured")+.1); self.play(LaggedStart(*[Create(m) for m in ck],lag_ratio=.06),run_time=.8)
        self.on("none defaulted"); self.play(FadeIn(t),run_time=.5)
        self.on("What default"); b=RoundedRectangle(width=2.6,height=2.6,corner_radius=.15,stroke_width=5,stroke_color=Y).move_to([3.4,.75,0]); n=T("loan 21",42,Y).move_to([3.4,3.1,0]); q=M(r"?\,\%",96,Y).move_to(b)
        self.play(Create(b),run_time=.7); self.on("the price"); self.play(FadeIn(q,scale=1.4),run_time=.5); self.on("twenty one"); self.play(FadeIn(n),run_time=.4); self.play(Indicate(q,color=W),run_time=.7)
        self.at(self.dur[0]); self.play(*[FadeOut(m) for m in(t,b,n,q,hd)],run_time=.35); self.remove(g,ck)
    def c1(self):
        g,ck=self.tiles(-3.4); self.add(g,ck); a=T("Rule A",44,BL).move_to([-3.4,3.1,0]); fa=M(r"\frac{0}{20}=0\%",56,BL).move_to([-3.4,-2.3,0])
        self.play(FadeIn(a),run_time=.5); self.on("Zero out"); self.play(Write(fa),run_time=1.0); self.on("zero percent"); self.play(Indicate(fa[0][-2:],color=W),run_time=.7)
        self.on("Rule B"); b=T("Rule B",44,Y).move_to([0,3.1,0]); h,hk=self.tiles(3.4,G)
        self.play(FadeOut(fa),FadeOut(a),FadeIn(b),run_time=.5)
        self.on("adds twenty"); self.play(LaggedStart(*[FadeIn(m,shift=LEFT*.6) for m in h],lag_ratio=.04),run_time=1.1); im=T("imaginary",36,G).move_to([3.4,-1.6,0]); re=T("real",36,BL).move_to([-3.4,-1.6,0])
        self.on("imaginary",0) if 0 else None; self.play(FadeIn(im),FadeIn(re),run_time=.4)
        self.on("five percent"); j=7; x=VGroup(*[Line(h[j].get_center()+np.array([-.17,s*.17,0]),h[j].get_center()+np.array([.17,-s*.17,0]),color=R,stroke_width=6) for s in(1,-1)])
        self.play(h[j].animate.set_stroke(R).set_fill(R,.35),Create(x),*[FadeIn(hk[i]) for i in range(20) if i!=j],run_time=.7)
        fb=M(r"\frac{0+1}{20+20}=\frac{1}{40}=2.5\%",56,Y).move_to([0,-2.7,0]); self.on("one default in"); self.play(Write(fb),run_time=1.4)
        self.on("two and a half"); self.play(Indicate(fb[0][-4:],color=W),run_time=.8)
        ch=T("cheating?",46,R).move_to([4.9,-2.7,0]); self.on("cheating"); self.play(FadeIn(ch,scale=1.3),run_time=.4); self.end(); self.clear_all(.35)
    def panels(self):
        X=lambda v:-4.2+v*.3; ya,yb=.25,-2.9; o=VGroup()
        def bars(v,wd,y,c):
            g=VGroup()
            for k in range(8):
                h=st.binom.pmf(k,20,.1)
                if h>.0015: g.add(Rectangle(width=wd*.3*.86,height=h*7.4,fill_color=c,fill_opacity=.8,stroke_width=0).move_to([X(v(k)),y,0],aligned_edge=DOWN))
            return g
        A=bars(lambda k:5*k,2.5,ya,BL); B=bars(lambda k:2.5*(k+1),2.5,yb,Y)
        ln=[Line([X(-2),y,0],[X(36),y,0],color=G,stroke_width=3) for y in(ya,yb)]
        tr=DashedLine([X(10),yb,0],[X(10),3.35,0],color=R,stroke_width=5); tl=T("truth: 10%",36,R).next_to([X(10),3.3,0],RIGHT,buff=.25)
        return X,ya,yb,A,B,ln,tr,tl
    def c2(self):
        X,ya,yb,A,B,ln,tr,tl=self.panels(); a=T("Rule A",40,BL).move_to([5.4,ya+1.6,0]); b=T("Rule B",40,Y).move_to([5.4,yb+1.6,0])
        tk=VGroup(*[M(f"{v}\\%",30,G).move_to([X(v),y-.3,0]) for y in(ya,yb) for v in(0,20,30)])
        self.on("true rate"); self.play(Create(tr),FadeIn(tl),Create(ln[0]),Create(ln[1]),FadeIn(tk),run_time=1.0)
        self.on("repeated"); rng=np.random.default_rng(3); d=VGroup(); an=[]
        for k in rng.binomial(20,.1,26):
            for v,y,c in((5*k,ya,BL),(2.5*(k+1),yb,Y)): m=Dot([X(v),y+2.3,0],radius=.07,color=c); d.add(m); an.append(Succession(FadeIn(m,run_time=.05),m.animate(rate_func=rate_functions.ease_in_quad).move_to([X(v),y+.07,0]).set_opacity(0)))
        self.play(FadeIn(a),FadeIn(b),LaggedStart(*an,lag_ratio=.03),run_time=1.9); self.remove(d)
        self.on("Rule A"); self.play(LaggedStart(*[GrowFromEdge(m,DOWN) for m in A],lag_ratio=.1),run_time=.9)
        mk=lambda x,y,c:Triangle(color=c,fill_opacity=1,stroke_width=0).scale(.16).move_to([x,y-.12,0]); m1=mk(X(10),ya,W); m2=mk(X(7.5),yb,W)
        self.on("on the truth"); self.play(FadeIn(m1,scale=2),run_time=.5)
        ar=lambda x,s,y:DoubleArrow([X(x-s),y,0],[X(x+s),y,0],buff=0,color=W,stroke_width=5,tip_length=.18)
        w1=ar(10,6.71,ya+2.35); self.on("scatter widely"); self.play(GrowFromCenter(w1),run_time=.6)
        self.on("Rule B"); self.play(LaggedStart(*[GrowFromEdge(m,DOWN) for m in B],lag_ratio=.1),run_time=.8); self.on("too low"); self.play(FadeIn(m2,scale=2),run_time=.5)
        w2=ar(7.5,3.354,yb+2.35); self.on("stay close"); self.play(GrowFromCenter(w2),run_time=.6); self.end(); self.clear_all(.35)
    # ---- the bowl
    def stage(self):
        self.set_camera_orientation(phi=62*DEGREES,theta=-84*DEGREES)
        self.O=np.array([-.7,-2.2,-1.2]); self.P=lambda b,s,z=0:self.O+np.array([b*U,s*U,z*ZS])
        P=self.P; F=VGroup(Line(P(-12,0),P(12,0),color=G,stroke_width=4),Line(P(0,0),P(0,12.6),color=G,stroke_width=4))
        F.add(Arrow(P(13.2,.5),P(13.2,10),buff=0,color=G,stroke_width=4,max_tip_length_to_length_ratio=.08))
        for b in(-10,-5,5,10): F.add(Line(P(b,0),P(b,.4),color=G,stroke_width=3))
        for s in(5,10): F.add(Line(P(-.4,s),P(.4,s),color=G,stroke_width=3))
        th=np.linspace(0,np.pi,40); F.add(Polygon(*[P(12*np.cos(a),12*np.sin(a)) for a in th],stroke_width=1.5,stroke_color=G,fill_color=G,fill_opacity=.1))
        L=[T("bias",34).move_to(P(9.6,-2.0)),VGroup(T("standard",32),T("error",32)).arrange(DOWN,buff=.12).move_to(P(16.6,5.5)),M("-10",28,G).move_to(P(-10,-1.1)),M("5",28,G).move_to(P(5,-1.1)),M("10",28,G).move_to(P(13,.3))]
        L[4]=M("-5",28,G).move_to(P(-5,-1.1))
        self.bowl=Surface(lambda r,a:P(r*np.cos(a),r*np.sin(a),r*r),u_range=[0,12],v_range=[0,PI],resolution=(9,18),fill_opacity=.42,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
        return F,L
    def ring(self,r,c,floor=False): return VMobject(stroke_color=c,stroke_width=5).set_points_as_corners([self.P(r*np.cos(a),r*np.sin(a),0 if floor else r*r) for a in np.linspace(0,np.pi,50)])
    def labs(self,*L):
        self.add_fixed_orientation_mobjects(*L); self.remove(*L); return L
    def c3(self):
        X,ya,yb,A,B,ln,tr,tl=self.panels(); g=VGroup(B,ln[1]).shift(UP*1.6); y=yb+1.6; t=DashedLine([X(10),y,0],[X(10),y+3.2,0],color=R,stroke_width=5); c=Line([X(7.5),y,0],[X(7.5),y+3.2,0],color=W,stroke_width=4); tl.next_to([X(10),y+3.2,0],UP,buff=.2)
        self.play(FadeIn(g),FadeIn(t),FadeIn(tl),run_time=.5); self.on("two ways"); self.play(Create(c),run_time=.6)
        self.on("Bias is"); b=Line([X(7.5),y+2.75,0],[X(10),y+2.75,0],color=R,stroke_width=10); bl=T("bias",42,R).next_to(b,LEFT,buff=.35); self.play(Create(b),FadeIn(bl),run_time=.8)
        self.on("The standard error"); w=DoubleArrow([X(7.5-3.354),y-.55,0],[X(7.5+3.354),y-.55,0],buff=0,color=Y,stroke_width=7,tip_length=.2); wl=T("standard error",42,Y).next_to(w,RIGHT,buff=.35); self.play(GrowFromCenter(w),FadeIn(wl),run_time=.8)
        self.on("Lay these",-.5); self.clear_all(.35); F,L=self.stage(); self.labs(*L)
        self.play(Create(F),run_time=.9); self.play(*[FadeIn(m) for m in L],run_time=.4); self.begin_ambient_camera_rotation(rate=.012)
        self.on("the height"); f=self.fix(M(r"\text{MSE}=\text{bias}^2+\text{SE}^2",46).move_to([-3.9,3.25,0])); v=ValueTracker(0)
        st_=VGroup(*[Line(self.P(q*np.cos(a),q*np.sin(a)),self.P(q*np.cos(a),q*np.sin(a),q*q),color=Y,stroke_width=4) for q in(4,8,12) for a in np.linspace(0,np.pi,9)]); self.play(LaggedStart(*[Create(m) for m in st_],lag_ratio=.03),run_time=1.0)
        self.on("bias squared"); self.play(Write(f),run_time=1.4)
        self.on("form a bowl",-.6); self.play(FadeOut(st_),FadeIn(self.bowl,shift=OUT*.5),run_time=1.1); self.end(); self.stop_ambient_camera_rotation(); self.clear()
    def base3(self,op=.42):
        th=self.camera.get_theta(); F,L=self.stage(); self.labs(*L); self.bowl.set_opacity(op); f=self.fix(M(r"\text{MSE}=\text{bias}^2+\text{SE}^2",46).move_to([-3.9,3.25,0]))
        self.add(F,*L,self.bowl); self.add_fixed_in_frame_mobjects(f); return F,L,f
    def mark(self,q,c,floor=True):
        P=self.P; r2=q[0]**2+q[1]**2; return VGroup(Line(P(0,0),P(*q),color=c,stroke_width=8),Line(P(*q),P(*q,r2),color=c,stroke_width=4))
    def ball(self,q,c): return Sphere(center=self.P(*q,q[0]**2+q[1]**2),radius=.13,resolution=(8,8)).set_color(c).set_opacity(1)
    def c4(self):
        F,L,f=self.base3(); P=self.P; self.begin_ambient_camera_rotation(rate=.012)
        d=Sphere(center=P(0,0),radius=.13,resolution=(8,8)).set_color(W); self.play(FadeIn(d,scale=2),run_time=.5); pl=self.fix(T("no error",32).move_to([-.7,-2.95,0])); self.play(FadeIn(pl),run_time=.3)
        self.on("measured along"); r=self.ring(9,W,True); self.play(self.bowl.animate.set_opacity(.2),Create(r),run_time=.9)
        self.on("typical error"); self.play(FadeOut(r),run_time=.4)
        a,b=rA(.1),rB(.1); mA,mB=self.mark(a,BL),self.mark(b,Y); bA,bB=self.ball(a,BL),self.ball(b,Y)
        la=self.fix(T("A: 6.7",44,BL).move_to([5.3,3.2,0])); lb=self.fix(T("B: 4.2",44,Y).move_to([5.3,2.5,0])); ty=self.fix(T("typical error",30,G).move_to([3.0,3.2,0]))
        self.on("Rule A"); self.play(Create(mA[0]),run_time=.8); self.play(Create(mA[1]),FadeIn(bA),run_time=.5); self.on("six point"); self.play(FadeIn(la),FadeIn(ty),run_time=.4)
        self.on("Rule B"); bs=Line(P(0,0),P(-2.5,0),color=R,stroke_width=9); self.play(Create(bs),run_time=.7); self.play(Create(mB[0]),run_time=.6); self.play(Create(mB[1]),FadeIn(bB),run_time=.4)
        self.on("four point"); self.play(FadeIn(lb),run_time=.4); R1,R2=self.ring(a[1],BL),self.ring(np.hypot(*b),Y)
        self.play(Create(R1),Create(R2),run_time=.8); self.on("biased rule"); self.play(Indicate(lb,color=W,scale_factor=1.25),run_time=.8); self.end(); self.stop_ambient_camera_rotation(); self.clear()
    def live(self,m,fn):
        def u(x): x.set_value(fn()); self.camera.add_fixed_in_frame_mobjects(x)
        m.add_updater(u); return m
    def c5(self):
        F,L,f=self.base3(.2); p=ValueTracker(.1); g=p.get_value
        def tr(rule,c,r=False):
            return always_redraw(lambda:self.mark(rule(g()),c)),always_redraw(lambda:self.ring(np.hypot(*rule(g())),c)),self.ball(rule(.1),c).add_updater(lambda m:m.move_to(self.P(*rule(g()),sum(v*v for v in rule(g())))))
        A=tr(rA,BL); B=tr(rB,Y); num=lambda v,c,y,d=1:DecimalNumber(v,num_decimal_places=d,font_size=62,color=c).move_to([5.95,y,0])
        na,nb,np_=num(6.7,BL,3.2),num(4.2,Y,2.5),DecimalNumber(10,num_decimal_places=0,font_size=62,color=R,unit=r"\%").move_to([-3.2,-3.35,0]); ta,tb=T("A:",44,BL).move_to([4.8,3.2,0]),T("B:",44,Y).move_to([4.8,2.5,0]); tp=T("true rate:",42,R).move_to([-5.2,-3.35,0]); ty=T("typical error",30,G).move_to([2.7,3.2,0])
        self.fix(na,nb,np_,ta,tb,tp,ty); self.add(*A,*B); self.add_fixed_in_frame_mobjects(na,nb,ta,tb,ty); 
        self.play(FadeIn(tp),FadeIn(np_),run_time=.4)
        self.live(na,lambda:np.hypot(*rA(g()))); self.live(nb,lambda:np.hypot(*rB(g()))); self.live(np_,lambda:100*g())
        self.on("climb"); self.play(p.animate.set_value(.18),run_time=2.2,rate_func=linear)
        self.on("The bias of"); bs=always_redraw(lambda:Line(self.P(0,0),self.P(rB(g())[0],0),color=R,stroke_width=9)); self.play(FadeIn(bs),run_time=.3); self.play(p.animate.set_value(.25),run_time=2.0)
        self.on("ends up higher"); self.play(Indicate(tb,color=R,scale_factor=1.3),nb.animate.set_color(R),run_time=.8)
        for m in(*A,*B,na,nb,np_,bs): m.clear_updaters()
        self.play(*[m.animate(rate_func=there_and_back).set_stroke(width=11) for m in(B[1],)],run_time=.8); self.end(); self.clear()
    def c6(self):
        F,L,f=self.base3(.12); P=self.P; ps=np.linspace(.0002,.285,240); w=[np.hypot(*rB(p))<=np.hypot(*rA(p)) for p in ps]; i0=w.index(True); i1=len(w)-w[::-1].index(True)-1
        crv=lambda a,b,c:VMobject(stroke_color=c,stroke_width=11).set_points_as_corners([P(*rB(p)) for p in ps[a:b+1]])
        C=VGroup(crv(0,i0,R),crv(i0,i1,BL),crv(i1,239,R))
        d=Dot3D(P(*rB(.05)),radius=.14,color=Y)
        self.move_camera(phi=0,theta=-90*DEGREES,frame_center=[-.7,-.4,0],run_time=1.2,added_anims=[FadeOut(self.bowl),FadeOut(f)])
        self.add_fixed_in_frame_mobjects
        t1=self.fix(T("similar: B wins",40,BL).move_to([4.2,2.9,0])); t2=self.fix(T("different: A wins",40,R).move_to([-4.2,2.9,0]))
        self.on("somewhere similar",-.4); self.play(Create(C[1]),FadeIn(d),FadeIn(t1),run_time=.9)
        self.on("It hurts"); q=ValueTracker(.05); d.add_updater(lambda m:m.move_to(P(*rB(q.get_value()))))
        self.play(Create(C[2]),Create(C[0]),FadeIn(t2),q.animate.set_value(.285),run_time=1.2); d.clear_updaters(); self.end(); self.clear_all(.3); self.set_camera_orientation(frame_center=ORIGIN)
    def c7(self):
        F,L,f=self.base3(.42); P=self.P; a,b=rA(.1),rB(.1); bA,bB=self.ball(a,BL),self.ball(b,Y); R1,R2=self.ring(a[1],BL),self.ring(np.hypot(*b),Y)
        self.remove(f); self.play(FadeIn(bA),Create(R1),run_time=.6); self.begin_ambient_camera_rotation(rate=.03)
        t1=self.fix(T("a little bias",44,R).move_to([-3.6,3.2,0])); t2=self.fix(T("much less scatter",44,Y).move_to([3.4,3.2,0]))
        self.on("A little bias"); m=self.ball(a,Y); pa=VMobject(stroke_color=Y,stroke_width=8).set_points_as_corners([P(x:=a[0]+(b[0]-a[0])*u,y:=a[1]+(b[1]-a[1])*u,x*x+y*y) for u in np.linspace(0,1,30)])
        self.play(FadeIn(t1),run_time=.4); self.play(Create(pa),MoveAlongPath(m,pa),run_time=1.4); self.on("much less",-.3); self.play(FadeIn(t2),Create(R2),run_time=.6); self.end(); self.wait(1.2)
