from film import *
from scipy.stats import norm
from scipy.optimize import brentq
ZA=1.644854; N0=500
SE=lambda p,n=N0: np.sqrt(p*(1-p)/n)
K=.4+ZA*np.sqrt(.24/N0)
def pw(x,n): p=.4+x/100; return norm.sf((.4+ZA*np.sqrt(.24/n)-p)/SE(p,n))
OPT=dict(BL=BL)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def c0(self):
        L=-3.6
        t1=T('loan form',40).move_to([L,2.9,0]); box=Rectangle(width=4.4,height=.7,stroke_color=G,stroke_width=3).move_to([L,1.95,0])
        b=Rectangle(width=4.4*.4,height=.7,stroke_width=0,fill_color=BL,fill_opacity=.9).move_to(box,aligned_edge=LEFT); n1=T('40% finish',34,BL).next_to(box,DOWN,buff=.25)
        t2=T('new form',40).move_to([L,-.3,0]); box2=box.copy().move_to([L,-1.25,0]); q2=T('?',54,Y).move_to(box2)
        dots=VGroup(*[Dot(radius=.055,color=G) for _ in range(500)]).arrange_in_grid(20,25,buff=.09).move_to([3.4,.75,0]); n2=T('500 customers',34).next_to(dots,DOWN,buff=.25)
        st=T('not significant',46,R); st=VGroup(SurroundingRectangle(st,color=R,buff=.22,stroke_width=5),st).rotate(8*DEGREES).move_to([3.4,.75,0]); bg=BackgroundRectangle(st,color=BG,fill_opacity=.85,buff=-.05)
        x=VGroup(Line(box2.get_corner(UL)+LEFT*.3+UP*.3,box2.get_corner(DR)+RIGHT*.3+DOWN*.3),Line(box2.get_corner(DL)+LEFT*.3+DOWN*.3,box2.get_corner(UR)+RIGHT*.3+UP*.3)).set_stroke(R,7)
        w=T('Was that right?',48,Y).move_to(DOWN*3.1)
        self.at(.2); self.play(FadeIn(t1),Create(box),run_time=.7); self.on('forty percent'); self.play(GrowFromEdge(b,LEFT),FadeIn(n1),run_time=1.0)
        self.on('A new form'); self.play(FadeIn(t2),Create(box2),FadeIn(q2),run_time=.7)
        self.on('five hundred'); self.play(LaggedStart(*[FadeIn(VGroup(*dots[i::20])) for i in range(20)],lag_ratio=.2),FadeIn(n2),run_time=1.4)
        self.on('no significant'); self.play(FadeIn(bg),FadeIn(st,scale=1.8),run_time=.5)
        self.on('cancels'); self.play(Create(x),run_time=.7); self.on('Was that'); self.play(Write(w),run_time=.8)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- densities (x: percent, y: density to scale)
    X=lambda self,p: (p-42.5)*.72
    Y0=-2.3
    def pt(self,p,m): s=SE(m)*100; return [self.X(100*p),self.Y0+norm.pdf(100*p,100*m,s)*23,0]
    def curve(self,m,c,w=5): return VMobject(color=c,stroke_width=w).set_points_smoothly([self.pt(p,m) for p in np.linspace(.335,.515,90)])
    def area(self,m,a,b,c,op=.6):
        g=np.linspace(a,b,60); return Polygon(*[self.pt(p,m) for p in g],[self.X(100*b),self.Y0,0],[self.X(100*a),self.Y0,0],stroke_width=0,fill_color=c,fill_opacity=op)
    def base(self):
        self.axf=VGroup(Line([self.X(33.8),self.Y0,0],[self.X(51.2),self.Y0,0],color=G,stroke_width=3),
            *[VGroup(Line([self.X(v),self.Y0-.1,0],[self.X(v),self.Y0+.1,0],color=G,stroke_width=3),T(f'{v}%',30,W).move_to([self.X(v),self.Y0-.42,0])) for v in (35,40,45,50)],
            T('sample rate, 500 customers',30,G).move_to([0,self.Y0-1.1,0]))
        x=self.X(100*K); self.ln=Line([x,self.Y0,0],[x,3.05,0],color=W,stroke_width=5); self.lnl=T('43.6%',34,W).move_to([x,3.35,0])
        self.h0=self.curve(.40,BL); self.tail=self.area(.40,K,.505,R,.8)
    def need(self):
        if hasattr(self,'h0'): return
        self.base(); self.add(self.axf,self.ln,self.lnl,self.h0,self.tail)
    def c1(self):
        self.base(); q=T('What could it have seen?',44,Y).move_to([-3.2,3.3,0]).scale_to_fit_width(5.4); no=T('nothing changed',34,BL).move_to([-4.75,2.0,0])
        self.at(.15); self.play(Write(q),run_time=1.0); self.on('If nothing'); self.play(FadeIn(self.axf),FadeIn(no),run_time=.7)
        self.on('the sample rate'); self.play(Create(self.h0),run_time=1.0)
        rng=np.random.default_rng(3); d=VGroup(*[Dot([self.X(v),self.Y0+.14+.0*v,0],radius=.07,color=W) for v in rng.normal(40,2.19,22)])
        self.play(LaggedStart(*[FadeIn(m,shift=DOWN*1.2) for m in d],lag_ratio=.07),run_time=1.0)
        self.on('only beyond',-.6); self.play(Create(self.ln),FadeOut(d),run_time=.7); self.on('forty three'); self.play(FadeIn(self.lnl),run_time=.4)
        self.play(FadeIn(self.tail),run_time=.5); s=T('success',34,W).move_to([self.X(100*K)+1.5,2.6,0]); self.play(FadeIn(s,shift=RIGHT*.3),run_time=.4)
        self.end(); self.play(FadeOut(q),FadeOut(no),FadeOut(s),run_time=.35)
    def beta(self,rt):
        m=self.m.get_value(); return norm.cdf((K-m)/SE(m))
    def c2(self):
        self.need(); self.m=ValueTracker(.40); self.op=ValueTracker(0)
        self.ha=always_redraw(lambda: self.curve(self.m.get_value(),Y)); self.ar=always_redraw(lambda: self.area(self.m.get_value(),.335,K,Y,.5*self.op.get_value()))
        self.on('truly better'); self.play(self.h0.animate.set_stroke(opacity=.45),self.tail.animate.set_fill(opacity=.3),run_time=.4); self.add(self.ar,self.ha)
        self.on('two points',-.35); self.play(self.m.animate.set_value(.42),run_time=1.4)
        self.l2=T('truth: 42%',36,Y).move_to([self.X(47.4),1.4,0]); self.play(FadeIn(self.l2),run_time=.4)
        self.on('Most of it'); self.play(self.op.animate.set_value(1),run_time=1.3)
        self.on('before the line',.2); self.play(Indicate(self.ln,color=W,scale_factor=1.05),run_time=.7)
        self.bl=M(r'\beta',60,Y).move_to([-5.6,2.75,0]); self.on('beta'); self.play(FadeIn(self.bl,scale=1.4),run_time=.4)
        self.on('the chance'); s=T('improvement missed',34,Y).move_to([-4.75,2.05,0]); self.play(FadeIn(s),run_time=.5)
        self.on('seventy seven'); self.bn=T('= 77%',50,Y).next_to(self.bl,RIGHT,buff=.25); self.play(FadeIn(self.bn,scale=1.3),run_time=.5); self.miss=s
        self.end()
    def c3(self):
        if not hasattr(self,'m'):
            self.need(); self.m=ValueTracker(.42); self.op=ValueTracker(1); self.ha=always_redraw(lambda: self.curve(self.m.get_value(),Y)); self.ar=always_redraw(lambda: self.area(self.m.get_value(),.335,K,Y,.5)); self.add(self.ar,self.ha)
            self.bl=M(r'\beta',60,Y).move_to([-5.6,2.75,0]); self.bn=T('= 77%',50,Y).next_to(self.bl,RIGHT,buff=.25); self.l2=T('truth: 42%',36,Y).move_to([self.X(47.4),1.4,0]); self.miss=T('improvement missed',34,Y).move_to([-4.75,2.05,0]); self.add(self.bl,self.bn,self.l2,self.miss)
        cache={i:T(f'= {i}%',50,Y).move_to(self.bn,aligned_edge=LEFT) for i in range(26,78)}
        live=always_redraw(lambda: cache[int(round(100*self.beta(0)))])
        self.on('five points',-.2); l3=T('truth: 45%',36,Y).move_to([self.X(49.6),1.4,0]); self.remove(self.bn); self.add(live)
        self.play(FadeOut(self.l2),run_time=.2); self.play(self.m.animate.set_value(.45),run_time=2.0); self.play(FadeIn(l3),run_time=.3)
        self.on('twenty seven'); self.play(Indicate(live,color=W,scale_factor=1.2) if False else Flash([-4.5,2.75,0],color=Y,line_length=.3,flash_radius=1.1),run_time=.7)
        self.on('large effects',.1); self.play(Indicate(l3,color=W,scale_factor=1.15),run_time=.7)
        self.on('It was read'); self.play(FadeOut(l3),run_time=.2); self.play(self.m.animate.set_value(.42),run_time=1.6); self.play(FadeIn(self.l2),run_time=.3)
        self.end(); self.clear_all()
    # ---------------------------------------------------------- landscape
    def land(self):
        self.set_camera_orientation(phi=64*DEGREES,theta=-116*DEGREES,zoom=.86)
        self.ax=ThreeDAxes(x_range=[0,6,2],y_range=[0,6000,2000],z_range=[0,1,.5],x_length=6.4,y_length=5.6,z_length=3.5,axis_config={'color':G,'include_tip':False,'stroke_width':3})
        self.ax.shift(-self.ax.c2p(3,3000,.42)+RIGHT*1.7); c=self.ax.c2p
        self.floor=Polygon(c(0,0,0),c(6,0,0),c(6,6000,0),c(0,6000,0),stroke_color=G,stroke_width=2,fill_color=W,fill_opacity=.04)
        lb=lambda s,p,z=30,cl=W: T(s,z,cl).move_to(c(*p))
        self.lx=VGroup(*[lb(str(v),(v,-420,0)) for v in (2,4,6)],lb('rise, points',(3.2,-1250,0),32))
        self.ly=VGroup(*[lb(f'{v}',(-.55,v,0)) for v in (2000,4000,6000)],lb('customers',(-1.75,3300,0),32))
        self.lz=VGroup(lb('1',(-.0,6000,1.09)),lb('0.5',(-.35,6300,.5)))
        self.lz[0].move_to(c(-.3,6200,1)); self.zax=Line(c(0,6000,0),c(0,6000,1),color=G,stroke_width=3)
        self.sf=surf(self.ax,lambda u,v: pw(u,v),[0,6],[200,6000],18,.8,('#46A6C0','#378EA6')); self.c=c
    def c4(self):
        self.land(); ax=self.ax
        self.at(.1); self.play(FadeIn(self.floor),run_time=.6); hx=self.fix(T('height = chance of detection',36,W).to_corner(UL,buff=.4)); self.on('chance of',.1); self.play(FadeIn(hx),run_time=.5)
        for g in (self.lx,self.ly,self.lz): self.add_fixed_orientation_mobjects(*g); self.remove(*g)
        self.on('size of the effect'); self.play(Create(ax.x_axis),FadeIn(self.lx),run_time=.8)
        self.on('number of customers'); self.play(Create(ax.y_axis),FadeIn(self.ly),run_time=.8)
        self.on('Together'); t=self.sf.copy(); o=self.c(0,0,0)
        self.play(UpdateFromAlphaFunc(self.sf,lambda m,a:m.become(t).stretch(max(a,.01),2,about_point=o)),run_time=1.8); self.sf.become(t)
        self.begin_ambient_camera_rotation(rate=.02)
        self.on('Its height'); self.play(Create(self.zax),FadeIn(self.lz),run_time=.6)
        p=(4,2500); s=ValueTracker(0); self.play(Indicate(hx,color=Y,scale_factor=1.08),run_time=.5)
        dot=Dot3D(self.c(4,1000,pw(4,1000)),radius=.09,color=W); ln=Line(self.c(4,1000,0),self.c(4,1000,pw(4,1000)),color=W,stroke_width=6); self.play(Create(ln),run_time=.5); self.play(FadeIn(dot),run_time=.3)
        self.end(); self.stop_ambient_camera_rotation(); self.play(FadeOut(dot),FadeOut(ln),FadeOut(hx),run_time=.3)
    def need3(self):
        if hasattr(self,'sf'): return
        self.land(); self.add(self.floor,self.ax.x_axis,self.ax.y_axis,self.zax,self.sf); self.add_fixed_orientation_mobjects(*self.lx,*self.ly,*self.lz)
    def slice(self):
        g=np.linspace(0,6,31); self.sl=VGroup(*[wall(self.ax,[(a,500,pw(a,500)),(b,500,pw(b,500))],R,.75).set_stroke(width=0) for a,b in zip(g,g[1:])])
        self.top=VMobject(color=R,stroke_width=6).set_points_smoothly([self.c(a,500,pw(a,500)) for a in g])
    def c5(self):
        self.need3(); self.slice(); s500=self.fix(T('500 customers',38,R).to_corner(UL,buff=.4))
        self.on('five hundred'); self.play(LaggedStart(*[FadeIn(m) for m in self.sl],lag_ratio=.1),FadeIn(s500),self.sf.animate.set_fill(opacity=.35),run_time=1.3); self.play(Create(self.top),run_time=.6)
        s=ValueTracker(0); d=Dot3D(radius=.11,color=W).add_updater(lambda m:m.move_to(self.c(s.get_value(),500,pw(s.get_value(),500)))); d.update(); self.add(d)
        self.on('At two'); self.play(s.animate.set_value(2),run_time=1.0); d.clear_updaters(); h=pw(2,500)
        q=self.fix(T('2 points: 23%',38,W).next_to(s500,DOWN,buff=.25,aligned_edge=LEFT)); self.on('a little under'); self.play(FadeIn(q),run_time=.5)
        st=Line(self.c(2,500,h),self.c(2,500,1),color=Y,stroke_width=10); self.on('The missing'); self.play(Create(st),run_time=1.2)
        b=self.fix(VGroup(T('missed:',38,Y),M(r'\beta=77\%',46,Y)).arrange(RIGHT,buff=.25).next_to(q,DOWN,buff=.3,aligned_edge=LEFT)); self.on('beta',-.3); self.play(FadeIn(b,scale=1.4),run_time=.5)
        self.end(); self.dd=d; self.play(FadeOut(st),FadeOut(b),FadeOut(q),FadeOut(s500),run_time=.3)
    def con(self):
        f=lambda x: brentq(lambda n: pw(x,n)-.9,30,1e6)
        x0=brentq(lambda x:f(x)-6000,1.2,3); g=np.linspace(6,x0,60); return VMobject(color=Y,stroke_width=9).set_points_as_corners([self.c(x,f(x),.905) for x in g])
    def c6(self):
        self.need3(); 
        if not hasattr(self,'dd'): self.slice(); self.add(self.sl,self.top); self.dd=Dot3D(self.c(2,500,pw(2,500)),radius=.11,color=W); self.add(self.dd); self.sf.set_fill(opacity=.35)
        cn=self.con(); self.cn=cn; h=self.fix(M(r'\beta=10\%',46,Y).to_corner(UL,buff=.4))
        self.at(.1); self.play(self.sf.animate.set_fill(opacity=.7),self.sl.animate.set_fill(opacity=.25),run_time=.6); self.on('draw the line',.2); self.play(Create(cn),FadeIn(h),run_time=1.4)
        def mark(x,n,y,l):
            p=self.c(x,n,.905); d=Dot3D(p,radius=.11,color=Y); a=Line(p,self.c(x,n,0),color=Y,stroke_width=5); b=DashedLine(self.c(x,n,0),self.c(0,n,0),color=Y,stroke_width=4)
            r=Rectangle(width=n/5141*2.15,height=.36,stroke_width=0,fill_color=Y,fill_opacity=.9).move_to([-6.3,y-.5,0],aligned_edge=LEFT); t=T(l,34,W).move_to([-6.3,y,0],aligned_edge=LEFT); v=T(f'{n}',36,Y).next_to(r,RIGHT,buff=.2)
            self.fix(r,t,v); return d,a,b,r,t,v
        m=mark(4,1286,2.3,'4 points'); self.on('four points'); self.play(FadeIn(m[0],scale=2),Create(m[1]),FadeIn(m[4]),run_time=.6); self.play(Create(m[2]),run_time=.6)
        self.on('thirteen hundred',-.3); self.play(GrowFromEdge(m[3],LEFT),FadeIn(m[5]),run_time=.6)
        m2=mark(2,5141,1.15,'2 points'); self.on('For two'); self.play(FadeIn(m2[0],scale=2),Create(m2[1]),FadeIn(m2[4]),run_time=.6); self.play(Create(m2[2]),run_time=.4)
        self.on('more than five',.1); self.play(GrowFromEdge(m2[3],LEFT),run_time=.9); self.play(FadeIn(m2[5]),run_time=.3)
        f1=self.fix(para(['half the effect,','4 × the data'],36,W,.18).move_to([-6.3,-.5,0],aligned_edge=LEFT)); self.on('Halve'); self.play(FadeIn(f1),run_time=.6)
        self.on('four times'); self.play(Indicate(m2[3],color=W,scale_factor=1.06),run_time=.9)
        self.end(); self.play(*[FadeOut(x) for x in (*m,*m2,f1,h)],run_time=.4)
    def c7(self):
        self.need3()
        if not hasattr(self,'cn'): self.cn=self.con(); self.add(self.cn); self.slice(); self.add(self.sl,self.top); self.dd=Dot3D(self.c(2,500,pw(2,500)),radius=.11,color=W); self.add(self.dd)
        z9=self.c(0,0,.9)[2]; lo=[f for f in self.sf if f.get_center()[2]<z9]
        l1=self.fix(T('How small an effect would still matter?',42,Y).move_to(UP*3.35)); l2=self.fix(T('blind',46,R).move_to([-4.9,.4,0]))
        self.begin_ambient_camera_rotation(rate=.02); self.on('how small'); self.play(FadeIn(l1),run_time=.7)
        self.on('could not'); self.play(*[f.animate.set_fill("#4A2320",opacity=.75) for f in lo],FadeOut(self.sl),FadeOut(self.top),run_time=.9)
        self.on('finding nothing'); w=self.fix(T('Below the line, “found nothing” says little.',36,W).move_to(DOWN*3.4)); self.play(FadeIn(w),self.dd.animate.scale(1.6),run_time=.6); self.play(Flash(self.dd.get_center(),color=W),run_time=.7)
        self.at(self.dur[self.cur]+1.8); self.stop_ambient_camera_rotation(); self.clear_all(.5)
