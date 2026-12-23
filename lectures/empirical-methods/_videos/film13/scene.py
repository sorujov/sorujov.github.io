from film import *
import csv
D='/home/claude/w/lectures/empirical-methods/13-countries-and-shocks/data/'
R0=list(csv.DictReader(open(D+'growth.csv'))); C=lambda n:np.array([float(r[n]) for r in R0])
g=C('growth'); x=C('log_gdp0'); s=C('school_m'); dec=np.array([r['decade']=='1975-85' for r in R0],float); ONE=np.ones(len(g))
EX=[[],['log_life'],['log_life','invest'],['log_life','invest','gov','black_mkt','instability'],['log_life','invest','gov','black_mkt','instability','terms_trade','d']]
def model(ex):
    Z=np.column_stack([dec if e=='d' else C(e) for e in ex]) if ex else np.zeros((len(g),0)); k=np.linalg.lstsq(np.column_stack([ONE,x,s,Z]),g,rcond=None)[0]
    c=Z-Z.mean(0); return k[0]+Z.mean(0)@k[3:],k[1],k[2],g-c@k[3:]
MO=[model(e) for e in EX]; b0,a0=np.polyfit(x,g,1); SL=[m[1] for m in MO]; assert abs(b0-.24)<.01 and abs(SL[0]+.25)<.01 and abs(SL[-1]+2.88)<.01
def subsets(v):
    N=[n for n in R0[0] if n not in('country','decade','growth')]; o=[C(n) for n in N if n!=v]; out=[]
    for k in range(4096):
        Z=np.column_stack([ONE,C(v) if k==0 else V0]+[o[i] for i in range(12) if k>>i&1]) if k else np.column_stack([ONE,C(v)]); 
        if k==0: V0=Z[:,1]
        Q=np.linalg.inv(Z.T@Z); b=Q@(Z.T@g); e=g-Z@b; out.append((b[1],b[1]/np.sqrt(Q[1,1]*(e@e)/(len(g)-Z.shape[1]))))
    return np.array(out)
def P(lx,sc=None,gr=0): return np.array([(lx-7.7)*2.55+.2,0 if sc is None else (sc-2.05)*1.7,(gr-1.6)*.33])
minus=lambda q:q.replace('-','\u2212')
class Film(Base):
    def construct(self): self.flat(); self.run()
    def fo(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m
    def c0(self):
        W0=[r for r in csv.DictReader(open(D+'world.csv')) if r['country'] in('Ghana','Korea, Rep.')]; ser=lambda c:[(int(r['year']),float(r['gdpPercap'])) for r in W0 if r['country']==c]; X=lambda y:-5.2+(y-1952)/55*8.6; YY=lambda v:-2.7+np.log(v/450)/np.log(30000/450)*5.4
        ax=VGroup(Line([X(1952),-2.8,0],[X(2007),-2.8,0],color=G,stroke_width=3),Line([X(1952),-2.8,0],[X(1952),2.9,0],color=G,stroke_width=3)); tk=VGroup(*[T(t,28,G).move_to([X(y),-3.25,0]) for t,y in(('1952',1952),('1980',1980),('2007',2007))],*[T(t,28,G).move_to([X(1952)-.75,YY(v),0]) for t,v in(('$1,000',1000),('$5,000',5000),('$20,000',20000))]); cap=T("income per person",32,G).move_to([X(1952)+1.6,3.35,0])
        pg,pk=[[np.array([X(y),YY(v),0]) for y,v in ser(c)] for c in('Ghana','Korea, Rep.')]; self.play(Create(ax),FadeIn(tk),FadeIn(cap),run_time=.8)
        dg,dk=Dot(pg[0],radius=.12,color=R),Dot(pk[0],radius=.12,color=BL); lg=T("Ghana",36,R).move_to(pg[0]+np.array([1.1,-.32,0])); lk=T("South Korea",36,BL).move_to(pk[0]+np.array([1.5,1.75,0])); self.on('Ghana',-.2); self.play(FadeIn(dg,scale=2),FadeIn(lg),run_time=.6); self.on('South Korea'); self.play(FadeIn(dk,scale=2),FadeIn(lk),run_time=.6); self.on('almost equally'); self.play(Indicate(dg,scale_factor=1.6,color=R),Indicate(dk,scale_factor=1.6,color=BL),run_time=.9)
        cg,ck=[VMobject(color=c,stroke_width=7).set_points_as_corners(p) for c,p in((R,pg),(BL,pk))]; self.on('By two thousand',-.2); lg2=T("$1,328",36,R).next_to(pg[-1],RIGHT,buff=.25); lk2=T("$23,348",36,BL).next_to(pk[-1],RIGHT,buff=.25)
        self.play(Create(cg),Create(ck),MoveAlongPath(dg,cg),MoveAlongPath(dk,ck),run_time=2.4,rate_func=linear); self.play(FadeIn(lg2),FadeIn(lk2),run_time=.4)
        ar=DoubleArrow(pg[-1]+UP*.1,pk[-1]+DOWN*.1,buff=.1,color=Y,stroke_width=5); t=T("\u00d7 17.6",54,Y).next_to(ar,RIGHT,buff=.2); self.on('seventeen times',-.3); self.play(GrowFromCenter(ar),FadeIn(t),run_time=.7)
        q=T("the rule?",44).move_to([-1.2,1.3,0]); self.on('as a rule'); self.play(FadeIn(q),run_time=.5); self.end(); self.clear_all()
    def dot(self,p,c=BL,r=.07): return Dot(radius=r,color=c,fill_opacity=.85).move_to(p)
    def c1(self):
        self.set_camera_orientation(phi=90*DEGREES,theta=-90*DEGREES,zoom=1); xa=Line(P(5.75,None,-6),P(9.7,None,-6),color=G,stroke_width=3); za=Line(P(5.75,None,-6),P(5.75,None,10.5),color=G,stroke_width=3)
        lb=VGroup(*[T(f"${v:,}",28,G).move_to([P(np.log(v))[0],P(7,None,-6)[2]-.35,0]) for v in(500,1500,4000,12000)],*[T(minus(f"{v}%"),28,G).move_to([P(5.75)[0]-.55,P(7,None,v)[2],0]) for v in(-5,0,5,10)]); lx=T("income at the start",32).move_to([4.6,P(7,None,-6)[2]+.35,0]); lz=T("growth per year",32).move_to([P(5.75)[0]+1.35,3.45,0]); self.fix(lb,lx,lz)
        self.ds=VGroup(*[self.dot(P(a,None,b)).rotate(PI/2,RIGHT) for a,b in zip(x,g)]); self.play(Create(xa),Create(za),run_time=.6); o=np.random.default_rng(2).permutation(len(g)); self.on('one hundred',-.1); self.play(LaggedStart(*[FadeIn(self.ds[i],scale=2) for i in o],lag_ratio=.012),run_time=2.4)
        self.on('Across'); self.play(FadeIn(lx),FadeIn(lb[:4]),run_time=.5); self.on('Upwards'); self.play(FadeIn(lz),FadeIn(lb[4:]),run_time=.5)
        self.ln=Line(P(5.8,None,a0+b0*5.8),P(9.6,None,a0+b0*9.6),color=R,stroke_width=8); self.on('The line',-.1); self.play(Create(self.ln),run_time=1.2); sl=T("slope +0.24",40,R).move_to([4.7,3.2,0]); self.fix(sl); self.on('almost flat'); self.play(FadeIn(sl),run_time=.5); self.on('The poor do not'); self.play(Indicate(self.ln,color=Y,scale_factor=1.03),run_time=.9); self.end(); self.k=dict(ax=VGroup(xa,za),lb=lb,lx=lx,lz=lz,sl=sl)
    CAM=dict(phi=73*DEGREES,theta=-62*DEGREES,zoom=.7)
    def box(self):
        z=-6.; f=VGroup(*[Line(P(a,-.1,z),P(a,4.35,z),color=G,stroke_width=1.2) for a in np.linspace(5.75,9.65,7)],*[Line(P(5.75,q,z),P(9.65,q,z),color=G,stroke_width=1.2) for q in np.linspace(-.1,4.35,6)]); a=T("income",34).move_to(P(8.3,-.75,z-.4)); b=T("schooling",34,Y).move_to(P(10.45,2.5,z-.3)); self.fo(a,b); return f,a,b
    def c2(self):
        k=self.k; q=T("schooling is hidden",36,Y).move_to([3.9,2.55,0]); self.fix(q); self.on('and this picture',-.2); self.play(FadeIn(q),run_time=.4); self.on('Give schooling',-.35); nd=VGroup(*[self.dot(P(a,None,b)) for a,b in zip(x,g)]); f,a,b=self.box()
        self.play(*[FadeOut(k[n]) for n in('ax','lb','lx','lz','sl')],FadeOut(q),FadeOut(self.ln),run_time=.35); self.remove(self.ds,*self.ds); self.fo(*nd); self.add(*nd); self.ds=nd
        self.move_camera(**self.CAM,run_time=2.6,added_anims=[FadeIn(f),*[d.animate.move_to(P(u,v,w)) for d,u,v,w in zip(nd,x,s,g)]]); self.play(FadeIn(a),FadeIn(b),run_time=.4); self.begin_ambient_camera_rotation(rate=.015); self.end(); self.k=dict(f=f,a=a,b=b)
    def plane(self,m,op=.5):
        h=lambda u,v:m[0]+m[1]*u+m[2]*v; return Surface(lambda u,v:P(u,v,h(u,v)),u_range=[5.75,9.65],v_range=[-.1,4.35],resolution=(8,8),fill_opacity=op,checkerboard_colors=[BL,DB],stroke_width=.6,stroke_color=G)
    def pl(self,m,u,v): return P(u,v,m[0]+m[1]*u+m[2]*v+.12)
    def c3(self):
        m=MO[0]; pl=self.plane(m); self.on('a plane'); self.play(FadeIn(pl),run_time=1.2); e=Arrow(self.pl(m,9.65,-.1),self.pl(m,9.65,4.35),buff=0,color=Y,stroke_width=9); self.on('It climbs'); self.play(GrowArrow(e),run_time=1.2)
        i=Arrow(self.pl(m,5.75,-.1),self.pl(m,9.65,-.1),buff=0,color=R,stroke_width=9); self.on('along income'); self.play(GrowArrow(i),run_time=1.1); n=T(minus("slope along income  -0.25"),38,R).move_to([-3.4,3.35,0]); self.fix(n); self.on('slightly down'); self.play(FadeIn(n),run_time=.4)
        c=Line(self.pl(m,5.75,2),self.pl(m,9.65,2),color=W,stroke_width=8); self.on('with the same schooling',-.2); self.play(Create(c),run_time=1.0); d=Dot(radius=.16,color=W).move_to(self.pl(m,6.2,2)); self.fo(d); self.on('the richer one'); self.play(FadeIn(d),run_time=.2); self.play(d.animate.move_to(self.pl(m,9.4,2)),run_time=1.4); self.end(); self.k.update(pl=pl,e=e,i=i,n=n,c=c,d=d)
    def c4(self):
        k=self.k; self.play(FadeOut(k['n']),FadeOut(k['d']),FadeOut(k['e']),FadeOut(k['c']),run_time=.4); wd=['health','investment','policy','terms of trade']; L=VGroup(*[T(w,36,Y) for w in wd]).arrange(DOWN,buff=.2,aligned_edge=LEFT).move_to([4.9,2.5,0]); lab=T("slope along income",34,R).move_to([-4.3,3.4,0]); num=[T(minus(f"{v:+.2f}"),52,R).move_to([-4.3,2.75,0]) for v in SL]; self.fix(*L,lab,*num); self.play(FadeIn(lab),FadeIn(num[0]),run_time=.3)
        for j,w in enumerate(wd,1):
            self.on(w,-.1); m=MO[j]; self.play(FadeIn(L[j-1]),FadeOut(num[j-1],run_time=.2),FadeIn(num[j]),Transform(k['pl'],self.plane(m)),Transform(k['i'],Arrow(self.pl(m,5.75,-.1),self.pl(m,9.65,-.1),buff=0,color=R,stroke_width=9)),*[d.animate.move_to(P(u,v,q)) for d,u,v,q in zip(self.ds,x,s,m[3])],run_time=.75)
        z=T("+0.24",44,G).move_to([-5.7,2.75,0]); a=Arrow([-4.78,2.75,0],[-4.08,2.75,0],buff=0,color=G); z2=T(minus("-2.88"),44,R).move_to([-3.1,2.75,0]); self.fix(z,a,z2); self.on('began just above',-.3); self.play(FadeOut(num[-1]),run_time=.25); self.play(FadeIn(z),run_time=.4); self.on('almost minus three',-.2); self.play(GrowArrow(a),FadeIn(z2),run_time=.6); self.end(); self.stop_ambient_camera_rotation(); self.clear_all()
    def c5(self):
        self.flat(); 
        def panel(x0,ys,lines,c):
            X=lambda u:x0+(u-7.7)*1.35; Z=lambda v:-.35+(v-1.6)*.24; ax=VGroup(Line([X(5.75),Z(-6),0],[X(9.65),Z(-6),0],color=G,stroke_width=3),Line([X(5.75),Z(-6),0],[X(5.75),Z(10),0],color=G,stroke_width=3)); d=VGroup(*[Dot([X(u),Z(v),0],radius=.045,color=BL,fill_opacity=.45) for u,v in zip(x,ys)]); l=VGroup(*[Line([X(p),Z(f(p)),0],[X(q),Z(f(q)),0],color=c,stroke_width=7) for f,p,q in lines]); return ax,d,l
        A=panel(-3.5,g,[(lambda u:a0+b0*u,5.8,9.6)],R); m=MO[-1]; f=lambda sc:(lambda u:m[0]+m[1]*u+m[2]*sc); B=panel(3.5,m[3],[(f(.5),6.0,8.4),(f(1.5),6.8,9.3),(f(3.),8.0,9.55)],Y)
        ta=T("all countries",38).move_to([-3.5,2.6,0]); tb=T("same schooling, health, policy",36,W,6.0).move_to([3.5,2.6,0]); inc=VGroup(T("income",28,G).move_to([-3.5,-2.6,0]),T("income",28,G).move_to([3.5,-2.6,0])); self.play(*[FadeIn(q) for q in(A[0],A[1],B[0],B[1],inc)],run_time=.6)
        self.on('Both are',-.1); self.play(Create(A[2]),*[Create(l) for l in B[2]],run_time=1.0); self.on('The line asks'); self.play(FadeIn(ta),B[1].animate.set_opacity(.12),run_time=.6); self.play(A[2].animate(rate_func=there_and_back).set_stroke(width=14),run_time=1.0)
        self.on('The plane asks'); self.play(B[1].animate.set_opacity(.45),A[1].animate.set_opacity(.12),run_time=.6); self.play(LaggedStart(*[l.animate(rate_func=there_and_back).set_stroke(width=14) for l in B[2]],lag_ratio=.3),run_time=1.6); self.on('that have the same',-.1); self.play(FadeIn(tb),run_time=.5)
        n=T("Catch up? No.",50,R).move_to([-3.5,-3.3,0]); y=T("Catch up? Yes.",50,Y).move_to([3.5,-3.3,0]); self.on('The first answer'); self.play(FadeIn(n,scale=1.2),run_time=.5); self.on('The second'); self.play(FadeIn(y,scale=1.2),run_time=.5); self.end(); self.clear_all()
    def c6(self):
        V=[subsets('log_gdp0'),subsets('school_f')]; 
        def hist(x0,H,lo,hi,n=34,lim=2.9):
            e=np.linspace(lo,hi,n+1); w=5.6/n; X=lambda v:x0-2.8+(v-lo)/(hi-lo)*5.6; cat=[H[H[:,1]<-1.96,0],H[abs(H[:,1])<=1.96,0],H[H[:,1]>1.96,0]]; h=[np.histogram(q,e)[0] for q in cat]; S=4.1/np.max(sum(h)); B=[VGroup() for _ in cat]
            for i in range(n):
                y=-2.2
                for j,c in enumerate((R,G,GR)):
                    if h[j][i]: r=Rectangle(width=w*.94,height=h[j][i]*S,fill_color=c,fill_opacity=.9,stroke_width=0).move_to([X((e[i]+e[i+1])/2),y,0],aligned_edge=DOWN); B[j].add(r); y+=h[j][i]*S
            return B,VGroup(Line([x0-2.8,-2.2,0],[x0+2.8,-2.2,0],color=G,stroke_width=3),DashedLine([X(0),-2.2,0],[X(0),2.2,0],color=W),T("0",30).move_to([X(0),-2.55,0]))
        print('neg',(V[0][:,0]<0).mean(),'sig',[(V[1][:,1]<-1.96).mean(),(V[1][:,1]>1.96).mean()],V[0][:,0].min(),V[0][:,0].max(),V[1][:,0].min(),V[1][:,0].max())
        A,aa=hist(-3.4,V[0],V[0][:,0].min()-.05,V[0][:,0].max()+.3); B,ba=hist(3.4,V[1],V[1][:,0].min()-.05,V[1][:,0].max()+.05); ta=T("slope along income",36).move_to([-3.4,2.75,0]); tb=T("slope along female schooling",36).move_to([3.4,2.75,0]); n=Integer(0,font_size=48,color=W).move_to([-.6,3.4,0]); nl=T("planes each",34).next_to(n,RIGHT,buff=.6)
        v13=T("13 candidate variables",42,Y).move_to([0,.3,0]); self.on('thirteen'); self.play(FadeIn(v13),run_time=.5); self.on('thousands of planes'); self.play(FadeOut(v13),FadeIn(aa),FadeIn(ba),FadeIn(n),FadeIn(nl),run_time=.5); q=ValueTracker(0); n.add_updater(lambda m:m.set_value(int(q.get_value())).move_to([-.75,3.4,0]))
        allb=VGroup(*A,*B); tg=allb.copy(); self.on('Fit them all',-.1); allb.stretch(.01,1,about_edge=DOWN); self.add(allb); self.play(Transform(allb,tg),q.animate.set_value(4096),run_time=2.0); n.clear_updaters()
        self.on('The slope along income'); self.play(FadeIn(ta),run_time=.4); self.on('nearly every',-.2); pt=T("below zero in 99%",36,R).move_to([-3.4,-3.2,0]); self.play(FadeIn(pt),run_time=.5)
        self.on('The slope along female'); self.play(FadeIn(tb),run_time=.4); self.on('significant',-.2); l=T("29% negative",34,R).move_to([1.9,-3.2,0]); r=T("10% positive",34,GR).move_to([5.0,-3.2,0]); self.play(FadeIn(l),run_time=.5); self.on('either sign',-.3); self.play(FadeIn(r),run_time=.5); self.end(); self.clear_all()
    def c7(self):
        self.set_camera_orientation(**self.CAM); f,a,b=self.box(); m0=(a0,b0,0,g); pl=self.plane(m0,.55); ds=VGroup(*[self.dot(P(u,v,w)) for u,v,w in zip(x,s,g)]); self.fo(*ds); self.play(FadeIn(f),FadeIn(a),FadeIn(b),FadeIn(pl),*[FadeIn(d) for d in ds],run_time=.6)
        l0=T("no controls",38,G).move_to([4.6,3.2,0]); l1=T("all controls",38,Y).move_to([4.6,3.2,0]); t=T("A new list, a new question.",44,W).move_to([-2.7,3.3,0]); self.fix(l0,l1,t); self.play(FadeIn(l0),run_time=.3); self.on('Change the list',-.7); m=MO[-1]
        self.play(FadeOut(l0,run_time=.3),FadeIn(l1),Transform(pl,self.plane(m,.55)),*[d.animate.move_to(P(u,v,w)) for d,u,v,w in zip(ds,x,s,m[3])],run_time=1.6); self.on('changed the question',-.2); self.play(FadeIn(t),run_time=.6); self.end(); self.wait(1.2)
