from film import *
L=3.9
class Stage(Base):
    """3D picture centred on the world origin, drawn at screen offset off; flat things through fix()."""
    def stage(self,sx=-3.2,sy=-.3,phi=66,theta=-40):
        cam=self.camera; self.ox=ValueTracker(sx); self.oy=ValueTracker(sy); pp=type(cam).project_points; vt=type(cam).get_value_trackers
        cam.project_points=lambda p: pp(cam,p)+np.array([self.ox.get_value(),self.oy.get_value(),0.])
        cam.get_value_trackers=lambda: vt(cam)+[self.ox,self.oy]
        self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES)
    def ori(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else VGroup(*m)
    def hud(self,fn): m=always_redraw(fn); self.add_fixed_in_frame_mobjects(m); self.remove(m); return m
    def live(self,m,fn):
        def u(x):
            v=fn()
            if abs(v-x.get_value())>1e-9: x.set_value(v); self.camera.add_fixed_in_frame_mobjects(x)
        m.add_updater(u); return m
    def ball(self,fn):
        m=always_redraw(fn); self.camera.add_fixed_orientation_mobjects(m); return m
    def drop(self,*ms,rt=.5,also=()):
        for m in ms: m.clear_updaters()
        self.play(*[FadeOut(m) for m in ms],*also,run_time=rt)
def frame2(x0,y0,w,h,xr,yr):
    """flat axes: returns group and map (x,y)->screen"""
    c=lambda x,y: np.array([x0+w*(x-xr[0])/(xr[1]-xr[0]),y0+h*(y-yr[0])/(yr[1]-yr[0]),0])
    return VGroup(Line(c(xr[0],yr[0]),c(xr[1],yr[0]),color=G,stroke_width=3),Line(c(xr[0],yr[0]),c(xr[0],yr[1]),color=G,stroke_width=3)),c

V=lambda a,b,r=-.2:324*a*a+64*b*b+288*a*b*r
sd=lambda w,r=-.2:np.sqrt(V(w,1-w,r))
wmin=lambda r:max(0.,(64-144*r)/(388-288*r))
HZ=.0098
P=lambda a,b,z=0: np.array([L*(a-.5),L*(b-.5),HZ*z-1.3])
WW=np.linspace(0,1,41)
class Film(Stage):
    def construct(self):
        self.stage(0,.0,phi=66,theta=-135); self.r=ValueTracker(-.2); self.w=ValueTracker(0); self.zm=ValueTracker(0); self.run()
    def wallp(self): r=self.r.get_value(); return Polygon(*[P(w,1-w,V(w,1-w,r)) for w in WW],P(1,0),P(0,1),color=R,fill_opacity=.6,stroke_width=5)
    def surface(self): return Surface(lambda u,v:P(u,v,V(u,v)),u_range=[0,1],v_range=[0,1],resolution=(16,16),fill_opacity=.45,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G)
    def c(self,x,y):
        z=self.zm.get_value(); X=1-.5*z; lo=5*z; hi=19-9*z
        return np.array([1.6+4.4*x/X,-2.2+4.2*(y-lo)/(hi-lo),0])
    def panel(self):
        self.fr=VGroup(Line([1.6,-2.2,0],[6.0,-2.2,0],color=G,stroke_width=3),Line([1.6,-2.2,0],[1.6,2.0,0],color=G,stroke_width=3))
        self.ti=T("standard deviation, %",30).move_to([3.9,2.4,0]); self.xl=T("weight of shares",28).move_to([3.8,-3.15,0])
        self.k0=M("0",28,G).move_to([1.6,-2.5,0]); self.xa=M(r"100\%",28,G).move_to([5.9,-2.5,0]); self.xb=M(r"50\%",28,G).move_to([5.9,-2.5,0])
        self.lo5=M("5",28,G).move_to([1.3,-2.2,0]); self.l8=M("8",32,W).move_to([1.3,0,0]); self.l18=M("18",32,W).move_to([6.35,self.c(1,18)[1],0])
        self.l8.add_updater(lambda m:m.move_to([1.3,self.c(0,8)[1],0])); self.l8.update()
        self.fix(self.fr,self.ti,self.xl,self.k0,self.xa,self.xb,self.lo5,self.l8,self.l18)
        def cu():
            X=1-.5*self.zm.get_value(); r=self.r.get_value(); hi=19-9*self.zm.get_value()
            ws=np.linspace(0,X,400); X=ws[sd(ws,r)<=hi].max(); return VMobject(color=R,stroke_width=6).set_points_as_corners([self.c(w,sd(w,r)) for w in np.linspace(0,X,60)])
        self.cv=self.hud(cu); g=self.w.get_value; ro=self.r.get_value
        self.b2=self.hud(lambda:Dot(self.c(g(),sd(g(),ro())),radius=.14,color=Y))
        self.b3=self.ball(lambda:Dot(P(g(),1-g(),V(g(),1-g(),ro())),radius=.13,color=Y))
        self.d8=self.hud(lambda:DashedLine(self.c(0,8),self.c(1-.5*self.zm.get_value(),8),color=W,stroke_width=3,dash_length=.14))
        self.pn=[self.fr,self.ti,self.xl,self.k0,self.lo5,self.xb,self.l8,self.cv,self.d8]
    # ---- clips
    def c0(self):
        rg=np.random.default_rng(5); k=.075; y0=-1.05; g={}
        for n,x,mu,s,col in (("shares",-2.9,9,18,BL),("bonds",2.0,5,8,BL)):
            z=rg.normal(size=70); z=(z-z.mean())/z.std(); z=np.clip(z,-2.1,2.1)
            d=VGroup(*[Dot([x+rg.uniform(-.85,.85),y0+k*(mu+s*v),0],radius=.055,color=col,fill_opacity=.75) for v in z])
            m=Line([x-1,y0+k*mu,0],[x+1,y0+k*mu,0],color=W,stroke_width=4)
            br=DoubleArrow([x+1.35,y0+k*(mu-s),0],[x+1.35,y0+k*(mu+s),0],color=Y,buff=0,stroke_width=5,tip_length=.18)
            br=Line([x+1.3,y0+k*mu,0],[x+1.3,y0+k*(mu+s),0],color=Y,stroke_width=7)
            g[n]=(d,m,br,T(n,40).move_to([x,3.2,0]),M(f"{s}\\%",46,Y).next_to(br,RIGHT,buff=.25)); self.fix(*g[n])
        yr=T("yearly return",30,G).move_to([-5.45,y0+k*9,0]); self.fix(yr)
        for n in ("shares","bonds"):
            self.on('shares or' if n=="shares" else 'bonds.',-.2); self.play(FadeIn(g[n][3]),LaggedStart(*[FadeIn(q,scale=2) for q in g[n][0]],lag_ratio=.02),run_time=.55)
        self.on('The standard'); self.play(FadeIn(yr),Create(g["shares"][1]),Create(g["bonds"][1]),run_time=.8)
        self.on('eighteen',-.4); self.play(Create(g["shares"][2]),FadeIn(g["shares"][4]),run_time=.8)
        self.on('and eight'); self.play(Create(g["bonds"][2]),FadeIn(g["bonds"][4]),run_time=.7)
        bx=RoundedRectangle(width=4.3,height=6.6,corner_radius=.2,color=Y,stroke_width=4).move_to([2.5,.15,0]); q=T("safest?",44,Y).move_to([5.6,2.4,0]); self.fix(bx,q)
        self.on('the safest'); self.play(Create(bx),run_time=1); self.on('Is he'); self.play(FadeIn(q,scale=1.4),*[m.animate.set_opacity(.3) for m in g["shares"][:3]],run_time=.6)
        self.gone=[*g["shares"],*g["bonds"],yr,bx,q]
    def c1(self):
        self.drop(*self.gone,rt=.5)
        E=lambda p,q,c,w:Line(P(*p),P(*q),color=c,stroke_width=w)
        self.ed=[E((0,0),(1,0),W,4),E((0,0),(0,1),W,4),E((1,0),(1,1),G,2),E((0,1),(1,1),G,2)]
        self.lb=self.ori(T("shares",32).move_to(P(.5,-.16)),T("bonds",32).move_to(P(-.16,.5))); self.nu=self.ori(M("0",28,G).move_to(P(-.07,-.07)),M("1",28,G).move_to(P(1.07,-.05)),M("1",28,G).move_to(P(-.05,1.07)))
        self.play(Create(self.ed[0]),FadeIn(self.lb[0]),FadeIn(self.nu[0]),run_time=.8)
        self.on('bonds on'); self.play(Create(self.ed[1]),FadeIn(self.lb[1]),FadeIn(self.nu[1:]),run_time=.8); self.play(Create(self.ed[2]),Create(self.ed[3]),run_time=.6)
        st=VGroup(*[Line(P(a,b),P(a,b,V(a,b)),color=Y,stroke_width=4) for a in (.2,.4,.6,.8,1) for b in (.2,.4,.6,.8,1)])
        self.on('Above every',-.1); self.play(LaggedStart(*[Create(x) for x in st],lag_ratio=.1),run_time=2)
        vl=T("variance",34,BL).move_to([-3.6,2.3,0]); self.fix(vl); self.sf=self.surface()
        self.on('the variance'); self.play(FadeIn(self.sf),FadeIn(vl),FadeOut(st),run_time=1); self.vl=vl
        s=ValueTracker(0); d=self.ball(lambda:Dot(P(s.get_value(),.0,V(s.get_value(),0)),radius=.13,color=Y))
        self.on('starts at'); self.play(FadeIn(d,scale=2),run_time=.5); self.on('climbs',-.2); self.play(s.animate.set_value(1),run_time=1.9); self.d=d
    def c2(self):
        ln=Line(P(0,1),P(1,0),color=Y,stroke_width=8); bt=M("a_1+a_2=1",44,Y).move_to([3.6,2.6,0]); self.fix(bt)
        self.drop(self.d,rt=.4); self.on('add up'); self.play(FadeIn(bt),run_time=.6)
        self.on('straight line'); self.play(Create(ln),run_time=1.2); self.ln=ln
        self.wl=always_redraw(self.wallp); s2=self.sf.copy().set_opacity(.18)
        self.on('Cut the'); self.play(FadeIn(self.wl),self.sf.animate.set_fill(opacity=.2),run_time=1.1)
        self.panel(); self.on('The cut is',-.5); self.play(self.ox.animate.set_value(-3.35),FadeOut(bt),FadeOut(self.vl),*[FadeIn(m) for m in (self.fr,self.ti,self.xl,self.k0,self.xa)],run_time=1)
        self.play(Create(self.cv.copy() if 0 else self.fix(self.cv.copy().clear_updaters())),run_time=.9); self.remove(self.mobjects[-1]); self.add(self.cv)
        self.on('bonds only'); self.play(FadeIn(self.l8,scale=1.4),Indicate(self.lb[1],color=Y),run_time=.7)
        self.on('shares only'); self.play(FadeIn(self.l18,scale=1.4),Indicate(self.lb[0],color=Y),run_time=.7)
    def c3(self):
        self.play(FadeIn(self.b2,scale=2),FadeIn(self.b3,scale=2),run_time=.5); self.l18.clear_updaters()
        self.on('buy some'); self.play(FadeIn(self.d8),run_time=.3)
        self.play(self.zm.animate.set_value(1),FadeOut(self.l18),FadeOut(self.xa),FadeIn(self.xb),FadeIn(self.lo5),run_time=1.4)
        self.on('and yet'); self.play(self.w.animate.set_value(.208),run_time=2)
        c=self.c(.208,sd(.208)); v=DashedLine(c,[c[0],-2.2,0],color=Y,stroke_width=3); a=M(r"21\%",36,Y).move_to([c[0],-2.5,0]); b=M("6.7",44,Y).next_to(c,UR,buff=.12).shift(DOWN*.5+RIGHT*.15); self.fix(v,a,b)
        self.on('twenty one',-.2); self.play(Create(v),FadeIn(a),run_time=.6); self.on('six point'); self.play(FadeIn(b,scale=1.4),run_time=.5)
        self.on('Bonds alone'); self.d8.clear_updaters(); self.play(Indicate(self.l8,color=Y,scale_factor=1.6),Indicate(self.d8,color=Y),run_time=1); self.x3=[v,a,b]
        self.on('The trustee'); self.play(Indicate(b,color=W),run_time=.8)
    def c4(self):
        self.drop(self.b2,self.xb,*self.x3,*self.pn,rt=.5); self.play(self.w.animate.set_value(.2),run_time=.4)
        u=.056; y0=-2.7; Bx=lambda x,lo,hi,c,o=.85:Rectangle(width=1.3,height=u*(hi-lo),stroke_width=2,stroke_color=c,fill_color=c,fill_opacity=o).move_to([x,y0+u*(lo+hi)/2,0])
        A=Bx(2.0,0,64,BL); la=M("64",44).move_to(A); n1=T("bonds only",28).move_to([2.0,-3.1,0]); n2=T("20% shares",28).move_to([4.6,-3.1,0])
        ti=T("variance",34).move_to([3.3,2.6,0]); B=Bx(4.6,0,64,BL); lb=M("41",44).move_to(Bx(4.6,0,40.96,BL)); S=Bx(4.6,40.96,53.92,Y); ls=M("+13",38,BG).move_to(S); K=Bx(4.6,44.7,53.92,R,.9); lk=M("-9",38,R).next_to(K,RIGHT,buff=.25)
        ls.set_color("#111111"); hi=DashedLine([1.3,y0+u*64,0],[5.4,y0+u*64,0],color=G,stroke_width=3); to=Line([3.9,y0+u*44.7,0],[5.3,y0+u*44.7,0],color=W,stroke_width=7); lt=M("45",48).next_to(to,LEFT,buff=.15)
        S2=Bx(4.6,40.96,44.7,Y); self.fix(A,la,n1,n2,ti,B,lb,S,ls,K,lk,hi,to,lt,S2)
        self.on('Take twenty',-.2); self.play(FadeIn(ti),FadeIn(n1),FadeIn(A),FadeIn(la),FadeIn(hi),run_time=.7); self.play(FadeIn(n2),FadeIn(B),run_time=.5)
        self.on('the bond part'); self.play(Transform(B,Bx(4.6,0,40.96,BL)),run_time=1.4); self.on('forty one',-.1); self.play(FadeIn(lb),run_time=.4)
        self.on('Shares add'); self.play(FadeIn(S,shift=DOWN*.4),FadeIn(ls),run_time=.8)
        self.on('The covariance'); self.play(FadeIn(K),FadeOut(ls),run_time=.7); self.on('takes away',-.1); self.play(FadeIn(lk),run_time=.4)
        self.add(S2,to); self.remove(S); self.play(FadeOut(K,shift=RIGHT*.9),FadeIn(to),FadeIn(lt),run_time=.8); self.x4=[A,la,n1,n2,ti,B,lb,S2,lk,hi,to,lt]
    def rho(self):
        a=M(r"\rho=",46).move_to([3.4,3.3,0]); n=DecimalNumber(-.2,2,font_size=46,color=W,include_sign=False).next_to(a,RIGHT,buff=.2); self.fix(a,n); self.live(n,lambda:round(self.r.get_value(),2)); return a,n
    def c5(self):
        self.d8.add_updater(lambda m:None); self.drop(*self.x4,rt=.4,also=[FadeOut(self.b3),FadeOut(self.sf)]); self.zm.set_value(1); self.panel(); self.rn=self.rho(); r=self.r.get_value
        self.mn=self.hud(lambda:Dot(self.c(wmin(r()),sd(wmin(r()),r())),radius=.14,color=Y)); self.m3=self.ball(lambda:Dot(P(wmin(r()),1-wmin(r()),V(wmin(r()),1-wmin(r()),r())),radius=.13,color=Y))
        self.play(*[FadeIn(m) for m in self.pn],*[FadeIn(m) for m in self.rn],FadeIn(self.mn),FadeIn(self.m3),run_time=.6)
        self.on('The valley'); self.play(self.r.animate.set_value(0),run_time=1.7)
        self.on('still there'); self.play(Flash(self.fix(Dot(self.mn.get_center(),radius=.01,color=Y)),color=Y,flash_radius=.35) if 0 else Indicate(self.rn[0],color=Y),run_time=.7)
        self.on('Even at'); self.play(self.r.animate.set_value(.2),run_time=1.3); self.on('it is there',-.1); self.play(Indicate(self.rn[0],color=Y),run_time=.7)
    def c6(self):
        self.play(self.r.animate.set_value(8/18),run_time=1.4)
        f=M(r"=\tfrac{8}{18}",46,Y).next_to(self.rn[1],RIGHT,buff=.2); self.fix(f); self.on('eight divided',-.2); self.play(FadeIn(f),run_time=.6)
        self.on('From here',-.3); self.play(FadeOut(f),self.r.animate.set_value(.7),run_time=1.1)
        self.w.set_value(0); self.b2.update(); self.b3.update(); self.play(FadeIn(self.b2),FadeOut(self.mn),FadeIn(self.b3),FadeOut(self.m3),run_time=.3); self.on('any purchase',.1); self.play(self.w.animate.set_value(.3),run_time=1.8)
    def c7(self):
        self.play(self.r.animate.set_value(-.2),self.w.animate.set_value(0),FadeIn(self.sf.set_fill(opacity=.3)),run_time=.9)
        self.on('safer',-.6); self.play(self.w.animate.set_value(.208),run_time=1.5)
        t=T("Judge a risk by what it adds to the whole.",40,Y).move_to([0,-3.65,0]).shift(UP*.05); self.fix(t)
        self.on('What it adds'); self.play(FadeOut(self.xl),FadeIn(t),run_time=.7); self.on('how it moves',-.2); self.play(Indicate(self.rn[0],color=Y),Indicate(self.wl if 0 else self.lb[0],color=Y),run_time=.8); self.end(); self.wait(.8)
