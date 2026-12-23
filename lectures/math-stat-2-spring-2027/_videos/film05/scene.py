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

MU,SG=.06,.2
fY=lambda y:np.exp(-(y-MU)**2/(2*SG*SG))/(SG*np.sqrt(2*np.pi))
fU=lambda u:fY(np.log(u/100))/u
y0,y1,u0,u1=-.56,.68,50,200
X=lambda y:(y-y0)/(y1-y0); YY=lambda u:(u-u0)/(u1-u0)
ZK=4.0/L     # one constant for both walls, so equal probability is equal drawn area
P=lambda a,b,z=0: np.array([L*(a-.5),L*(b-.5),z-1.35])
zY=lambda y:ZK*fY(y)*(y1-y0); zU=lambda u:ZK*fU(u)*(u1-u0)
h=lambda y:100*np.exp(y)
def pc(p,c,w=5): return VMobject(color=c,stroke_width=w).set_points_as_corners(p)
def onY(a,b,c=R,o=.85,s=2): t=np.linspace(a,b,14); return Polygon(P(X(a),1),*[P(X(v),1,zY(v)) for v in t],P(X(b),1),color=c,fill_opacity=o,stroke_width=s)
def onU(a,b,c=R,o=.85,s=2,k=1): t=np.linspace(h(a),h(b),14); return Polygon(P(0,YY(h(a))),*[P(0,YY(v),k*zU(v)) for v in t],P(0,YY(h(b))),color=c,fill_opacity=o,stroke_width=s)
def band1(a,b,s=1):
    t=np.linspace(a,b,10); e=lambda v:1-s*(1-YY(h(v))); return Polygon(P(X(a),1),*[P(X(v),e(v)) for v in t],P(X(b),1),color=R,fill_opacity=.3,stroke_width=1)
def band2(a,b,s=1): t=np.linspace(a,b,10); e=lambda v:X(v)*(1-s); return Polygon(*[P(X(v),YY(h(v))) for v in t],P(e(b),YY(h(b))),P(e(a),YY(h(a))),color=R,fill_opacity=.3,stroke_width=1)
A1,A2,B1,B2=-.34,-.24,.36,.46
class Film(Stage):
    def construct(self): self.stage(0,.15,phi=52,theta=-45); self.run()
    def c0(self):
        fr,c=frame2(-6.0,-1.8,5.0,3.6,(y0,y1),(0,2.1)); fr=fr[0]; b=pc([c(v,fY(v)) for v in np.linspace(y0,y1,90)],BL,6); a=Polygon(c(y0,0),*[c(v,fY(v)) for v in np.linspace(y0,y1,60)],c(y1,0),stroke_width=0,fill_color=BL,fill_opacity=.25); n=T("log return",34).move_to([-3.5,-2.75,0]); m=DashedLine(c(MU,0),c(MU,fY(MU)),color=Y,stroke_width=4); k=M("0.06",34,Y).move_to([c(MU,0)[0],-2.15,0]); self.fix(fr,b,a,n,m,k)
        self.play(Create(fr),FadeIn(n),run_time=.8); self.play(Create(b),run_time=1.5); self.play(FadeIn(a),run_time=.4)
        self.on('mean zero'); self.play(Create(m),FadeIn(k),run_time=.8)
        co=VGroup(*[Ellipse(width=1.2,height=.36,color="#111111",fill_color=Y,fill_opacity=1,stroke_width=2).shift(UP*.16*i) for i in range(6)]).move_to([3.4,.6,0]); q=T("100 manat",38,Y).move_to([3.4,-.45,0]); self.fix(co,q)
        self.on('one hundred manat',-.4); self.play(LaggedStart(*[FadeIn(x,shift=DOWN*.4) for x in co],lag_ratio=.15),FadeIn(q),run_time=1.2)
        ax=Line([.9,-1.8,0],[6.1,-1.8,0],color=G,stroke_width=3); mo=T("money, manat",34).move_to([3.5,-2.75,0]); tk=VGroup(*[M(str(v),30,G).move_to([.9+5.2*YY(v),-2.15,0]) for v in (50,100,150,200)]); qq=T("?",110,Y).move_to([3.4,.3,0]); self.fix(ax,mo,tk,qq)
        self.on('She does not'); self.play(n.animate.set_opacity(.3),b.animate.set_stroke(opacity=.4),run_time=.6)
        self.on('What is'); self.play(Create(ax),FadeIn(mo),FadeIn(tk),run_time=.8); self.play(FadeOut(co),FadeOut(q),FadeIn(qq,scale=1.4),run_time=.7); self.gone=[fr,b,a,n,m,k,ax,mo,tk,qq]
    def c1(self):
        self.drop(*self.gone,rt=.4); fr,c=frame2(-5.3,-2.1,7.4,4.2,(40,220),(0,2.1)); fr=fr[0]; g=lambda u:fY(np.log(u/100)); us=np.linspace(40,220,110)
        tk=VGroup(*[M(str(v),30,G).next_to(c(v,0),DOWN,buff=.15) for v in (50,100,150,200)],T("money, manat",32).next_to(c(130,0),DOWN,buff=.6)); fo=M(r"f_Y\!\left(\ln\tfrac{u}{100}\right)",50,BL).move_to([-.1,1.6,0]); cu=pc([c(v,g(v)) for v in us],BL,6); self.fix(fr,tk,fo,cu)
        self.play(FadeIn(fr),FadeIn(tk),run_time=.5); self.on('the log of',-.2); self.play(FadeIn(fo),run_time=.6); self.play(Create(cu),run_time=1.6)
        self.on('looks sensible'); self.play(Indicate(cu,color=W,scale_factor=1.02),run_time=.8)
        s=ValueTracker(40.01); G_=np.cumsum(g(np.linspace(40,220,2001)))*.09; G_=G_*108.3/G_[-1]
        ar=self.hud(lambda:Polygon(c(40,0),*[c(v,g(v)) for v in np.linspace(40,s.get_value(),60)],c(s.get_value(),0),stroke_width=0,fill_color=BL,fill_opacity=.45)); t=T("area",40).move_to([4.6,1.1,0]); nu=DecimalNumber(0,1,font_size=72,color=R).move_to([4.6,.2,0]); self.fix(t,nu); nu.add_updater(lambda m:m.move_to([4.6,.2,0])); self.live(nu,lambda:round(float(np.interp(s.get_value(),np.linspace(40,220,2001),G_)),1))
        self.on('But the area'); self.add(ar); self.play(FadeIn(t),FadeIn(nu),run_time=.3); self.play(s.animate.set_value(220),run_time=1.7)
        o=T("should be 1",40,Y).move_to([4.6,-1.0,0]); self.fix(o); self.on('it should',-.1); self.play(FadeIn(o,scale=1.2),run_time=.5); self.gone=[fr,tk,fo,cu,ar,t,nu,o]
    def c2(self):
        self.drop(*self.gone,rt=.4); E=lambda p,q,c=W,w=4:Line(P(*p),P(*q),color=c,stroke_width=w)
        self.fl=[E((0,0),(1,0)),E((1,0),(1,1)),E((0,1),(1,1),G,3),E((0,0),(0,1),G,3)]
        self.lb=self.ori(T("log return",32,BL).move_to(P(.76,-.2)),T("money",32,Y).move_to(P(1.36,.6))); self.nu=self.ori(M("0",30,G).move_to(P(X(0),-.09)),*[M(str(v),30,G).move_to(P(1.1,YY(v))) for v in (50,100,150,200)])
        vs=np.linspace(y0,y1,70); self.bell=pc([P(X(v),1,zY(v)) for v in vs],BL,6); self.ba=onY(y0,y1,BL,.25,0)
        self.play(Create(self.fl[2]),Create(self.bell),FadeIn(self.ba),run_time=1.3)
        self.on('The return'); self.play(Create(self.fl[0]),FadeIn(self.lb[0]),FadeIn(self.nu[0]),run_time=.8)
        self.on('the money'); self.play(Create(self.fl[1]),FadeIn(self.lb[1]),FadeIn(self.nu[1:]),run_time=.8); self.play(Create(self.fl[3]),run_time=.4)
        self.mp=pc([P(X(v),YY(h(v))) for v in np.linspace(y0,y1,60)],W,8); self.on('The curve on'); self.play(Create(self.mp),run_time=1.6)
        f=M("u=100\\,e^{y}",50).move_to([-4.6,2.8,0]); self.fix(f); self.on('one hundred times'); self.play(FadeIn(f),run_time=.6); self.fo=f
    def carry(self,ivs,t1=1.2,t2=1.2,show=True):
        s=ValueTracker(0); r=ValueTracker(0); k=ValueTracker(0)
        g=VGroup(*[onY(*i) for i in ivs]); m=[]
        for i in ivs:
            m.append(always_redraw(lambda i=i:band1(*i,max(s.get_value(),.001))))
        n=[always_redraw(lambda i=i:band2(*i,max(r.get_value(),.001))) for i in ivs]
        return g,m,n,s,r
    def c3(self):
        iv=[(.12,.22)]; g,m,n,s,r=self.carry(iv); self.on('Take a'); self.play(FadeIn(g,scale=1.05),run_time=.8)
        self.on('Carry it'); self.add(*m); self.play(s.animate.set_value(1),run_time=1.2); self.bring_to_front(self.mp)
        self.on('across to',-.2); self.add(*n); self.play(r.animate.set_value(1),run_time=1.2); self.bring_to_front(self.mp)
        a,b=iv[0]; q=onU(a,b,k=.01); self.play(Transform(q,onU(a,b)),run_time=.9)
        self.on('fall in both'); self.play(Indicate(g,color=Y,scale_factor=1.05),Indicate(q,color=Y,scale_factor=1.05),run_time=1)
        w=T("same probability",42,R).move_to([4.2,2.9,0]); self.fix(w); self.on('the same probability',-.1); self.play(FadeIn(w),run_time=.6); self.x=[g,*m,*n,q,w]
    def c4(self):
        self.drop(*self.x,rt=.4); iv=[(A1,A2),(B1,B2)]; g,m,n,s,r=self.carry(iv); ce=DashedLine(P(X(MU),1),P(X(MU),1,zY(MU)),color=W,stroke_width=3)
        self.play(FadeIn(g),run_time=.8); self.on('equally far'); self.play(Create(ce),run_time=.7)
        pr=self.ori(M(r"4.4\%",32,R).move_to(P(X(A1)-.06,1,zY(A2)+.45)),M(r"4.4\%",32,R).move_to(P(X(B2)+.1,1,zY(B1)+.5))); self.on('Each holds'); self.play(FadeIn(pr),run_time=.7)
        self.on('of the prob',-.3); self.add(*m); self.play(s.animate.set_value(1),run_time=1.1); self.bring_to_front(self.mp); self.add(*n); self.play(r.animate.set_value(1),run_time=1.1); self.bring_to_front(self.mp)
        q=[onU(*i,k=.01) for i in iv]; self.play(*[Transform(a,onU(*i)) for a,i in zip(q,iv)],run_time=.8)
        um=lambda a,b:P(-.0,YY((h(a)+h(b))/2),max(zU(h(a)),zU(h(b)))+.45)
        wi=self.ori(M("7.5",38,Y).move_to(um(A1,A2)),M("15",38,Y).move_to(um(B1,B2))); self.on('the left one'); self.play(FadeIn(wi[0],scale=1.4),run_time=.6); self.on('The right one'); self.play(FadeIn(wi[1],scale=1.4),run_time=.6); self.x=[g,*m,*n,*q,wi,ce,pr]; self.q=q
    def c5(self):
        fr,c=frame2(1.5,-1.9,4.8,3.2,(60,170),(0,.0072)); fr=fr[0]; S=lambda a,b:Polygon(c(h(a),0),*[c(v,fU(v)) for v in np.linspace(h(a),h(b),20)],c(h(b),0),color=R,fill_opacity=.75,stroke_width=3)
        s1,s2=S(A1,A2),S(B1,B2); la=VGroup(M("7.5",36,Y).next_to(s1,DOWN,buff=.15),M("15",36,Y).next_to(s2,DOWN,buff=.15)); x3=T("money, manat",28).move_to([3.9,-2.95,0]); self.fix(fr,s1,s2,la,x3)
        self.play(self.ox.animate.set_value(-3.3),FadeOut(self.fo),FadeOut(self.x[-1]),FadeOut(self.x[-2]),FadeOut(self.x[-3]),*[FadeOut(z.clear_updaters()) for z in self.x[1:5]],FadeIn(fr),FadeIn(s1),FadeIn(s2),FadeIn(x3),run_time=.6)
        self.on('twice the'); self.play(FadeIn(la,scale=1.3),run_time=.5)
        T1=DashedLine(c(h(A1),fU(h((A1+A2)/2))),c(168,fU(h((A1+A2)/2))),color=G,stroke_width=3); ar=DoubleArrow(c(151,0),c(151,fU(h(.41))),color=W,buff=0,tip_length=.18,stroke_width=4); a2=DoubleArrow(c(151,fU(h(.41))),c(151,fU(h(-.29))),color=G,buff=0,tip_length=.18,stroke_width=4); self.fix(T1,a2)
        self.on('so half'); self.play(Create(T1),FadeIn(a2),run_time=.7)
        t=ValueTracker(-.42)
        def tan():
            v=t.get_value(); d=.18; a,b=X(v),YY(h(v)); a2,b2=X(v+d),YY(h(v+d)); return VGroup(Line(P(a,b),P(a2,b),color=G,stroke_width=6),Line(P(a2,b),P(a2,b2),color=Y,stroke_width=10))
        tg=always_redraw(tan); dt=self.ball(lambda:Dot(P(X(t.get_value()),YY(h(t.get_value()))),radius=.11,color=Y)); self.on('Where the map'); self.play(FadeIn(tg),FadeIn(dt),run_time=.4); self.play(t.animate.set_value(.47),run_time=2.3)
        f1=M(r"\frac{du}{dy}=100\,e^y=u",44,Y).move_to([3.9,2.75,0]); f2=M(r"f_U(u)=\frac{f_Y(y)}{u}",50).move_to([3.9,2.75,0]); st=T("slope of the map",36,Y).move_to([3.9,2.75,0]); self.fix(f1,f2,st)
        self.on('The stretch'); self.play(FadeIn(st),run_time=.5); self.play(t.animate.set_value(-.2),run_time=1.4)
        self.on('For this map',-.2); self.play(FadeOut(st),run_time=.25); self.play(FadeIn(f1),t.animate.set_value(.3),run_time=.8); self.on('the money itself'); self.play(FadeOut(f1),run_time=.25); self.play(FadeIn(f2),run_time=.5); self.x=[self.x[0],*self.q,fr,s1,s2,la,x3,T1,a2,tg,dt,f2]
    def c6(self):
        self.drop(*self.x,rt=.4); iv=[(round(-.54+.1*i,2),round(-.44+.1*i,2)) for i in range(12)]
        fr,c=frame2(1.4,-2.0,5.0,4.2,(55,185),(0,.0205)); fr=fr[0]; S=lambda a,b,co=R,o=.55,s=2:Polygon(c(a,0),*[c(v,fU(v)) for v in np.linspace(a,b,40)],c(b,0),color=co,fill_opacity=o,stroke_width=s)
        tk=VGroup(*[M(str(v),28,G).next_to(c(v,0),DOWN,buff=.15) for v in (60,140,180)],T("money, manat",28).next_to(c(120,0),DOWN,buff=.65)); self.fix(fr,tk)
        g=[onY(*i,o=.6) for i in iv]; q=[onU(*i,o=.6) for i in iv]; w=[self.fix(S(max(h(a),55),min(h(b),185))) for a,b in iv]
        self.play(FadeIn(fr),FadeIn(tk),LaggedStart(*[AnimationGroup(FadeIn(a),FadeIn(b),FadeIn(d)) for a,b,d in zip(g,q,w)],lag_ratio=.3),run_time=1.7)
        cu=self.fix(pc([c(v,fU(v)) for v in np.linspace(55,185,90)],W,6)); self.lc=pc([P(0,YY(v),zU(v)) for v in np.linspace(56,197,70)],Y,6); a1=T("area 1",38).move_to([5.3,.9,0]); self.fix(a1)
        self.on('lopsided'); self.play(Create(cu),Create(self.lc),run_time=.9); self.on('area one'); self.play(FadeIn(a1),run_time=.4)
        md=self.fix(Line(c(106.18,0),c(106.18,fU(106.18)),color=BL,stroke_width=6)); mn=self.fix(Line(c(108.33,0),c(108.33,.0197),color=Y,stroke_width=6)); half=self.fix(S(55,106.18,BL,.55,0)); l1=T("median 106",32,BL).move_to([1.95,2.5,0]); l2=T("mean 108",32,Y).move_to([4.75,2.5,0]); self.fix(l1,l2)
        self.on('Half of'); self.play(*[FadeOut(z) for z in w],FadeIn(half),run_time=.7); self.on('one hundred and six',-.1); self.play(Create(md),FadeIn(l1),run_time=.6)
        self.on('The mean'); self.play(Create(mn),FadeIn(l2),run_time=.7); self.on('the right side'); rt=self.fix(S(150,185,R,.8,0)); self.play(FadeIn(rt),*[Indicate(z,color=Y,scale_factor=1.03) for z in q[8:]],run_time=1.1); self.x=[fr,tk,cu,a1,md,mn,half,l1,l2,rt,*g,*q]
    def c7(self):
        self.drop(*self.x,rt=.4,also=[self.ox.animate.set_value(0),self.oy.animate.set_value(.5)]); t=ValueTracker(-.4); I=lambda:(t.get_value()-.05,t.get_value()+.05)
        m=[always_redraw(lambda:band1(*I())),always_redraw(lambda:band2(*I())),always_redraw(lambda:onY(*I())),always_redraw(lambda:onU(*I()))]; self.play(*[FadeIn(z) for z in m],run_time=.5); self.bring_to_front(self.mp)
        w=T("Same probability, new width, new height.",40,Y).move_to([0,-3.62,0]); self.fix(w); self.play(t.animate.set_value(.1),run_time=1.7,rate_func=linear); self.on('Widths change',-.1); self.play(FadeIn(w),t.animate.set_value(.3),run_time=.8,rate_func=linear); self.play(t.animate.set_value(.45),run_time=1.1); self.end(); self.wait(1.4)
