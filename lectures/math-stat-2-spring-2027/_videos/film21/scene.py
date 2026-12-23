from film import *
from scipy.stats import norm, chi, t as tdist
from scipy.integrate import quad
D=[44,49,46,51,45,48,43,50]; assert np.mean(D)==47
SD=np.std(D,ddof=1); RU=SD/8**.5; SIG=3.0; SE=SIG/8**.5
XM=3.4
class Film(Base):
    def construct(self): self.flat(); self.run()
    # ---------------------------------------------------------- number line
    X=lambda self,v: (v-48)*1.02
    LY=-1.0
    def line(self):
        g=VGroup(Line([self.X(41.9),self.LY,0],[self.X(54.1),self.LY,0],color=G,stroke_width=3))
        for v in range(42,55,2): g.add(Line([self.X(v),self.LY-.1,0],[self.X(v),self.LY+.1,0],color=G,stroke_width=3),T(str(v),30).move_to([self.X(v),self.LY-.42,0]))
        g.add(T('speed, Mb/s',30,G).move_to([self.X(53),self.LY-1.0,0])); return g
    def prom(self): return VGroup(Line([self.X(50),self.LY,0],[self.X(50),self.LY+2.9,0],color=W,stroke_width=5),T('promise: 50',36).move_to([self.X(50),self.LY+3.25,0]))
    def dots(self,v): return VGroup(*[Dot([self.X(a),self.LY+.22,0],radius=.13,color=BL) for a in v])
    def c0(self):
        self.ln=self.line(); self.pr=self.prom(); self.ds=self.dots(D)
        self.at(.15); self.play(FadeIn(self.ln),run_time=.7); self.on('fifty'); self.play(Create(self.pr[0]),FadeIn(self.pr[1]),run_time=.8)
        n=T('8 measurements',36,BL).move_to([-4.6,2.6,0]); self.on('eight measurements',-.4); self.play(FadeIn(n),run_time=.4); self.play(LaggedStart(*[FadeIn(d,shift=DOWN*2) for d in self.ds],lag_ratio=.2),run_time=1.6)
        self.mm=VGroup(Line([self.X(47),self.LY,0],[self.X(47),self.LY+2.0,0],color=Y,stroke_width=5),T('mean: 47',36,Y).move_to([self.X(47),self.LY+2.35,0]))
        self.on('forty seven'); self.play(Create(self.mm[0]),FadeIn(self.mm[1]),run_time=.8)
        q1=T('slower',44,R).move_to([-2.6,-3.0,0]); q2=T('or bad luck?',44,Y).next_to(q1,RIGHT,buff=.35,aligned_edge=DOWN); self.on('slower than'); self.play(FadeIn(q1),run_time=.5); self.on('unlucky'); self.play(FadeIn(q2),run_time=.5)
        self.play(*[d.animate(rate_func=there_and_back).shift(UP*.35) for d in self.ds],run_time=.9)
        self.end(); self.play(FadeOut(q1),FadeOut(q2),FadeOut(n),run_time=.3)
    def need(self):
        if hasattr(self,'ln'): return
        self.ln=self.line(); self.pr=self.prom(); self.ds=self.dots(D); self.mm=VGroup(Line([self.X(47),self.LY,0],[self.X(47),self.LY+2.0,0],color=Y,stroke_width=5),T('mean: 47',36,Y).move_to([self.X(47),self.LY+2.35,0])); self.add(self.ln,self.pr,self.ds,self.mm)
    def ruler(self,x,l,y,c,k=5):
        """a ruler of length l (Mb/s) whose right end is at speed x"""
        a,b=self.X(x-l),self.X(x); g=VGroup(Rectangle(width=b-a,height=.42,fill_color=c,fill_opacity=.85,stroke_color=BG,stroke_width=2).move_to([(a+b)/2,y,0]))
        for i in range(1,k): u=a+(b-a)*i/k; g.add(Line([u,y+.21,0],[u,y+.05,0],color=BG,stroke_width=2.5))
        return g
    def c1(self):
        self.need(); y=self.LY+.95
        br=DoubleArrow([self.X(47),y+.55,0],[self.X(50),y+.55,0],buff=0,color=Y,stroke_width=5,tip_length=.2); bt=T('3',40,Y).move_to([self.X(48.5),y+.9,0])
        self.at(.1); self.play(GrowFromCenter(br),FadeIn(bt),run_time=.8)
        self.on('is that far'); self.play(Indicate(bt,color=W,scale_factor=1.4),run_time=.8)
        ru=self.ruler(50,RU,3.0-.4,GR); ru.move_to([-4.9,2.6,0]); rl=T('one standard error',34,GR).next_to(ru,RIGHT,buff=.25)
        self.on('needs a ruler'); self.play(FadeIn(ru,scale=1.3),run_time=.6); self.on('standard error'); self.play(FadeIn(rl),run_time=.5)
        v=T('≈ 1 Mb/s',34,GR).next_to(rl,DOWN,buff=.2,aligned_edge=LEFT); self.on('about one'); self.play(FadeIn(v),run_time=.4)
        n=(50-47)/RU; rs=[self.ruler(50-i*RU,RU,y,GR) for i in range(2)]; last=self.ruler(50-2*RU,RU,y,GR); cut=self.ruler(50-2*RU,RU*(n-2),y,GR)
        self.on('the mean lies')
        for r in rs+[cut]: self.play(FadeIn(r,shift=DOWN*.5),run_time=.42)
        t=T('2.9 rulers',44,GR).move_to([self.X(48.5),self.LY-1.6,0]); self.on('two point nine'); self.play(FadeIn(t,scale=1.3),run_time=.5); self.play(Indicate(VGroup(*rs,cut),color=W,scale_factor=1.05),run_time=.8)
        self.end(); self.clear_all()
    def c2(self):
        rng=np.random.default_rng(1)
        for sd in range(1,400):
            rng=np.random.default_rng(sd); S=rng.normal(50,SIG,(20,8)); r=S.std(1,ddof=1)/SIG; bad=abs(r-1)>1/3
            if bad.sum()==4 and bad[:3].sum()==1 and (r[bad]>1).sum()==1: break
        assert bad.sum()==4
        y0=-3.1; H=2.3; xs=np.linspace(-3.9,5.9,20)
        self.ln=self.line(); self.ln.shift(UP*2.35); ds=self.dots(D).shift(UP*2.35)
        tl=DashedLine([-6.3,y0+H,0],[6.3,y0+H,0],color=W,stroke_width=3); tt=T('true length',30,W).move_to([-5.35,y0+H+.32,0])
        self.at(.1); self.play(FadeIn(self.ln),FadeIn(ds),run_time=.5)
        b0=Line([-6.3,y0,0],[6.3,y0,0],color=G,stroke_width=3); self.on('same eight'); self.play(Create(b0),Create(tl),FadeIn(tt),*[d.animate(rate_func=there_and_back).set_color(W) for d in ds],run_time=.9)
        def bar(i):
            h=H*r[i]; g=VGroup(Rectangle(width=.4,height=h,fill_color=GR,fill_opacity=.85,stroke_width=0).move_to([xs[i],y0+h/2,0]))
            for k in range(1,5): g.add(Line([xs[i]-.2,y0+h*k/5,0],[xs[i]-.05,y0+h*k/5,0],color=BG,stroke_width=2.5))
            return g
        bs=[bar(i) for i in range(20)]
        self.on('Take eight',-.1)
        for i in range(20):
            nd=self.dots(S[i]).shift(UP*2.35); rt=.3 if i<4 else .08
            self.play(*[a.animate.move_to(b) for a,b in zip(ds,nd)],GrowFromEdge(bs[i],DOWN),run_time=rt)
        self.on('About one time',.3); bg=[VGroup(bs[i]) for i in range(20) if bad[i]]; self.play(*[b[0][0].animate.set_fill(R) for b in bg],run_time=.5)
        band=Rectangle(width=12.6,height=2*H/3,stroke_width=0,fill_color=W,fill_opacity=.12).move_to([0,y0+H,0]); self.on('misses the true'); self.play(FadeIn(band),run_time=.5)
        self.on('more than a third'); self.play(*[Indicate(b,color=R,scale_factor=1.08) for b in bg],run_time=.8)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- hill, in standard units: x = (mean-50)/(sigma/sqrt n), y = S/sigma
    f0=lambda self,x,y,nu: norm.pdf(x)*chi.pdf(y*np.sqrt(nu),nu)*np.sqrt(nu)
    def stage(self):
        self.set_camera_orientation(phi=58*DEGREES,theta=-108*DEGREES,zoom=.88)
        self.ax=ThreeDAxes(x_range=[-XM,XM,1],y_range=[0,2,1],z_range=[0,1,1],x_length=7.6,y_length=5.6,z_length=3.0,axis_config={'color':G,'include_tip':False}); self.ax.shift(-self.ax.c2p(0,1,.33)+RIGHT*.9)
        c=self.c=self.ax.c2p; self.top8=self.f0(0,np.sqrt(6/7),7)
        self.fl=Polygon(c(-XM,0,0),c(XM,0,0),c(XM,2,0),c(-XM,2,0),stroke_color=G,stroke_width=2,fill_color=W,fill_opacity=.04)
        u=lambda v:(v-50)/SE
        self.lab=VGroup(*[T(str(v),30).move_to(c(u(v),-.14,0)) for v in (47,48,49,50,51,52,53)],T('sample mean',32).move_to(c(1.3,-.5,0)),*[T(str(v),30).move_to(c(-XM-.25,v/3,0)) for v in (2,4,6)],T('spread',32).move_to(c(-XM-.95,1.0,0)))
        self.nu=7; self.tops=self.top8
    def h(self,x,y,nu=None):
        nu=nu or 7; m=np.sqrt((nu-1)/nu); return self.f0(x,y,nu)/self.f0(0,m,nu)
    def bd(self,y,a,c): return max(-XM,(1-a)*(-1.644854)+a*(-c*y))
    def parts(self,a,c,nx=(4,10),ny=14,nu=7,yr=(0.05,2.0),op=.88):
        B=lambda y:self.bd(y,a,c); H=lambda x,y:self.h(x,y,nu); q=self.c
        rd=Surface(lambda u,v:q(-XM+u*(B(v)+XM),v,H(-XM+u*(B(v)+XM),v)),u_range=[0,1],v_range=yr,resolution=(nx[0],ny),fill_opacity=op,checkerboard_colors=[R,'#E2574C'],stroke_width=.4,stroke_color=G)
        bl=Surface(lambda u,v:q(B(v)+u*(XM-B(v)),v,H(B(v)+u*(XM-B(v)),v)),u_range=[0,1],v_range=yr,resolution=(nx[1],ny),fill_opacity=op,checkerboard_colors=['#46A6C0','#378EA6'],stroke_width=.4,stroke_color=G)
        return VGroup(rd,bl)
    def cut(self,a,c,nu=7,yr=(0.0,2.0),top=1.15):
        q=self.c; ys=np.linspace(*yr,25); ys=[y for y in ys if self.bd(y,a,c)>-XM+1e-6] or [0,.01]
        lo=[q(self.bd(y,a,c),y,0) for y in ys]; e=[q(self.bd(y,a,c),y,self.h(self.bd(y,a,c),y,nu)) for y in ys]
        w=Polygon(*e,*lo[::-1],stroke_width=0,fill_color=W,fill_opacity=.35)
        pane=Polygon(lo[0],lo[-1],lo[-1]+OUT*top*1.5,lo[0]+OUT*top*1.5,stroke_color=W,stroke_width=2.5,fill_color=W,fill_opacity=.13)
        return VGroup(pane,w,Line(lo[0],lo[-1],color=W,stroke_width=6),VMobject(color=W,stroke_width=4).set_points_as_corners(e))
    def vol(self,a,c): return quad(lambda y: norm.cdf((1-a)*(-1.644854)-a*c*y)*chi.pdf(y*7**.5,7)*7**.5,0,4)[0]
    def morph(self,p0,p1,rt,num=None):
        """move the wall from (a,c) to (a,c); swap the percentage as it changes"""
        o=self.hl; w=self.wl
        def upd(m,t):
            a=p0[0]+(p1[0]-p0[0])*t; c=p0[1]+(p1[1]-p0[1])*t
            m[0].become(self.parts(a,c)); m[1].become(self.cut(a,c)); v=int(round(100*self.vol(a,c)))
            for k,s in self.pc.items(): s.set_opacity(1 if k==v else 0)
        g=VGroup(o,w); self.play(UpdateFromAlphaFunc(g,upd),*[UpdateFromAlphaFunc(s,lambda m,t:m) for s in self.pc.values()],run_time=rt)
    def readouts(self):
        self.rl=self.fix(T('beyond the wall:',36,R).move_to([-6.4,3.3,0],aligned_edge=LEFT)); self.pc={k:self.fix(T(f'{k}%',46,R).next_to(self.rl,RIGHT,buff=.3)) for k in (5,6,7)}
        self.cz=self.fix(T('wall at 1.645',36).move_to([-6.4,2.65,0],aligned_edge=LEFT))
    def need3(self,a,c,k):
        if hasattr(self,'wl'): return
        self.stage(); self.readouts(); self.hl=self.parts(a,c); self.wl=self.cut(a,c); self.add(self.fl,self.hl,self.wl,self.rl,self.cz); self.add_fixed_orientation_mobjects(*self.lab)
        for j,s in self.pc.items(): s.set_opacity(1 if j==k else 0); self.add(s)
    def c3(self):
        self.stage(); c=self.c; self.at(.1); self.play(FadeIn(self.fl),run_time=.5)
        self.add_fixed_orientation_mobjects(*self.lab); self.remove(*self.lab)
        self.on('its mean'); self.play(FadeIn(self.lab[:8]),run_time=.5); self.on('its spread'); self.play(FadeIn(self.lab[8:]),run_time=.5)
        rng=np.random.default_rng(5); S=rng.normal(0,1,(160,8)); xx=S.mean(1)*8**.5; yy=S.std(1,ddof=1); ok=(abs(xx)<XM)&(yy<2)
        pts=VGroup(*[Dot(c(x,y,0),radius=.055,color=BL) for x,y in zip(xx[ok],yy[ok])])
        t0=self.fix(T('if the promise is true',36,W).move_to([-6.4,3.3,0],aligned_edge=LEFT)); self.on('Suppose'); self.play(FadeIn(t0),run_time=.4); self.play(LaggedStart(*[FadeIn(p,shift=IN*.8) for p in pts],lag_ratio=.02),run_time=2.0)
        self.begin_ambient_camera_rotation(rate=-.015)
        o=c(0,0,0); H=surf(self.ax,lambda x,y:self.h(x,y),[-XM,XM],[.05,2],18,.88,('#46A6C0','#378EA6')); t=H.copy()
        self.on('This hill'); self.play(UpdateFromAlphaFunc(H,lambda m,a:m.become(t).stretch(max(a,.01),2,about_point=o)),FadeOut(pts),run_time=1.6)
        tv=self.fix(T('volume = probability',36,BL).next_to(t0,DOWN,buff=.25,aligned_edge=LEFT)); self.on('volume'); self.play(FadeIn(tv),run_time=.5)
        self.end(); self.stop_ambient_camera_rotation(); self.H=H; self.play(FadeOut(t0),FadeOut(tv),run_time=.3)
    def c4(self):
        if not hasattr(self,'H'):
            self.stage(); self.H=surf(self.ax,lambda x,y:self.h(x,y),[-XM,XM],[.05,2],18,.88,('#46A6C0','#378EA6')); self.add(self.fl,self.H); self.add_fixed_orientation_mobjects(*self.lab)
        self.readouts(); wl=self.cut(0,1.645); tk=self.fix(T('spread known',36,W).move_to([-6.4,2.05,0],aligned_edge=LEFT))
        self.on('true spread'); self.play(FadeIn(tk),run_time=.4); self.on('the wall'); wl.shift(OUT*4); self.play(wl.animate.shift(IN*4),run_time=1.0); self.wl=wl
        self.on('one point six'); self.play(FadeIn(self.cz),run_time=.5); br=Line(self.c(0,0,0),self.c(-1.645,0,0),color=Y,stroke_width=9); self.play(Create(br),run_time=.7)
        self.on('Five percent'); hl=self.parts(0,1.645); self.remove(self.H); self.add(hl); self.hl=hl; self.remove(wl); self.add(wl); [s.set_opacity(1 if k==5 else 0) for k,s in self.pc.items()]
        self.play(FadeIn(self.rl),FadeIn(self.pc[5]),run_time=.5); self.add(self.pc[6],self.pc[7]); self.on('lie beyond'); self.play(hl[0].animate(rate_func=there_and_back).set_fill(W),run_time=.9)
        self.end(); self.play(FadeOut(tk),FadeOut(br),run_time=.3)
    def c5(self):
        self.need3(0,1.645,5); c=self.c; te=self.fix(T('spread estimated',36,W).move_to([-6.4,2.05,0],aligned_edge=LEFT))
        self.on('estimated'); self.play(FadeIn(te),run_time=.4); self.on('the wall turns'); self.morph((0,1.645),(1,1.645),2.2)
        tri=Polygon(c(0,0,.01),c(-1.645,1,.01),c(-1.645,0,.01),stroke_color=Y,stroke_width=4,fill_color=Y,fill_opacity=.55)
        self.on('A small spread',.3); self.play(FadeIn(tri),run_time=.7); sm=self.fix(T('small spread',34,Y).move_to([-4.6,-3.0,0])); self.on('look large',-.6); self.play(FadeIn(sm),run_time=.5)
        self.on('seven percent'); self.play(Indicate(self.pc[7],color=W,scale_factor=1.3),run_time=.6); self.play(FadeOut(tri),FadeOut(sm),run_time=.4)
        self.on('honest providers'); self.play(self.hl[0].animate(rate_func=there_and_back).set_fill(W),run_time=1.1); self.end(); self.te=te
    def c6(self):
        self.need3(1,1.645,7); n=self.fix(T('wall at 1.895',36,Y).move_to(self.cz,aligned_edge=LEFT)); 
        self.on('move the wall'); self.morph((1,1.645),(1,1.895),2.2); self.on('one point eight',.1); self.play(FadeOut(self.cz),run_time=.2); self.play(FadeIn(n),run_time=.4); self.cz=n
        self.on('five percent is'); self.play(Indicate(self.pc[5],color=W,scale_factor=1.3),run_time=.7)
        t=self.fix(M(r't_{0.05},\ \text{7 df}',44,Y).move_to([-6.4,1.4,0],aligned_edge=LEFT)); self.on('t distribution'); self.play(FadeIn(t),run_time=.6); self.on('seven degrees'); self.play(Indicate(t,color=W,scale_factor=1.1),run_time=.9)
        self.end(); self.play(FadeOut(t),*([FadeOut(self.te)] if hasattr(self,'te') else []),run_time=.3)
    def c7(self):
        self.need3(1,1.895,5); c=self.c; p=c((47-50)/SE,SD/SIG,0)
        self.move_camera(phi=14*DEGREES,theta=-92*DEGREES,zoom=.84,run_time=1.2,added_anims=[self.hl.animate.set_fill(opacity=.45),self.wl[0].animate.set_opacity(0)])
        d=Dot(p,radius=.14,color=Y); self.play(FadeIn(d,scale=4),run_time=.5)
        x=(47-50)/SE; y=SD/SIG; k=XM/abs(x); ray=DashedLine(c(0,0,0),c(-XM,y*k,0),color=Y,stroke_width=5); self.on('two point nine',-.2); self.play(Create(ray),run_time=.7)
        l=self.fix(T('2.9',42,Y)); l.move_to([-1.65,-1.75,0]); self.play(FadeIn(l),run_time=.3)
        self.on('beyond the wall'); self.play(Indicate(d,color=W,scale_factor=2),run_time=.8)
        r=self.fix(T('rejected',46,R).move_to([-5.3,1.6,0])); self.on('is rejected'); self.play(FadeIn(r,scale=1.4),run_time=.5)
        self.end(); self.clear_all()
    def c8(self):
        self.stage(); c=self.c
        lab=VGroup(*[T(str(v).replace('-','−'),30).move_to(c(v,-.14,0)) for v in (-3,-2,-1,0,1,2,3)],T('mean, in standard errors',32).move_to(c(1.7,-.72,0)),*[T(s,30).move_to(c(-XM-.25,v,0)) for s,v in (('1',1),('2',2))],T('spread / true',32).move_to(c(-XM-1.55,1.45,0)))
        self.add_fixed_orientation_mobjects(*lab); self.remove(*lab); nt={n:self.fix(T(f'n = {n}',44).move_to([-6.4,3.2,0],aligned_edge=LEFT)) for n in (8,20,50,100,200)}
        nus=ValueTracker(np.log(7)); yr=lambda nu:(max(.05,1-3.7/np.sqrt(2*nu)),min(2,1+3.9/np.sqrt(2*nu)))
        cr=lambda nu: -tdist.ppf(.05,nu); H=self.parts(1,cr(7),yr=yr(7))
        fw=lambda nu: VGroup(Line(c(-1.645,0,0),c(-1.645,2,0),color=W,stroke_width=5),Line(c(0,0,0),c(-cr(nu)*min(2,XM/cr(nu)),min(2,XM/cr(nu)),0),color=Y,stroke_width=6)); L=fw(7)
        self.play(FadeIn(self.fl),FadeIn(lab),FadeIn(H),FadeIn(L),FadeIn(nt[8]),run_time=.5)
        def lvl(nu): return min(nt,key=lambda n:abs(np.log(n-1)-np.log(nu)))
        for n in nt: nt[n].set_opacity(1 if n==8 else 0); self.add(nt[n])
        def upd(m,t):
            nu=np.exp(np.log(7)+(np.log(199)-np.log(7))*t); m[0].become(self.parts(1,cr(nu),nu=nu,yr=yr(nu))); m[1].become(fw(nu)); [s.set_opacity(1 if k==lvl(nu) else 0) for k,s in nt.items()]
        self.play(UpdateFromAlphaFunc(VGroup(H,L),upd),*[UpdateFromAlphaFunc(s,lambda m,t:m) for s in nt.values()],run_time=2.2)
        a=self.fix(T('1.645, spread known',34,W).move_to([-6.4,2.5,0],aligned_edge=LEFT)); b=self.fix(T('1.653, spread estimated',34,Y).move_to([-6.4,1.95,0],aligned_edge=LEFT))
        self.on('the two walls'); self.play(FadeIn(a),FadeIn(b),run_time=.6); self.play(Flash(c(-1.645,1,0),color=Y,flash_radius=.4),run_time=.7)
        e=self.fix(T('Few data: ask for more distance.',38,Y).move_to([2.7,3.3,0])); self.on('must ask'); self.play(FadeIn(e),run_time=.7)
        self.at(self.dur[self.cur]+1.8); self.clear_all(.5)
