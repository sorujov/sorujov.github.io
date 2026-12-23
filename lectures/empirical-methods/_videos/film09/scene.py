from film import *
import csv, functools
MI="\u2212"
D=list(csv.DictReader(open('/home/claude/w/lectures/empirical-methods/09-rd-in-practice/data/senate.csv')))
D=[(float(r['margin']),float(r['next_vote'])) for r in D if r['next_vote'] not in('NA','')]
XM=np.array([d[0] for d in D]); YV=np.array([d[1] for d in D])
@functools.lru_cache(None)
def rd(h,p=1):
    """triangular kernel, order p: jump, robust se, n, left and right coefficients in powers of margin/h"""
    i=abs(XM)<h; t=XM[i]/h; y=YV[i]; d=(XM[i]>=0)*1.; w=1-abs(t)
    A=np.stack([(1-d)*t**k for k in range(p+1)]+[d*t**k for k in range(p+1)],1); Q=np.linalg.pinv((A*w[:,None]).T@A); b=Q@((A*w[:,None]).T@y); e=y-A@b
    S=A*(w*e)[:,None]; V=Q@(S.T@S)@Q*len(y)/(len(y)-2*(p+1)); se=np.sqrt(V[0,0]+V[p+1,p+1]-2*V[0,p+1])
    return b[p+1]-b[0],se,int(i.sum()),b[:p+1],b[p+1:]
RD=lambda h,p=1: rd(round(float(h),2),p)
CX0,WD=-1.35,4.55
def Yf(v): return -2.75+(v-20)/70*5.7
GX=5.35
def Gy(g): return -2.75+g/20*5.7
P3=lambda h,o,z:np.array([(h-33)/27*3.4,(o-2)*1.35,(z-5)/11*3.6-1.9])
class Film(Base):
    def construct(self): self.flat(); self.run()
    def L3(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    def plot(self,L=30,h=18.0):
        """scatter with half-width L; window tracker h; scale tracker s=1/L"""
        self.sc=ValueTracker(1/L); self.h=ValueTracker(h); self.fx=lambda m:CX0+m*self.sc.get_value()*WD
        k=(YV>20)&(YV<90); self.pm,self.pv=XM[k],YV[k]
        self.dots=VGroup(*[Dot([CX0+m/L*WD,Yf(v),0],radius=.04,color=Y if m>=0 else BL,fill_opacity=.6 if abs(m)<=L else 0) for m,v in zip(self.pm,self.pv)])
        self.ax=Line([CX0-WD,Yf(20),0],[CX0+WD,Yf(20),0],color=G,stroke_width=3); self.zl=DashedLine([CX0,Yf(20),0],[CX0,Yf(90),0],color=W,stroke_width=2.5); self.tk=self.ticks(L)
        self.xl=T("margin of victory, points",28,G).move_to([CX0,-3.55,0]); self.yl=T("next vote, %",28,G).move_to([CX0-WD-.1,3.35,0],aligned_edge=LEFT)
        return [self.dots,self.ax,self.zl,self.tk,self.xl,self.yl]
    def ticks(self,L):
        return VGroup(*[T((MI if v<0 else "")+str(abs(v)),28,G).move_to([CX0+v/L*WD,Yf(20)-.32,0]) for v in((-20,-10,0,10,20) if L==30 else(-80,-40,0,40,80))])
    def live(self):
        """lines, gap, window edges, shade: follow self.h"""
        def ln():
            h=self.h.get_value(); j,se,n,a,b=RD(h); e=min(h,1/self.sc.get_value()); q=e/h
            return VGroup(Line([self.fx(-e),Yf(a[0]-a[1]*q),0],[CX0,Yf(a[0]),0],color=BL,stroke_width=8),Line([CX0,Yf(b[0]),0],[self.fx(e),Yf(b[0]+b[1]*q),0],color=Y,stroke_width=8),Line([CX0,Yf(a[0]),0],[CX0,Yf(b[0]),0],color=R,stroke_width=15))
        def sh():
            h=self.h.get_value(); g=VGroup(); y=Yf(55)
            for k in(-1,1):
                x=self.fx(k*h); e=CX0+k*(WD+.1)
                if abs(e-x)>.12 and k*(e-x)>0: g.add(Rectangle(width=abs(e-x),height=5.72,fill_color=BG,fill_opacity=.72,stroke_width=0).move_to([(e+x)/2,y+.03,0]))
                g.add(Line([x,Yf(20),0],[x,Yf(90),0],color=W,stroke_width=4))
            return g
        return ln,sh
    def gauge(self):
        a=Line([GX,Gy(0),0],[GX,Gy(20),0],color=G,stroke_width=3); t=VGroup(*[VGroup(Line([GX-.1,Gy(v),0],[GX+.1,Gy(v),0],color=G,stroke_width=3),T(str(v),28,G).move_to([GX-.45,Gy(v),0])) for v in(0,5,10,15,20)]); n=T("gap",32,R).move_to([GX+.1,3.35,0]); return VGroup(a,t,n)
    def bar(self):
        j,se,*_=RD(self.h.get_value()); x=GX+.38; u,l=Gy(min(20.4,j+1.96*se)),Gy(max(0,j-1.96*se))
        return VGroup(Line([x,l,0],[x,u,0],color=R,stroke_width=7),Line([x-.13,l,0],[x+.13,l,0],color=R,stroke_width=5),Line([x-.13,u,0],[x+.13,u,0],color=R,stroke_width=5),Dot([x,Gy(j),0],radius=.12,color=W))
    def val(self,s): return T(s,44,R).move_to([CX0-1.35,Yf(80),0])
    def c0(self):
        b=self.plot(); q=T("How many votes is a seat worth?",40).move_to([0,0,0]); self.at(.1); self.play(FadeIn(q),run_time=.6)
        self.on('From the same',-.45); self.play(FadeOut(q),run_time=.3); self.play(*[FadeIn(m) for m in b],run_time=.8)
        j,se,n,a,c=RD(18); L1=VGroup(Line([CX0-18/30*WD,Yf(a[0]-a[1]),0],[CX0,Yf(a[0]),0],color=W,stroke_width=8),Line([CX0,Yf(c[0]),0],[CX0+18/30*WD,Yf(c[0]+c[1]),0],color=W,stroke_width=8),Line([CX0,Yf(a[0]),0],[CX0,Yf(c[0]),0],color=R,stroke_width=15))
        j,se,n,a,c=RD(60,0); L2=VGroup(Line([CX0-WD,Yf(a[0]),0],[CX0,Yf(a[0]),0],color=W,stroke_width=8),Line([CX0,Yf(c[0]),0],[CX0+WD,Yf(c[0]),0],color=W,stroke_width=8),Line([CX0,Yf(a[0]),0],[CX0,Yf(c[0]),0],color=R,stroke_width=15))
        v1=T("7.4",64,R).move_to([5.2,1.5,0]); w1=T("lines, near zero",28,G).next_to(v1,DOWN,buff=.18); v2=T("13.9",64,R).move_to([5.2,-.9,0]); w2=T("averages, wide",28,G).next_to(v2,DOWN,buff=.18)
        self.on('one analysis'); self.play(VGroup(*[d for d,m in zip(self.dots,self.pm) if abs(m)<=30]).animate.set_opacity(.3),Create(L1),run_time=.8); self.play(FadeIn(v1),FadeIn(w1),run_time=.4)
        self.on('and another'); self.play(FadeOut(L1),run_time=.3); self.play(Create(L2),run_time=.7); self.play(FadeIn(v2),FadeIn(w2),run_time=.4)
        self.on('The arithmetic'); self.play(FadeOut(L2),FadeIn(L1),run_time=.6); self.at(self.cue('is right')+.0); self.play(FadeOut(L1),FadeIn(L2),run_time=.6)
        z=T("?",70,Y).move_to([6.4,.05,0]); self.on('So which'); self.play(FadeIn(z,scale=1.5),Indicate(v1,color=R),Indicate(v2,color=R),run_time=.8); self.at(self.dur[0]+.1); self.clear_all(.35)
    def c1(self):
        b=self.plot(h=18); ln,sh=self.live(); self.at(.02); self.play(*[FadeIn(m) for m in b],run_time=.5)
        g=ln(); self.on('We fit a line'); self.play(Create(g[0]),run_time=.7); self.play(Create(g[1]),run_time=.7); self.on('read the gap'); self.play(Create(g[2]),run_time=.5)
        ga=self.gauge(); br=self.bar(); self.play(FadeIn(ga),FadeIn(br[3]),run_time=.5); self.remove(*g,br[3])
        lines=always_redraw(ln); shade=always_redraw(sh); s0=sh(); dot=always_redraw(lambda:self.bar()[3]); self.add(lines,dot)
        self.on('But one choice'); self.play(FadeIn(s0),run_time=.5); self.remove(s0); self.remove(lines); self.add(shade,lines)
        self.play(self.h.animate.set_value(27),run_time=1.1); self.on('how wide',-.4); self.play(self.h.animate.set_value(9),run_time=1.5)
        self.o=dict(b=b,lines=lines,shade=shade,dot=dot,ga=ga)
    def c2(self):
        o=self.o; self.at(.05); self.play(self.h.animate.set_value(4),run_time=1.4)
        nn=T("195 elections",38).move_to([CX0+2.6,Yf(83),0]); self.on('Fewer than'); self.play(FadeIn(nn),run_time=.5)
        nr=VGroup(*[Dot([self.fx(m),Yf(v),0],radius=.06,color="#A0A0A0") for m,v in zip(self.pm,self.pv) if abs(m)<4]); self.play(FadeIn(nr),run_time=.5); self.remove(o['lines']); self.add(o['lines'])
        v=self.val("12.7"); self.on('The gap is'); self.play(FadeIn(v),run_time=.4); b=self.bar()[:3]; self.on('give or take'); self.play(*[GrowFromCenter(m) for m in b],run_time=.7); self.remove(*b,o['dot']); br=always_redraw(self.bar); self.add(br)
        self.on('A few races'); 
        for x in(4.6,3.5,4.3,4.0): self.play(self.h.animate.set_value(x),run_time=.42)
        t=T("noise",46,W).move_to([CX0+2.6,Yf(83),0]); self.on('This is noise'); self.play(FadeOut(nn),run_time=.2); self.play(FadeIn(t),run_time=.4); self.x=[v,t,nr]; self.br=br
    def c3(self):
        o=self.o; tg=VGroup(*[Dot([CX0+m/100*WD,Yf(v),0],radius=.036,color=Y if m>=0 else BL,fill_opacity=.6) for m,v in zip(self.pm,self.pv)]); t2=self.ticks(100)
        self.at(.05); self.play(*[FadeOut(m) for m in self.x],FadeOut(self.tk),run_time=.3); self.remove(o['lines'],o['shade']); self.add(o['shade'],o['lines'])
        self.play(Transform(self.dots,tg),self.sc.animate.set_value(1/100),run_time=.8); self.play(self.h.animate.set_value(100),FadeIn(t2),run_time=2.0)
        v=self.val("5.6"); self.on('below six'); self.play(FadeIn(v),run_time=.4)
        ls=VGroup(*[Dot([CX0+m/100*WD,Yf(q),0],radius=.075,color=W) for m,q in zip(self.pm,self.pv) if abs(m)>50]); self.on('But races won'); self.play(LaggedStart(*[FadeIn(d,scale=2) for d in ls],lag_ratio=.02),run_time=1.2)
        self.on('now tilt'); g=self.live()[0]()[:2]; self.play(*[m.animate(rate_func=there_and_back).set_stroke(width=16) for m in g],run_time=.8); self.remove(*g)
        c=[]
        for s in(-1,1):
            pts=[]
            for a in range(0,80,10):
                i=(s*XM>=a)&(s*XM<a+10)&((XM>=0)==(s>0))
                if i.sum()>=30: pts.append([CX0+s*(a+5)/100*WD,Yf(min(89,YV[i].mean())),0])
            c.append(VMobject(color=W,stroke_width=7).set_points_smoothly(pts if s>0 else pts[::-1]))
        self.on('a straight line'); self.play(FadeOut(ls),self.dots.animate.set_opacity(.25),run_time=.3); self.play(*[Create(m) for m in c],run_time=1.2)
        t=T("bias",46,W).move_to([CX0+2.6,Yf(24),0]); self.on('This is bias'); self.play(FadeIn(t),run_time=.4); self.at(self.dur[3]+.1); self.clear_all(.35)
    def c4(self):
        X=lambda h:-5.2+(h-4)/42*9.6; Yc=lambda e:-2.7+e*1.02; N=lambda h:np.sqrt(80/h); B=lambda h:.0025*h*h; TT=lambda h:np.sqrt(N(h)**2+B(h)**2)
        f=lambda q,c,a=4,b=46:ParametricFunction(lambda t:np.array([X(t),Yc(q(t)),0]),t_range=[a,b,.5],color=c,stroke_width=7)
        ax=Line([X(4),Yc(0),0],[X(46)+.3,Yc(0),0],color=G,stroke_width=3); ay=Line([X(4),Yc(0),0],[X(4),Yc(5.8),0],color=G,stroke_width=3); lx=T("width of the window",32,G).move_to([X(25),Yc(0)-.5,0]); ly=T("error",32,G).move_to([X(4)+.1,Yc(5.8)+.35,0])
        self.at(.02); self.play(Create(ax),Create(ay),FadeIn(lx),FadeIn(ly),run_time=.7)
        n,b,t=f(N,BL),f(B,R),f(TT,Y); ln=T("noise",38,BL).move_to([X(46)+.85,Yc(N(46))-.0,0]); lb=T("bias",38,R).move_to([X(46)+.75,Yc(B(46))-.45,0]); lt=T("total",38,Y).move_to([X(40),Yc(5.55),0])
        self.on('Noise falls'); self.play(Create(n),run_time=1.4); self.play(FadeIn(ln),run_time=.3); self.on('Bias grows'); self.play(Create(b),run_time=1.6); self.play(FadeIn(lb),run_time=.3)
        self.on('The total'); self.play(Create(t),FadeIn(lt),run_time=.8); k=ValueTracker(5); bl=always_redraw(lambda:Dot([X(k.get_value()),Yc(TT(k.get_value()))+.17,0],radius=.17,color=W)); self.add(bl); self.play(k.animate.set_value(20),run_time=1.2,rate_func=rate_functions.ease_out_back)
        d=DashedLine([X(20),Yc(TT(20)),0],[X(20),Yc(0),0],color=W,stroke_width=4); hh=T("best width",36).move_to([X(20)+1.35,Yc(.42),0]); self.on('that is the window'); self.play(Create(d),FadeIn(hh),run_time=.6); self.at(self.dur[4]+.1); self.clear_all(.35)
    def c5(self):
        b=self.plot(h=29); ln,sh=self.live(); lines,shade,br=always_redraw(ln),always_redraw(sh),always_redraw(self.bar); ga=self.gauge()
        self.at(.02); self.play(*[FadeIn(m) for m in b],FadeIn(ga),run_time=.4); self.add(shade,lines,br); self.play(self.h.animate.set_value(18),run_time=1.25)
        w=T("18 points on each side",34).move_to([CX0,3.35,0]); self.on('eighteen'); self.play(FadeOut(self.yl),FadeIn(w),run_time=.5); v=self.val("7.4"); self.on('seven point'); self.play(FadeIn(v,scale=1.2),run_time=.4); self.at(self.dur[5]+.1); self.clear_all(.3)
    def c6(self):
        self.set_camera_orientation(phi=64*DEGREES,theta=-112*DEGREES,zoom=.95,focal_distance=80); z0=5
        E=lambda h,o:(lambda i,f:RD(h,i)[0]*(1-f)+(RD(h,i+1)[0]*f if f>1e-9 else 0))(int(min(np.floor(o+1e-9),4)),max(0,o-np.floor(o+1e-9)))
        s=Surface(lambda u,v:P3(u,v,E(u,v)),u_range=[6,60],v_range=[0,4],resolution=(18,8),fill_opacity=.9,checkerboard_colors=[BL,BL],stroke_width=.5,stroke_color="#333333")
        def cols(hot):
            for m in s:
                z=(m.get_center()[2]+1.9)/3.6*11+5; m.set_fill(interpolate_color(ManimColor("#2F7F96"),ManimColor(R if hot else "#9ADCEB"),float(np.clip((z-7.5)/6,0,1))),opacity=.9)
        cols(False)
        fl=VGroup(*[Line(P3(h,0,z0),P3(h,4,z0),color="#666666",stroke_width=1.5) for h in(6,20,40,60)],*[Line(P3(6,o,z0),P3(60,o,z0),color="#666666",stroke_width=1.5) for o in range(5)])
        al=Arrow(P3(6,0,z0)+[0,-.35,0],P3(60,0,z0)+[0,-.35,0],buff=0,color=W,stroke_width=5); lw=T("width",34).move_to(P3(33,0,z0)+[0,-.8,-.25])
        nm=[(lambda t:t.move_to(P3(6,o,z0)+[-.3-t.width/2,0,0]))(T(n,28,c)) for o,n,c in((0,"means","#BBBBBB"),(1,"lines",Y),(2,"quadratics","#BBBBBB"),(3,"cubics","#BBBBBB"),(4,"quartics","#BBBBBB"))]; nt=[T(str(h),28,G).move_to(P3(h,0,z0)+[.1,-.6,-.1]) for h in(10,60)]
        self.L3(lw,*nm,*nt); self.at(.02); self.play(Create(fl),run_time=.5)
        self.begin_ambient_camera_rotation(rate=.012)
        self.on('One direction'); self.play(GrowArrow(al),FadeIn(lw),*[FadeIn(t) for t in nt],run_time=.8); self.on('the other is'); self.play(LaggedStart(*[FadeIn(n) for n in nm],lag_ratio=.2),run_time=1.0)
        f0=s.copy(); 
        for m in f0: m.stretch(.001,2,about_point=[0,0,P3(6,0,z0)[2]])
        self.on('and the height'); self.add(f0); self.play(Transform(f0,s),run_time=1.4)
        l1=VMobject(color=Y,stroke_width=12).set_points_smoothly([P3(h,1,RD(h)[0]+.12) for h in np.linspace(10,40,16)]); self.on('Along the straight'); self.play(Create(l1),run_time=2.0,rate_func=linear)
        t=self.fix(T("7 to 8 points",40,Y).move_to([0,3.45,0])); self.on('the ground is'); self.play(FadeIn(t),run_time=.4)
        cols(True); self.on('The hills'); self.play(Transform(f0,s),run_time=1.0)
        r=self.fix(T("up to 15",40,R).move_to([4.4,3.45,0])); self.play(FadeIn(r),run_time=.4); self.s=(f0,l1,t,r); self.fl=fl
    def c7(self):
        f0,l1,t,r=self.s; self.at(.05); self.play(FadeOut(t),FadeOut(r),run_time=.3); p=Dot3D(P3(18,1,RD(18)[0]+.3),radius=.17,color=R); p.shift(OUT*2.5); self.add(p); self.play(p.animate.shift(IN*2.5),run_time=.9,rate_func=rate_functions.ease_out_bounce)
        self.on('and then show'); ring=ParametricFunction(lambda a:P3(18+9*np.cos(a),1+.5*np.sin(a),RD(np.clip(18+9*np.cos(a),6,60))[0]+.25),t_range=[0,TAU,.1],color=W,stroke_width=6); self.play(Create(ring),run_time=1.0)
        c=self.fix(T("Choose by a rule. Show the ground around it.",40,Y).move_to([0,3.45,0])); self.on('An answer'); self.play(FadeIn(c),run_time=.5); self.at(self.dur[7]+1.3); self.stop_ambient_camera_rotation(); self.clear_all(.6)
