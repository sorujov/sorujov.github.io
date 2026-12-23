from film import *
from scipy.stats import chi2, norm
from scipy.interpolate import RectBivariateSpline
SIM=np.load(os.path.dirname(os.path.abspath(__file__))+'/sim.npz'); F=SIM['F']; MM=SIM['M']; KK=SIM['K']; NN=SIM['N']
CR=chi2.ppf(.95,15)
q=norm.ppf((np.arange(1,17)-.5)/16); DV=np.random.default_rng(11).permutation(q); DV=(DV-DV.mean()); DV=DV/DV.std(ddof=1)*2.6      # invented months, s = 2.6 exactly
assert abs((DV**2).sum()/4-25.35)<1e-9
WILD=DV.copy(); IW=int(np.argsort(abs(DV))[8]); 
QUIET=np.sort(abs(DV))[:10]; assert (QUIET**2).sum()<49
U=.40
class Film(Base):
    def construct(self): self.flat(); self.run()
    XS=np.linspace(-6.0,.55,16); Y0=.2
    def frame0(self):
        self.b0=Line([-6.35,self.Y0,0],[1.0,self.Y0,0],color=G,stroke_width=3); self.bt=T('average',28,G).move_to([1.75,self.Y0,0])
    def stems(self,dv,c=BL):
        return VGroup(*[VGroup(Line([x,self.Y0,0],[x,self.Y0+d*U,0],color=c,stroke_width=5),Dot([x,self.Y0+d*U,0],radius=.075,color=c)) for x,d in zip(self.XS,dv)])
    def sq(self,x,d,c=BL,op=.33):
        s=abs(d)*U; return Square(s,stroke_color=c,stroke_width=2.5,fill_color=c,fill_opacity=op).move_to([x+s/2,self.Y0+np.sign(d)*s/2,0])
    def band(self,v,c,op):
        return Rectangle(width=7.35,height=2*v*U,stroke_width=0,fill_color=c,fill_opacity=op).move_to([-2.675,self.Y0,0])
    def c0(self):
        self.frame0(); self.st=self.stems(DV); b2=self.band(2,Y,.22); h=T('pension fund, monthly returns',40).move_to([-2.7,3.3,0])
        a=VGroup(T('promise:',38,Y),T('at most 2%',46,Y)).arrange(DOWN,buff=.18).move_to([4.6,2.0,0]); b=VGroup(T('16 months:',38,R),T('2.6%',52,R)).arrange(DOWN,buff=.18).move_to([4.6,.1,0]); z=T('broken, or chance?',44).move_to([4.2,-2.2,0])
        self.at(.2); self.play(FadeIn(h),Create(self.b0),FadeIn(self.bt),run_time=.9); self.on('standard deviation'); self.play(FadeIn(a[0]),run_time=.5); self.on('at most'); self.play(FadeIn(b2),FadeIn(a[1]),run_time=.8)
        self.on('Over the last'); self.play(LaggedStart(*[AnimationGroup(Create(s[0]),FadeIn(s[1])) for s in self.st],lag_ratio=.15),run_time=2.0)
        self.on('two point six'); e=VGroup(*[DashedLine([-6.35,self.Y0+k*2.6*U,0],[1.0,self.Y0+k*2.6*U,0],color=R,stroke_width=4) for k in (1,-1)]); self.play(Create(e),FadeIn(b),run_time=.9)
        self.on('Has the'); self.play(Write(z),run_time=1.2); self.on('by chance'); self.play(Indicate(z,color=Y,scale_factor=1.08),run_time=.8)
        self.end(); self.play(*[FadeOut(m) for m in (h,a,b,z,e,b2)],run_time=.35)
    def need(self,sqs=False):
        if hasattr(self,'st'): return
        self.frame0(); self.st=self.stems(DV); self.add(self.b0,self.bt,self.st)
        if sqs: self.sqs=VGroup(*[self.sq(x,d) for x,d in zip(self.XS,DV)]); self.add(self.sqs); self.us=self.unit(); self.add(self.us)
    def unit(self): 
        s=Square(2*U,stroke_color=Y,stroke_width=3,fill_color=Y,fill_opacity=.8).move_to([4.3,2.55,0]); return VGroup(s,T('promise: 2% by 2%',32,Y).next_to(s,DOWN,buff=.2))
    def c1(self):
        self.need(); self.sqs=VGroup(*[self.sq(x,d) for x,d in zip(self.XS,DV)])
        an=[]
        for s,x,d in zip(self.sqs,self.XS,DV):
            t=s.copy(); an.append(UpdateFromAlphaFunc(s,lambda m,a,t=t,x=x:m.become(t).stretch(max(a,.01),0,about_point=np.array([x,0,0]))))
        self.at(.25); self.play(LaggedStart(*an,lag_ratio=.12),self.bt.animate.move_to([2.85,self.Y0,0]),run_time=2.0)
        i=int(np.argmax(abs(DV))); sd=Line([self.XS[i],self.Y0,0],[self.XS[i],self.Y0+DV[i]*U,0],color=W,stroke_width=10)
        self.on('Its side'); self.play(self.sqs[i].animate.set_fill(opacity=.75),Create(sd),run_time=.7); self.on('from the average'); self.play(Indicate(self.bt,color=W,scale_factor=1.3),run_time=.7); self.play(FadeOut(sd),self.sqs[i].animate.set_fill(opacity=.33),run_time=.4)
        self.us=self.unit(); self.on('The promise'); self.play(FadeIn(self.us[0],scale=1.6),run_time=.7); self.on('two percent by'); self.play(FadeIn(self.us[1]),run_time=.6)
        self.end()
    def c2(self):
        self.need(True); S=2*U; ox,oy=2.35,-3.35; A=ValueTracker(0); cum=np.cumsum(DV**2)/4
        def pile():
            a=A.get_value(); g=VGroup()
            for i in range(26):
                f=min(max(a-i,0),1)
                if f<=.01: break
                g.add(Rectangle(width=S*f,height=S,fill_color=Y if i<15 else R,fill_opacity=.85,stroke_color=BG,stroke_width=2).move_to([ox+(i%5)*S,oy+(i//5)*S,0],aligned_edge=LEFT))
            return g if len(g) else VGroup(Dot(radius=.001,color=BG))
        pl=always_redraw(pile); num=DecimalNumber(0,num_decimal_places=2,font_size=54,color=W).move_to([5.0+1.45-.3,2.6,0])
        self.on('promised squares',-.6); self.play(FadeOut(self.us[1]),self.us[0].animate.move_to([ox+S/2,oy,0]).set_opacity(.85),run_time=.9); 
        ex=DashedVMobject(Rectangle(width=5*S,height=3*S,stroke_color=W,stroke_width=4).move_to([ox,oy-S/2,0],aligned_edge=DL),num_dashes=50); el=T('15',44,W).next_to(ex,LEFT,buff=.2)
        self.on('If the promise'); self.play(Create(ex),FadeOut(self.bt),run_time=1.0); self.on('about fifteen'); self.play(FadeIn(el,scale=1.4),run_time=.5)
        self.on('The fund gives',-1.3); self.remove(self.us); self.add(pl,ex); num.add_updater(lambda m:m.set_value(A.get_value()).move_to([4.35,2.55,0])); self.add(num)
        n=[0]+list(cum)
        def fade(m,t):
            a=A.get_value()
            for k,s in enumerate(m[0]): f=min(max((a-n[k])/(n[k+1]-n[k]+1e-9),0),1); s.set_fill(opacity=.33*(1-f)).set_stroke(opacity=1-f)
        sg=VGroup(self.sqs)
        self.play(A.animate.set_value(25.35),UpdateFromAlphaFunc(sg,fade),run_time=3.0,rate_func=linear); num.clear_updaters(); pl.clear_updaters()
        self.play(Indicate(num,color=R,scale_factor=1.2),run_time=.6)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- chi-square density
    CX=lambda self,v: -6.0+v*.30
    CY=-2.3
    def dens(self,z=60):
        P=lambda v:[self.CX(v),self.CY+chi2.pdf(v,15)*z,0]; g=np.linspace(0,40,120); t=np.linspace(CR,40,50)
        ax=VGroup(Line([self.CX(0),self.CY,0],[self.CX(40),self.CY,0],color=G,stroke_width=3),*[VGroup(Line([self.CX(v),self.CY-.1,0],[self.CX(v),self.CY+.1,0],color=G,stroke_width=3),T(str(v),30).move_to([self.CX(v),self.CY-.42,0])) for v in (0,5,10,15,20,25,30,35,40)],T('total area, in promised squares',30,G).move_to([0,self.CY-1.05,0]))
        cu=VMobject(color=BL,stroke_width=5).set_points_smoothly([P(v) for v in g]); ta=Polygon(*[P(v) for v in t],[self.CX(40),self.CY,0],[self.CX(CR),self.CY,0],stroke_width=0,fill_color=R,fill_opacity=.85)
        ln=Line([self.CX(CR),self.CY,0],[self.CX(CR),self.CY+2.6,0],color=W,stroke_width=4); return ax,cu,ta,ln
    def c3(self):
        ax,cu,ta,ln=self.dens(); self.at(.1); self.play(FadeIn(ax),run_time=.7)
        d=Dot([self.CX(25.35),self.CY+.1,0],radius=.11,color=Y); self.on('For normal'); self.play(Create(cu),run_time=1.6)
        l=T('chi square, 15 df',38,BL).move_to([.75,2.8,0]); self.on('chi square'); self.play(FadeIn(l),run_time=.5)
        pk=DashedLine([self.CX(15),self.CY,0],[self.CX(15),self.CY+chi2.pdf(15,15)*60,0],color=G,stroke_width=3); self.on('fifteen degrees'); self.play(Create(pk),run_time=.6)
        f=T('5%',44,R).move_to([self.CX(30.5),self.CY+1.1,0]); self.on('Five percent'); self.play(FadeIn(ta),FadeIn(f),run_time=.6); self.on('beyond twenty'); self.play(Create(ln),run_time=.7)
        fl=T('the fund: 25.35',40,Y).move_to([self.CX(33.5),self.CY+3.3,0]); ar=Arrow(fl.get_bottom()+LEFT*1.2+DOWN*.05,d.get_center()+UP*.1+RIGHT*.05,buff=.08,color=Y,stroke_width=5,max_tip_length_to_length_ratio=.08)
        self.on('Our fund'); self.play(FadeIn(fl),GrowArrow(ar),FadeIn(d,scale=3),run_time=.8); r=T('reject the promise',44,R).move_to([self.CX(33.5),self.CY+4.1,0]); self.on('rejects'); self.play(FadeIn(r,scale=1.2),run_time=.6)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- a wild month
    WX=-1.75
    def quiet(self):
        g=VGroup(*[Square(v*U,stroke_color=BL,stroke_width=2.5,fill_color=BL,fill_opacity=.4) for v in QUIET[::-1]]); return VGroup(VGroup(*g[:4]).arrange(RIGHT,buff=.12,aligned_edge=DOWN),VGroup(*g[4:]).arrange(RIGHT,buff=.12,aligned_edge=DOWN)).arrange(DOWN,buff=.15)
    def c4(self):
        self.frame0(); d0=float(DV[IW]); sg=1 if d0>0 else -1; sq=VGroup(*[self.sq(x,d) for x,d in zip(self.XS,DV)]); st=self.stems(DV)
        self.at(.1); self.play(FadeIn(self.b0),FadeIn(st),FadeIn(sq),run_time=.6)
        self.on('Squaring'); D=ValueTracker(abs(d0)); x=self.XS[IW]; sq[IW].set_opacity(0); st[IW].set_opacity(0)
        def big():
            d=sg*D.get_value(); return VGroup(self.sq(x,d,R,.55),Line([x,self.Y0,0],[x,self.Y0+d*U,0],color=R,stroke_width=7),Dot([x,self.Y0+d*U,0],radius=.09,color=R))
        b=always_redraw(big); self.add(b)
        lab=T('7%',42,R); lab.add_updater(lambda m:m.move_to([x-.5,self.Y0+sg*D.get_value()*U*.6,0])); 
        self.play(D.animate.set_value(3.5),run_time=1.0); self.on('enormous',-.5); self.play(D.animate.set_value(7),run_time=1.2); b.clear_updaters(); lab.update(); lab.clear_updaters(); self.play(FadeIn(lab),run_time=.3)
        t=T('heavy tails',44,R).move_to([4.5,3.2,0]); self.on('When tails'); self.play(FadeIn(t),run_time=.5)
        self.on('one wild'); v1=T('1 wild month: 12.25 squares',34,R).move_to([4.2,2.4,0]); v1=T('one month: 12.25',36,R).move_to([4.5,2.4,0]); self.play(FadeIn(v1),Indicate(b,color=R,scale_factor=1.04),run_time=.8)
        idx=np.argsort(abs(DV))[:10]; qg=self.quiet().move_to([4.5,-.9,0]); fl=[m for r in qg for m in r]; o=np.argsort(abs(DV))[:10][::-1]
        cp=[sq[i].copy() if i!=IW else self.sq(self.XS[IW],DV[IW]) for i in o]; self.on('ten quiet',-1.0); self.play(*[ReplacementTransform(a,m) for a,m in zip(cp,fl)],run_time=1.1)
        v2=T(f'ten quiet: {(QUIET**2).sum()/4:.2f}',36,BL).next_to(qg,UP,buff=.35); self.play(FadeIn(v2),run_time=.4)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- ridges over tail weight
    def c5(self):
        self.set_camera_orientation(phi=62*DEGREES,theta=-80*DEGREES,zoom=.86); LX,LYY=10.4,5.4; X=lambda v:-5.0+v/45*LX; Y_=lambda k:-2.4+k/6*LYY; Z0=-1.15; ZS=39
        P=lambda v,k,h:np.array([X(v),Y_(k),Z0+h*ZS]); ks=[0,1,3,6]; rate={0:F[0,0],1:F[2,0],3:F[4,0],6:F[6,0]}
        fl=Polygon(P(0,-.4,0),P(45,-.4,0),P(45,6.4,0),P(0,6.4,0),stroke_color=G,stroke_width=2,fill_color=W,fill_opacity=.04).set_z_index(-5)
        l25=Line(P(CR,-.4,0),P(CR,6.4,0),color=W,stroke_width=5).set_z_index(-4)
        lab=VGroup(*[T(str(v),30).move_to(P(v,-1.0,0)) for v in (0,15,25,40)],*[T(str(k),30,Y).move_to(P(-1.6,k,0)) for k in ks])
        def ridge(k):
            f=(lambda v:chi2.pdf(v,15)) if k==0 else (lambda v,d=SIM[f'd{float(k)}' if f'd{float(k)}' in SIM else f'd{k}']:np.interp(v,SIM['x'],d))
            a=np.linspace(0,CR,50); b=np.linspace(CR,45,30)
            g=VGroup(Polygon(*[P(v,k,f(v)) for v in a],P(CR,k,0),P(0,k,0),stroke_width=0,fill_color=BL if k==0 else DB,fill_opacity=.75),Polygon(*[P(v,k,f(v)) for v in b],P(45,k,0),P(CR,k,0),stroke_width=0,fill_color=R,fill_opacity=.95),VMobject(color=W,stroke_width=3).set_points_as_corners([P(v,k,f(v)) for v in np.linspace(0,45,120)]))
            for m in g: m.set_z_index(20-2*k)
            return g
        R_={k:ridge(k) for k in ks}; o=np.array([0,0,Z0])
        rise=lambda g:UpdateFromAlphaFunc(g,lambda m,a,t=g.copy():[x.become(y).stretch(max(a,.01),2,about_point=o) for x,y in zip(m,t)])
        pc={k:T(f'{100*rate[k]:.0f}%',36,R).move_to(P(47.6,k,.012)) for k in ks}
        h=self.fix(T('true risk: exactly 2%',38,Y).move_to([-6.4,3.3,0],aligned_edge=LEFT)); h2=self.fix(T('16 months',34,G).move_to([-6.4,2.7,0],aligned_edge=LEFT))
        self.at(.1); self.play(FadeIn(fl),run_time=.5); self.add_fixed_orientation_mobjects(*lab,*pc.values()); self.remove(*lab,*pc.values())
        ek=self.fix(T('excess kurtosis',34,Y).move_to([-6.4,1.75,0],aligned_edge=LEFT)); self.play(FadeIn(lab),FadeIn(ek),run_time=.5); self.on('exactly two'); self.play(FadeIn(h),FadeIn(h2),run_time=.5)
        self.on('Each ridge'); self.add(R_[0]); self.play(rise(R_[0]),run_time=1.1); self.play(FadeIn(pc[0]),run_time=.3)
        self.on('The ridges stretch',-.9); 
        for k in (1,3,6): self.add(R_[k]); self.play(rise(R_[k]),run_time=.65)
        self.on('beyond twenty five',-.5); self.play(Create(l25),run_time=.6); self.play(*[R_[k][1].animate(rate_func=there_and_back).set_fill(W) for k in ks],run_time=.8)
        self.on('At an excess'); self.move_camera(theta=-72*DEGREES,phi=56*DEGREES,run_time=1.5,added_anims=[FadeIn(pc[1]),FadeIn(pc[3]),*[R_[k].animate.set_opacity(.3) for k in (0,1,3)]])
        self.on('fails one time'); self.play(FadeIn(pc[6],scale=1.5),run_time=.5); self.play(R_[6][1].animate(rate_func=there_and_back).set_fill(W),run_time=.8)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- false-alarm surface
    def c6(self):
        self.set_camera_orientation(phi=66*DEGREES,theta=-118*DEGREES,zoom=.88); s=RectBivariateSpline(KK,np.log(NN),F,kx=2,ky=2,s=2e-5); g=lambda k,n:float(s(k,np.log(n))[0,0])
        ax=ThreeDAxes(x_range=[0,6,2],y_range=[0,160,40],z_range=[0,.15,.05],x_length=6.2,y_length=5.4,z_length=3.4,axis_config={'color':G,'include_tip':False,'stroke_width':3}); ax.shift(-ax.c2p(3,80,.065)+RIGHT*1.2); c=ax.c2p
        fl=Polygon(c(0,0,0),c(6,0,0),c(6,160,0),c(0,160,0),stroke_color=G,stroke_width=2,fill_color=W,fill_opacity=.04); zax=Line(c(0,160,0),c(0,160,.15),color=G,stroke_width=3)
        lab=VGroup(*[T(str(k),30,Y).move_to(c(k,-11,0)) for k in (2,4,6)],T('excess kurtosis',32,Y).move_to(c(4.1,-40,0)),*[T(str(n),30).move_to(c(-.5,n,0)) for n in (40,80,120,160)],T('months',32).move_to(c(-1.6,72,0)),*[T(f'{int(100*z)}%',30).move_to(c(-.5,166,z)) for z in (.05,.1,.15)])
        sf=surf(ax,g,[0,6],[16,160],16,.88,('#E2574C','#C9483E')); sh=Polygon(c(0,16,.05),c(6,16,.05),c(6,160,.05),c(0,160,.05),stroke_color=BL,stroke_width=3,fill_color=BL,fill_opacity=.22)
        t0=self.fix(T('rate of false alarms',38,R).move_to([-6.4,3.3,0],aligned_edge=LEFT)); q=self.fix(T('more data?',38).move_to([-6.4,2.65,0],aligned_edge=LEFT))
        self.at(.1); self.play(FadeIn(fl),FadeIn(q),run_time=.6); self.add_fixed_orientation_mobjects(*lab); self.remove(*lab)
        self.on('rate of false'); self.play(FadeIn(t0),FadeIn(lab[8:]),Create(zax),run_time=.6); self.on('over tail'); self.play(FadeIn(lab[:4]),Create(ax.x_axis),run_time=.5); self.on('number of months'); self.play(FadeIn(lab[4:8]),Create(ax.y_axis),run_time=.5)
        t=sf.copy(); o=c(0,0,0); self.play(UpdateFromAlphaFunc(sf,lambda m,a:m.become(t).stretch(max(a,.01),2,about_point=o)),run_time=1.3); self.play(FadeIn(sh),run_time=.4)
        self.begin_ambient_camera_rotation(rate=-.012)
        v=ValueTracker(16); d=Dot3D(radius=.12,color=W).add_updater(lambda m:m.move_to(c(6,v.get_value(),g(6,v.get_value())+.003))); tr=VMobject(color=W,stroke_width=6).set_points_as_corners([c(6,n,g(6,n)+.002) for n in np.linspace(16,160,40)])
        d.update(); self.add(d); self.on('it climbs',-1.4); self.play(v.animate.set_value(160),Create(tr),run_time=1.9,rate_func=linear); d.clear_updaters()
        s7=self.fix(T('16 months: 1 in 10',36,W).move_to([6.5,3.3,0],aligned_edge=RIGHT)); s8=self.fix(T('160 months: 1 in 7',36,W).move_to([6.5,2.7,0],aligned_edge=RIGHT)); self.on('one in seven',-.4); self.play(FadeOut(q),FadeIn(s7),FadeIn(s8),run_time=.5)
        mc=VMobject(color=BL,stroke_width=9).set_points_as_corners([c(6,n,m) for n,m in zip(NN,MM[6])]); ml=self.fix(T('test of an average: 5%',36,BL).move_to([6.5,-3.35,0],aligned_edge=RIGHT)); 
        self.on('For an average'); self.play(sf.animate.set_fill(opacity=.45),Create(mc),FadeIn(ml),run_time=.9); self.on('For a variance'); self.play(sf.animate.set_fill(opacity=.9),Flash(d.get_center(),color=W),run_time=.8)
        self.end(); self.stop_ambient_camera_rotation(); self.clear_all()
    def c7(self):
        self.flat(); s=7*.36; big=Square(s,stroke_color=R,stroke_width=4,fill_color=R,fill_opacity=.55).move_to([-4.6,.2,0]); sm=VGroup(*[Square(v*.36,stroke_color=BL,stroke_width=2.5,fill_color=BL,fill_opacity=.4) for v in QUIET[4:]]).arrange(RIGHT,buff=.08,aligned_edge=DOWN).next_to(big,RIGHT,buff=.15,aligned_edge=DOWN)
        ax,cu,ta,ln=self.dens(); de=VGroup(ax[0],cu,ta,ln).copy().scale(.42).move_to([3.9,.1,0]); de.align_to(big,DOWN); g=VGroup(big,sm)
        a=T('1. the tails',42,R).move_to([-3.4,2.6,0]); b=T('2. the table',42,BL).move_to([3.9,2.6,0]); e=T('For a variance, look at the tails before the table.',42,Y).move_to(DOWN*2.7)
        self.at(.1); self.play(FadeIn(de),run_time=.8); self.on('normal tails'); self.play(Indicate(de[2],color=W,scale_factor=1.2),run_time=.7)
        self.on('Look at the tails'); self.play(FadeIn(a),FadeIn(big,scale=.4),FadeIn(sm),run_time=.8); self.on('and then'); self.play(FadeIn(b),run_time=.5); self.play(Write(e),run_time=1.0)
        self.at(self.dur[self.cur]+2.2); self.clear_all(.5)
