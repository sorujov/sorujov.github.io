from film import *
from math import comb, factorial
S=.2; ZF=-2.0; DEP=.95; TH=30.
def X(m): return (m-30)*S
def Yd(n): return (n-5)*DEP
def P(m,n=5,h=0.): return np.array([X(m),Yd(n),ZF+h])
def dA(x,n):
    if x<=0 or x>=2*TH: return 0.
    u=x*n/(2*TH); return max(0.,sum((-1)**k*comb(n,k)*(u-k)**(n-1) for k in range(int(u)+1))/factorial(n-1))*n/(2*TH)
def top(n): return TH*(n+1)/n
def dB(x,n): return 0. if x<0 or x>top(n)+1e-9 else n*(x/top(n))**(n-1)/top(n)
XA=np.linspace(0,60,61)
def XB(n): return np.linspace(8,top(n),41)
def hill(who,n,H,op=.35,sw=4):
    c=BL if who=='A' else R; xs=XA if who=='A' else XB(n); d=dA if who=='A' else dB
    pts=[P(x,n,H*d(x,n)) for x in xs]
    if who=='B': pts.append(P(top(n),n,0))
    g=VGroup(Polygon(*pts,P(xs[-1],n),P(xs[0],n),fill_color=c,fill_opacity=op,stroke_width=0),
             VMobject(stroke_color=c,stroke_width=sw).set_points_as_corners(pts))
    return g
H1,H2=26.,9.8
def fd(x,z,c,r=.11): return Dot(radius=r,color=c).rotate(PI/2,RIGHT).move_to([x,0,z])
class Film(Base):
    def construct(self):
        self.set_camera_orientation(phi=90*DEGREES,theta=-90*DEGREES); self.run()
    def ori(self,*m):
        self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    def base(self):
        ln=Line(P(0),P(60),color=G,stroke_width=4)
        tk=VGroup(*[Line(P(m)+[0,0,-.08],P(m)+[0,0,.08],color=G,stroke_width=3) for m in range(0,61,10)])
        nb=VGroup(*[M(str(m),32,G).move_to(P(m)+[0,0,-.42]) for m in range(0,61,10)]); self.ori(*nb)
        self.ln,self.tk,self.nb=ln,tk,nb
    # 0: five waits
    def c0(self):
        self.base(); t=ValueTracker(44)
        cap=self.fix(T('minutes until the bank calls back',32,G).move_to([0,-3.35,0]))
        prom=self.fix(T('“We call back within θ minutes”',42).move_to([0,2.9,0]))
        self.play(FadeIn(prom),Create(self.ln),run_time=.9); self.play(FadeIn(self.tk),*[FadeIn(b) for b in self.nb],FadeIn(cap),run_time=.6)
        mk=Line([X(44),0,ZF-.02],[X(44),0,ZF+1.3],color=Y,stroke_width=6); mk.add_updater(lambda m:m.move_to([X(t.get_value()),0,ZF+.65]))
        th=self.fix(M(r'\theta=\,?',50,Y).move_to([X(44),ZF+1.7,0])); th.add_updater(lambda m:m.move_to([X(t.get_value()),ZF+1.7,0]))
        self.on('within theta'); self.play(FadeIn(mk),FadeIn(th),run_time=.5)
        self.on('never says'); self.play(t.animate.set_value(33),run_time=.8); self.play(t.animate.set_value(50),run_time=.9)
        self.on('five times'); self.play(t.animate.set_value(42),run_time=.6)
        self.w=VGroup(); self.wl=VGroup()
        for v,s in ((4,'wait four'),(11,'eleven'),(19,'nineteen'),(7,'seven'),(26,'twenty six')):
            d=fd(X(v),ZF+2.2,W,.14); l=self.fix(M(str(v),36).move_to([X(v),ZF+.55,0]))
            self.on(s,-.1 if v!=4 else .1); self.add(d); self.play(d.animate.move_to([X(v),0,ZF]),FadeIn(l),run_time=.35,rate_func=rush_into)
            self.w.add(d); self.wl.add(l)
        self.on('What is theta'); self.play(t.animate.set_value(28),run_time=.7); self.play(t.animate.set_value(36),run_time=.7)
        self.mk,self.th,self.tt,self.prom,self.cap=mk,th,t,prom,cap; self.end()
    # 1: two answers
    def c1(self):
        self.play(FadeOut(self.prom),run_time=.4); self.mk.clear_updaters(); self.th.clear_updaters()
        band=Rectangle(width=36*S,height=.5,fill_color=Y,fill_opacity=.18,stroke_width=0).rotate(PI/2,RIGHT).move_to([X(18),0,ZF])
        eq=self.fix(T('every delay up to θ equally likely',32,Y).move_to([0,3.1,0]))
        self.on('every delay'); self.play(FadeIn(eq),FadeIn(band),run_time=.6)
        na=self.fix(T('A',46,BL).move_to([-6.4,1.35,0])); nb=self.fix(T('B',46,R).move_to([-6.4,.1,0]))
        ya,yb=1.35,.1
        def bar(m,y,c): return Line([X(0),0,y],[X(m),0,y],color=c,stroke_width=16)
        a=bar(13.4,ya,BL); la=self.fix(M(r'\bar y=13.4',38,BL).next_to([X(13.4),ya,0],RIGHT,buff=.25))
        a2=bar(26.8,ya,BL); la2=self.fix(M(r'2\bar y=26.8',44,BL).next_to([X(26.8),ya,0],RIGHT,buff=.25))
        self.on('Analyst A'); self.play(FadeIn(na),FadeOut(band),FadeOut(self.mk),FadeOut(self.th),run_time=.4)
        self.on('takes the average'); self.play(Create(a),*[Indicate(d,color=BL) for d in self.w],run_time=.9); self.play(FadeIn(la),run_time=.3)
        self.on('doubles it'); self.play(FadeOut(la),Transform(a,a2),run_time=.8); self.on('twenty six point eight'); self.play(FadeIn(la2),run_time=.4)
        b=bar(26,yb,R); b2=bar(31.2,yb,R); lb=self.fix(M('26',38,R).next_to([X(26),yb,0],RIGHT,buff=.25))
        lb2=self.fix(M(r'\tfrac65\cdot 26=31.2',44,R).next_to([X(31.2),yb,0],RIGHT,buff=.25))
        self.on('Analyst B'); self.play(FadeIn(nb),run_time=.3)
        self.on('longest wait'); self.play(Create(b),Indicate(self.w[-1],color=R,scale_factor=1.8),run_time=.8); self.play(FadeIn(lb),run_time=.3)
        self.on('stretches it'); self.play(FadeOut(lb),Transform(b,b2),run_time=.9); self.on('thirty one point two'); self.play(FadeIn(lb2),run_time=.4)
        self.end(); self.old=[na,nb,a,b,la2,lb2,eq,*self.w,*self.wl]
    # 2: two hills
    def c2(self):
        o=self.cap; self.cap=self.fix(T('estimate of θ, minutes',32,G).move_to([0,-3.35,0])); self.play(*[FadeOut(m) for m in self.old],FadeOut(o),FadeIn(self.cap),run_time=.6)
        self.tl=Line(P(30),P(30)+[0,0,4.6],color=Y,stroke_width=5)
        self.t30=self.fix(M(r'\theta=30',42,Y).move_to([0,3.05,0]))
        self.on('the truth is thirty'); self.play(Create(self.tl),FadeIn(self.t30),run_time=.7)
        rng=np.random.default_rng(3); y=rng.uniform(0,30,(60,5)); ea=2*y.mean(1); eb=1.2*y.max(1)
        def pile(e,c,sh):
            cnt={}; o=[]
            for v in e:
                k=int(v//3); j=cnt.get(k,0); cnt[k]=j+1; o.append(fd(X(3*k+1.5+sh),ZF+.0725+.1444*j,c,.066))
            return o
        pa,pb=pile(ea,BL,-.36),pile(eb,R,.36)
        fall=lambda ds,rt:LaggedStart(*[FadeIn(d,shift=IN*1.2) for d in ds],lag_ratio=.12,run_time=rt)
        self.nA=self.fix(T('A: twice the average',34,BL).move_to([-4.3,1.2,0])); self.nB=self.fix(T('B: stretched maximum',34,R).move_to([-4.3,1.9,0]))
        self.on('let both'); self.play(fall(pa,1.8),FadeIn(self.nA,run_time=.5))
        self.play(fall(pb,1.7),FadeIn(self.nB,run_time=.5))
        self.hA,self.hB=hill('A',5,H1),hill('B',5,H1)
        self.on('a hill of answers'); self.play(*[FadeOut(d) for d in pa],FadeIn(self.hA),run_time=.7)
        self.play(*[FadeOut(d) for d in pb],FadeIn(self.hB),run_time=.7)
        tri=Triangle(color=Y,fill_opacity=1).scale(.24).rotate(PI/2,RIGHT).move_to(P(30)+[0,0,-.24])
        self.on('balance at thirty'); self.play(FadeIn(tri,shift=OUT*.4),FadeOut(self.nb[3]),run_time=.5); self.play(Indicate(tri,color=W),run_time=.7)
        self.on('Neither is biased'); self.play(Indicate(self.t30,color=W),run_time=.8); self.tri=tri; self.end()
    # 3: spread
    def c3(self):
        self.play(self.tl.animate.set_stroke(opacity=.5),run_time=.4)
        def br(se,z,c): 
            g=VGroup(Line([X(30-se),0,z],[X(30+se),0,z],color=c,stroke_width=8),*[Line([X(30+s*se),0,z-.14],[X(30+s*se),0,z+.14],color=c,stroke_width=6) for s in(-1,1)]); return g
        a,b=br(7.746,ZF+.55,W),br(5.071,ZF+2.6,W)
        la=self.fix(M(r'\pm\,7.75',46,BL).move_to([3.6,ZF+1.25,0])); lb=self.fix(M(r'\pm\,5.07',46,R).move_to([2.75,ZF+2.6,0]))
        self.on('standard error of A'); self.play(GrowFromCenter(a),self.hB.animate.set_opacity(.12),run_time=.9)
        self.on('seven point'); self.play(FadeIn(la),run_time=.4)
        self.on('For B'); self.play(GrowFromCenter(b),self.hB[0].animate.set_fill(opacity=.35),self.hB[1].animate.set_stroke(opacity=1),self.hA.animate.set_opacity(.12),run_time=.7)
        self.on('five point'); self.play(FadeIn(lb),run_time=.4); self.end()
        self.old=[a,b,la,lb]
    def ridges(self):
        rA=Surface(lambda u,v:P(u,v,H2*np.interp(v,range(5,13),[dA(u,k) for k in range(5,13)])),u_range=[0,60],v_range=[5,12],resolution=(20,7),fill_opacity=.45,checkerboard_colors=[BL,DB],stroke_width=.3,stroke_color=BL)
        rB=Surface(lambda u,v:P(u*top(v),v,H2*dB(u*top(v),v)),u_range=[.3,1],v_range=[5,12],resolution=(14,7),fill_opacity=.5,checkerboard_colors=[R,"#B8453B"],stroke_width=.3,stroke_color=R)
        return rA,rB
    # 4: more calls
    def c4(self):
        self.play(*[FadeOut(m) for m in self.old+[self.tri,self.nA,self.nB,self.t30,self.cap,self.tl]],run_time=.5)
        a2,b2=hill('A',5,H2,.4),hill('B',5,H2,.4)
        self.fl=Polygon(P(0),P(60),P(60,12),P(0,12),stroke_color=G,stroke_width=2,fill_color=W,fill_opacity=.04)
        self.tl=Line(P(30),P(30,12),color=Y,stroke_width=6)
        self.move_camera(phi=63*DEGREES,theta=-112*DEGREES,zoom=.8,frame_center=[.3,2.2,-.6],run_time=1.8,
            added_anims=[Transform(self.hA,a2),Transform(self.hB,b2),FadeIn(self.fl),FadeIn(self.nb[3])])
        self.ns=VGroup(*[M(str(n),32,W).move_to(P(63.5,n)) for n in(5,8,12)]); self.nl=T('calls',32).move_to(P(70,9.6)); self.el=T('estimate',32,G).move_to(P(45,5)+[0,-1.35,0])
        self.ori(*self.ns,self.nl,self.el); self.play(*[FadeIn(m) for m in (*self.ns,self.nl,self.el)],Create(self.tl),run_time=.5)
        self.begin_ambient_camera_rotation(rate=.012)
        self.sl=VGroup()
        self.on('for six calls',-.3)
        for n in range(6,13):
            g=VGroup(hill('A',n,H2,.25,3),hill('B',n,H2,.25,3)); self.play(FadeIn(g,shift=UP*.3),run_time=.38); self.sl.add(g)
        self.rA,self.rB=self.ridges()
        self.on('Both ridges'); self.play(FadeIn(self.rA),FadeIn(self.rB),run_time=.9)
        band=Polygon(P(27),P(33),P(33,12),P(27,12),fill_color=Y,fill_opacity=.45,stroke_color=Y,stroke_width=3)
        self.on('any tolerance'); self.play(self.rA.animate.set_fill(opacity=.12),self.rB.animate.set_fill(opacity=.12),*[g[i][0].animate.set_fill(opacity=.04) for g in self.sl for i in(0,1)],FadeIn(band),run_time=.7)
        cw=self.fix(T('consistent: both close in on θ',40,Y).move_to([0,3.35,0]))
        self.on('with enough calls'); self.play(ShowPassingFlash(Line(P(30),P(30,12),color=W,stroke_width=12),time_width=.5),run_time=1.4)
        self.on('That is consistency'); self.play(FadeIn(cw),run_time=.5); self.end(); self.old=[band,cw]
    # 5: rates
    def c5(self):
        self.play(*[FadeOut(m) for m in self.old],self.rA.animate.set_fill(opacity=.45),self.rB.animate.set_fill(opacity=.5),run_time=.6)
        def crest(who):
            pts=[P(30,n,H2*dA(30,n)) if who=='A' else P(top(n),n,H2*n/top(n)) for n in range(5,13)]
            return VMobject(stroke_color=W,stroke_width=8).set_points_as_corners(pts)
        kA,kB=crest('A'),crest('B')
        self.on('climbs'); self.play(Create(kB),run_time=1.6)
        va=self.fix(M(r'V(A)=\frac{\theta^2}{3n}',46,BL).move_to([-4.7,2.7,0])); vb=self.fix(M(r'V(B)=\frac{\theta^2}{n(n+2)}',46,R).move_to([4.6,2.7,0]))
        self.on('variance of A'); self.play(FadeIn(va),Create(kA),run_time=1.2)
        self.on('variance of B'); self.play(FadeIn(vb),run_time=.5); self.play(Indicate(kB,color=Y,scale_factor=1.02),run_time=.9)
        self.on('squared'); self.play(Indicate(vb,color=W),run_time=.8); self.end()
        self.keep=[self.ln,self.tk,*self.nb,self.fl,self.tl,*self.ns,self.nl,self.el,self.sl,self.rA,self.rB,self.hA,self.hB]
    # 6: count calls
    def c6(self):
        self.stop_ambient_camera_rotation(); self.clear_all(.35)
        self.set_camera_orientation(phi=0,theta=-90*DEGREES,zoom=1,frame_center=ORIGIN)
        def grid(n,c,y): return VGroup(*[Dot([-4.6+.46*(i%10),y-.46*(i//10),0],radius=.16,color=c) for i in range(n)])
        db,da=grid(10,R,1.9),grid(40,BL,-.4)
        nb,na=T('B',46,R).move_to([-5.7,1.9,0]),T('A',46,BL).move_to([-5.7,-.4,0])
        hd=T('variance',34,G).move_to([1.6,2.85,0],aligned_edge=LEFT)
        k=ValueTracker(10); U=4.6/30
        def bA():
            v=900/(3*k.get_value()); return Rectangle(width=v*U,height=.6,fill_color=BL,fill_opacity=.9,stroke_width=0).move_to([1.6,-.4,0],aligned_edge=LEFT)
        bB=Rectangle(width=7.5*U,height=.6,fill_color=R,fill_opacity=.9,stroke_width=0).move_to([1.6,1.9,0],aligned_edge=LEFT)
        ba=always_redraw(bA); cb=T('10 calls',34,R).move_to([-2.5,1.25,0])
        self.on('count in calls',-.7); self.play(FadeIn(nb),FadeIn(na),FadeIn(hd),run_time=.4)
        self.on('With ten calls'); self.play(LaggedStart(*[FadeIn(d,scale=.4) for d in db],lag_ratio=.1),LaggedStart(*[FadeIn(d,scale=.4) for d in da[:10]],lag_ratio=.1),FadeIn(cb),run_time=.8)
        self.play(GrowFromEdge(bB,LEFT),FadeIn(ba),run_time=.5)
        g=DashedLine([1.6+7.5*U,2.2,0],[1.6+7.5*U,-2.3,0],color=Y,stroke_width=3)
        self.on('as precise',-.2); self.play(LaggedStart(*[FadeIn(d,scale=.4) for d in da[10:]],lag_ratio=.05),k.animate.set_value(40),run_time=1.5,rate_func=linear)
        ca=T('40 calls',34,BL).move_to([-2.5,-2.45,0]); self.play(FadeIn(ca),Create(g),run_time=.4)
        ex=T('30 extra calls',34,Y).move_to([-2.5,-2.45,0])
        self.on('pays for'); self.play(da[10:].animate.set_color(G),FadeOut(ca),run_time=.6); self.play(FadeIn(ex),run_time=.4)
        self.on('gains nothing'); self.play(Indicate(ba,color=W),Indicate(bB,color=W),run_time=.8); self.end()
    # 7: closing
    def c7(self):
        self.clear_all(.35); self.set_camera_orientation(phi=63*DEGREES,theta=-118*DEGREES,zoom=.8,frame_center=[.3,2.2,-.6])
        self.add_fixed_orientation_mobjects(*self.nb,*self.ns,self.nl,self.el); self.remove(*self.nb,*self.ns,self.nl,self.el)
        self.play(*[FadeIn(m) for m in self.keep],run_time=.8); self.begin_ambient_camera_rotation(rate=.035)
        c=self.fix(T('Both unbiased? Compare the variances.',44,Y).move_to([0,3.3,0]))
        self.on('compare their'); self.play(FadeIn(c),run_time=.6)
        self.on('The better one'); self.play(self.rA.animate.set_fill(opacity=.15),self.rB.animate.set_fill(opacity=.75),run_time=1.0)
        self.end(); self.wait(1)
