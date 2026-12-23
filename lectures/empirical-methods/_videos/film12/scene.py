from film import *
rg=np.random.default_rng(11); ZB=np.sort(np.clip(rg.normal(0,.95,36),-1.7,1.7))
# deck world: eta=1, office mean ybar=2*zbar, office part of behaviour = beta*ybar+gamma*zbar = zbar
SX,SY,SZ=1.75,1.0,1.15
def P(z,y,h=0): return np.array([z*SX,y*SY,h*SZ])
ZM,YM=1.85,3.7
sheet=lambda t:(lambda z,y:t*.5*y+(1-t)*z)      # t=1 imitation, t=0 background; all give h=z on y=2z
CL=lambda b,g:(lambda z,y:b*y+g*z)
def person(c,s=1.): return VGroup(Circle(radius=.17*s,fill_color=c,fill_opacity=1,stroke_width=0),ArcPolygon([-.3*s,-.62*s,0],[.3*s,-.62*s,0],[.3*s,-.42*s,0],[-.3*s,-.42*s,0],arc_config=[{'angle':0},{'angle':0},{'angle':PI*.75},{'angle':0}],fill_color=c,fill_opacity=1,stroke_width=0)).set_stroke(width=0)
def office(x0,cols=6,rows=3,dx=1.7,dy=1.55,s=1.15,y0=0): return VGroup(*[person(G,s).move_to([x0+(c-(cols-1)/2)*dx,y0+((rows-1)/2-r)*dy,0]) for r in range(rows) for c in range(cols)])
class Film(Base):
    def construct(self): self.flat(); self.run()
    def fo(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m
    def rings(self,o,k,cols,rows): 
        r0,c0=divmod(k,cols); out={}
        for i in range(cols*rows):
            r,c=divmod(i,cols); out.setdefault(abs(r-r0)+abs(c-c0),[]).append(i)
        return out
    def c0(self):
        o=office(0,y0=.2); self.play(LaggedStart(*[FadeIn(p,scale=.6) for p in o],lag_ratio=.05),run_time=1.3); t=T("a bank in Baku",36,G).move_to([-4.9,3.4,0]); self.play(FadeIn(t),run_time=.4)
        R0=self.rings(o,7,6,3); self.on('join the pension'); self.play(o[7].animate.set_color(Y),run_time=.7); t2=T("joined",34,Y).move_to([4.9,3.4,0]); self.play(FadeIn(t2),run_time=.3); self.on('when their colleagues'); self.play(*[o[i].animate.set_color(Y) for i in R0[1]],run_time=.7)
        q=T("cause?",44,R).move_to([0,-3.1,0]); self.on('Did the colleagues'); self.play(FadeIn(q),run_time=.4); self.on('If they did',-.1); self.play(FadeOut(q),*[p.animate.set_color(G) for i,p in enumerate(o) if i!=7],run_time=.5)
        self.on('will spread',-.7)
        for d in range(1,6): self.play(*[o[i].animate.set_color(Y) for i in R0.get(d,[])],run_time=.33)
        self.on('If they did not',-.05); self.play(*[p.animate.set_color(G) for i,p in enumerate(o) if i!=7],run_time=.5); self.on('it stops'); c=Circle(radius=.75,color=R,stroke_width=6).move_to(o[7]); self.play(Create(c),run_time=.7); self.end(); self.clear_all()
    def c1(self):
        A,B=office(-3.5,3,2,1.5,1.7,1.1,-.3),office(3.5,3,2,1.5,1.7,1.1,-.3); sp=Line([0,-3,0],[0,3,0],color=G,stroke_width=2); self.play(FadeIn(A),FadeIn(B),Create(sp),run_time=.8)
        ta=T("what they do",42,BL).move_to([-3.5,2.7,0]); tb=T("who they are",42,Y).move_to([3.5,2.7,0]); self.on('In the first'); self.play(FadeIn(ta),run_time=.4)
        ar=VGroup(*[Arrow(A[i].get_center(),A[j].get_center(),buff=.48,color=BL,stroke_width=5,max_tip_length_to_length_ratio=.3) for i,j in((0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5))]); self.play(LaggedStart(*[GrowArrow(x) for x in ar],lag_ratio=.15),*[A[i].animate.set_color(BL) for i in range(6)],run_time=1.5)
        self.on('In the second'); self.play(FadeIn(tb),run_time=.4); self.on('is who the',-.1); self.play(*[p.animate.set_color(Y) for p in B],run_time=.6)
        ages=(24,51,33,45,29,58); tg=VGroup(*[T(f"{a}",28,W).next_to(p,DOWN,buff=.1) for a,p in zip(ages,B)]); ca=T("age",32).move_to([2.6,-2.9,0]); self.on('their age'); self.play(FadeIn(ca),LaggedStart(*[FadeIn(x) for x in tg],lag_ratio=.1),run_time=.7)
        hats=VGroup(*[Polygon([-.3,0,0],[0,.13,0],[.3,0,0],[0,-.13,0],fill_color=W,fill_opacity=1,stroke_width=0).next_to(p,UP,buff=.01) for p in [B[0],B[2],B[3],B[4]]]); ce=T("education",32).move_to([4.5,-2.9,0]); self.on('their education'); self.play(FadeIn(ce),FadeIn(hats,shift=DOWN*.2),run_time=.6); self.end(); self.clear_all()
    def floor(self):
        g=VGroup(*[Line(P(z,-YM),P(z,YM),color=G,stroke_width=1.2) for z in np.linspace(-ZM,ZM,7)],*[Line(P(-ZM,y),P(ZM,y),color=G,stroke_width=1.2) for y in np.linspace(-YM,YM,9)])
        a=T("who they are",32,Y).move_to(P(0,-YM-.75,0)); b=T("how many join",32,BL).move_to(P(ZM+1.3,-.6,0)); self.fo(a,b); return g,a,b
    def cam(self): self.set_camera_orientation(phi=62*DEGREES,theta=-84*DEGREES,zoom=.78)
    def c2(self):
        self.cam(); g,a,b=self.floor(); self.play(Create(g),run_time=.5); r2=np.random.default_rng(5); pos=np.c_[r2.uniform(-1.6,1.6,36),r2.uniform(-3.2,3.2,36)]
        ds=VGroup(*[Dot(radius=.09,color=W).move_to(P(*p)) for p in pos]); self.fo(*ds); self.on('Give every',.2); self.play(LaggedStart(*[FadeIn(d,scale=3) for d in ds],lag_ratio=.03),run_time=1.0)
        self.on('One direction'); e1=Arrow(P(-ZM,-YM-.15),P(ZM,-YM-.15),buff=0,color=Y,stroke_width=6); self.play(GrowArrow(e1),FadeIn(a),run_time=.8); self.on('The other is'); e2=Arrow(P(ZM+.1,-YM),P(ZM+.1,YM),buff=0,color=BL,stroke_width=6); self.play(GrowArrow(e2),FadeIn(b),run_time=.8)
        hs=r2.uniform(-.3,1.5,36); st=VGroup(*[Line(P(*p),P(*p,h),color=G,stroke_width=2.5) for p,h in zip(pos,hs)]); t=T("height: what the office adds",34).move_to([-3.6,3.4,0]); self.fix(t); self.on('The height is'); self.play(FadeIn(t),*[d.animate.move_to(P(*p,h)) for d,p,h in zip(ds,pos,hs)],LaggedStart(*[Create(s) for s in st],lag_ratio=0),run_time=1.4)
        self.end(); self.k=dict(g=g,a=a,b=b,e1=e1,e2=e2,ds=ds,st=st,t=t)
    def c3(self):
        k=self.k; self.begin_ambient_camera_rotation(rate=-.006); self.on('But joining',.1); nl=[Line(P(z,2*z),P(z,2*z,z)+OUT*1e-3,color=G,stroke_width=2.5) for z in ZB]
        self.play(*[d.animate.move_to(P(z,2*z,z)) for d,z in zip(k['ds'],ZB)],*[Transform(s,l) for s,l in zip(k['st'],nl)],run_time=2.0); fl=Line(P(-ZM,-2*ZM),P(ZM,2*ZM),color=R,stroke_width=6)
        e=VGroup(Polygon(P(-ZM,-YM),P(-ZM,YM),P(ZM,YM),fill_color=W,fill_opacity=.14,stroke_width=0),Polygon(P(-ZM,-YM),P(ZM,-YM),P(ZM,YM),fill_color=W,fill_opacity=.14,stroke_width=0)); self.on('do not fill'); self.play(FadeIn(e),rate_func=there_and_back,run_time=1.5); self.on('a single line',-.4); self.play(Create(fl),run_time=1.0)
        t2=T("one is the mirror of the other",34,R).move_to([3.6,3.4,0]); self.fix(t2); self.on('mirror image',-.3); self.play(FadeIn(t2),run_time=.5); m=Dot(radius=.15,color=R).move_to(P(-ZM,-2*ZM)); self.fo(m); self.add(m); self.play(m.animate.move_to(P(ZM,2*ZM)),run_time=1.8); self.remove(m); self.end(); k.update(fl=fl,t2=t2)
    def sh(self,t,c,op=.42):
        h=sheet(t); return Polygon(*[P(z,y,h(z,y)) for z,y in((-ZM,-YM),(ZM,-YM),(ZM,YM),(-ZM,YM))],fill_color=c,fill_opacity=op,stroke_color=c,stroke_width=3)
    def c4(self):
        k=self.k; self.play(FadeOut(k['a']),FadeOut(k['b']),FadeOut(k['t']),FadeOut(k['t2']),FadeOut(k['e1']),FadeOut(k['e2']),k['st'].animate.set_stroke(opacity=.25),k['g'].animate.set_stroke(opacity=.3),run_time=.5)
        I=self.sh(1,BL); B=self.sh(0,Y); ti=VGroup(T("imitation",38,BL),T("what they do",30,BL)).arrange(DOWN,buff=.12).move_to([-5.1,3.1,0]); tb=VGroup(T("background",38,Y),T("who they are",30,Y)).arrange(DOWN,buff=.12).move_to([5.1,3.1,0]); self.fix(ti,tb)
        self.on('The imitation sheet'); self.play(FadeIn(I),FadeIn(ti),run_time=.9); self.on('what colleagues do'); self.play(Indicate(ti[1],color=W),run_time=.8); self.on('The background sheet'); self.play(FadeIn(B),FadeIn(tb),run_time=.9); self.on('who they are'); self.play(Indicate(tb[1],color=W),run_time=.8)
        self.on('through every point',-.6); self.play(LaggedStart(*[Indicate(d,color=R,scale_factor=2) for d in k['ds']],lag_ratio=.02),run_time=1.3)
        q=ValueTracker(1); mid=lambda t:interpolate_color(ManimColor(Y),ManimColor(BL),t); S=always_redraw(lambda:self.sh(q.get_value(),mid(q.get_value()),.5)); self.on('so does every',-.2); self.add(S); self.play(I.animate.set_fill(opacity=.12),B.animate.set_fill(opacity=.12),q.animate.set_value(0),run_time=1.6); self.play(q.animate.set_value(1),run_time=1.4); self.play(q.animate.set_value(.0),run_time=1.4); self.play(q.animate.set_value(.5),run_time=.7)
        self.end(); k.update(I=I,B=B,S=S,q=q,ti=ti,tb=tb)
    def c5(self):
        k=self.k; q=k['q']; t=T("the reflection problem",38,W).move_to([0,3.4,0]); self.fix(t); self.on('the reflection'); self.play(FadeIn(t),run_time=.5); zz=np.linspace(-1.75,1.75,34)+.03; nd=VGroup(*[Dot(radius=.09,color=W).move_to(P(z,2*z,z)) for z in zz]); self.fo(*nd)
        self.on('More offices'); self.play(LaggedStart(*[FadeIn(d,scale=3) for d in nd],lag_ratio=.03),q.animate.set_value(1),run_time=1.6); self.play(q.animate.set_value(0),run_time=1.2)
        z0=-.55; d=Dot(radius=.17,color=R).move_to(P(z0,2*z0,z0)); self.fo(d); sh=Dot(radius=.1,color=R).move_to(P(z0,2*z0)); self.on('We need',-.1); self.play(FadeOut(k['S']),k['I'].animate.set_fill(opacity=.4),k['B'].animate.set_fill(opacity=.4),FadeIn(d,scale=2),FadeOut(t),run_time=.5)
        y1=3.1; ar=Arrow(P(z0,2*z0),P(z0,y1),buff=0,color=R,stroke_width=8); self.on('change what'); self.play(GrowArrow(ar),d.animate.move_to(P(z0,y1,0)),run_time=1.6); self.on('leave who'); st=Line(P(-ZM,2*z0),P(z0,2*z0),color=Y,stroke_width=5); ln=DashedLine(P(z0,-YM),P(z0,YM),color=Y,stroke_width=4); self.play(Create(ln),run_time=.9); self.end(); k.update(d=d,ar=ar,ln=ln,z0=z0,y1=y1,nd=nd)
    def c6(self):
        k=self.k; z0,y1=k['z0'],k['y1']; hi,hb=sheet(1)(z0,y1),sheet(0)(z0,y1); a=Dot(radius=.15,color=BL).move_to(P(z0,y1,hi)); b=Dot(radius=.15,color=Y).move_to(P(z0,y1,hb)); self.fo(a,b); gap=Line(P(z0,y1,hb),P(z0,y1,hi),color=W,stroke_width=9)
        self.play(FadeOut(k['d']),run_time=.2); self.play(Create(gap),FadeIn(a),FadeIn(b),run_time=.9); self.stop_ambient_camera_rotation(); self.on('In rural China'); keep=VGroup(k['g'],k['I'],k['B'],gap,k['fl'],k['ln'],k['ar'])
        self.play(FadeOut(k['ti']),FadeOut(k['tb']),*[FadeOut(x) for x in(k['ds'],k['nd'],k['st'],a,b)],FadeOut(keep),run_time=.7); self.clear(); self.flat()
        hd=T("rice farmers, rural China",36,G).move_to([-4.2,3.4,0]); E=VGroup(*[person(G,1) for _ in range(10)]).arrange_in_grid(2,5,buff=(.45,.35)).move_to([-3.7,1.6,0]); L=VGroup(*[person(G,1) for _ in range(10)]).arrange_in_grid(2,5,buff=(.45,.35)).move_to([3.3,1.6,0]); te=T("invited first",34).move_to([-3.7,.25,0]); tl=T("invited later",34).move_to([3.3,.25,0]); co=VGroup(Circle(radius=.42,color=Y,fill_color=Y,fill_opacity=.9),T("?",40,BG)).move_to([-.2,3.1,0])
        self.play(FadeIn(hd),FadeIn(E),FadeIn(te),FadeIn(co),run_time=.6); self.on('a coin',0); self.play(Rotate(co,PI,axis=RIGHT),run_time=.6); self.play(Rotate(co,PI,axis=RIGHT),run_time=.6)
        y0=-3.1; u=2.9/12; bs=Line([-6,y0,0],[6,y0,0],color=G,stroke_width=3); b1=Rectangle(width=1.3,height=11.9*u,fill_color=R,fill_opacity=.9,stroke_width=0).move_to([-3.7,y0,0],aligned_edge=DOWN); b2=Rectangle(width=1.3,height=10.6*u,fill_color=BL,fill_opacity=.9,stroke_width=0).move_to([3.3,y0,0],aligned_edge=DOWN); v1=T("+12 points",42,R).next_to(b1,RIGHT,buff=.3); v2=T("+11 points",42,BL).next_to(b2,RIGHT,buff=.25)
        self.on('the first farmers',-.2); self.play(LaggedStart(*[Indicate(p,color=R) for p in E],lag_ratio=.06),run_time=1.0); self.on('It raised'); self.play(Create(bs),GrowFromEdge(b1,DOWN),run_time=1.1); self.on('twelve points'); self.play(FadeIn(v1),run_time=.4)
        self.on('The later farmers'); self.play(FadeIn(L),FadeIn(tl),run_time=.6); x=T("never saw the offer",30,G).next_to(tl,DOWN,buff=.12); self.on('who never saw'); self.play(FadeIn(x),run_time=.4); self.on('bought eleven',-.1); self.play(GrowFromEdge(b2,DOWN),run_time=.9); self.play(FadeIn(v2),run_time=.4)
        self.on('Neighbours matter',-.1); ar=Arrow([-1.3,1.6,0],[.9,1.6,0],buff=0,color=Y,stroke_width=8); self.play(GrowArrow(ar),L.animate.set_color(BL),run_time=.7); self.end(); self.clear_all()
    def c7(self):
        o=office(0,y0=.35); self.play(FadeIn(o),run_time=.5); P0=[1,9,16]; near=[0,2,7,3,8,10,15,17,4]; t=T("watching is not enough",40,G).move_to([0,-2.9,0]); self.on('watching them',-.1); self.play(FadeIn(t),run_time=.5)
        self.on('Push some'); t2=T("Push some. Look at the others.",44,W).move_to([0,-2.9,0]); self.play(FadeOut(t,run_time=.2),*[o[i].animate.set_color(R).shift(RIGHT*.18) for i in P0],run_time=.6); self.on('look at the',-.1); self.play(FadeIn(t2),LaggedStart(*[o[i].animate.set_color(BL) for i in near],lag_ratio=.12),run_time=1.3); self.end(); self.wait(1.2)
