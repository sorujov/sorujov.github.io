from film import *
from scipy import stats as st
P=.1; Q=.9; SD=.3
loan=lambda t:Q*np.exp(-t/3)+P*np.exp(3*t)
claim=lambda t:np.exp(-t)/(1-t) if t<.985 else 1e3
gauss=lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi)
CX,B1,XW,K,TOP,BOT=0,-1.35,5.0,5.0,3.0,-3.25     # window: t=H at CX+XW, height one at B1
def curve(pts,c,w=6):
    m=VMobject(stroke_color=c,stroke_width=w); m.set_points_as_corners([np.array([a,b,0]) for a,b in pts]); return m
def finger(f,H,c,w=6,p=1,n=1,cx=CX,s=1):
    """fingerprint seen through a window |t|<H; p: power taken so far, n: scale (n=1/zoom^2)"""
    o=[]
    for u in np.linspace(-1,1,161):
        v=f(u*H); g=(v**p-1)*n/p if v<50 else 1e3
        y=B1+g*K/2.56*s
        if y>TOP:
            if u>0: break
            continue
        o.append((cx+u*XW*s,y))
    return curve(o,c,w)
def area(f,a,b,X,Yy,c,op=.35,w=5,k=90):
    p=[X(x) for x in np.linspace(a,b,k)]; q=[Yy(f(x)) for x in np.linspace(a,b,k)]
    pl=Polygon(*[[u,v,0] for u,v in zip(p,q)],[p[-1],Yy(0),0],[p[0],Yy(0),0],fill_color=c,fill_opacity=op,stroke_width=0)
    return VGroup(pl,curve(list(zip(p,q)),c,w))
def binbars(n,X,Yy,c,op=.7):
    sd=np.sqrt(n*P*Q); g=VGroup(); w=X(1/sd)-X(0)
    for k in range(n+1):
        z=(k-n*P)/sd; h=st.binom.pmf(k,n,P)*sd
        if abs(z)<3.4 and h>.002: g.add(Rectangle(width=w*.94,height=Yy(h)-Yy(0),fill_color=c,fill_opacity=op,stroke_width=0).move_to([X(z),Yy(0),0],aligned_edge=DOWN))
    return g
def gam(n,X,Yy,c):
    r=np.sqrt(n); return area(lambda z:r*st.gamma.pdf(n+r*z,n),max(-r+1e-6,-3.3),3.5,X,Yy,c)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def c0(self):
        XL=lambda z:-3.4+z*.85; XR=lambda z:3.4+z*.85; Yy=lambda h:-1.9+h*7.6
        bl,br=[Line([x-3,-1.9,0],[x+3,-1.9,0],color=G,stroke_width=3) for x in(-3.4,3.4)]
        tl,tr=T("one loan",40,BL).move_to([-3.4,3.0,0]),T("one claim",40,Y).move_to([3.4,3.0,0])
        b0=Rectangle(width=1,height=3.6,fill_color=BL,fill_opacity=.75,stroke_width=0).move_to([-4.4,-1.9,0],aligned_edge=DOWN)
        b1=Rectangle(width=1,height=.4,fill_color=BL,fill_opacity=.75,stroke_width=0).move_to([-2.4,-1.9,0],aligned_edge=DOWN)
        l0=T("repaid",30,G).move_to([-4.4,-2.35,0]); l1=T("default",30,G).move_to([-2.4,-2.35,0])
        ex=area(lambda x:np.exp(-x),0,5.2,lambda x:.9+x*.95,lambda h:-1.9+h*3.9,Y)
        e0=T("small",30,G).move_to([1.2,-2.35,0]); e1=T("a fortune",30,G).move_to([5.3,-2.35,0])
        self.play(Create(bl),FadeIn(tl),run_time=.5); self.on("defaults"); self.play(GrowFromEdge(b1,DOWN),FadeIn(l1),run_time=.5)
        self.on("does not"); self.play(GrowFromEdge(b0,DOWN),FadeIn(l0),run_time=.6)
        self.on("insurance claim"); self.play(Create(br),FadeIn(tr),run_time=.6)
        self.on("small change"); self.play(FadeIn(ex),FadeIn(e0),run_time=.7); self.on("a fortune"); self.play(FadeIn(e1),run_time=.5)
        self.on("Add up"); ns=[10,20,40,80,160,400]
        nl,nr=[M("n=10",38,W).move_to([x,-2.6,0]) for x in(-3.4,3.4)]
        A,B=binbars(10,XL,Yy,BL),gam(4,XR,Yy,Y)
        t2=T("the total of many loans",36,BL).move_to(tl); t3=T("the total of many claims",36,Y).move_to(tr)
        nr=M("n=4",38,W).move_to(nr)
        self.play(*[FadeOut(m) for m in(b0,b1,l0,l1,ex,e0,e1,tl,tr)],run_time=.3)
        self.play(*[FadeIn(m) for m in(A,B,t2,t3,nl,nr)],run_time=.4)
        for a,b in zip(ns[1:],(10,25,60,150,400)):
            self.wait(.2); self.remove(A,B,nl,nr); A,B=binbars(a,XL,Yy,BL),gam(b,XR,Yy,Y)
            nl=M(f"n={a}",38).move_to([-3.4,-2.6,0]); nr=M(f"n={b}",38).move_to([3.4,-2.6,0]); self.add(A,B,nl,nr)
        self.on("same bell"); z=np.linspace(-3.4,3.4,120)
        g=[curve([(X(a),Yy(gauss(a))) for a in z],R,7) for X in(XL,XR)]
        self.play(*[Create(m) for m in g],run_time=1.0)
        self.on("How do two"); self.play(A.animate.set_opacity(.25),B[0].animate.set_opacity(.12),B[1].animate.set_stroke(opacity=.3),FadeOut(nl),FadeOut(nr),run_time=.7)
        q=T("How do they forget?",46).move_to([0,-3.05,0]); self.on("forget"); self.play(Write(q),run_time=.9)
        self.at(self.dur[0]); self.clear_all()
    # ------- window with axes
    def axes(self):
        return VGroup(Line([CX-XW-.3,B1,0],[CX+XW+.3,B1,0],color=G,stroke_width=3),Line([CX,BOT,0],[CX,TOP+.2,0],color=G,stroke_width=3))
    def frame(self,h="1.6"):
        ax=self.axes(); one=M("1",36,G).move_to([CX-.3,B1-.32,0]); tl=M("t",40).move_to([CX+XW+.6,B1,0])
        return ax,one,tl
    def ticks(self,s,c=G): return VGroup(*[VGroup(Line([x,B1-.1,0],[x,B1+.1,0],color=G,stroke_width=3),M(g+s,34,c).move_to([x,B1-.42,0])) for x,g in((CX-XW,"-"),(CX+XW,""))])
    def legend(self): return VGroup(T("loan",36,BL),T("claim",36,Y)).arrange(DOWN,buff=.2,aligned_edge=LEFT).move_to([-5.6,2.9,0])
    def c1(self):
        t=T("The fingerprint",44).move_to([-4.3,3.25,0]); f=M(r"m(t)=E\left(e^{tZ}\right)",44).move_to([-4.3,2.45,0])
        z=M(r"Z=\frac{Y-\mu}{\sigma}",42,G).move_to([-4.3,1.3,0])
        ax,one,tl=self.frame(); tk=self.ticks("1.6"); L,C=finger(loan,1.6,BL),finger(claim,1.6,Y)
        ic=VGroup(Line([-5.5,-2.6,0],[-1.2,-2.6,0],color=G,stroke_width=3),Rectangle(width=1,height=3.0,fill_color=BL,fill_opacity=.75,stroke_width=0).move_to([-4.3,-2.6,0],aligned_edge=DOWN),
            Rectangle(width=1,height=.333,fill_color=BL,fill_opacity=.75,stroke_width=0).move_to([-2.4,-2.6,0],aligned_edge=DOWN),Line([1.2,-2.6,0],[6.2,-2.6,0],color=G,stroke_width=3),area(lambda x:np.exp(-x),0,5.2,lambda x:1.4+x*.9,lambda h:-2.6+h*3.3,Y))
        self.play(FadeIn(ic),run_time=.4); self.on("fingerprint"); self.play(FadeIn(t),run_time=.5); self.on("moment"); self.play(Write(f),run_time=1.1)
        self.on("No two"); self.play(FadeOut(ic),Create(ax),FadeIn(one),FadeIn(tl),FadeIn(tk),run_time=1.2)
        self.on("Here is the loan"); ll=T("loan",38,BL).move_to([4.5,2.5,0]); lc=T("claim",38,Y).move_to([1.8,2.5,0])
        self.play(Create(L),run_time=.9); self.play(FadeIn(ll),run_time=.2)
        self.on("here is the claim",n=1); self.play(Create(C),FadeIn(lc),run_time=.9)
        self.on("shifted"); self.play(Write(z),run_time=.9)
        self.on("mean zero"); self.play(Indicate(z,color=W,scale_factor=1.12),run_time=.6)
        self.on("Far from"); y=lambda v:B1+(v-1)*K/2.56; g=VGroup()
        for a in(-1.6,.8): g.add(Line([CX+a/1.6*XW,y(loan(a)),0],[CX+a/1.6*XW,y(claim(a)),0],color=R,stroke_width=9))
        self.play(*[Create(m) for m in g],run_time=.7); self.play(*[Indicate(m,color=R,scale_factor=1.25) for m in g],run_time=.8)
        self.at(self.dur[1]); self.play(*[FadeOut(m) for m in(g,t,f,z,ll,lc)],run_time=.4)
        self.keep=(ax,one,tl,tk,L,C)
        for m in self.keep: self.remove(m)
    def c2(self):
        ax,one,tl=self.frame(); h=ValueTracker(1.6)
        L=always_redraw(lambda:finger(loan,h.get_value(),BL,n=(1.6/h.get_value())**2)); C=always_redraw(lambda:finger(claim,h.get_value(),Y,n=(1.6/h.get_value())**2))
        tk=self.ticks("1.6"); le=self.legend(); self.add(ax,one,tl,tk,L,C); self.add(le)
        s=.35; box=Rectangle(width=2*XW*s,height=2.0,color=W,stroke_width=3).move_to([CX,B1+.3,0])
        self.on("look closely"); self.play(Create(box),run_time=.6)
        self.play(FadeOut(tk),h.animate.set_value(.56),box.animate.stretch_to_fit_width(2*XW+.2).stretch_to_fit_height(6.2).move_to([CX,0,0]).set_stroke(opacity=0),run_time=1.0)
        tk=self.ticks("0.56"); self.play(FadeIn(tk),run_time=.2); self.remove(box)
        self.on("height one"); d=Dot([CX,B1,0],radius=.13,color=R); self.play(FadeIn(d,scale=3),Flash(d,color=R),run_time=.6)
        self.on("flat"); f=Line([CX-1.5,B1,0],[CX+1.5,B1,0],color=R,stroke_width=8); a=T("slope 0: the mean",34,R).move_to([2.5,B1-.75,0]); self.play(GrowFromCenter(f),FadeOut(one),FadeIn(a),run_time=.7)
        self.on("Both bend"); self.play(FadeOut(tk),FadeOut(f),FadeOut(a),h.animate.set_value(.1),run_time=.9)
        tk=self.ticks("0.1"); pb=DashedVMobject(finger(lambda t:1+t*t/2,.1,R,7,n=256),num_dashes=45)
        b=M(r"1+\tfrac{t^2}{2}",46,R).move_to([2.5,1.2,0]); v=T("bend 1: the variance",34,R).move_to([2.7,B1-1.1,0])
        self.play(FadeIn(tk),Create(pb),FadeIn(b),run_time=.5); self.on("the variance"); self.play(FadeIn(v),run_time=.4)
        self.at(self.dur[2]); self.play(*[FadeOut(m) for m in(tk,pb,b,v,d)],run_time=.4); L.clear_updaters(); C.clear_updaters(); self.clear()
    def c3(self):
        ax,one,tl=self.frame(); tk=self.ticks("1.6"); le=self.legend(); h=ValueTracker(np.log(256)); p=ValueTracker(0)   # logs of n, power
        def mk(f,c): return always_redraw(lambda:finger(f,1.6/np.exp(h.get_value()/2),c,p=np.exp(p.get_value()),n=np.exp(h.get_value())))
        L,C=mk(loan,BL),mk(claim,Y)
        u=M(r"U_n=\frac{Z_1+\cdots+Z_n}{\sqrt n}",44).move_to([0,2.7,0]).set_background_stroke(color=BG,width=8)
        self.add(ax,tl,L,C,le); self.play(FadeIn(one),FadeIn(tk),h.animate.set_value(0),run_time=1.0)
        u.move_to([-2.4,2.6,0]); self.on("n independent"); self.play(Write(u),run_time=1.2)
        self.on("in two steps"); self.play(FadeOut(u),run_time=.4)
        f1=M(r"m\!\left(\tfrac{t}{\sqrt n}\right)",52).move_to([-2.4,2.6,0]); f2=M(r"\left[m\!\left(\tfrac{t}{\sqrt n}\right)\right]^n",52).move_to([-2.4,2.6,0]); f2[0][-1].set_color(R)
        self.on("First"); self.play(Write(f1),FadeOut(tk),run_time=.8); N=M("n=256",42).move_to([4.9,2.8,0])
        self.on("read it"); self.play(h.animate.set_value(np.log(256)),run_time=1.7)
        tk=self.ticks("0.1"); self.play(FadeIn(tk),FadeIn(N),run_time=.3); 
        self.on("common bend"); pb=DashedVMobject(finger(lambda t:1+t*t/2,.1,R,7,n=256),num_dashes=45); self.play(Create(pb),run_time=.8)
        self.on("Then we"); self.play(FadeOut(f1),FadeOut(tk),run_time=.2); self.play(FadeIn(f2),run_time=.3)
        self.on("raise it"); tk=self.ticks("1.6"); self.play(p.animate.set_value(np.log(256)),FadeIn(tk),run_time=1.5)
        self.end(); L.clear_updaters(); C.clear_updaters(); self.clear_all(.3)
    def c4(self):
        b=1.28; X=lambda x:.6+x*5.2; Yy=lambda v:-2.7+(v-1)*1.75
        f=M(r"\left(1+\frac{t^2/2}{n}\right)^{\!n}",60); self.play(Write(f),run_time=1.0)
        self.on("small piece"); self.play(Indicate(f[0][3:9],color=Y,scale_factor=1.25),run_time=.8); self.on("to the power"); self.play(Indicate(f[0][-1],color=R,scale_factor=1.8),run_time=.7); self.play(f.animate.move_to([-3.7,1.8,0]),run_time=.6)
        ax=VGroup(Line([X(0),Yy(1),0],[X(1.03),Yy(1),0],color=G,stroke_width=3),Line([X(0),Yy(1),0],[X(0),Yy(3.8),0],color=G,stroke_width=3))
        l0=M("1",34,G).move_to([X(0)-.3,Yy(1),0]); l1=T("one year",30,G).move_to([X(.5),Yy(1)-.4,0]); hd=T("money in the bank",34).move_to([X(.5),3.2,0])
        self.on("This is interest"); self.play(Create(ax),FadeIn(l0),FadeIn(l1),FadeIn(hd),run_time=.7)
        def stair(n):
            p=[]
            for k in range(n): p+=[(X(k/n),Yy((1+b/n)**k)),(X((k+1)/n),Yy((1+b/n)**k))]
            p.append((X(1),Yy((1+b/n)**n))); return curve(p,BL,6)
        S=stair(1); N=M("n=1",44,BL).move_to([-3.7,-.2,0]); self.play(Create(S),FadeIn(N),run_time=.6)
        self.on("more and more")
        for n in(2,4,12,52):
            S2=stair(n); self.remove(N); N=M(f"n={n}",44,BL).move_to([-3.7,-.2,0]); self.add(N); self.remove(S); S=S2; self.add(S); self.wait(.4)
        self.on("The limit"); e=curve([(X(x),Yy(np.exp(b*x))) for x in np.linspace(0,1,80)],R,8); self.play(Create(e),run_time=1.0)
        ar=M(r"\longrightarrow\; e^{t^2/2}",64,R).move_to([-3.7,-1.6,0]); self.on("e to the t"); self.play(Write(ar),FadeOut(N),run_time=1.1)
        self.on("That is the fingerprint"); s=.62
        g=VGroup(self.axes(),finger(lambda t:np.exp(t*t/2),1.6,R,8)).scale(.55).move_to([3.3,-1.7,0])
        be=area(gauss,-3.2,3.2,lambda x:3.3+x*.85,lambda h:.75+h*5.2,R,.3)
        self.play(*[FadeOut(m) for m in(ax,l0,l1,hd,S,e)],run_time=.4); self.play(Create(g[0]),Create(g[1]),run_time=.6)
        self.on("bell curve"); self.play(FadeIn(be),run_time=.4)
        self.end(); self.clear_all(.3)
    def c5(self):
        self.set_camera_orientation(phi=64*DEGREES,theta=-62*DEGREES)
        mg=lambda f:(lambda t,q:f(t/2**q)**(4**q))
        g=VGroup(); axs=[]; S=[]
        th=-62*DEGREES; rt=np.array([-np.sin(th),np.cos(th),0])
        for f,c,s in((loan,(BL,DB),-1),(claim,(Y,"#A8912B"),1)):
            ax=ThreeDAxes(x_range=[-1.2,1.2,1.2],y_range=[1,4,1],z_range=[.7,3.7,1],x_length=3.7,y_length=4.5,z_length=4.4,axis_config={"color":G,"include_tip":False,"include_ticks":False})
            ax.shift(rt*3.3*s-ax.c2p(0,2.5,2)+np.array([0,0,.35])); axs.append(ax)
            fl=Polygon(*[ax.c2p(a,b,.7) for a,b in((-1.2,1),(1.2,1),(1.2,4),(-1.2,4))],stroke_color=G,stroke_width=2,fill_color=G,fill_opacity=.1)
            S.append((ax,mg(f),surf(ax,mg(f),[-1.2,1.2],[1,4],16,.7,c),c[0],fl))
        lab=VGroup(T("loan",40,BL).move_to([-3.4,3.3,0]),T("claim",40,Y).move_to([3.4,3.3,0])); self.fix(lab)
        nl=[]
        for ax in axs:
            for q in(1,2,3,4): nl.append(M(str(4**q),28,G).move_to(ax.c2p(1.5,q,.7)))
            nl.append(M("n",38).move_to(ax.c2p(1.95,2.6,.7))); nl.append(M("t",38).move_to(ax.c2p(0,.5,.7)))
        self.play(*[FadeIn(s[4]) for s in S],FadeIn(lab),run_time=.5); self.add_fixed_orientation_mobjects(*nl); self.remove(*nl); self.play(*[FadeIn(m) for m in nl],run_time=.3)
        self.begin_ambient_camera_rotation(rate=.018); self.on("becomes a sheet",-.5); self.play(*[Create(s[2]) for s in S],run_time=1.3)
        q=ValueTracker(1)
        def ln(ax,f,c,w,dz=0): return always_redraw(lambda:VMobject(stroke_color=c,stroke_width=w).set_points_as_corners([ax.c2p(t,q.get_value(),f(t,q.get_value())+dz) for t in np.linspace(-1.2,1.2,25)]))
        red=[ln(s[0],lambda t,a:np.exp(t*t/2),R,7) for s in S]; wh=[ln(s[0],s[1],W,5) for s in S]
        self.on("For small"); self.play(*[FadeIn(m) for m in wh+red],*[s[2].animate.set_opacity(.35) for s in S],run_time=.7)
        rl=T("the bell's fingerprint",36,R).move_to([0,3.3,0]); self.fix(rl); self.on("the bell"); self.play(FadeIn(rl),run_time=.4)
        self.on("As n grows"); self.play(q.animate.set_value(4),run_time=2.0)
        for m in red+wh: m.clear_updaters()
        self.play(*[m.animate(rate_func=there_and_back).set_stroke(width=12) for m in red],run_time=.6)
        self.end(); self.clear_all(.3); self.flat()
    def c6(self):
        X=lambda k:(k-41)*.33; Yy=lambda h:-2.6+h*66; self.play(FadeIn(d:=VGroup(*[Dot(radius=.075,color=BL) for _ in range(400)]).arrange_in_grid(16,25,buff=.14).move_to([0,-.2,0])),run_time=.5)
        t=T("400 loans",44).move_to([0,3.2,0]); self.on("four hundred"); self.play(FadeIn(t),run_time=.4)
        rng=np.random.default_rng(4); idx=rng.choice(400,40,replace=False); self.on("defaults with"); self.play(LaggedStart(*[d[i].animate.set_color(R).scale(1.4) for i in idx],lag_ratio=.03),run_time=1.1)
        self.on("What is the"); self.play(FadeOut(d),FadeOut(t),run_time=.3)
        ks=range(23,60); bars={k:Rectangle(width=.33,height=66*st.binom.pmf(k,400,P),fill_color=BL,fill_opacity=.75,stroke_color=BG,stroke_width=2).move_to([X(k),Yy(0),0],aligned_edge=DOWN) for k in ks}
        base=Line([-6.4,Yy(0),0],[6.4,Yy(0),0],color=G,stroke_width=3); lb=VGroup(*[M(str(k),34,G).move_to([X(k),Yy(0)-.35,0]) for k in(30,40,50)]); nm=T("number of defaults",32,G).move_to([X(40),Yy(0)-.85,0])
        self.play(Create(base),FadeIn(lb),FadeIn(nm),LaggedStart(*[GrowFromEdge(b,DOWN) for b in bars.values()],lag_ratio=.02),run_time=.8)
        self.on("fifty defaults"); self.play(*[bars[k].animate.set_fill(R,.85) for k in ks if k>=50],run_time=.6)
        ph=lambda x:gauss((x-40)/6)/6; be=curve([(X(x),Yy(ph(x))) for x in np.linspace(22,60,120)],Y,6)
        self.on("Start the area"); self.play(Create(be),run_time=.9)
        cut=DashedLine([X(49.5),Yy(0),0],[X(49.5),Yy(.036),0],color=W,stroke_width=4); cl=M("49.5",38).move_to([X(49.5),Yy(.036)+.3,0])
        self.on("forty nine"); self.play(Create(cut),FadeIn(cl),run_time=.6); ar=area(ph,49.5,59.8,X,Yy,Y,.55)
        self.on("to keep"); self.play(Indicate(bars[50],color=W,scale_factor=1.05),run_time=.7)
        self.on("The bell says"); self.play(FadeIn(ar),run_time=.4); a=T("bell: 5.7%",42,Y).move_to([4.6,1.9,0]); b=T("exact: 6.0%",42,R).move_to([4.6,1.1,0])
        self.on("five point seven"); self.play(FadeIn(a,shift=UP*.1),run_time=.4); self.on("The exact"); self.play(FadeOut(ar),FadeIn(b,shift=UP*.1),run_time=.6)
        self.end(); self.clear_all(.3)
    def c7(self):
        X=lambda z:z*1.5; Yy=lambda h:-1.7+h*9; A=binbars(100,X,Yy,BL,.5); C=gam(4,X,Yy,Y)
        be=area(gauss,-3.6,3.6,X,Yy,R,.25,7); bl=Line([-6,-1.7,0],[6,-1.7,0],color=G,stroke_width=3)
        self.add(bl); self.play(FadeIn(A),FadeIn(C),FadeIn(be[1]),run_time=.5)
        self.on("the mean"); d=DashedLine([0,-1.7,0],[0,Yy(.399),0],color=W,stroke_width=4); m=T("mean",44).move_to([0,-2.25,0]); self.play(Create(d),FadeIn(m),run_time=.5)
        self.on("the variance"); w=DoubleArrow([0,Yy(.242),0],[X(1),Yy(.242),0],buff=0,color=W,stroke_width=5,tip_length=.2); v=VGroup(T("variance",44),M(r"\sigma^2",48)).arrange(RIGHT,buff=.25).next_to([X(1),Yy(.242),0],RIGHT,buff=.5); si=M(r"\sigma",40).move_to([X(.5),Yy(.242)-.35,0]); self.play(GrowFromCenter(w),FadeIn(v),FadeIn(si),run_time=.5)
        self.on("Everything else"); self.play(FadeOut(A),FadeOut(C),FadeIn(be[0]),run_time=.9); self.end(); self.wait(1.2)
