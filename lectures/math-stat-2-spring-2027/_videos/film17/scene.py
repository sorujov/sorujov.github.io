from film import *
from math import gamma as Gam
def P(a,b,h=0.): return np.array([(a-2)*1.5,(b/650-.5)*6,h/600*3.4-1.7])
def gpdf(x,a,b): return x**(a-1)*np.exp(-x/b)/(Gam(a)*b**a)
A0,B0=1.5625,192.
cB=lambda m:(lambda a:m/a); cR=lambda s:(lambda a:s/np.sqrt(a))
def curve(f,h,c,w=7):
    al=np.linspace(.05,4,400); pts=[P(a,f(a),h) for a in al if f(a)<=650]
    return VMobject(stroke_color=c,stroke_width=w).set_points_as_corners(pts[::4]+[pts[-1]])
TH,PH=-48*DEGREES,62*DEGREES
RV=np.array([-np.sin(TH),np.cos(TH),0])
# inset: spending 0..1200, density up to .0042
IX,IY=2.35,.2
def ip(x,d): return np.array([IX+x/1200*4.1,IY+d/.0042*2.7,0])
def dens(a,b,c=Y,w=5,op=.25):
    x=np.linspace(2,1200,90); pts=[ip(t,min(gpdf(t,a,b),.0044)) for t in x]
    return VGroup(Polygon(*pts,ip(1200,0),ip(2,0),fill_color=c,fill_opacity=op,stroke_width=0),VMobject(stroke_color=c,stroke_width=w).set_points_as_corners(pts))
class Film(Base):
    def construct(self): self.flat(); self.run()
    def ori(self,*m):
        self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    # 0: two numbers
    def c0(self):
        q=lambda x,d:np.array([-5.6+x/1200*11.2,-2.2+d/.0042*4.2,0])
        ax=Line(q(0,0),q(1200,0),color=G,stroke_width=4); tk=VGroup(*[M(str(v),32,G).move_to(q(v,0)+DOWN*.4) for v in range(0,1201,300)])
        cap=T('monthly spending, manat',32,G).move_to([0,-3.25,0])
        def cv(a,b,c,w): x=np.linspace(2,1200,120); return VMobject(stroke_color=c,stroke_width=w).set_points_as_corners([q(t,min(gpdf(t,a,b),.0046)) for t in x])
        self.play(Create(ax),FadeIn(tk),FadeIn(cap),run_time=1.0)
        self.on('price a credit card',-.2); cs=VGroup(*[cv(a,b,W,3) for a,b in((1.1,240),(2,100),(3,130),(5,90),(1.5,330),(6,50))]).set_stroke(opacity=.55)
        self.on('whole distribution'); self.play(LaggedStart(*[Create(c) for c in cs],lag_ratio=.25),run_time=2.2)
        self.on('only two numbers'); self.play(cs.animate.set_stroke(opacity=.15),run_time=.6)
        l=DashedLine(q(300,0),q(300,.0040),color=BL,stroke_width=5); lt=M(r'\text{mean}=300',42,BL).next_to(q(300,.0040),UP,buff=.15)
        self.on('three hundred'); self.play(Create(l),FadeIn(lt),run_time=.7)
        s=Line(q(60,.0016),q(540,.0016),color=R,stroke_width=8); sc=VGroup(*[Line(q(v,.0016)+DOWN*.15,q(v,.0016)+UP*.15,color=R,stroke_width=6) for v in(60,540)])
        st=M(r'\text{st.\ dev.}=240',42,R).next_to(q(540,.0016),RIGHT,buff=.3).add_background_rectangle(color=BG,opacity=.9,buff=.08)
        self.on('standard deviation'); self.play(GrowFromCenter(s),FadeIn(sc),run_time=.8); self.on('two hundred'); self.play(FadeIn(st),run_time=.5)
        self.on('Is that enough'); self.play(cs.animate.set_stroke(opacity=.5),run_time=.7); self.play(cs.animate.set_stroke(opacity=.15),run_time=.5); self.end(); self.clear_all(.35)
    def cam(self): self.set_camera_orientation(phi=PH,theta=TH,zoom=.86,frame_center=RV*3.0+np.array([0,0,-.3]))
    # 1: the floor
    def c1(self):
        self.cam()
        self.fl=Polygon(P(0,0),P(4,0),P(4,650),P(0,650),stroke_color=G,stroke_width=3,fill_color=W,fill_opacity=.05)
        self.gr=VGroup(*[Line(P(a,0),P(a,650),color=G,stroke_width=1.2) for a in(1,2,3)],*[Line(P(0,b),P(4,b),color=G,stroke_width=1.2) for b in(200,400,600)])
        self.nm=self.ori(*[M(str(a),34,G).move_to(P(a,-45)) for a in(1,2,3,4)],*[M(str(b),34,G).move_to(P(4.35,b)) for b in(200,400,600)])
        self.la=self.ori(M(r'\alpha',56,W).move_to(P(2.5,-120))); self.lb=self.ori(M(r'\beta',56,W).move_to(P(4.8,300)))
        self.ix=self.fix(VGroup(Line(ip(0,0),ip(1200,0),color=G,stroke_width=3),*[M(str(v),30,G).move_to(ip(v,0)+DOWN*.32) for v in(0,300,600,900,1200)],T('monthly spending',30,G).move_to(ip(600,0)+DOWN*.85)))
        self.a,self.b=ValueTracker(1.5),ValueTracker(200)
        self.pt=Sphere(radius=.13,resolution=(8,8),checkerboard_colors=[Y,Y],stroke_width=0).move_to(P(1.5,200)); self.pt.add_updater(lambda m:m.move_to(P(self.a.get_value(),self.b.get_value(),self.hh(self.a.get_value(),self.b.get_value()))))
        self.hh=lambda a,b:0.
        self.play(FadeIn(self.fl),Create(self.gr),FadeIn(self.ix),run_time=.9)
        self.dn=dens(1.5,200); self.add_fixed_in_frame_mobjects(self.dn); self.remove(self.dn)
        self.on('gamma distribution'); self.play(FadeIn(self.dn),FadeIn(self.pt),run_time=.6); self.ondn()
        self.on('alpha for'); self.play(FadeIn(self.la),*[FadeIn(m) for m in self.nm[:4]],self.a.animate.set_value(3),run_time=1.0)
        self.on('beta for'); self.play(FadeIn(self.lb),*[FadeIn(m) for m in self.nm[4:]],self.b.animate.set_value(330),run_time=1.0)
        self.on('every point')
        for a,b,t in((1.2,430,.9),(2.4,140,.9),(3.6,200,.7)): self.play(self.a.animate.set_value(a),self.b.animate.set_value(b),run_time=t)
        self.on('we want one'); self.play(self.a.animate.set_value(2.2),self.b.animate.set_value(260),run_time=.9); self.end()
    def ondn(self):
        self.last=(0,0)
        def u(m):
            k=(self.a.get_value(),self.b.get_value())
            if k!=self.last: self.last=k; m.become(dens(*k)); self.camera.add_fixed_in_frame_mobjects(m)
        self.dn.add_updater(u)
    def srf(self,f,lim,cs,z=1.):
        return Surface(lambda a,t:P(a,t*min(650,lim(a)),z*f(a,t*min(650,lim(a)))),u_range=[.05,4],v_range=[0,1],resolution=(18,12),fill_opacity=.5,checkerboard_colors=cs,stroke_width=.4,stroke_color=cs[0])
    # 2: the surface of means
    def c2(self):
        a,b=2.2,260; st=Line(P(a,b),P(a,b,a*b),color=Y,stroke_width=6)
        self.t1=self.fix(M(r'\text{mean}=\alpha\beta',44,BL).move_to([-4.9,3.3,0]))
        self.hh=lambda x,y:0.; k=ValueTracker(0); self.hh=lambda x,y:k.get_value()*x*y
        self.on('raise the mean'); self.play(Create(st),k.animate.set_value(1),run_time=.9)
        self.on('alpha times'); self.play(FadeIn(self.t1),run_time=.5)
        s0=self.srf(lambda x,y:x*y,lambda x:600/x,[BL,DB],.01); s1=self.srf(lambda x,y:x*y,lambda x:600/x,[BL,DB])
        self.on('The means form'); self.add(s0); self.play(ReplacementTransform(s0,s1),run_time=.9); self.s1=s1
        pl=Polygon(P(0,0,590),P(4,0,590),P(4,650,590),P(0,650,590),fill_color=Y,fill_opacity=.22,stroke_color=Y,stroke_width=3); self.play(FadeOut(st),FadeOut(self.pt),run_time=.15)
        self.on('Now cut'); self.play(FadeIn(pl),run_time=.15); self.play(pl.animate.shift(P(0,0,300)-P(0,0,590)),run_time=.65)
        self.h3=self.ori(M('300',36,Y).move_to(P(4.2,700,300))); self.on('three hundred'); self.play(FadeIn(self.h3),run_time=.4); self.end(); self.plane=pl
    # 3: one curve, a whole family
    def c3(self):
        up=curve(cB(300),300,BL,9); self.kB=curve(cB(300),0,BL,8)
        self.play(Create(up),run_time=1.0)
        self.on('every gamma on it'); self.play(FadeOut(self.plane),FadeOut(self.h3),self.s1.animate.set_opacity(.1),ReplacementTransform(up,self.kB),run_time=1.1)
        self.hh=lambda x,y:0.; self.dn.clear_updaters(); self.play(FadeOut(self.dn),run_time=.2)
        self.a.set_value(1.); self.b.set_value(300.); self.pt.update(); self.last=None
        mm=self.fix(DashedLine(ip(300,0),ip(300,.0040),color=BL,stroke_width=4)); self.mm=mm
        d1=self.fix(dens(1,300,Y)); l1=self.fix(M(r'\alpha=1,\ \beta=300',38,Y).move_to([4.6,3.45,0]))
        self.on('Here is alpha one'); self.play(FadeIn(self.pt),FadeIn(d1),FadeIn(mm),FadeIn(l1),run_time=.7)
        tr=ValueTracker(1.); self.pt.clear_updaters(); self.pt.add_updater(lambda m:m.move_to(P(tr.get_value(),300/tr.get_value())))
        d2=self.fix(dens(4,75,W)); l2=self.fix(M(r'\alpha=4,\ \beta=75',38,W).move_to([4.6,3.45,0]))
        self.on('Here is alpha four',-.6); self.play(tr.animate.set_value(4),FadeOut(l1),run_time=.9); self.play(FadeIn(d2),FadeIn(l2),run_time=.5)
        self.on('The same average'); self.play(Indicate(mm,color=W,scale_factor=1.05),run_time=.8)
        self.on('very different'); self.play(d1[0].animate(rate_func=there_and_back).set_fill(opacity=.6),d2[0].animate(rate_func=there_and_back).set_fill(opacity=.6),run_time=1.1)
        self.on('One number'); self.play(FadeOut(d1),FadeOut(d2),FadeOut(l2),run_time=.25)
        g=dens(4,75); self.add_fixed_in_frame_mobjects(g)
        g.add_updater(lambda m:(m.become(dens(tr.get_value(),300/tr.get_value())),self.camera.add_fixed_in_frame_mobjects(m)))
        self.play(tr.animate.set_value(.9),run_time=1.7); g.clear_updaters(); self.end(); self.old=[g]
    # 4: the second surface
    def c4(self):
        self.pt.clear_updaters()
        self.t2=self.fix(M(r'\text{st.\ dev.}=\sqrt{\alpha}\,\beta',44,R).move_to([-4.7,2.6,0])); f=lambda x,y:np.sqrt(x)*y; lm=lambda x:600/np.sqrt(x)
        s0,s1=self.srf(f,lm,[R,"#B8453B"],.01),self.srf(f,lm,[R,"#B8453B"])
        self.play(FadeOut(self.s1),FadeOut(self.pt),*[FadeOut(m) for m in self.old],run_time=.4); self.add(s0); self.play(ReplacementTransform(s0,s1),FadeIn(self.t2),run_time=1.2)
        pl=Polygon(P(0,0,590),P(4,0,590),P(4,650,590),P(0,650,590),fill_color=Y,fill_opacity=.22,stroke_color=Y,stroke_width=3)
        self.on('Cut that one'); self.play(FadeIn(pl),run_time=.2); self.play(pl.animate.shift(P(0,0,240)-P(0,0,590)),run_time=.8)
        up=curve(cR(240),240,R,9); self.kR=curve(cR(240),0,R,8); self.on('and a second',-.5); self.play(Create(up),run_time=.6)
        self.play(ReplacementTransform(up,self.kR),FadeOut(pl),s1.animate.set_opacity(.08),run_time=1.1); self.end(); self.s2=s1
    # 5: the crossing
    def c5(self):
        self.move_camera(phi=0,theta=-90*DEGREES,frame_center=np.array([3.05,-.1,0]),zoom=.95,run_time=.9,added_anims=[FadeOut(self.s2),FadeOut(self.mm),FadeOut(self.t1),FadeOut(self.t2),self.la.animate.move_to(P(3.4,-55)),self.lb.animate.move_to(P(-.35,500)),*[m.animate.move_to(P(-.3,b)) for m,b in zip(self.nm[4:],(200,400,600))]])
        d=Dot(P(A0,B0),radius=.14,color=Y); self.on('cross once',-.1); self.play(FadeIn(d,scale=3),Flash(d,color=Y,line_length=.3,flash_radius=.3),run_time=.6)
        ga,gb=DashedLine(P(A0,B0),P(A0,0),color=Y,stroke_width=4),DashedLine(P(A0,B0),P(0,B0),color=Y,stroke_width=4)
        la,lb=self.fix(M(r'\hat\alpha=1.56',46,Y).move_to([3.4,3.3,0]),M(r'\hat\beta=192',46,Y).move_to([5.7,3.3,0]))
        self.on('Alpha is'); self.play(Create(ga),FadeIn(la),run_time=.7); self.on('beta is'); self.play(Create(gb),FadeIn(lb),run_time=.7)
        g=self.fix(dens(A0,B0)); self.on('This gamma'); self.play(FadeIn(g),run_time=.6)
        m=self.fix(DashedLine(ip(300,0),ip(300,.0036),color=BL,stroke_width=5)); s=self.fix(Line(ip(60,.0013),ip(540,.0013),color=R,stroke_width=7))
        self.on('the mean and'); self.play(Create(m),run_time=.5); self.on('the spread'); self.play(GrowFromCenter(s),run_time=.6)
        mt=self.fix(T('method of moments',38).move_to([4.3,-1.75,0])); self.on('method of'); self.play(FadeIn(mt),run_time=.5); self.end()
        self.d,self.old=d,[ga,gb,la,lb,g,m,s,mt,self.ix]
    # 6: new samples, more customers
    def c6(self):
        rng=np.random.default_rng(4); self.play(*[FadeOut(m) for m in self.old],self.d.animate.set_opacity(0),run_time=.5)
        tl=self.fix(T('customers in the sample',32,G).move_to([4.3,1.9,0])); nn=self.fix(M('50',70).move_to([4.5,1.1,0])); e=None
        ml,sl=self.fix(T('mean',34,BL).move_to([3.6,-.1,0]),T('st. dev.',34,R).move_to([5.5,-.1,0])); sl.align_to(ml,DOWN); num=None
        self.play(FadeIn(tl),FadeIn(nn),FadeIn(ml),FadeIn(sl),run_time=.4); dots=[]; cl=[W]
        def step(n,rt):
            nonlocal num
            y=rng.gamma(A0,B0,n); m,s=y.mean(),y.std(); new=self.fix(VGroup(M(f'{m:.0f}',46,BL).move_to([3.6,-.75,0]),M(f'{s:.0f}',46,R).move_to([5.5,-.75,0])))
            if num is not None: self.remove(num)
            self.add_fixed_in_frame_mobjects(new); num=new; a,b=(m/s)**2,s*s/m
            self.play(Transform(self.kB,curve(cB(m),0,BL,6)),Transform(self.kR,curve(cR(s),0,R,6)),run_time=rt); d=Dot(P(a,b),radius=.085,color=W); self.add(d); dots.append(d)
        self.on('would move',-.3)
        while self.renderer.time-self.t0<self.cue('With more and more')-1.0: step(50,.55); self.wait(.15)
        for n,ph,k in((500,'With more and more',4),(5000,'moments settle',4)):
            self.on(ph); o=nn; nn=self.fix(M(str(n),70).move_to([4.5,1.1,0])); self.play(FadeOut(o),FadeIn(nn),*[x.animate.set_opacity(.3) for x in dots],run_time=.35)
            for _ in range(k): step(n,.4)
        t=Dot(P(A0,B0),radius=.15,color=Y); self.on('settles at'); tt=self.fix(T('the true gamma',36,Y).move_to([4.5,-2.0,0]))
        self.play(Transform(self.kB,curve(cB(300),0,BL,8)),Transform(self.kR,curve(cR(240),0,R,8)),FadeIn(t,scale=2),FadeIn(tt),FadeOut(num),FadeOut(ml),FadeOut(sl),run_time=.8); self.end(); self.old=[tl,nn,tt,*dots]; self.d2=t
    # 7: closing
    def c7(self):
        self.play(*[FadeOut(m) for m in self.old],FadeOut(self.d2),run_time=.35)
        t=self.fix(VGroup(T('Each moment: a curve.',38),T('The estimate:',38,Y),T('where they cross.',38,Y)).arrange(DOWN,buff=.4,aligned_edge=LEFT).move_to([4.1,.4,0]))
        self.play(FadeIn(t[0]),ShowPassingFlash(self.kB.copy().set_stroke(W,14),time_width=.4),ShowPassingFlash(self.kR.copy().set_stroke(W,14),time_width=.4),run_time=1.0)
        self.on('where the curves'); d=Dot(P(A0,B0),radius=.17,color=Y); self.play(FadeIn(d,scale=3),FadeIn(t[1:]),run_time=.6); self.play(Flash(d,color=Y,line_length=.35,flash_radius=.35),run_time=.6); self.end(); self.wait(1.3)
