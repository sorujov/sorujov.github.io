from film import *
from math import comb
def bn(n,p): return np.array([comb(n,y)*p**y*(1-p)**(n-y) for y in range(n+1)])
P0,P1=bn(20,.5),bn(20,.7); Q0,Q1=bn(100,.5),bn(100,.7)
AL=lambda k,q=P0: q[k:].sum()
BE=lambda k,q=P1: q[:k].sum()
Z0=-1.25; YF,YB=-1.5,1.35; SX=.56; HS=17.0; WZ=3.42
class Film(Base):
    def construct(self): self.flat(); self.run()
    # ---------------------------------------------------------- pieces
    X=lambda self,s: (s-10)*SX
    def row(self,q,y,c,n=20,op=.92):
        g={}; w=SX*20/n; hs=HS*(1 if n==20 else 2.35)
        for s,p in enumerate(q):
            h=p*hs
            if h<.012: continue
            b=Prism(dimensions=[w*.8,.62,h],fill_color=c,fill_opacity=op,stroke_width=.5,stroke_color=BG)
            g[s]=b.move_to([(s*20/n-10)*SX,y,Z0+h/2])
        return g
    def rise(self,g,rt,order=None,lag=.04):
        ks=order or list(g); an=[]
        for s in ks:
            b=g[s]; t=b.copy(); b.stretch(.01,2).move_to([t.get_x(),t.get_y(),Z0]); self.add(b)
            an.append(UpdateFromAlphaFunc(b,lambda m,a,t=t:(m.become(t).stretch(max(a,.01),2,about_point=np.array([0,0,Z0])))))
        return LaggedStart(*an,lag_ratio=lag,run_time=rt)
    def wall(self,k,n=20):
        x=((k-.5)*20/n-10)*SX; v=VGroup()
        for a in -2.4+.7833*np.arange(6):
            for z in range(3):
                v.add(Polygon(*[[x,a+i*.7833,Z0+(z+j)*WZ/3] for i,j in((0,0),(1,0),(1,1),(0,1))],stroke_width=0,fill_color=W,fill_opacity=.3))
        e=[[x,-2.4,Z0],[x,2.3,Z0],[x,2.3,Z0+WZ],[x,-2.4,Z0+WZ]]
        v.add(*[Line(e[i],e[(i+1)%4],color=W,stroke_width=3) for i in range(4)])
        v.x=x; return v
    def axis(self,labs):
        g=VGroup(Polygon(*[[x,y,Z0] for x,y in((-5.9,-2.4),(5.9,-2.4),(5.9,2.3),(-5.9,2.3))],stroke_color=G,stroke_width=2,fill_color=W,fill_opacity=.04))
        t=VGroup(*[T(str(l),30,W).move_to([(s-10)*SX,-2.75,Z0-.1]) for s,l in labs])
        return g,t
    def cam(self): self.set_camera_orientation(phi=64*DEGREES,theta=-76*DEGREES,zoom=.9)
    LX=-6.3
    def meter(self,sym,v,c,y):
        """horizontal bar to scale: full track = 100%"""
        l=M(sym,46,c).move_to([self.LX,y,0]); x=self.LX+.45; L=2.6
        tr=Rectangle(width=L,height=.3,stroke_color=G,stroke_width=2).move_to([x,y,0],aligned_edge=LEFT)
        b=Rectangle(width=max(L*v,.01),height=.3,fill_color=c,fill_opacity=1,stroke_width=0).move_to([x,y,0],aligned_edge=LEFT)
        n=T(f'{round(100*v)}%',38,c).move_to([x+L+.2,y,0],aligned_edge=LEFT)
        return self.fix(VGroup(l,tr,b,n))
    YA,YBE=3.25,2.6
    def colour(self,k,do=('a','b')):
        an=[]
        for s,b in self.fr.items():
            an.append(b.animate.set_fill(R if s>=k and 'a' in do else BL))
        for s,b in self.bk.items():
            an.append(b.animate.set_fill(Y if s<k and 'b' in do else DB))
        return an
    def setk(self,k,rt=.5):
        a=self.meter(r'\alpha',AL(k),R,self.YA); b=self.meter(r'\beta',BE(k),Y,self.YBE)
        self.remove(self.ma,self.mb); self.add(a,b); self.ma,self.mb=a,b
        dx=((k-.5)-10)*SX-self.w.x; self.w.x+=dx
        self.play(self.w.animate.shift(RIGHT*dx),*self.colour(k),run_time=rt)
        self.k=k
    def need(self,lvl,k=15):
        """build the stage when a clip is drafted alone. lvl 1 front, 2 back, 3 wall+alpha, 4 beta"""
        if getattr(self,'lvl',0)>=lvl: return
        self.cam(); self.ax,self.lb=self.axis([(s,s) for s in range(0,21,5)]); self.add(self.ax); self.add_fixed_orientation_mobjects(*self.lb)
        self.fr=self.row(P0,YF,BL); self.add(*self.fr.values())
        if lvl>1: self.bk=self.row(P1,YB,DB); self.add(*self.bk.values()); self.names(); self.add(self.nf,self.nb)
        if lvl>2:
            self.w=self.wall(k); self.add(self.w); [b.set_fill(R) for s,b in self.fr.items() if s>=k]
            self.ma=self.meter(r'\alpha',AL(k),R,self.YA); self.add(self.ma)
        if lvl>3:
            [b.set_fill(Y) for s,b in self.bk.items() if s<k]; self.mb=self.meter(r'\beta',BE(k),Y,self.YBE); self.add(self.mb)
        self.lvl=lvl
    def names(self):
        self.nf=self.fix(T('front: a coin, 50%',32,BL).to_corner(UR,buff=.35)); self.nb=self.fix(T('back: skill, 70%',32,"#4FA9C4").next_to(self.nf,DOWN,buff=.2,aligned_edge=RIGHT))
    # ---------------------------------------------------------- clips
    def c0(self):
        rng=np.random.default_rng(4); ok=np.array([1,0,1,1,0,1,1,1,0,1,1,0,1,0,1,1,0,1,0,1]); assert ok.sum()==13
        h=T('EUR/USD: up or down next week?',40).move_to(UP*2.9)
        sl=VGroup(*[Square(.56,stroke_color=G,stroke_width=3) for _ in range(20)]).arrange_in_grid(2,10,buff=.3).move_to(UP*.75)
        marks=VGroup()
        for i,s in enumerate(sl):
            up=rng.random()<.5; c=BL if ok[i] else G
            marks.add(VGroup(Square(.56,stroke_width=0,fill_color=c,fill_opacity=.9 if ok[i] else .35),Arrow(DOWN*.24,UP*.24,buff=0,color=BG if ok[i] else W,stroke_width=5,max_tip_length_to_length_ratio=.45).rotate(0 if up else PI)).move_to(s))
        l=T('correct calls',34,BL); n=[T(str(i),60,BL) for i in range(14)]; g=VGroup(l,n[13]).arrange(RIGHT,buff=.4).move_to(DOWN*1.5)
        for m in n: m.move_to(n[13],aligned_edge=LEFT)
        q=T('How many are enough?',48,Y).move_to(DOWN*2.8)
        self.at(.2); self.play(FadeIn(h),run_time=.6)
        ar=Arrow(DOWN*1.1,UP*1.1,buff=0,color=BL,stroke_width=16).move_to(DOWN*.4); self.play(GrowArrow(ar),run_time=.5)
        self.on('calls the'); self.play(Rotate(ar,PI),run_time=.5); self.play(Rotate(ar,PI),run_time=.5); self.play(Rotate(ar,PI),run_time=.5)
        self.on('better than'); co=T('better than a coin?',34,G).next_to(h,DOWN,buff=.25); self.play(FadeIn(co),run_time=.5)
        self.on('You give'); self.play(FadeOut(ar),LaggedStart(*[Create(s) for s in sl],lag_ratio=.06),run_time=1.0)
        self.play(FadeIn(l),FadeIn(n[0]),run_time=.2); c=0; cur=n[0]
        for i in range(20):
            self.add(marks[i])
            if ok[i]: c+=1; self.remove(cur); cur=n[c]; self.add(cur)
            self.wait(.1)
        self.on('should she need'); self.play(Write(q),run_time=1.0)
        self.on('hire her'); self.play(Indicate(q,color=W,scale_factor=1.08),run_time=.9)
        self.end(); self.clear_all()
    def c1(self):
        self.cam(); self.ax,self.lb=self.axis([(s,s) for s in range(0,21,5)])
        t=self.fix(T('correct calls out of 20',30,G).move_to([-6.3,-3.3,0],aligned_edge=LEFT)); 
        cn=self.fix(T('a coin',44,BL).to_corner(UL,buff=.5))
        self.play(FadeIn(self.ax),FadeIn(cn),run_time=.6); self.add_fixed_orientation_mobjects(*self.lb); self.play(FadeIn(t),run_time=.4)
        self.begin_ambient_camera_rotation(rate=.012)
        self.fr=self.row(P0,YF,BL); od=sorted(self.fr,key=lambda s:abs(s-10))
        self.on('These columns'); self.play(self.rise(self.fr,2.4,od))
        def lit(s,l,d=0):
            b=self.fr[s]; x=T(l,34,Y).move_to([b.get_x()+d,b.get_y(),b.get_zenith()[2]+.38]); self.add_fixed_orientation_mobjects(x); self.remove(x)
            return b,x
        self.on('Ten is'); b,x=lit(10,'18%'); self.play(b.animate.set_fill(Y),FadeIn(x),run_time=.5)
        self.on('but twelve'); self.play(b.animate.set_fill(BL),FadeOut(x),run_time=.3)
        b1,x1=lit(12,'12%',.52); self.play(b1.animate.set_fill(Y),FadeIn(x1),run_time=.4)
        self.on('thirteen'); b2,x2=lit(13,'7%',.45); self.play(b2.animate.set_fill(Y),FadeIn(x2),run_time=.4)
        self.end(); self.play(*[m.animate.set_fill(BL) for m in (b1,b2)],FadeOut(x1),FadeOut(x2),FadeOut(cn),FadeOut(t),run_time=.4); self.lvl=1
    def c2(self):
        self.need(1); self.names(); self.stop_ambient_camera_rotation()
        self.play(FadeIn(self.nf),run_time=.4)
        self.on('she is right'); self.play(FadeIn(self.nb),run_time=.4)
        self.bk=self.row(P1,YB,DB); od=sorted(self.bk,key=lambda s:abs(s-14))
        self.on('seventy',0); self.play(self.rise(self.bk,2.0,od))
        self.move_camera(theta=-70*DEGREES,phi=60*DEGREES,run_time=1.4)
        self.on('overlap'); ov=[g[s] for g in (self.fr,self.bk) for s in range(11,15)]; old=[m.get_fill_color() for m in ov]
        self.play(*[m.animate.set_fill(W) for m in ov],run_time=.6)
        self.on('no score',.3); self.play(*[m.animate.set_fill(c) for m,c in zip(ov,old)],run_time=.8)
        self.end(); self.lvl=2
    def c3(self):
        self.need(2); w=self.wall(15); w.shift(OUT*4.5); self.w=w
        self.at(.1); self.play(w.animate.shift(IN*4.5),run_time=.9)
        k=T('hire from 15',34,W); self.on('fifteen'); self.kl=self.fix(k.move_to([-6.3,-3.3,0],aligned_edge=LEFT)); self.play(FadeIn(self.kl),run_time=.5)
        self.on('In the front'); self.play(*[b.animate(rate_func=there_and_back).set_fill(opacity=.25) for b in self.bk.values()],run_time=1.2)
        self.on('the red'); self.play(LaggedStart(*[b.animate.set_fill(R) for s,b in self.fr.items() if s>=15],lag_ratio=.3),run_time=1.2)
        self.on('coins that'); r=[b for s,b in self.fr.items() if s>=15]; self.play(*[b.animate(rate_func=there_and_back).set_fill(W) for b in r],run_time=.9)
        self.on('alpha'); self.ma=self.meter(r'\alpha',AL(15),R,self.YA); self.play(FadeIn(self.ma),run_time=.5)
        self.on('two percent',.2); self.play(Indicate(self.ma[3],color=W,scale_factor=1.25),run_time=.8)
        self.end(); self.lvl=3
    def c4(self):
        self.need(3); self.move_camera(theta=-60*DEGREES,phi=54*DEGREES,zoom=.82,run_time=1.3,added_anims=[*[b.animate.set_fill(opacity=.35) for b in self.fr.values()]])
        self.on('yellow'); od=[self.bk[s] for s in sorted(self.bk,reverse=True) if s<15]
        self.play(LaggedStart(*[b.animate.set_fill(Y) for b in od],lag_ratio=.25),run_time=1.6)
        self.on('real talent',.2); self.play(*[b.animate(rate_func=there_and_back).set_fill(W) for b in od],run_time=.9)
        self.on('beta'); self.mb=self.meter(r'\beta',BE(15),Y,self.YBE); self.play(FadeIn(self.mb),run_time=.5)
        self.on('fifty eight',.2); self.play(Indicate(self.mb[3],color=W,scale_factor=1.25),run_time=.8)
        self.on('This careful'); self.move_camera(theta=-70*DEGREES,phi=60*DEGREES,zoom=.9,run_time=1.6,added_anims=[*[b.animate.set_fill(opacity=.92) for b in self.fr.values()]])
        self.on('more often'); self.play(Indicate(self.mb,color=Y,scale_factor=1.08),run_time=1.0)
        self.end(); self.lvl=4
    def c5(self):
        self.need(4); 
        if hasattr(self,'kl'): self.on('Slide'); self.play(FadeOut(self.kl),run_time=.2)
        self.on('the wall',.1); self.setk(14,.6)
        self.kl=self.fix(T('hire from 13',34,W).move_to([-6.3,-3.3,0],aligned_edge=LEFT))
        self.on('thirteen',-.1); self.setk(13,.6); self.play(FadeIn(self.kl),run_time=.3)
        self.on('twenty three',-.05); self.play(Indicate(self.mb,color=Y,scale_factor=1.1),run_time=.9)
        self.on('climbs',-.05); self.play(Indicate(self.ma,color=R,scale_factor=1.1),run_time=.9)
        self.on('Push one'); self.play(FadeOut(self.kl),run_time=.15)
        for k,r in((14,.4),(15,.4),(16,.45),(15,.4),(14,.35),(13,.35),(12,.45)): self.setk(k,r)
        self.end(); 
    def c6(self):
        self.need(4,12); self.at(.1); self.play(self.w.animate.set_opacity(0),run_time=.5); self.remove(self.w)
        h=self.fix(T('100 weeks',46,W).move_to([self.LX+1.4,1.75,0]))
        self.on('Give her'); self.play(FadeOut(self.ma),FadeOut(self.mb),*[b.animate.set_fill(BL) for b in self.fr.values()],*[b.animate.set_fill(DB) for b in self.bk.values()],run_time=.5)
        self.on('hundred'); all_=list(self.fr.values())+list(self.bk.values())
        ax,lb=self.axis([(s,5*s) for s in range(0,21,4)])
        self.play(FadeIn(h),*[FadeOut(b,shift=IN*b.get_height()*0) for b in all_],*[FadeOut(l) for l in self.lb],run_time=.6)
        self.add_fixed_orientation_mobjects(*lb); self.lb=lb
        self.fr=self.row(Q0,YF,BL,100); self.bk=self.row(Q1,YB,DB,100)
        self.on('Each row'); self.play(self.rise(self.fr,1.9,sorted(self.fr,key=lambda s:abs(s-50)),.02),self.rise(self.bk,1.9,sorted(self.bk,key=lambda s:abs(s-70)),.02))
        x=(61-.5)*.2; gap=Line([(x-10)*SX,-2.4,Z0+.03],[(x-10)*SX,2.3,Z0+.03],color=W,stroke_width=7)
        self.on('a valley'); self.play(Create(gap),run_time=.9)
        self.w=self.wall(61,100); self.w.shift(OUT*4.5)
        self.on('A wall'); self.play(self.w.animate.shift(IN*4.5),run_time=.7); self.remove(gap)
        self.on('sixty one'); self.play(*[b.animate.set_fill(R) for s,b in self.fr.items() if s>=61],*[b.animate.set_fill(Y) for s,b in self.bk.items() if s<61],run_time=.6)
        a=self.meter(r'\alpha',AL(61,Q0),R,self.YA); b=self.meter(r'\beta',BE(61,Q1),Y,self.YBE)
        self.on('both errors'); self.play(FadeIn(a),FadeIn(b),run_time=.5)
        self.on('two percent',.1); self.play(Indicate(a[3],color=W,scale_factor=1.25),Indicate(b[3],color=W,scale_factor=1.25),run_time=.8)
        self.end(); self.clear_all(); self.lvl=0
    def c7(self):
        self.cam(); self.set_camera_orientation(phi=60*DEGREES,theta=-70*DEGREES,zoom=.9); self.lvl=0
        self.ax,self.lb=self.axis([(s,s) for s in range(0,21,5)]); self.w=self.wall(15); self.w.shift(OUT*4.5); self.add(self.ax); self.add_fixed_orientation_mobjects(*self.lb)
        self.at(.1); self.play(self.w.animate.shift(IN*4.5),run_time=.8)
        self.fr=self.row(P0,YF,BL); self.bk=self.row(P1,YB,DB)
        self.on('before the',.1); self.play(self.rise(self.fr,1.3,None,.03),self.rise(self.bk,1.3,None,.03))
        l1=self.fix(T('Where you put the wall decides',40).move_to(UP*3.4)); l2=self.fix(T('which mistake you make more often.',40).move_to(UP*2.8))
        self.on('Where you',.1); self.play(FadeIn(l1),*[b.animate.set_fill(R) for s,b in self.fr.items() if s>=15],run_time=.6)
        self.on('which mistake'); self.play(FadeIn(l2),*[b.animate.set_fill(Y) for s,b in self.bk.items() if s<15],run_time=.6)
        self.at(self.dur[self.cur]+1.8); self.clear_all(.5)
