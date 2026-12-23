from film import *
L=3.3; TH0=-20*DEGREES; PH0=62*DEGREES
RV=np.array([-np.sin(TH0),np.cos(TH0),0]); UV=np.array([-np.cos(TH0)*np.cos(PH0),-np.sin(TH0)*np.cos(PH0),np.sin(PH0)])
COL=["#D8D8D8",BL,Y,R]
CN=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
def C(q): return (np.array(q,float)-.5)*L
def pr(q,p): k=sum(q); return p**k*(1-p)**(3-k)
def rad(v): return .5*(v/.343)**(1/3)
def out(q,d=.78):
    v=C(q); a,b=v@RV,v@UV; n=np.hypot(a,b); return v+(RV*a+UV*b)/n*d
class Film(Base):
    def construct(self): self.flat(); self.run()
    def ori(self,*m):
        self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    # 0: the archive
    def c0(self):
        rng=np.random.default_rng(5); idx=np.r_[2,6,rng.choice(np.arange(7,1000),118,replace=False)]
        pos=[np.array([-6+.245*(i%50),1.35-.245*(i//50),0]) for i in range(1000)]
        sq=VGroup(*[Square(.19,fill_color=G,fill_opacity=.45,stroke_width=0).move_to(p) for p in pos])
        for i in idx: sq[i].set_fill(R,1)
        s=VGroup(*[M(x,54,R if x=='1' else W) for x in '0010001000']).arrange(RIGHT,buff=.42).move_to([-1.1,2.6,0]); dots=M(r'\cdots',54).next_to(s,RIGHT,buff=.4)
        self.at(.3); self.play(LaggedStart(*[FadeIn(m,shift=LEFT*.3) for m in s],lag_ratio=.3),run_time=2.8); self.play(FadeIn(dots),run_time=.2)
        self.on('One means default'); self.play(*[Indicate(s[i],color=R,scale_factor=1.6) for i in(2,6)],run_time=.8)
        self.on('Storage'); self.play(LaggedStart(*[FadeIn(VGroup(*sq[50*i:50*i+50])) for i in range(20)],lag_ratio=.3),run_time=1.6)
        c=T('1000 loans, 120 defaults',40,Y).move_to([0,2.6,0])
        self.on('can we keep'); self.play(FadeOut(s),FadeOut(dots),run_time=.35)
        ones=VGroup(*[sq[i] for i in idx]); self.play(FadeIn(c),ones.animate.set_fill(Y),run_time=.7)
        self.on('order matter',-.5); new=rng.permutation(1000)[:120]
        gr=VGroup(*[Square(.19,fill_color=G,fill_opacity=.45,stroke_width=0).move_to(pos[i]) for i in idx]); self.add(gr,ones)
        self.play(*[m.animate.move_to(pos[j]) for m,j in zip(ones,new)],run_time=1.6); self.end(); self.clear_all(.35)
    # cube furniture
    def cube(self):
        self.p=ValueTracker(.3)
        self.ed=VGroup(*[Line(C(a),C(b),color=G,stroke_width=2.5) for i,a in enumerate(CN) for b in CN[i+1:] if sum(abs(x-y) for x,y in zip(a,b))==1])
        self.ar=[Line(C((0,0,0)),C(e),color=W,stroke_width=5) for e in((1.36,0,0),(0,1.32,0),(0,0,1.26))]
        self.axl=[self.ori(T(f'loan {i+1}',32).move_to(C(e))) for i,e in enumerate(((1.56,0,0),(0,1.56,0),(0,-.02,1.36)))]
        self.bl=[]
        for q in CN:
            b=Sphere(radius=rad(pr(q,.3)),resolution=(10,8),fill_opacity=1,checkerboard_colors=[COL[sum(q)]]*2,stroke_width=0).move_to(C(q)); b.q=q; b.r=rad(pr(q,.3)); self.bl.append(b)
        self.rl=[self.ori(M(''.join(map(str,q)),34,COL[sum(q)]).move_to(out(q))) for q in CN]
        self.pl=[Polygon(*[C(q) for q in CN[a:b]],fill_color=COL[k],fill_opacity=.3,stroke_color=COL[k],stroke_width=3) for k,a,b in((1,1,4),(2,4,7))]
    def live(self):
        def u(b):
            r=rad(pr(b.q,self.p.get_value()))
            if abs(r-b.r)>1e-6: b.scale(r/b.r,about_point=C(b.q)); b.r=r
        for b in self.bl: b.add_updater(u)
    def cam(self,z=1.): self.set_camera_orientation(phi=PH0,theta=TH0,zoom=z,frame_center=RV*2.3-UV*.25)
    # 1: the cube
    def c1(self):
        self.cam(); self.cube()
        self.play(FadeIn(Dot3D(C((0,0,0)),radius=.06,color=W)),run_time=.4)
        for i,s in enumerate(('three independent','loans','own direction')):
            self.on(s,-.1); self.play(Create(self.ar[i]),FadeIn(self.axl[i]),run_time=.7)
        self.on('every possible',-.2); self.play(Create(self.ed),*[FadeOut(a) for a in self.axl],run_time=1.1)
        self.on('corner of a cube'); self.play(LaggedStart(*[FadeIn(l,scale=1.5) for l in self.rl],lag_ratio=.15),run_time=1.4)
        self.on('The size'); self.play(LaggedStart(*[GrowFromCenter(b) for b in self.bl],lag_ratio=.12),run_time=1.8)
        # slider
        self.sx=lambda p:3.2+2.9*p
        ln=Line([3.2,1.9,0],[6.1,1.9,0],color=G,stroke_width=5); e=VGroup(M('0',30,G).move_to([3.2,1.5,0]),M('1',30,G).move_to([6.1,1.5,0]))
        self.st=self.fix(T('chance of default',34).move_to([4.65,3.1,0])); self.sl=self.fix(VGroup(ln,e))
        self.kn=self.fix(Dot([self.sx(.3),1.9,0],radius=.15,color=W)); self.pv=self.fix(M('p=0.3',40).move_to([4.65,2.5,0]))
        self.on('chance of default'); self.play(FadeIn(self.st),FadeIn(self.sl),FadeIn(self.kn),run_time=.5)
        self.on('zero point three'); self.play(FadeIn(self.pv),run_time=.4); self.end()
    # 2: planes of equal total
    def c2(self):
        self.play(*[a.animate.set_stroke(G,2.5) for a in self.ar],run_time=.5)
        tx=['no default','one default','two defaults','three defaults']
        self.tt=[self.fix(T(t,36,COL[i]).move_to([3.4,.5-.75*i,0],aligned_edge=LEFT)) for i,t in enumerate(tx)]
        self.begin_ambient_camera_rotation(rate=-.018)
        def hit(k): return [Indicate(b,color=COL[k],scale_factor=1.35) for b in self.bl if sum(b.q)==k]
        self.on('No defaults'); self.play(FadeIn(self.tt[0]),*hit(0),run_time=1.0)
        self.on('One default gives'); self.play(FadeIn(self.tt[1]),*hit(1),run_time=1.0); self.on('tilted plane'); self.play(FadeIn(self.pl[0]),run_time=.7)
        self.on('Two defaults'); self.play(FadeIn(self.tt[2]),*hit(2),run_time=1.0); self.play(FadeIn(self.pl[1]),run_time=.6)
        self.on('Three defaults is'); self.play(FadeIn(self.tt[3]),*hit(3),run_time=1.0); self.end()
    def to(self,v,rt):
        self.play(self.p.animate.set_value(v),self.kn.animate.move_to([self.sx(v),1.9,0]),run_time=rt)
    def newp(self,s):
        n=self.fix(M(f'p={s}',40).move_to([4.65,2.5,0])); o=self.pv; self.pv=n; return [FadeOut(o,run_time=.2),FadeIn(n,run_time=.35)]
    # 3: move p
    def c3(self):
        self.stop_ambient_camera_rotation(); self.live(); self.begin_ambient_camera_rotation(rate=.016)
        self.on('Raise the',-.1); self.play(self.p.animate.set_value(.6),self.kn.animate.move_to([self.sx(.6),1.9,0]),*self.newp('0.6'),run_time=2.6)
        self.on('Yet on each'); self.play(*[pl.animate(rate_func=there_and_back).set_fill(opacity=.75) for pl in self.pl],run_time=1.4)
        self.on('Given one default'); one=[1,2,3]
        self.play(*[self.bl[i].animate.set_opacity(.12) for i in range(8) if i not in one],self.pl[1].animate.set_opacity(.06),*[FadeOut(l) for l in self.rl],*[t.animate.set_opacity(.25) for i,t in enumerate(self.tt) if i!=1],run_time=.7)
        self.th=[self.ori(M(r'\tfrac13',50,BL).move_to(out(CN[i],.85))) for i in one]
        self.on('one third'); self.play(*[FadeIn(t,scale=1.4) for t in self.th],run_time=.5)
        self.on('safe bank'); self.play(self.p.animate.set_value(.1),self.kn.animate.move_to([self.sx(.1),1.9,0]),*self.newp('0.1'),run_time=1.0)
        self.on('reckless'); self.play(self.p.animate.set_value(.8),self.kn.animate.move_to([self.sx(.8),1.9,0]),*self.newp('0.8'),run_time=1.1); self.end()
    # 4: which plane, not where
    def c4(self):
        self.stop_ambient_camera_rotation()
        self.play(*[FadeOut(t) for t in self.th],*[b.animate.set_opacity(1) for b in self.bl],*[t.animate.set_opacity(1) for t in self.tt],self.pl[1].animate.set_fill(opacity=.3).set_stroke(opacity=1),run_time=.5)
        self.on('chance of default',-.9); self.play(self.pl[0].animate(rate_func=there_and_back).set_fill(opacity=.85),run_time=.7); self.play(self.pl[1].animate(rate_func=there_and_back).set_fill(opacity=.85),run_time=.7)
        ring=self.ori(Circle(radius=.62,color=W,stroke_width=7).move_to(C(CN[4])))
        self.on('The place'); self.play(FadeIn(ring),run_time=.25)
        for i in(5,6,4): self.play(ring.animate.move_to(C(CN[i])),run_time=.55)
        s=self.fix(T('the total is sufficient',34,W).move_to([4.5,-2.75,0]))
        self.on('The total is'); self.play(FadeOut(ring),FadeIn(s),run_time=.5)
        self.on('order can go'); self.play(*[Indicate(t,color=W,scale_factor=1.06) for t in self.tt],run_time=.7); self.end(); self.sf=s
    # 5: a poor estimator
    def c5(self):
        for b in self.bl: b.clear_updaters()
        self.play(FadeOut(self.sf),*[FadeOut(t) for t in self.tt],*[FadeOut(m) for m in(self.st,self.sl,self.kn,self.pv)],
                  *[b.animate.scale(.24/b.r) for b in self.bl],run_time=.8)
        self.hd=self.fix(VGroup(T('estimate from',36),T('the first loan alone',36)).arrange(DOWN,buff=.18).move_to([4.4,2.7,0]))
        self.on('repairs'); self.play(*[pl.animate(rate_func=there_and_back).set_fill(opacity=.8) for pl in self.pl],run_time=1.3)
        self.on('Suppose'); self.play(FadeIn(self.hd),FadeIn(self.axl[0]),run_time=.6); self.on('looks only')
        sh=Line(C((0,0,0)),C((1,0,0)),color=W,stroke_width=12); self.play(ShowPassingFlash(sh,time_width=.6),run_time=1.0); self.play(FadeOut(self.axl[0]),run_time=.3)
        self.v=[self.ori(M(str(q[0]),54,W if q[0] else "#B0B0B0").move_to(out(q,.62))) for q in CN]
        self.on('zero or one',-.2); self.play(LaggedStart(*[FadeIn(x,scale=1.5) for x in self.v],lag_ratio=.12),run_time=1.4)
        self.on('On a single'); self.play(self.pl[0].animate.set_fill(opacity=.65),self.pl[1].animate.set_fill(opacity=.07).set_stroke(opacity=.3),*[self.bl[i].animate.set_opacity(.15) for i in(0,4,5,6,7)],*[self.v[i].animate.set_opacity(.15) for i in(0,4,5,6,7)],run_time=.8)
        self.on('disagree'); self.play(LaggedStart(*[Indicate(self.v[i],color=Y,scale_factor=1.6) for i in(1,2,3)],lag_ratio=.35),run_time=1.6)
        w=self.fix(T('1, 0, 0: noise',42,BL).move_to([4.5,.6,0]))
        self.on('That is noise',-.3); self.play(FadeIn(w),run_time=.5); self.nw=w; self.end()
    # 6: average over the plane
    def c6(self):
        self.play(FadeOut(self.nw),FadeOut(self.hd),self.pl[0].animate.set_fill(opacity=.4),self.pl[1].animate.set_fill(opacity=.4).set_stroke(opacity=1),*[b.animate.set_opacity(1) for b in self.bl],*[x.animate.set_opacity(1) for x in self.v],run_time=.6)
        def avg(a,b,s,col):
            c=sum(C(q) for q in CN[a:b])/3; l=self.ori(VGroup(Circle(radius=.5,fill_color=BG,fill_opacity=.85,stroke_color=col,stroke_width=3),M(s,50,W)).move_to(c))
            self.play(*[self.v[i].animate.move_to(c).set_opacity(0) for i in range(a,b)],run_time=.8); self.remove(*self.v[a:b]); self.play(FadeIn(l,scale=1.6),run_time=.35); return l
        self.on('One default gives',-.35); a1=avg(1,4,r'\tfrac13',BL)
        self.on('Two defaults give',-.35); a2=avg(4,7,r'\tfrac23',Y)
        vt=self.fix(T('variance at p = 0.3',34,G).move_to([4.55,2.4,0])); U=2.9/.21; z=-1.6
        def bar(x,h,c): return Rectangle(width=.95,height=h*U,fill_color=c,fill_opacity=.95,stroke_width=0).move_to([x,z,0],aligned_edge=DOWN)
        b1,b2=self.fix(bar(3.9,.21,G),bar(5.5,.07,R)); l1,l2=self.fix(M('0.21',36).next_to(b1,UP,buff=.15),M('0.07',36,R).next_to(b2,UP,buff=.15))
        n1,n2=self.fix(T('before',32,G).next_to(b1,DOWN,buff=.2),T('after',32,R).next_to(b2,DOWN,buff=.2))
        self.on('still unbiased'); self.play(FadeIn(vt),FadeIn(b1),FadeIn(l1),FadeIn(n1),run_time=.6)
        g=self.fix(bar(5.5,.21,G)); self.on('variance is'); self.play(FadeIn(g),run_time=.3); self.play(ReplacementTransform(g,b2),run_time=.9); self.play(FadeIn(l2),FadeIn(n2),run_time=.35)
        rb=self.fix(T('Rao and Blackwell',40,Y).move_to([4.5,-3.1,0]))
        self.on('Rao'); self.play(FadeIn(rb),run_time=.5); self.end()
        self.old=[vt,b1,b2,l1,l2,n1,n2,rb]
    # 7: closing
    def c7(self):
        self.begin_ambient_camera_rotation(rate=-.04)
        t=self.fix(VGroup(T('Keep the total.',44,Y),T('Average the rest.',44,W)).arrange(DOWN,buff=.4,aligned_edge=LEFT).move_to([4.35,.3,0]))
        self.play(*[FadeOut(m) for m in self.old],run_time=.4)
        self.play(FadeIn(t[0]),run_time=.5); self.on('average away'); self.play(FadeIn(t[1]),run_time=.5); self.end(); self.wait(1.2)
