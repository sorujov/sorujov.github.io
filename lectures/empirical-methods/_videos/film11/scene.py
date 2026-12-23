from film import *
B0,K=9.40888,122.998          # estimate ($1000) and SE*sqrt(df), regression with all controls
f=lambda d,w:B0-K*np.sqrt(d*w/(1-d))
AGE=(.005244,.035158); INC=(.074720,.145346); DM,WM=.12,.20
zw=lambda d:(B0/K)**2*(1-d)/d
def P(d,w,z=0): return np.array([(d/DM-.5)*6.2,(w/WM-.5)*6.2,z*.18+.3])
def house(c,s=.5): return VGroup(Square(s,fill_color=c,fill_opacity=.9,stroke_width=0),Polygon([-s*.68,s/2,0],[s*.68,s/2,0],[0,s*1.05,0],fill_color=c,fill_opacity=.9,stroke_width=0))
class Film(Base):
    def construct(self): self.flat(); self.run()
    def fo(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m
    def c0(self):
        hd=T("United States, 1991",36,G).move_to([-4.7,3.4,0]); y0=-1.2
        L=VGroup(*[house(G) for _ in range(8)]).arrange_in_grid(2,4,buff=.35).move_to([-3.6,-2.55,0]); Rr=VGroup(*[house(BL) for _ in range(8)]).arrange_in_grid(2,4,buff=.35).move_to([1.6,-2.55,0])
        self.play(FadeIn(hd),LaggedStart(*[FadeIn(h,scale=.5) for h in L],*[FadeIn(h.set_color(G),scale=.5) for h in Rr],lag_ratio=.06),run_time=1.6)
        tr=T("pension account offered",34,BL).move_to([1.6,-.9,0]); tl=T("no offer",34,G).move_to([-3.6,-.9,0])
        self.on('offered a pension'); self.play(Rr.animate.set_color(BL),FadeIn(tr),run_time=.8); self.on('Their households'); self.play(LaggedStart(*[Indicate(h,color=W) for h in Rr],lag_ratio=.05),run_time=1.0)
        base=DashedLine([-5.6,-.4,0],[3.6,-.4,0],color=G); col=Rectangle(width=1.1,height=B0*.33,fill_color=BL,fill_opacity=.9,stroke_width=0).move_to([1.6,-.4,0],aligned_edge=DOWN)
        self.on('nine thousand',-.3); self.play(Create(base),run_time=.4); self.play(GrowFromEdge(col,DOWN),run_time=1.2)
        v=T("+$9,400",54,BL).move_to([4.0,1.6,0]); s=T("financial assets",32,G).next_to(v,DOWN,buff=.15); self.play(FadeIn(v,scale=1.2),FadeIn(s),run_time=.5)
        self.on('similar households'); self.play(FadeIn(tl),LaggedStart(*[Indicate(h,color=W) for h in L],lag_ratio=.05),run_time=1.0)
        q=T("caused by the offer?",42,Y).move_to([-3.9,1.5,0]); ar=Arrow([-1.2,1.5,0],[.9,1.5,0],buff=0,color=Y); self.on('Did the offer'); self.play(FadeIn(q),GrowArrow(ar),run_time=.8); self.on('the savings'); self.play(Indicate(col,color=Y,scale_factor=1.05),run_time=.8)
        self.end(); self.clear_all()
    def nodes(self):
        o=VGroup(RoundedRectangle(width=2.4,height=1.0,corner_radius=.15,color=BL,stroke_width=4),T("offer",40,BL)); w=VGroup(RoundedRectangle(width=2.4,height=1.0,corner_radius=.15,color=BL,stroke_width=4),T("wealth",40,BL)); o.move_to([-3.6,-1.2,0]); w.move_to([3.6,-1.2,0])
        h=VGroup(DashedVMobject(Ellipse(width=4.6,height=1.4,color=Y,stroke_width=4),num_dashes=40),T("taste for saving",38,Y)).move_to([0,2.2,0]); a=Arrow(o.get_right(),w.get_left(),buff=.15,color=G); return o,w,h,a
    def c1(self):
        o,w,h,a=self.nodes(); v=T("+$9,400",38,BL).next_to(a,UP,buff=.12); self.play(FadeIn(o),FadeIn(w),GrowArrow(a),FadeIn(v),run_time=.9)
        self.on('people who like'); self.play(FadeIn(h),run_time=.7)
        l1=DashedLine([-1.4,1.55,0],[-3.3,-.6,0],color=Y,stroke_width=5); l2=DashedLine([1.4,1.55,0],[3.3,-.6,0],color=Y,stroke_width=5); self.on('choose such',-.3); self.play(Create(l1),run_time=.7); self.play(Create(l2),run_time=.6)
        q=T("not recorded",34,R).next_to(h,RIGHT,buff=.4); self.on('Nobody recorded'); self.play(FadeIn(q),run_time=.4)
        ds=VGroup(*[Dot(radius=.07,color=G) for _ in range(120)]).arrange_in_grid(4,30,buff=.24).move_to([0,-2.85,0]); idx=np.random.default_rng(1).permutation(120)
        self.play(FadeIn(VGroup(*[ds[i] for i in idx[:20]])),run_time=.5); self.on('a larger sample'); self.play(LaggedStart(*[FadeIn(ds[i],scale=.3) for i in idx[20:]],lag_ratio=.01),run_time=1.3); self.on('would not record',-.05); self.play(Indicate(q,color=R,scale_factor=1.25),run_time=.7)
        self.k=dict(o=o,w=w,h=h,a=a,v=v,l1=l1,l2=l2,q=q,ds=ds); self.end()
    def c2(self):
        k=self.k; self.play(FadeOut(k['q']),FadeOut(k['ds']),FadeOut(k['v']),run_time=.4); q=T("how strong?",42,W).move_to([0,3.4,0]); self.on('how strong',-.1); self.play(FadeIn(q),run_time=.4)
        t=[ValueTracker(0),ValueTracker(0)]; A=[np.array([-1.4,1.55,0]),np.array([1.4,1.55,0])]; Bb=[np.array([-3.3,-.6,0]),np.array([3.3,-.6,0])]
        ln=[always_redraw(lambda i=i:Line(A[i],Bb[i],color=R,stroke_width=.5+26*t[i].get_value())) for i in(0,1)]
        self.on('one to the offer'); self.play(k['l1'].animate.set_color(R),Indicate(k['o'],color=R),run_time=.8); self.on('one to wealth'); self.play(k['l2'].animate.set_color(R),Indicate(k['w'],color=R),run_time=.8)
        n=[DecimalNumber(0,num_decimal_places=2,font_size=44,color=R).move_to([x,.75,0]) for x in(-3.7,3.7)]
        for i in(0,1): n[i].add_updater(lambda m,i=i:m.set_value(.2*t[i].get_value()))
        self.on('a strength'); self.add(*ln); self.play(FadeIn(n[0]),FadeIn(n[1]),run_time=.4); self.on('starting from zero',.4); self.play(t[0].animate.set_value(.6),run_time=.6); self.play(t[1].animate.set_value(.9),run_time=.6)
        self.end(); self.clear_all()
    def stage(self):
        fl=VGroup(*[Line(P(d,0),P(d,WM),color=G,stroke_width=1.3) for d in np.linspace(0,DM,5)],*[Line(P(0,w),P(DM,w),color=G,stroke_width=1.3) for w in np.linspace(0,WM,5)])
        a1=Line(P(0,0),P(DM,0),color=W,stroke_width=4); a2=Line(P(0,0),P(0,WM),color=W,stroke_width=4)
        t1=T("link to the offer",32).move_to(P(DM*1.2,-.062,-.4)); t2=T("link to wealth",32).move_to(P(-.034,WM*1.08,-.4)); self.fo(t1,t2); return VGroup(fl,a1,a2),VGroup(t1,t2)
    def sf(self,op=.75,red=False):
        s=Surface(lambda u,v:P(DM*u*u,WM*v*v,f(DM*u*u,WM*v*v)),u_range=[0,1],v_range=[0,1],resolution=(16,16),fill_opacity=op,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
        if red:
            top=lambda d:min(WM,zw(d)) if d>0 else WM; d0=(B0/K)**2/(WM+(B0/K)**2)
            A=Surface(lambda u,v:P(DM*u*u,v*v*top(DM*u*u),f(DM*u*u,v*v*top(DM*u*u))),u_range=[0,1],v_range=[0,1],resolution=(20,14),fill_opacity=op,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
            def lo(u,v):
                d=d0+(DM-d0)*u; w=zw(d)+(WM-zw(d))*v; return P(d,w,f(d,w))
            B=Surface(lo,u_range=[0,1],v_range=[0,1],resolution=(12,8),fill_opacity=op,checkerboard_colors=[R,"#C94C42"],stroke_width=.4,stroke_color=G); return VGroup(*A,*B)
        return s
    def cam(self,ph=66,th=52,z=.9): self.set_camera_orientation(phi=ph*DEGREES,theta=th*DEGREES,zoom=z)
    def c3(self):
        self.cam(); g,tt=self.stage(); self.play(Create(g),FadeIn(tt),run_time=1.0)
        col=Line(P(0,0,0),P(0,0,B0),color=Y,stroke_width=9); v=T("$9,400",38,Y).move_to(P(0,0,B0+2.6)); self.fo(v); self.on('what is left'); self.play(Create(col),run_time=.8); self.play(FadeIn(v),run_time=.4)
        e1=Line(P(0,0,B0),P(DM,0,B0),color=Y,stroke_width=6); e2=Line(P(0,0,B0),P(0,WM,B0),color=Y,stroke_width=6)
        self.on('If either link'); self.play(Create(e1),run_time=.9); self.play(Create(e2),run_time=.9); self.on('we stay at'); self.play(Indicate(v,color=W),run_time=.8)
        s=self.sf(); self.on('When both',-.2); self.begin_ambient_camera_rotation(rate=.025)
        # the surface unrolls away from the level edges
        self.play(LaggedStart(*[FadeIn(q) for q in s],lag_ratio=.008),run_time=2.2); self.add(s); self.end(); self.k=dict(g=g,tt=tt,col=col,v=v,e=VGroup(e1,e2),s=s)
    def c4(self):
        k=self.k; sea=Polygon(P(0,0),P(DM,0),P(DM,WM),P(0,WM),fill_color=W,fill_opacity=.22,stroke_color=W,stroke_width=2); sea.set_shade_in_3d(True); t=T("level of zero effect",34).move_to([4.5,-2.7,0]); self.fix(t)
        self.play(FadeIn(sea),run_time=1.0); self.play(FadeIn(t),run_time=.5); ds=np.linspace((B0/K)**2/(WM+(B0/K)**2),DM,60); cv=VMobject(color=R,stroke_width=9).set_points_as_corners([P(d,zw(d),.12) for d in ds])
        self.on('sinks through',-.2); self.play(Create(cv),run_time=2.0); red=self.sf(red=True); self.on('Beyond that curve'); self.play(FadeOut(k['s']),FadeIn(red),run_time=1.0); self.remove(cv); self.add(cv)
        self.on('could explain'); self.play(Indicate(cv,color=W,scale_factor=1.0),cv.animate(rate_func=there_and_back).set_stroke(width=16),run_time=1.1); self.end(); k.update(sea=sea,cv=cv,s=red,t=t); self.stop_ambient_camera_rotation()
    def pin(self,p,c):
        z=f(*p); return Line(P(*p,B0),P(*p,z),color=c,stroke_width=8),Dot(radius=.15,color=c).move_to(P(*p,z))
    def c5(self):
        k=self.k; self.play(k['s'].animate.set_opacity(.4),FadeOut(k['t']),FadeOut(k['v']),FadeOut(k['tt']),run_time=.6); lev=DashedLine(P(0,0,B0),P(*AGE,B0),color=W)
        a,ad=self.pin(AGE,Y); i,idd=self.pin(INC,R); self.fo(ad,idd)
        ah=Line(P(*AGE,0),P(*AGE,f(*AGE)),color=Y,stroke_width=5)
        ta=VGroup(T("as strong as age",36,Y),T("$7,700 left",42,Y)).arrange(DOWN,buff=.12).move_to([4.2,3.0,0]); ti=VGroup(T("as strong as income",36,R),T("nothing left",42,R)).arrange(DOWN,buff=.12).move_to([-4.3,3.0,0]); self.fix(ta,ti)
        hq=T("How strong is strong?",42,W).move_to([0,3.35,0]); hw=VGroup(T("age",40,Y),T("income",40,R)).arrange(RIGHT,buff=1.2).move_to([0,3.35,0]); self.fix(hq,hw); self.play(FadeIn(hq),run_time=.5); self.on('traits we did',-.4); self.play(FadeOut(hq),run_time=.3); self.play(FadeIn(hw),run_time=.4); self.on('A hidden trait',-.1); self.play(FadeOut(hw),run_time=.3)
        self.on('strong as age'); self.play(Create(ah),FadeIn(ad,scale=2),FadeIn(ta[0]),run_time=.8); self.on('seven thousand'); self.play(FadeIn(ta[1],scale=1.2),run_time=.5)
        self.on('One as strong'); self.play(Create(i),FadeIn(ti[0]),run_time=1.2,rate_func=linear); self.play(FadeIn(idd,scale=2),run_time=.3); self.on('leave nothing'); self.play(FadeIn(ti[1],scale=1.2),run_time=.5); self.end()
        k.update(ta=ta,ti=ti,pins=VGroup(ah,ad,i,idd))
    def c6(self):
        k=self.k; self.play(*[FadeOut(k[n]) for n in('ta','ti','col','e','s','sea','pins')],run_time=.5)
        self.move_camera(phi=0,theta=-90*DEGREES,zoom=.98,run_time=1.6)
        ds=np.linspace((B0/K)**2/(WM+(B0/K)**2),DM,60); rg=Polygon(*[P(d,zw(d),0) for d in ds],P(DM,WM,0),fill_color=R,fill_opacity=.3,stroke_width=0); self.play(FadeIn(rg),run_time=.4)
        l1=T("link to the offer",30).move_to([P(DM/2,0)[0],-3.45,0]); l2=T("link to wealth",30).rotate(PI/2).move_to([-3.5,0,0]); ex=T("explains all",32,R).move_to([P(.088,0)[0],2.6,0])
        da=Dot(P(*AGE),radius=.13,color=BL); di=Dot(P(*INC),radius=.13,color=R); la=T("age",32,BL).next_to(da,RIGHT,buff=.15); li=T("income",32,R).next_to(di,RIGHT,buff=.15)
        self.play(FadeIn(l1),FadeIn(l2),FadeIn(ex),FadeIn(da),FadeIn(di),FadeIn(la),FadeIn(li),run_time=.5)
        m=Dot(P(.03,.085),radius=.16,color=Y); lm=T("taste for saving?",34,Y).move_to([5.0,.6,0]); ln=always_redraw(lambda:Line(lm.get_left()+LEFT*.1,m.get_center(),color=Y,stroke_width=2.5))
        self.on('taste for saving',-.6); self.play(FadeIn(m,scale=2),FadeIn(lm),FadeIn(ln),run_time=.5)
        self.on('tied to the job'); self.play(m.animate.move_to(P(.075,.085)),run_time=1.0); self.on('and to wealth'); self.play(m.animate.move_to(P(.075,.125)),run_time=1.0); self.on('something two'); self.play(m.animate.move_to(P(.03,.05)),run_time=1.1); self.end(); self.clear_all(.3)
    def c7(self):
        self.cam(th=48); g,tt=self.stage(); s=self.sf(.5,True); ds=np.linspace((B0/K)**2/(WM+(B0/K)**2),DM,60); cv=VMobject(color=R,stroke_width=8).set_points_as_corners([P(d,zw(d),.12) for d in ds]); self.play(FadeIn(g),FadeIn(s),FadeIn(cv),run_time=.6)
        q=ValueTracker(.0); a=lambda:(q.get_value()*DM*.62,q.get_value()*WM*.62); d=Dot(radius=.16,color=Y); d.add_updater(lambda m:m.move_to(P(*a(),f(*a())))); d.update(); self.add_fixed_orientation_mobjects(d); ln=always_redraw(lambda:Line(P(*a(),0),P(*a(),f(*a())+1e-3),color=Y,stroke_width=8)); self.add(ln,d)
        # the root on the diagonal: DM*WM*.62^2*q^2/(1-.62*DM*q) = (B0/K)^2
        r=(B0/K)**2; A_,B_=DM*WM*.62**2,.62*DM*r; q1=(-B_+np.sqrt(B_*B_+4*A_*r))/(2*A_)
        t=T("How strong must it be?",46,Y).move_to([0,3.3,0]); self.fix(t); self.on('Do not ask',-1.0); self.play(q.animate.set_value(.25),run_time=1.4); self.on('Ask how strong'); self.play(FadeIn(t),q.animate.set_value(q1),run_time=2.4); self.end(); self.wait(1.0)
