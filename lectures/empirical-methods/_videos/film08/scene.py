from film import *
import csv, functools
MI="\u2212"
D=list(csv.DictReader(open('/home/claude/w/lectures/empirical-methods/08-regression-discontinuity/data/senate.csv')))
num=lambda s: float(s) if s not in('NA','') else np.nan
C={k:np.array([num(r[k]) for r in D]) for k in('margin','next_vote','before','pres')}
ok=~np.isnan(C['next_vote']); XM,YV=C['margin'][ok],C['next_vote'][ok]
def ols(s):
    i=(abs(XM)<=15)&((XM>=0)==s); b=np.polyfit(XM[i],YV[i],1); return b[1],b[0]
AL,BLs=ols(False); AR,BRs=ols(True)
@functools.lru_cache(None)
def fit(col,m0,p0,side):
    y=C[col]; i=~np.isnan(y)&~np.isnan(C['pres'])&((C['margin']>=0)==side); m,p,y=C['margin'][i],C['pres'][i],y[i]
    w=np.sqrt(np.maximum(0,1-abs(m-m0)/18)*np.exp(-((p-p0)/8)**2/2)); A=np.c_[np.ones(len(m)),m-m0,p-p0]
    return np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0][0]
F=lambda col,m,p,s:fit(col,round(float(m),4),round(float(p),4),s)
# 3D coordinates
P3=lambda m,p,v:np.array([m/24*3.3,(p-47)/17*2.5,(v-32)/36*4.6-2.5])
def sheet(col,side):
    a=(0,24) if side else (-24,0)
    return Surface(lambda u,v:P3(u,v,F(col,u,v,side)),u_range=a,v_range=[30,64],resolution=(10,12),fill_opacity=.8,checkerboard_colors=[Y,"#D9B92E"] if side else [BL,DB],stroke_width=.4,stroke_color=G)
def cliff(col):
    ps=np.linspace(30,64,13); g=VGroup()
    for a,b in zip(ps[:-1],ps[1:]):
        g.add(Polygon(P3(0,a,F(col,0,a,False)),P3(0,b,F(col,0,b,False)),P3(0,b,F(col,0,b,True)),P3(0,a,F(col,0,a,True)),fill_color=R,fill_opacity=.95,stroke_color=R,stroke_width=1))
    return g
# flat coordinates: wide view and close view
WX=lambda m:m/60*5.6; WY=lambda v:-2.75+(v-15)/75*5.6
CX=lambda m:m/15*5.0-.6; CY=lambda v:-2.75+(v-30)/40*5.6
class Film(Base):
    def construct(self): self.flat(); self.run()
    def L3(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    def c0(self):
        t=T("United States Senate, 1914 to 2010",40).move_to(UP*3.4); self.at(.1); self.play(FadeIn(t),run_time=.5)
        s=.062; y0=-2.3; base=Line([-3.6,y0,0],[2.2,y0,0],color=G,stroke_width=3); cap=T("Democratic vote at the next election, per cent",30,G).move_to([-.4,-3.3,0])
        self.on('to hold a seat'); self.play(Create(base),FadeIn(cap),run_time=.7)
        def bar(x,v,c,n,l):
            b=Rectangle(width=1.6,height=v*s,fill_color=c,fill_opacity=.92,stroke_width=0).move_to([x,y0,0],aligned_edge=DOWN); return b,T(n,34,c).move_to([x,y0-.38,0]),T(l,40,c).next_to(b,UP,buff=.12)
        a=bar(-2.1,62.6,Y,"won the seat","62.6"); b=bar(.9,40.9,BL,"lost the seat","40.9")
        self.on('After a Democrat won'); self.play(FadeIn(a[1]),run_time=.4); self.on("the party's next"); self.play(GrowFromEdge(a[0],DOWN),run_time=1.5); self.on('about sixty three'); self.play(FadeIn(a[2]),run_time=.4)
        self.on('After a Democrat lost'); self.play(FadeIn(b[1]),run_time=.3); self.play(GrowFromEdge(b[0],DOWN),run_time=.9); self.on('forty one'); self.play(FadeIn(b[2]),run_time=.3)
        ya,yb=y0+62.6*s,y0+40.9*s; g=DashedLine([-1.3,ya,0],[2.5,ya,0],color=G,stroke_width=2.5); d=DoubleArrow([2.3,ya,0],[2.3,yb,0],buff=0,color=R,stroke_width=6,tip_length=.2); l=T("22 points?",48,R).next_to(d,RIGHT,buff=.25)
        self.on('Is the seat'); self.play(Create(g),GrowArrow(d),run_time=.6); self.play(FadeIn(l),run_time=.4); self.at(self.dur[0]+.1); self.clear_all(.35)
    def c1(self):
        i=(YV>15)&(YV<90)&(abs(XM)<=60); self.m,self.v=XM[i],YV[i]
        self.dots=[Dot([WX(m),WY(v),0],radius=.036,color="#A0A0A0") for m,v in zip(self.m,self.v)]
        o=np.argsort(np.random.default_rng(1).random(len(self.dots))); gr=[VGroup(*[self.dots[j] for j in k]) for k in np.array_split(o,8)]
        ax=Line([-5.9,WY(15),0],[5.9,WY(15),0],color=G,stroke_width=3); tk=VGroup(*[T(s,28,G).move_to([WX(m),WY(15)-.32,0]) for m,s in((-40,MI+"40"),(-20,MI+"20"),(0,"0"),(20,"20"),(40,"40"))])
        xl=T("Democratic margin of victory, points",30).move_to([0,-3.55,0]); yl=T("next vote, %",30).move_to([-5.9,3.3,0],aligned_edge=LEFT); ya=VGroup(*[T(str(v),28,G).move_to([-6.25,WY(v),0]) for v in(25,50,75)])
        z=DashedLine([0,WY(15),0],[0,WY(90),0],color=W,stroke_width=3)
        self.at(.02); self.play(LaggedStart(*[FadeIn(g) for g in gr],lag_ratio=.25),run_time=1.4)
        self.on('From left'); self.play(Create(ax),FadeIn(tk),run_time=.8); self.play(FadeIn(xl),run_time=.5)
        self.on('The height'); self.play(FadeIn(yl),FadeIn(ya),run_time=.6)
        q=min(range(len(self.dots)),key=lambda j:abs(self.m[j]-18)+abs(self.v[j]-66)); e=Dot(self.dots[q].get_center(),radius=.11,color=W); h=DashedLine([-5.6,WY(self.v[q]),0],e.get_center(),color=W,stroke_width=2.5)
        vv=DashedLine([WX(self.m[q]),WY(15),0],e.get_center(),color=W,stroke_width=2.5); self.play(FadeIn(e),Create(vv),run_time=.6); self.play(Create(h),run_time=.6)
        rt=VGroup(*[d for d,m in zip(self.dots,self.m) if m>=0]); lf=VGroup(*[d for d,m in zip(self.dots,self.m) if m<0])
        lr=T("holds the seat",34,Y).move_to([3.6,3.3,0]); ll=T("does not",34,BL).move_to([-1.6,3.3,0])
        self.on('To the right'); self.play(FadeOut(e),FadeOut(h),FadeOut(vv),Create(z),rt.animate.set_color(Y).set_opacity(.75),FadeIn(lr),run_time=.9)
        self.on('To the left'); self.play(lf.animate.set_color(BL).set_opacity(.75),FadeIn(ll),run_time=.7)
        self.fl=dict(ax=ax,tk=tk,xl=xl,yl=yl,ya=ya,z=z,lr=lr,ll=ll,rt=rt,lf=lf)
    def c2(self):
        f=self.fl; bn=VGroup()
        for a in range(-60,60,10):
            i=(XM>=a)&(XM<a+10)
            if i.sum()>4: bn.add(Dot([WX(a+5),WY(YV[i].mean()),0],radius=.13,color=W))
        ln=VMobject(color=W,stroke_width=4).set_points_as_corners([d.get_center() for d in bn])
        self.at(.1); self.play(f['rt'].animate.set_opacity(.35),f['lf'].animate.set_opacity(.35),run_time=.3); self.play(LaggedStart(*[FadeIn(d,scale=1.8) for d in bn],lag_ratio=.3),Create(ln),run_time=1.9)
        r=lambda a,b,c:Rectangle(width=WX(b)-WX(a),height=5.6,stroke_color=c,stroke_width=4,fill_color=c,fill_opacity=.12).move_to([(WX(a)+WX(b))/2,WY(52.5),0])
        r1,r2=r(-60,-35,BL),r(35,60,Y); self.on('Far from'); self.play(FadeIn(r1),FadeIn(r2),FadeOut(f['ll']),FadeOut(f['lr']),run_time=.6)
        t=T("different states",40,R).move_to([1.6,3.3,0]); self.on('we compare'); self.play(FadeIn(t),run_time=.5); self.play(r1.animate.set_fill(opacity=.3),r2.animate.set_fill(opacity=.3),run_time=.5)
        self.b2=[bn,ln,r1,r2,t]
    def close(self,op=.55):
        """dots, axis and labels of the close view"""
        i=(abs(XM)<=15)&(YV>30)&(YV<70); self.cm,self.cv=XM[i],YV[i]
        ds=[Dot([CX(m),CY(v),0],radius=.05,color=Y if m>=0 else BL,fill_opacity=op) for m,v in zip(self.cm,self.cv)]
        ax=Line([CX(-15.5),CY(30),0],[CX(15.5),CY(30),0],color=G,stroke_width=3); tk=VGroup(*[T(s,28,G).move_to([CX(m),CY(30)-.32,0]) for m,s in((-15,MI+"15"),(-10,MI+"10"),(-5,MI+"5"),(0,"0"),(5,"5"),(10,"10"),(15,"15"))])
        z=DashedLine([CX(0),CY(30),0],[CX(0),CY(70),0],color=W,stroke_width=3); ya=VGroup(*[T(str(v),28,G).move_to([CX(-15.5)-.4,CY(v),0]) for v in(40,50,60)])
        return ds,ax,tk,z,ya
    def c3(self):
        f=self.fl; ds,ax,tk,z,ya=self.close()
        near=[j for j,(m,v) in enumerate(zip(self.m,self.v)) if abs(m)<=15 and 30<v<70]; far=VGroup(*[d for j,d in enumerate(self.dots) if j not in set(near)])
        nd=VGroup(*[self.dots[j] for j in near]); tg=VGroup(*ds)
        self.at(.1); self.play(*[FadeOut(m) for m in self.b2],FadeOut(far),FadeOut(f['tk']),FadeOut(f['ya']),run_time=.4)
        self.play(Transform(nd,tg),Transform(f['ax'],ax),Transform(f['z'],z),run_time=1.1); self.play(FadeIn(tk),FadeIn(ya),run_time=.25)
        y=CY(66); a=Dot([CX(.5),y,0],radius=.17,color=Y); 
        def hop(d,to,c): return d.animate(path_arc=PI*.8 if to<0 else -PI*.8).move_to([CX(to),y,0]).set_color(c)
        self.on('A race won',.2); self.play(FadeIn(a,scale=2),run_time=.4); self.on('could easily'); self.play(hop(a,-.5,BL),run_time=.7); self.on('lost by half'); self.play(hop(a,.5,Y),run_time=.6)
        self.play(hop(a,-.5,BL),run_time=.5)
        st=Rectangle(width=CX(2)-CX(-2),height=5.6,stroke_width=0,fill_color=W,fill_opacity=.16).move_to([CX(0),CY(50),0]); lk=T("luck",44,W).move_to([CX(0)+1.5,3.4,0])
        self.on('Close to zero'); self.play(FadeOut(a),FadeIn(st),FadeIn(lk),nd.animate.set_opacity(.3),run_time=.5)
        nr=VGroup(*[Dot([CX(m),CY(v),0],radius=.09,color=Y if m>=0 else BL) for m,v in zip(self.cm,self.cv) if abs(m)<2]); self.play(FadeIn(nr),run_time=.35)
        al=T("alike",44,W).move_to([CX(0)+1.5,3.4,0]); self.on('and the two sides'); self.play(FadeOut(lk),FadeIn(al),nr.animate.set_color(W),run_time=.9)
        self.cl=dict(nd=nd,ax=f['ax'],tk=tk,z=f['z'],ya=ya); self.x=[st,al,nr]
    def lines(self):
        l1=Line([CX(-15),CY(AL-15*BLs),0],[CX(0),CY(AL),0],color=BL,stroke_width=9); l2=Line([CX(0),CY(AR),0],[CX(15),CY(AR+15*BRs),0],color=Y,stroke_width=9)
        st=Line([CX(0),CY(AL),0],[CX(0),CY(AR),0],color=R,stroke_width=16); return l1,l2,st
    def c4(self):
        l1,l2,st=self.lines(); nd=self.cl['nd']
        self.at(.1); self.play(*[FadeOut(m) for m in self.x],run_time=.4)
        self.on('a line on each'); self.play(Create(l1),run_time=.8); self.play(Create(l2),run_time=.8)
        self.on('At zero'); c=Circle(radius=.85,color=W,stroke_width=4).move_to([CX(0),CY((AL+AR)/2),0]); self.play(Create(c),run_time=.6)
        self.on('The step'); self.play(Create(st),run_time=.5); t=T("7 points",46,R).move_to([CX(0)-1.75,CY(56),0]); self.play(FadeIn(t),FadeOut(c),run_time=.35)
        k=CY(1)-CY(0); y0=CY(38); b1=Rectangle(width=.5,height=21.7*k,fill_color=G,fill_opacity=.9,stroke_width=0).move_to([5.35,y0,0],aligned_edge=DOWN); b2=Rectangle(width=.5,height=(AR-AL)*k,fill_color=R,fill_opacity=1,stroke_width=0).move_to([6.05,y0,0],aligned_edge=DOWN)
        n1,n2=T("22",36,"#BBBBBB").next_to(b1,UP,buff=.12),T("7",36,R).next_to(b2,UP,buff=.12)
        self.on('about a third'); self.play(GrowFromEdge(b1,DOWN),FadeIn(n1),run_time=.5); self.play(GrowFromEdge(b2,DOWN),FadeIn(n2),run_time=.5); self.at(self.dur[4]+.1); self.clear_all(.35)
    def c5(self):
        self.set_camera_orientation(phi=88*DEGREES,theta=-90*DEGREES,zoom=.95,focal_distance=60); p0=46
        def cut(side): return VMobject(color=Y if side else BL,stroke_width=8).set_points_smoothly([P3(m,p0,F('next_vote',m,p0,side)) for m in(np.linspace(0,24,9) if side else np.linspace(-24,0,9))])
        c1,c2=cut(False),cut(True); s0=Line(P3(0,p0,F('next_vote',0,p0,False)),P3(0,p0,F('next_vote',0,p0,True)),color=R,stroke_width=12)
        z0=32; fl=VGroup(*[Line(P3(m,30,z0),P3(m,64,z0),color="#666666",stroke_width=1.5) for m in(-24,-12,0,12,24)],*[Line(P3(-24,p,z0),P3(24,p,z0),color="#666666",stroke_width=1.5) for p in(30,38.5,47,55.5,64)])
        self.at(.02); self.play(Create(c1),Create(c2),Create(s0),FadeIn(fl),run_time=.6)
        self.move_camera(phi=66*DEGREES,theta=-114*DEGREES,run_time=1.9)
        lx=T("margin",32).move_to(P3(12,30,z0)+[0,-.55,-.1]); ly=VGroup(T("vote for",32),T("president",32)).arrange(DOWN,buff=.12).move_to(P3(-24,47,z0)+[-1.45,0,-.25]); self.L3(lx,ly); self.play(FadeIn(lx),FadeIn(ly),run_time=.4)
        ar=Arrow(P3(-24,30,z0)+[-.35,0,0],P3(-24,64,z0)+[-.35,0,0],buff=0,color=W,stroke_width=5); self.play(GrowArrow(ar),run_time=.4)
        s1,s2,w=sheet('next_vote',False),sheet('next_vote',True),cliff('next_vote')
        self.on('The lines become'); self.play(Create(s1),Create(s2),run_time=1.6,rate_func=linear)
        self.on('and the step'); self.play(FadeOut(c1),FadeOut(c2),FadeOut(s0),LaggedStart(*[FadeIn(q) for q in w],lag_ratio=.15),run_time=1.2)
        lab=self.fix(T("vote six years later",38).move_to([0,3.5,0])); self.play(FadeIn(lab),run_time=.3)
        pv=ValueTracker(30); mk=always_redraw(lambda:Line(P3(0,pv.get_value(),F('next_vote',0,pv.get_value(),False)),P3(0,pv.get_value(),F('next_vote',0,pv.get_value(),True)),color=W,stroke_width=12))
        self.on('It runs'); self.add(mk); self.play(pv.animate.set_value(64),run_time=1.7,rate_func=linear); self.remove(mk)
        self.begin_ambient_camera_rotation(rate=.012); self.s=(s1,s2,w); self.lab=lab; self.l3=(lx,ly)
    def c6(self):
        s1,s2,w=self.s; n=self.fix(T("vote six years before",38,W).move_to([0,3.5,0]))
        self.on('Keep the same'); self.play(*[Indicate(l,color=W) for l in self.l3],run_time=.8)
        self.on('but show',-.1); self.play(FadeOut(self.lab),run_time=.3); self.play(FadeIn(n),run_time=.3)
        self.play(Transform(s1,sheet('before',False)),Transform(s2,sheet('before',True)),Transform(w,cliff('before')),run_time=2.0)
        t=self.fix(T("today's victory cannot reach it",32,G).move_to([0,2.95,0])); self.on("Today's victory"); self.play(FadeIn(t),run_time=.5)
        self.on('and the cliff',-.35); self.play(FadeOut(t),run_time=.25); e=self.fix(T("step: from "+MI+"3 to +2 points",40,R).move_to([0,2.95,0])); self.play(FadeIn(e),Indicate(w,color=W,scale_factor=1.03),run_time=.9)
        self.at(self.dur[6]+.1); self.stop_ambient_camera_rotation(); self.clear_all(.35)
    def c7(self):
        self.flat(); ds,ax,tk,z,ya=self.close(.45); l1,l2,st=self.lines(); g=VGroup(*ds)
        self.at(.02); self.play(FadeIn(g),*[FadeIn(m) for m in(ax,tk,z,ya,l1,l2,st)],run_time=.6)
        s=Rectangle(width=CX(3)-CX(-3),height=5.6,stroke_width=0,fill_color=W,fill_opacity=.16).move_to([CX(0),CY(50),0]); a=T("close races",36).move_to([CX(0),3.4,0]); self.play(FadeIn(s),FadeIn(a),run_time=.5)
        cv=VGroup(*[Rectangle(width=CX(15.5)-CX(3),height=5.75,stroke_width=0,fill_color=BG,fill_opacity=.72).move_to([CX(9.25)*k+(1-k)*CX(-9.25),CY(50.3),0]) for k in(0,1)]); q=VGroup(*[T("?",60,G).move_to([CX(k*9.2),CY(50),0]) for k in(-1,1)])
        self.on('and safe seats'); self.play(FadeIn(cv),FadeIn(q),run_time=.7)
        t=T("The jump is the effect.",44,R).move_to([CX(0)+.0,-3.55,0]); self.on('the jump is'); self.play(FadeOut(tk),FadeIn(t),st.animate.set_stroke(width=26),run_time=.6); self.play(st.animate.set_stroke(width=16),run_time=.5)
        self.at(self.dur[7]+1.2); self.clear_all(.6)
