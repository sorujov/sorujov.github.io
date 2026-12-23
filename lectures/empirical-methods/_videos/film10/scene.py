from film import *
import csv
D='/home/claude/w/lectures/empirical-methods/10-event-studies/data/'
rows=list(csv.DictReader(open(D+'alphabet_2015.csv')))
date=[r['date'] for r in rows]; gg=np.array([float(r['goog']) for r in rows])*100; mk=np.array([float(r['sp500']) for r in rows])*100
E0=date.index('2015-08-11'); J=date.index('2015-07-17'); EST=[i for i in range(59) if i!=J]
b,a=np.polyfit(mk[EST],gg[EST],1); AR=gg-a-b*mk; SG=np.sqrt(np.sum(AR[EST]**2)/(len(EST)-2)); XE=mk[E0]; ZE=a+b*XE
def placebo():
    R=list(csv.DictReader(open(D+'banks_2013_2018.csv'))); m=np.array([float(r['market']) for r in R]); y=np.array([float(r['GOOG']) if r['GOOG'] not in('NA','') else np.nan for r in R])
    s=int(np.where(~np.isnan(y))[0][0])+70; o=[]; k=None
    for e in range(s,len(y)):
        if R[e]['date']=='2015-08-11': k=e-s
        q=slice(e-70,e-10); B,A=np.polyfit(m[q],y[q],1); o.append(100*(y[e]-A-B*m[e]))
    return np.array(o),k
PL,KE=placebo(); assert len(PL)==904 and (abs(PL)>=PL[KE]).sum()==7
UX=2.3
class Film(Base):
    def construct(self): self.solid(); self.run()
    def P(self,x,z,y=0,u=.74,z0=-1.7): return np.array([x*UX+.55,y,z0+z*u])
    def front(self): self.stop_ambient_camera_rotation(); self.set_camera_orientation(phi=90*DEGREES,theta=-90*DEGREES,zoom=1)
    def dot(self,x,z,c=BL,r=.075,op=1,**k): return Dot(radius=r,color=c,fill_opacity=op).rotate(PI/2,RIGHT).move_to(self.P(x,z,**k))
    # ------------------------------------------------ 0
    def c0(self):
        self.flat(); y0=-1.9; u=.95; ks=list(range(E0-6,E0+1)); X=lambda j:-4.4+j*1.5
        base=Line([-6,y0,0],[6,y0,0],color=G,stroke_width=3); bars=VGroup(); labs=VGroup()
        for j,k in enumerate(ks):
            h=gg[k]*u; r=Rectangle(width=.75,height=max(abs(h),.02),stroke_width=0,fill_opacity=.9,fill_color=Y if k==E0 else G)
            r.move_to([X(j),y0,0],aligned_edge=DOWN if h>=0 else UP); bars.add(r); labs.add(T(str(int(date[k][-2:])),28,Y if k==E0 else G).move_to([X(j),y0-1.5,0]))
        mo=T("August 2015",30,G).move_to([5.0,3.3,0]).set_opacity(0); sub=T("Google, daily return, August 2015",30,G).move_to([-3.6,3.3,0])
        self.play(Create(base),FadeIn(sub),FadeIn(mo),run_time=.6)
        self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(r,DOWN if gg[k]>=0 else UP),FadeIn(l)) for r,l,k in zip(bars[:-1],labs[:-1],ks)],lag_ratio=.3),run_time=2.6)
        n1=T("Google",54).move_to([-1.9,1.6,0]); ar=Arrow([-.7,1.6,0],[.5,1.6,0],buff=0,color=G); n2=T("Alphabet",54,Y).move_to([1.95,1.6,0])
        self.on('Google announced'); self.play(FadeIn(n1),run_time=.4)
        self.on('Alphabet'); self.play(GrowArrow(ar),FadeIn(n2,shift=RIGHT*.2),run_time=.6)
        self.on('The next day'); self.play(FadeOut(n1),FadeOut(ar),FadeOut(n2),FadeIn(labs[-1]),run_time=.4)
        self.on('its shares rose'); self.play(GrowFromEdge(bars[-1],DOWN),run_time=1.0)
        v=T("+4.3%",48,Y).next_to(bars[-1],UP,buff=.15); self.on('four point three'); self.play(FadeIn(v,scale=1.3),run_time=.5)
        br=Brace(bars[-1],LEFT,color=W); q=T("the announcement?",44).next_to(br,LEFT,buff=.25).set_y(1.35)
        self.on('How much'); self.play(GrowFromCenter(br),run_time=.6); self.on('the announcement?'); self.play(FadeIn(q),run_time=.5)
        self.end(); self.clear_all()
    # ------------------------------------------------ stage, seen from the front
    def stage(self):
        P=self.P; xa=Line(P(-2.4,0),P(1.95,0),color=G,stroke_width=2.5); za=Line(P(0,-3.1),P(0,6.6),color=G,stroke_width=2.5)
        tk=VGroup(); lb=[]
        for v in (-2,-1,1): tk.add(Line(P(v,-.12),P(v,.12),color=G)); lb.append(T(f"{v}%".replace('-','\u2212'),28,G).move_to([P(v,0)[0],P(0,0)[2]-.38,0]))
        for v in (-2,2,4,6): tk.add(Line(P(-.04,v),P(.04,v),color=G)); lb.append(T(f"{v}%".replace('-','\u2212'),28,G).move_to([P(0,0)[0]+.55,P(0,v)[2],0]))
        lx=T("market",32,W).move_to([P(1.95,0)[0]+.75,P(0,0)[2],0]); lz=T("Google",32,W).move_to([P(0,0)[0]+1.0,3.5,0])
        L=VGroup(*lb,lx,lz); self.fix(L); return VGroup(xa,za,tk),L
    def line(self): return Line(self.P(-2.25,a-2.25*b),self.P(1.85,a+1.85*b),color=BL,stroke_width=5)
    def c1(self):
        self.front(); P=self.P; self.ax,self.lb=self.stage(); self.dots=VGroup(*[self.dot(mk[i],gg[i],op=.75) for i in EST])
        self.on('Shares move',0); self.play(Create(self.ax),run_time=1.6)
        w=self.dot(0,0,W,.11); self.add(w); rg=np.random.default_rng(4)
        for q in range(3):
            i=EST[rg.integers(40)]; self.play(w.animate.move_to(P(mk[i],gg[i])),run_time=.42)
        self.on('Take each',0); self.play(FadeOut(w),run_time=.4)
        self.on('Across'); self.play(FadeIn(self.lb[-2]),FadeIn(self.lb[:3]),run_time=.5)
        self.on('Upwards'); self.play(FadeIn(self.lb[-1]),FadeIn(self.lb[3:-2]),run_time=.5)
        self.play(LaggedStart(*[FadeIn(d,shift=IN*.5) for d in self.dots],lag_ratio=.04),run_time=1.5)
        self.ln=self.line(); self.on('follow a line',-.4); self.play(Create(self.ln),run_time=1.1)
        x0=.4; z0=a+b*x0; s1=Line(P(x0,z0),P(x0+1,z0),color=Y,stroke_width=5); s2=Line(P(x0+1,z0),P(x0+1,z0+b),color=Y,stroke_width=5)
        t1=T("1%",34,Y).move_to([P(x0+.5,0)[0],P(0,z0)[2]-.32,0]); t2=T("1.4%",34,Y).move_to([P(x0+1,0)[0]+.62,P(0,z0+b/2)[2],0]); self.fix(t1,t2)
        self.on('one percent of'); self.play(Create(s1),FadeIn(t1),FadeOut(self.lb[2]),run_time=.8); self.on('Google moves'); self.play(Create(s2),FadeIn(t2),run_time=.8)
        self.end(); self.play(FadeOut(s1),FadeOut(s2),FadeOut(t1),FadeOut(t2),self.dots.animate.set_opacity(.4),run_time=.4)
    def c2(self):
        P=self.P; hd=T("Tuesday, 11 August",38,W).move_to([-4.3,3.4,0]); self.fix(hd); self.play(FadeIn(hd),run_time=.4)
        m=self.dot(0,0,W,.1); self.add(m); self.on('the market fell'); self.play(m.animate.move_to(P(XE,0)),run_time=1.2)
        lm=T("\u22121.0%",32,W).move_to([P(XE,0)[0]-.2,P(0,0)[2]+.38,0]); self.fix(lm); self.play(FadeOut(self.lb[1]),FadeIn(lm),run_time=.4)
        v=DashedLine(P(XE,0),P(XE,ZE),color=W); h=self.dot(XE,ZE,Y,.13); h.set_fill(BG,1).set_stroke(Y,5)
        self.on('the line expected'); self.play(Create(v),run_time=.6); self.play(FadeIn(h,scale=2),run_time=.4)
        t=T("expected \u22121.3%",36,Y).move_to([-3.72,P(0,ZE)[2]+.08,0]); self.fix(t); self.on('one point three'); self.play(FadeIn(t),run_time=.4)
        c=T("never observed",36,G).move_to([-4.3,2.75,0]); self.fix(c); self.on('Nobody ever'); self.play(FadeIn(c),Indicate(h,color=Y,scale_factor=1.5),run_time=.9)
        t2=T("the counterfactual",40,Y).move_to([-4.3,2.75,0]); self.fix(t2); self.on('the counterfactual'); self.play(FadeOut(c),run_time=.2); self.play(FadeIn(t2),run_time=.4)
        self.k=dict(hd=hd,m=m,lm=lm,v=v,h=h,t=t,t2=t2); self.end()
    def c3(self):
        P=self.P; k=self.k; self.play(FadeOut(k['m']),FadeOut(k['lm']),FadeOut(k['v']),FadeOut(k['t2']),run_time=.3)
        d=self.dot(XE,ZE,R,.15); self.add(d); tr=ValueTracker(0)
        sg=always_redraw(lambda:Line(P(XE,ZE),P(XE,ZE+tr.get_value()+.001),color=R,stroke_width=8)); d.add_updater(lambda m:m.move_to(P(XE,ZE+tr.get_value())))
        self.add(sg,d); self.on('gained instead',-.3); self.play(tr.animate.set_value(AR[E0]),run_time=1.6)
        d.clear_updaters(); sg.clear_updaters(); br=T("5.6%",56,R).move_to([P(XE,0)[0]-1.15,1.0,0]); self.fix(br)
        self.on('five point six'); self.play(FadeIn(br,scale=1.3),run_time=.5)
        s2=Line(P(XE+.14,0),P(XE+.14,gg[E0]),color=Y,stroke_width=6); y=T("4.3%",38,Y).move_to([P(XE,0)[0]+1.0,.3,0]); self.fix(y)
        self.on('more than'); self.play(Create(s2),FadeIn(y),run_time=.6)
        ab=T("abnormal return",42,R).move_to([-4.6,1.75,0]); self.fix(ab); self.on('This distance'); self.play(FadeOut(s2),FadeOut(y),Indicate(sg,color=R),run_time=.7); self.on('abnormal return'); self.play(FadeIn(ab),run_time=.4)
        self.k.update(d=d,sg=sg,br=br,ab=ab); self.end()
    def c4(self):
        k=self.k; u=.33; z0=-1.75; P=lambda x,z,t:np.array([x*UX+.3,(t/83-.5)*9,z0+z*u])
        self.play(*[FadeOut(k[n]) for n in ('t','br','ab','h','hd')],FadeOut(self.lb),run_time=.4)
        ORD=[i for i in range(E0+6) if i not in(E0,J)]; more=[i for i in ORD if i not in EST]
        # shift to the new vertical scale, still from the front
        nd=VGroup(*[self.dot(mk[i],gg[i],op=0) for i in more]); al=VGroup(*self.dots,*nd)
        ln2=Line(P(-2.25,a-2.25*b,41.5),P(1.85,a+1.85*b,41.5),color=BL,stroke_width=5)
        tgt=[self.dot(mk[i],gg[i]) for i in EST+more]
        for d,i in zip(tgt,EST+more): d.move_to(P(mk[i],gg[i],41.5)).set_opacity(.9)
        self.play(FadeOut(self.ax),Transform(self.ln,ln2),*[Transform(d,t) for d,t in zip(al,tgt)],k['d'].animate.move_to(P(XE,gg[E0],41.5)),Transform(k['sg'],Line(P(XE,ZE,41.5),P(XE,gg[E0],41.5),color=R,stroke_width=8)),run_time=.8)
        gr=VGroup(*[Line(P(-2.4,0,t),P(1.95,0,t),color=G,stroke_width=1.2,stroke_opacity=.6) for t in (0,20,41,62,83)],*[Line(P(x,0,0),P(x,0,83),color=G,stroke_width=1.2,stroke_opacity=.6) for x in(-2,-1,0,1)])
        nw=VGroup(*[Dot(radius=.075,color=BL).move_to(d.get_center()) for d in al]); kd=Dot(radius=.15,color=R).move_to(k['d'].get_center())
        self.remove(*al,al,self.dots,nd,k['d']); al=nw; k['d']=kd; self.add_fixed_orientation_mobjects(*al,kd)
        self.move_camera(phi=74*DEGREES,theta=-38*DEGREES,zoom=.84,run_time=2.8,added_anims=[FadeIn(gr),*[d.animate.move_to(P(mk[i],gg[i],i)) for d,i in zip(al,EST+more)],k['d'].animate.move_to(P(XE,gg[E0],E0)),k['sg'].animate.shift(P(0,0,E0)-P(0,0,41.5))])
        sh=Surface(lambda x,t:P(x,a+b*x,t),u_range=[-2.25,1.85],v_range=[0,83],resolution=(8,10),fill_opacity=.45,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
        l1=T("market",32).move_to(P(-.3,-1.2,-7)); l2=T("days",32).move_to(P(2.45,-.6,41)); l3=T("May",28,G).move_to(P(2.35,-.4,3)); l4=T("August",28,G).move_to(P(2.5,-.2,75))
        self.add_fixed_orientation_mobjects(l1,l2,l3,l4); self.remove(l1,l2,l3,l4); self.play(FadeIn(l1),FadeIn(l2),FadeIn(l3),FadeIn(l4),run_time=.4)
        self.on('becomes a sheet',-.3); self.play(FadeIn(sh),FadeOut(self.ln),run_time=1.1)
        self.begin_ambient_camera_rotation(rate=-.02)
        q=ValueTracker(0); sw=always_redraw(lambda:Line(P(-2.25,a-2.25*b,q.get_value()),P(1.85,a+1.85*b,q.get_value()),color=Y,stroke_width=6))
        self.on('what to expect'); self.add(sw); self.play(q.animate.set_value(83),run_time=2.6); self.remove(sw); sw.clear_updaters()
        st=VGroup(*[Line(P(mk[i],a+b*mk[i],i),P(mk[i],gg[i],i),color=W,stroke_width=3) for i in ORD])
        self.on('Ordinary days'); self.play(LaggedStart(*[Create(s) for s in st],lag_ratio=.02),run_time=1.6)
        self.on('Two days'); jl=Line(P(mk[J],a+b*mk[J],J),P(mk[J],gg[J],J),color=Y,stroke_width=8); jd=Dot(radius=.14,color=Y).move_to(P(mk[J],gg[J],J)); self.add_fixed_orientation_mobjects(jd); self.remove(jd)
        self.play(Create(jl),FadeIn(jd),k['sg'].animate.set_stroke(width=12),run_time=1.0)
        t1=T("11 August",34,R).move_to(P(XE,gg[E0]+.9,E0)+1.75*np.array([-.62,-.79,0])); t2=T("17 July: results",34,Y).move_to(P(mk[J],gg[J]+1.5,J)); self.add_fixed_orientation_mobjects(t1,t2); self.remove(t1,t2)
        self.on('our Tuesday'); self.play(FadeIn(t1),run_time=.5); self.on('quarterly results',-.5); self.play(FadeIn(t2),run_time=.5)
        self.end(); self.stop_ambient_camera_rotation(); self.clear_all()
    # ------------------------------------------------ 5
    def c5(self):
        self.flat(); X=lambda v:-2.6+v*.5; y0=-2.6; ed=np.arange(-8,18,.4)
        ax=Line([X(-7),y0,0],[X(17.4),y0,0],color=G,stroke_width=3); tl=VGroup(*[T(f"{v}%".replace('-','\u2212'),28,G).move_to([X(v),y0-.38,0]) for v in(-5,0,5,10,15)])
        cap=T("abnormal return on one day",30,G).move_to([3.4,y0-.95,0]); H=np.histogram(PL,ed)[0].max(); S=4.6/H
        def hist(n): 
            c=np.histogram(PL[:n],ed)[0]; return VGroup(*[Rectangle(width=.4*.5*.94,height=max(k*S,1e-3),stroke_width=0,fill_color=BL,fill_opacity=.85).move_to([X(e+.2),y0,0],aligned_edge=DOWN) for k,e in zip(c,ed)])
        ev=PL[KE]; l=Line([X(ev),y0,0],[X(ev),y0+3.3,0],color=R,stroke_width=6); lt=T("11 August",34,R).next_to(l,UP,buff=.12); l2=DashedLine([X(-ev),y0,0],[X(-ev),y0+3.3,0],color=R,stroke_width=4)
        self.play(Create(ax),FadeIn(tl),FadeIn(cap),Create(l),FadeIn(lt),run_time=.8)
        self.on('Ask the other'); n=Integer(0,font_size=60,color=BL).move_to([4.6,2.7,0]); nl=T("trading days",34).move_to([4.6,2.05,0]); h=hist(1); self.add(h); self.play(FadeIn(n),FadeIn(nl),run_time=.4)
        g=ValueTracker(1); n.add_updater(lambda m:m.set_value(int(g.get_value())).move_to([4.6,2.7,0])); h.add_updater(lambda m:m.become(hist(int(g.get_value()))))
        self.on('Repeat'); self.play(g.animate.set_value(904),run_time=5.2,rate_func=linear); h.clear_updaters(); n.clear_updaters()
        self.on('Only seven',-.4); self.play(Create(l2),h.animate.set_opacity(.35),run_time=.4)
        far=[v for v in PL if abs(v)>=ev]; dd=VGroup(*[Dot([X(v),y0+.2,0],radius=.13,color=R) for v in far]); self.play(LaggedStart(*[FadeIn(d,scale=2.5) for d in dd],lag_ratio=.15),run_time=1.0)
        s=T("7 of 904",48,R).move_to([4.6,.6,0]); self.play(FadeIn(s),run_time=.4); self.on('from their sheet',-1.2); self.play(LaggedStart(*[Indicate(d,color=R,scale_factor=1.7) for d in dd],lag_ratio=.1),run_time=1.3)
        self.end(); self.clear_all()
    # ------------------------------------------------ 6
    def c6(self):
        self.flat(); y0=-1.5; u=.62; X=lambda w:-3.6+w*.52; ks=range(-5,6)
        def bar(w):
            h=AR[E0+w]*u; return Rectangle(width=.36,height=max(abs(h),.02),stroke_width=0,fill_opacity=.95,fill_color=R if w==0 else G).move_to([X(w),y0,0],aligned_edge=DOWN if h>0 else UP)
        B={w:bar(w) for w in ks}; base=Line([X(-5.7),y0,0],[X(5.7),y0,0],color=G,stroke_width=3)
        tl=T("abnormal return, day by day",30,G).move_to([-3.6,-3.4,0]); d0=T("day 0",30,R).move_to([X(0),2.4,0])
        # right: cumulative value with 95% interval
        XR=3.6; YR=lambda v:-1.5+v*.42; rb=Line([XR-2,YR(0),0],[XR+2,YR(0),0],color=G,stroke_width=3); rz=T("0",30,G).move_to([XR-2.3,YR(0),0]); rl=T("sum and its uncertainty",30,G).move_to([XR,-3.4,0])
        L=[AR[E0-k:E0+k+1].sum() for k in range(6)]; se=[SG*np.sqrt(2*k+1) for k in range(6)]; ts=[x/s for x,s in zip(L,se)]
        def iv(k):
            c,h=L[k],1.96*se[k]; q=lambda y:Line([XR-.2,YR(y),0],[XR+.2,YR(y),0],color=W,stroke_width=4)
            return VGroup(Line([XR,YR(c-h),0],[XR,YR(c+h),0],color=W,stroke_width=6),q(c-h),q(c+h),Dot([XR,YR(c),0],radius=.14,color=R))
        self.add(base); self.play(FadeIn(tl),GrowFromEdge(B[0],DOWN),FadeIn(d0),run_time=.7)
        wd=VGroup(*[DashedVMobject(Rectangle(width=.36,height=.7,color=G,stroke_width=3).move_to([X(w),y0+.35,0]),num_dashes=10) for w in ks if w]); self.on('the days around'); self.play(LaggedStart(*[FadeIn(q) for q in wd],lag_ratio=.05),run_time=.8)
        self.on('The news is still',-1.2); I=iv(0); self.play(Create(rb),FadeIn(rz),FadeIn(rl),FadeIn(I),run_time=.8)
        self.on('one jump'); self.play(Indicate(B[0],color=R,scale_factor=1.08),run_time=.8)
        nt=lambda k:VGroup(T(f"t = {ts[k]:.1f}",50,Y),T("1 day" if k==0 else f"{2*k+1} days",34)).arrange(DOWN,buff=.15).move_to([XR+1.95,1.9,0]); N=nt(0)
        self.on('every extra',-.2); self.play(FadeIn(N),FadeOut(wd),run_time=.4)
        for k in range(1,6):
            M2=nt(k); self.play(*[GrowFromEdge(B[w],DOWN if AR[E0+w]>0 else UP) for w in(-k,k)],Transform(I,iv(k)),FadeOut(N,run_time=.2),FadeIn(M2),run_time=.7); N=M2; self.wait(.15)
        self.on('six point nine'); z=T("6.9",54,Y).move_to([XR-1.7,3.2,0]); ar=Arrow([XR-1.0,3.2,0],[XR+.2,3.2,0],buff=0,color=G); z2=T("1.3",54,R).move_to([XR+.9,3.2,0])
        self.play(FadeIn(z),run_time=.3); self.on('one point three'); self.play(GrowArrow(ar),FadeIn(z2,scale=1.3),run_time=.5); self.end(); self.clear_all()
    # ------------------------------------------------ 7
    def c7(self):
        self.front(); P=self.P; ax,lb=self.stage(); ds=VGroup(*[self.dot(mk[i],gg[i],op=.3) for i in EST]); ln=self.line(); h=self.dot(XE,ZE,Y,.14); h.set_fill(BG,1).set_stroke(Y,5); d=self.dot(XE,gg[E0],R,.16); s=Line(P(XE,ZE),P(XE,gg[E0]),color=R,stroke_width=9)
        self.play(FadeIn(ax),FadeIn(ds),FadeIn(ln),run_time=.6)
        t1=T("the price we saw",38,R).move_to([-4.6,P(0,gg[E0])[2]+.45,0]); t2=T("without the news",38,Y).move_to([-4.0,P(0,ZE)[2]+.12,0]); self.fix(t1,t2)
        self.on('measures a distance',-.1); self.play(Create(s),run_time=.8); self.on('the price we saw'); self.play(FadeIn(d,scale=2),FadeIn(t1),run_time=.5)
        self.on('the price we would'); self.play(FadeIn(h,scale=2),FadeIn(t2),run_time=.5); self.play(s.animate(rate_func=there_and_back).set_stroke(width=18),run_time=1.2); self.end(); self.wait(1.0)
