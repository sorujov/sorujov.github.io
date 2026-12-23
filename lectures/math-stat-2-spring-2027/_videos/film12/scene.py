from film import *
SE=100*np.sqrt(.14*.86/600); D=1.96*SE       # 1.417 and 2.776 points
g0=lambda u:np.exp(-u*u/2)/np.sqrt(2*np.pi)/SE
def curve(p,c,w=6): return VMobject(stroke_color=c,stroke_width=w).set_points_as_corners([np.array(q,float) for q in p])
X=lambda v:(v-12.5)*1.02; Y0=-1.9; H=lambda h:Y0+h*15
class Film(Base):
    def construct(self): self.flat(); self.run()
    def c0(self):
        GX=lambda v:(v-10)*.5; gl=VGroup(Line([GX(0),2.75,0],[GX(20),2.75,0],color=G,stroke_width=8),*[M(f"{v}\\%",32,G).move_to([GX(v)+(0),2.3,0]) for v in(0,20)]); nm=T("customers with outages",34).move_to([GX(4.6),3.3,0])
        fz=Line([GX(10),2.75,0],[GX(20),2.75,0],color=R,stroke_width=14); ft=T("fine",38,R).move_to([GX(17),3.3,0]); lim=VGroup(Line([GX(10),2.5,0],[GX(10),3.0,0],color=R,stroke_width=6),M(r"10\%",36,R).move_to([GX(10),2.2,0]))
        self.play(Create(gl[0]),FadeIn(gl[1:]),FadeIn(nm),run_time=.8); self.on("will fine"); self.play(Create(fz),FadeIn(ft),run_time=.8)
        d=VGroup(*[Dot(radius=.07,color=BL) for _ in range(600)]).arrange_in_grid(20,30,buff=.055).move_to([0,-.6,0])
        self.on("ten percent"); self.play(FadeIn(lim,scale=1.2),run_time=.6)
        self.on("random sample"); self.play(LaggedStart(*[FadeIn(m) for m in d],lag_ratio=.002),run_time=1.0)
        rng=np.random.default_rng(5); ix=rng.choice(600,84,replace=False); self.on("fourteen percent"); self.play(*[d[i].animate.set_color(R) for i in ix],run_time=.7)
        s=T("600 customers: 14%",40).move_to([0,-3.3,0]); mk=Triangle(color=Y,fill_opacity=1,stroke_width=0).scale(.17).rotate(PI).move_to([GX(14),3.02,0]); self.play(FadeIn(s),FadeIn(mk,shift=DOWN*.4),run_time=.5)
        self.on("The operator's"); box=RoundedRectangle(width=12.4,height=5.4,corner_radius=.3,stroke_color=G,stroke_width=4,fill_color=G,fill_opacity=.12).move_to([0,-.35,0])
        s2=T("your sample: 14%",38).move_to([-3.6,-2.4,0]); self.play(FadeOut(s),*[FadeOut(m) for m in(lim,gl,nm,fz,ft,mk)],d.animate.scale(.7).move_to([-3.6,-.2,0]),run_time=.9)
        self.on("your sample"); self.play(FadeIn(s2),run_time=.4); self.on("What can"); self.play(Create(box),run_time=.9)
        a=T("all customers",44,Y).move_to([0,3.2,0]); q=M(r"?\,\%",110,Y).move_to([3.2,-.2,0]); self.on("all our"); self.play(FadeIn(a),FadeIn(q,scale=1.4),run_time=.6); self.end(); self.clear_all(.35)
    def bell(self,p=12):
        ax=Line([X(7),Y0,0],[X(18.6),Y0,0],color=G,stroke_width=3); tk=VGroup(*[M(f"{v}\\%",32,G).move_to([X(v),Y0-.4,0]) for v in(8,10,12,14,16,18)]); nm=T("sample share",32,G).move_to([X(16.6),Y0-1.1,0])
        c=curve([(X(p+u*SE),H(g0(u)),0) for u in np.linspace(-3.4,3.4,120)],BL,7); tr=DashedLine([X(p),Y0,0],[X(p),2.95,0],color=R,stroke_width=5); tl=T("truth: 12%",38,R).move_to([X(p),3.3,0]); return ax,tk,nm,c,tr,tl
    def c1(self):
        ax,tk,nm,c,tr,tl=self.bell(); self.play(Create(ax),FadeIn(tk),FadeIn(nm),run_time=.7); self.on("say twelve"); self.play(Create(tr),FadeIn(tl),run_time=.7)
        self.on("Samples of"); rng=np.random.default_rng(8); cnt={}; dots=VGroup(); an=[]
        for v in rng.binomial(600,.12,170)/6:
            b=round(v/.5)*.5; k=cnt.get(b,0); cnt[b]=k+1; m=Dot([X(b),2.9,0],radius=.075,color=BL); dots.add(m); an.append(Succession(FadeIn(m,run_time=.05),m.animate(rate_func=rate_functions.ease_in_quad).move_to([X(b),Y0+.088+k*.176,0])))
        self.play(LaggedStart(*an,lag_ratio=.012),run_time=2.9)
        self.on("bell curve"); self.play(Create(c),dots.animate.set_opacity(.4),run_time=1.0)
        self.on("its standard error"); y=H(g0(1)); a=DoubleArrow([X(12),y,0],[X(12+SE),y,0],buff=0,color=Y,stroke_width=6,tip_length=.2); t=T("standard error: 1.4 points",31,Y).next_to([X(12+SE),y,0],RIGHT,buff=.35)
        self.play(GrowFromPoint(a,[X(12),y,0]),run_time=.7); self.on("one point four"); self.play(FadeIn(t),run_time=.5); self.end(); self.play(FadeOut(a),FadeOut(t),FadeOut(dots),run_time=.3); self.clear()
    def c2(self):
        ax,tk,nm,c,tr,tl=self.bell(); self.add(ax,tk,nm,c,tr,tl); w=ValueTracker(.01)
        ar=always_redraw(lambda:Polygon(*[[X(12+u*SE),H(g0(u)),0] for u in np.linspace(-w.get_value(),w.get_value(),60)],[X(12+w.get_value()*SE),Y0,0],[X(12-w.get_value()*SE),Y0,0],fill_color=Y,fill_opacity=.55,stroke_width=0))
        self.add(ar); self.bring_to_front(c,tr); self.play(w.animate.set_value(1.96),run_time=2.0); n=M(r"95\%",64).move_to([X(12)+.95,-.7,0]); self.play(FadeIn(n),run_time=.4)
        self.on("one point nine"); b=VGroup(*[Line([X(12+s*D),Y0,0],[X(12+s*D),Y0+2.0,0],color=Y,stroke_width=6) for s in(-1,1)]); self.play(Create(b),run_time=.7); l=M(r"1.96\ \text{standard errors}",40,Y).move_to([X(12+D)+2.35,Y0+2.0,0]); self.play(FadeIn(l),run_time=.4)
        self.on("two point eight"); y=Y0-1.05; g=VGroup(*[DoubleArrow([X(12),y,0],[X(12+s*D),y,0],buff=0,color=Y,stroke_width=5,tip_length=.18) for s in(-1,1)]); u=VGroup(*[M("2.8",42,Y).move_to([X(12+s*D/2),y-.4,0]) for s in(-1,1)])
        self.play(FadeOut(nm),*[GrowFromPoint(m,[X(12),y,0]) for m in g],FadeIn(u),run_time=.8); self.end(); ar.clear_updaters(); self.clear_all(.35)
    # ---- ridge
    U=.4; Z=9.5
    def pt(self,p,y,z=0): return np.array([(p-14)*self.U,(y-14)*self.U,z*self.Z-.65])
    def ridge(self,op=.8):
        P=self.pt; f=lambda a,b,c1,c2,r:Surface(lambda p,v:P(p,p+v*SE,g0(v)),u_range=[9,19],v_range=[a,b],resolution=(10,r),fill_opacity=op,checkerboard_colors=[c1,c2],stroke_width=.4,stroke_color=G)
        return VGroup(f(-3.2,-1.96,BL,DB,5),f(-1.96,1.96,Y,"#C9AE33",14),f(1.96,3.2,BL,DB,5))
    def floor(self):
        P=self.pt; fl=Polygon(P(9,5),P(19,5),P(19,23),P(9,23),stroke_color=G,stroke_width=2,fill_color=G,fill_opacity=.08)
        L=[T("true share",34).move_to(P(14,1.3)),T("sample share",34).move_to(P(24.7,12.3))]+[M(f"{v}\\%",28,G).move_to(P(v,4)) for v in(10,14,18)]+[M(f"{v}\\%",28,G).move_to(P(19.9,v)) for v in(8,14,20)]; return fl,L
    def bellat(self,p,c=BL,op=.45): P=self.pt; return Polygon(*[P(p,p+u*SE,g0(u)) for u in np.linspace(-3.2,3.2,60)],stroke_color=c,stroke_width=4,fill_color=c,fill_opacity=op)
    def c3(self):
        self.set_camera_orientation(phi=84*DEGREES,theta=0*DEGREES,frame_center=[0,0,0]); b=self.bellat(12); fl,L=self.floor(); self.play(FadeIn(b),run_time=.4)
        self.on("could be",-.3); self.add_fixed_orientation_mobjects(*L); self.remove(*L); self.move_camera(phi=60*DEGREES,theta=-28*DEGREES,run_time=1.7,added_anims=[FadeIn(fl)]); self.play(*[FadeIn(m) for m in L],run_time=.3)
        self.on("all the possible",-.2); bs=VGroup(*[self.bellat(p) for p in(9,10,11,13,14,15,16,17,18,19)]); self.play(LaggedStart(*[FadeIn(m) for m in bs],lag_ratio=.25),run_time=1.6)
        R_=self.ridge(); self.on("The bells join"); self.play(FadeIn(R_[0]),FadeIn(R_[2]),R_[1].copy().animate.set_opacity(0) if 0 else FadeIn(R_[1]),FadeOut(bs),FadeOut(b),run_time=1.0)
        self.on("ninety five percent band"); n=self.fix(T("95% band",42,Y).move_to([-3.6,3.0,0])); self.play(FadeIn(n),R_[1].animate(rate_func=there_and_back).set_opacity(1),run_time=.9); self.end(); self.clear()
    def c4(self):
        self.set_camera_orientation(phi=60*DEGREES,theta=-28*DEGREES); P=self.pt; fl,L=self.floor(); R_=self.ridge(); self.add_fixed_orientation_mobjects(*L); self.add(fl,*L,R_)
        self.on("turns the picture"); self.move_camera(phi=62*DEGREES,theta=-72*DEGREES,run_time=1.8)
        t=self.fix(T("truth: unknown",40).move_to([-4.4,3.2,0])); s=self.fix(T("sample: 14%",40,R).move_to([-4.4,2.5,0])); self.on("do not know"); self.play(FadeIn(t),run_time=.4)
        ln=Line(P(9,14),P(19,14),color=R,stroke_width=7); self.on("We know the"); self.play(FadeIn(s),Create(ln),R_.animate.set_opacity(.35),run_time=.8)
        self.on("Cut the ridge"); cut=lambda a,b,c,o:Polygon(*[P(p,14,g0((14-p)/SE)) for p in np.linspace(a,b,50)],P(b,14),P(a,14),stroke_width=0,fill_color=c,fill_opacity=o)
        self.play(R_.animate.set_opacity(.1),FadeIn(w:=cut(9.5,18.5,R,.35)),Create(cc:=VMobject(stroke_color=R,stroke_width=6).set_points_as_corners([P(p,14,g0((14-p)/SE)) for p in np.linspace(9.5,18.5,70)])),run_time=1.2)
        self.on("The band covers"); band=cut(14-D,14+D,Y,.75); self.play(FadeIn(band),run_time=.7)
        a,b=14-D,14+D; seg=Line(P(a,14),P(b,14),color=Y,stroke_width=13); dl=VGroup(*[DashedLine(P(v,14),P(v,5),color=Y,stroke_width=4) for v in(a,b)])
        lo=M(r"11.2\%",38,Y).move_to(P(a,4)); hi=M(r"16.8\%",38,Y).move_to(P(b,4)); self.add_fixed_orientation_mobjects(lo,hi); self.remove(lo,hi)
        self.on("eleven point"); self.play(FadeOut(L[2]),FadeOut(L[4]),FadeOut(L[3]),Create(dl[0]),FadeIn(lo),run_time=.7); self.on("sixteen point"); self.play(Create(dl[1]),FadeIn(hi),run_time=.6)
        self.on("This cut"); n=self.fix(T("95% confidence interval",44,Y).move_to([3.0,3.2,0])); self.play(Create(seg),FadeIn(n),run_time=.8); self.end(); self.clear_all(.35); self.flat()
    def c5(self):
        S=.36; Q=lambda p,y:np.array([(p-14)*S*1.0,(y-14)*S-.05,0]); band=Polygon(Q(6,6-D),Q(22,22-D),Q(22,22+D),Q(6,6+D),stroke_width=0,fill_color=Y,fill_opacity=.2); m=Rectangle(width=16*S,height=17.6*S,stroke_color=G,stroke_width=3).move_to(Q(14,14))
        cov=VGroup(*[Rectangle(width=9,height=2,fill_color=BG,fill_opacity=1,stroke_width=0).move_to([0,s*(8.8*S+1)-.05,0]) for s in(-1,1)])
        lx=T("true share",32,G).move_to(Q(26.2,5.7)); ly=T("sample share",32,G).move_to(Q(2.0,22)); self.add(band,cov); self.play(FadeIn(band),FadeIn(m),FadeIn(lx),FadeIn(ly),run_time=.5)
        d=Dot(Q(12.5,14),radius=.14,color=W); self.play(FadeIn(d,scale=2),run_time=.4)
        v=always_redraw(lambda:Line(Q(12.5,12.5-D),Q(12.5,12.5+D),color=BL,stroke_width=9)); self.on("close to the truth"); self.play(Create(v),run_time=.7); self.bring_to_front(d)
        t1=T("sample near truth",36,BL).move_to([-4.85,.6,0]); t1.scale_to_fit_width(3.3); self.play(FadeIn(t1),run_time=.3); y=ValueTracker(14)
        h=always_redraw(lambda:Line(Q(y.get_value()-D,y.get_value()),Q(y.get_value()+D,y.get_value()),color=R,stroke_width=9)); self.on("the truth is close"); self.play(FadeIn(h),run_time=.5); self.bring_to_front(d); t2=T("truth near sample",36,R); t2.scale_to_fit_width(3.3).move_to([4.95,.6,0]); self.play(FadeIn(t2),run_time=.3)
        d.add_updater(lambda k:k.move_to(Q(12.5,y.get_value()))); self.on("One event"); self.play(y.animate.set_value(11),run_time=.8); self.play(y.animate.set_value(17.5),run_time=1.0); self.play(y.animate.set_value(14),run_time=.8)
        self.on("ninety five"); n=M(r"95\%",72,Y).move_to(Q(18.2,18.6)); self.play(FadeIn(n,scale=1.3),run_time=.5); self.end(); v.clear_updaters(); h.clear_updaters(); d.clear_updaters(); self.clear_all(.35)
    def c6(self):
        XX=lambda v:(v-12)*.95; tr=Line([0,-3.2,0],[0,3.0,0],color=W,stroke_width=5); tl=T("truth",38).move_to([0,3.35,0]); self.play(Create(tr),FadeIn(tl),run_time=.5)
        for sd in range(400):
            z=np.random.default_rng(sd).normal(size=100)
            if (abs(z)>1.96).sum()==5 and abs(z[62])<1.2: break
        L=VGroup(); 
        for i,q in enumerate(z): c=R if abs(q)>1.96 else BL; L.add(Line([XX(12+q*SE-D),-3.1+i*.06,0],[XX(12+q*SE+D),-3.1+i*.06,0],color=c,stroke_width=5 if c==R else 2.6))
        self.on("many times",-.6); self.play(LaggedStart(*[FadeIn(m,shift=UP*.05) for m in L],lag_ratio=.06),run_time=4.0); self.bring_to_front(tr)
        bad=VGroup(*[m for m in L if m.get_color().to_hex()==ManimColor(R).to_hex()]); self.on("five intervals"); n=T("5 of 100 miss",40,R).move_to([4.9,3.2,0]); self.play(FadeIn(n),bad.animate.set_stroke(width=10),run_time=.7)
        self.on("We own"); one=L[62].copy().set_color(W).set_stroke(width=12); self.play(FadeOut(L),FadeOut(n),FadeOut(tr),FadeOut(tl),FadeIn(one),run_time=.8); self.play(one.animate.move_to([0,0,0]).scale(1.3),run_time=.6)
        self.on("nobody tells"); q=T("hit or miss?",48,G).move_to([0,-1.1,0]); self.play(FadeIn(q),run_time=.5); self.end(); self.clear_all(.35)
    def c7(self):
        XX=lambda v:(v-13)*1.15; y=.6; ax=Line([XX(8),y,0],[XX(18.4),y,0],color=G,stroke_width=3); a,b=14-D,14+D; seg=Line([XX(a),y,0],[XX(b),y,0],color=Y,stroke_width=14); d=Dot([XX(14),y,0],radius=.15,color=W)
        l=VGroup(M(r"11.2\%",40,Y).move_to([XX(a),y-.55,0]),M(r"14\%",40).move_to([XX(14),y-.55,0]),M(r"16.8\%",40,Y).move_to([XX(b),y-.55,0])); self.play(Create(ax),Create(seg),FadeIn(d),FadeIn(l),run_time=.8)
        self.on("ten percent"); t=VGroup(Line([XX(10),y-.35,0],[XX(10),y+.9,0],color=R,stroke_width=7),M(r"10\%",44,R).move_to([XX(10),y+1.3,0])); self.play(FadeIn(t,shift=DOWN*.3),run_time=.5); self.on("outside"); self.play(Indicate(t,color=R,scale_factor=1.2),run_time=.7)
        self.on("The truth is"); self.play(FadeOut(t),FadeOut(l),FadeOut(d),run_time=.3); tr=Line([XX(12.6),y-1,0],[XX(12.6),y+1.4,0],color=W,stroke_width=6); tt=T("truth",36).next_to(tr,UP,buff=.15); self.play(Create(tr),FadeIn(tt),run_time=.5)
        self.on("the interval is random",-.1); 
        for u in(-1.5,1.2,-.5): self.play(seg.animate.shift(RIGHT*u),run_time=.42)
        self.on("ninety five"); c=T("95% belongs to the method",50,Y).move_to([0,-2.2,0]); self.play(FadeIn(c),run_time=.6); self.play(seg.animate.shift(RIGHT*.9),run_time=.5); self.end(); self.wait(1.2)
