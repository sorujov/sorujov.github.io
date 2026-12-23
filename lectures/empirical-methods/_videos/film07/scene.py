from film import *
MI="\u2212"; U=.86; Z0=-1.75
XP=lambda t:(t-2)*2.5
YP=dict(E=2.2,L=0.0,N=-2.0)
V=dict(E=[0,1,4],L=[0,0,1],N=[0,0,0]); GREY="#5A5A5A"; RD="#D24A40"
def block(r,t,h,c,op=.95):
    hh=max(h*U,.05)
    return Prism(dimensions=[1.25,1.0,hh],fill_color=c,fill_opacity=op,stroke_width=.8,stroke_color=BG).move_to([XP(t),YP[r],Z0+hh/2])
def plane(z,c,op=.33,y0=-1.0,y1=2.8):
    zz=Z0+z*U; return Polygon([-3.6,y0,zz],[3.6,y0,zz],[3.6,y1+.4,zz],[-3.6,y1+.4,zz],fill_color=c,fill_opacity=op,stroke_color=c,stroke_width=3)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def L3(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    def lab(self,s,p,z=34,c=W): return self.L3(T(s,z,c).move_to(p))
    def cam(self): self.set_camera_orientation(phi=66*DEGREES,theta=-79*DEGREES,zoom=1.08,focal_distance=300)
    def stage(self,rows='EL',tall=True):
        """blocks b[row,year], labels"""
        self.b={}; self.n={}
        for r in rows:
            for t in(1,2,3):
                h=V[r][t-1] if tall else 0
                self.b[r,t]=block(r,t,h,BL if h else GREY)
        yf=-1.05 if 'N' not in rows else -3.0
        self.rl={r:self.lab(dict(E="Early",L="Late",N="Never")[r],[-4.55,YP[r],Z0],36) for r in rows}
        self.yl=[self.lab(f"year {t}",[XP(t),yf,Z0-.25],30,"#BBBBBB") for t in(1,2,3)]
    def num(self,r,t,c=W):
        if r=='L': return self.lab(str(V[r][t-1]),[XP(t),YP[r]-.5,Z0+.45*U],44,BG)
        return self.lab(str(V[r][t-1]),[XP(t),YP[r],Z0+V[r][t-1]*U+.62],44,c)
    def c0(self):
        self.set_camera_orientation(phi=0,theta=-90*DEGREES,zoom=.95,focal_distance=300)
        self.stage(tall=False); b=self.b
        self.at(.1); self.play(*[FadeIn(b['E',t]) for t in(1,2,3)],FadeIn(self.rl['E']),run_time=.5); self.play(*[FadeIn(b['L',t]) for t in(1,2,3)],FadeIn(self.rl['L']),*[FadeIn(l) for l in self.yl],run_time=.5)
        self.app={}
        for (r,t),ph in((('E',2),'to its early'),(('L',3),'and to its late')):
            a=self.lab("app",[XP(t),YP[r],Z0+.1],34,BG); self.app[r]=a
            self.on(ph,.2); self.play(b[r,t].animate.set_color(Y).set_opacity(.95),FadeIn(a,scale=1.6),run_time=.6)
            if r=='E':
                self.play(b['E',3].animate.set_color(Y).set_opacity(.95),run_time=.4)
        h=self.fix(T("The app helps every time.",40,Y).move_to([0,3.45,0])); self.on('The app helps'); self.play(FadeIn(h),run_time=.5)
        self.on('everywhere'); self.play(*[Indicate(b[k],color=Y,scale_factor=1.1) for k in(('E',2),('E',3),('L',3))],run_time=.9)
        q=self.fix(T("Regression: it does harm.",40,R).move_to([0,-3.3,0])); self.on('it does harm',-.4); self.play(FadeIn(q,scale=1.1),run_time=.5)
        self.on('How is that'); self.play(Indicate(q,color=R),run_time=.8); self.h=(h,q)
    def c1(self):
        b=self.b; self.at(.1); self.play(*[FadeOut(m) for m in self.h],*[FadeOut(a) for a in self.app.values()],*[b[k].animate.set_color(GREY).set_opacity(.95) for k in(('E',2),('E',3),('L',3))],run_time=.5)
        self.move_camera(phi=66*DEGREES,theta=-79*DEGREES,zoom=1.08,run_time=2.0)
        t=self.fix(T("height = effect of the app",38).move_to([0,3.45,0])); self.on('nothing would change'); self.play(*[Indicate(m,color="#999999",scale_factor=1.06) for m in b.values()],run_time=.9)
        self.on('so each height'); self.play(FadeIn(t),run_time=.5)
        self.begin_ambient_camera_rotation(rate=.006)
        for r,y,ph,rt in(('E',2,'gains one',.7),('E',3,'then four',1.0),('L',3,'late branch gains one',.8)):
            n=self.num(r,y); self.n[r,y]=n; self.on(ph); self.play(Transform(b[r,y],block(r,y,V[r][y-1],BL)),run_time=rt); self.play(FadeIn(n),run_time=.25)
        p=plane(2,Y); l=self.lab("average 2",[4.7,2.0,Z0+2*U],36,Y); self.on('The average'); self.play(FadeIn(p),run_time=.7); self.play(FadeIn(l),run_time=.4)
        self.p,self.pl,self.t=p,l,t
    def c2(self):
        eq=self.fix(M(r"Y=\text{branch}+\text{year}+\delta\,\text{app}",44).move_to([0,3.4,0]))
        self.at(.1); self.play(FadeOut(self.t),FadeIn(eq),run_time=.6)
        self.on('branch effects'); self.play(*[Indicate(self.rl[r],color=Y) for r in 'EL'],run_time=.8); self.on('year effects'); self.play(*[Indicate(l,color=Y) for l in self.yl],run_time=.8)
        a=self.fix(T("no noise",32,G).move_to([-5.3,2.5,0])); c=self.fix(T("parallel trends",32,G).move_to([-4.85,1.95,0]))
        self.on('no noise'); self.play(FadeIn(a),run_time=.4); self.on('trends are'); self.play(FadeIn(c),run_time=.4)
        q=plane(2,R,.45); l=self.lab(MI+"0.5",[4.35,.6,Z0-.5*U],46,R)
        self.on('It answers'); self.add(q); self.play(q.animate.shift(IN*2.5*U),run_time=1.1); self.play(FadeIn(l,scale=1.2),run_time=.4)
        self.x=[eq,a,c,q,l,self.p,self.pl]
    def tint(self,cols,rt=.6):
        an=[]
        for k,m in self.b.items():
            c,o=cols.get(k,(GREY,.12)); an.append(m.animate.set_color(c).set_opacity(o))
        return an
    def rise(self,r,t,h0,h1,c,s):
        x=XP(t)+.9; y=YP[r]+.5; a=Arrow([x,y,Z0+h0*U],[x,y,Z0+h1*U],buff=0,color=W,stroke_width=8,max_tip_length_to_length_ratio=.22)
        return a,self.lab(s,[x+.55,y,Z0+(h0+h1)/2*U],44,c)
    def c3(self):
        self.stop_ambient_camera_rotation(); D="#6FB7C9"
        self.at(.1); self.play(*[FadeOut(m) for m in self.x],FadeOut(self.n['E',3]),FadeOut(self.n['L',3]),run_time=.5)
        t=self.fix(T("Comparison 1: year 2",40).move_to([0,3.45,0])); self.on('The first is'); self.play(FadeIn(t),*self.tint({('E',1):(Y,.95),('E',2):(Y,.95),('L',1):(BL,.95),('L',2):(BL,.95)}),run_time=.7)
        a,l=self.rise('E',2,0,1,Y,"+1"); self.on('The early branch'); self.play(GrowArrow(a),run_time=.7); self.play(FadeIn(l),run_time=.3)
        z=self.lab("+0",[XP(2)+1.4,YP['L']-.4,Z0+.15],44,BL); self.on('is still waiting'); self.play(Indicate(self.b['L',2],color=BL,scale_factor=1.12),run_time=.8); self.on('does not move'); self.play(FadeIn(z),run_time=.4)
        e=self.fix(T("1 "+MI+" 0 = 1",56,BL).move_to([-4.6,2.0,0])); self.on('One minus'); self.play(FadeIn(e),run_time=.5)
        ok=self.fix(T("correct",36,BL).move_to([-4.6,1.3,0])); self.on('that is correct'); self.play(FadeIn(ok),run_time=.4)
        self.x=[t,a,l,z,e,ok,self.n['E',2]]
    def c4(self):
        t=self.fix(T("Comparison 2: year 3",40).move_to([0,3.45,0]))
        self.at(.1); self.play(*[FadeOut(m) for m in self.x],FadeIn(t),*self.tint({('L',2):(Y,.95),('L',3):(Y,.95)}),run_time=.7)
        a,l=self.rise('L',3,0,1,Y,"+1"); self.on('The late branch'); self.play(GrowArrow(a),run_time=.7); self.play(FadeIn(l),run_time=.3)
        cl=self.lab("control",[XP(1)+.1,YP['E'],Z0+.95*U],38,R)
        self.on('Its control'); self.play(self.b['E',2].animate.set_color(RD).set_opacity(.95),self.b['E',3].animate.set_color(RD).set_opacity(.95),FadeIn(cl),run_time=.7)
        ap=[self.lab("app",[XP(k),YP['E'],Z0+V['E'][k-1]*U+.55],32,W) for k in(2,3)]; self.on('already has'); self.play(*[FadeIn(m) for m in ap],run_time=.5)
        self.on('is still climbing'); st=Line([XP(2)+.62,YP['E']-.5,Z0+U],[XP(3)+.62,YP['E']-.5,Z0+U],color=W,stroke_width=3); self.play(Create(st),run_time=.6)
        a2,l2=self.rise('E',3,1,4,R,"+3"); self.on('It rises'); self.play(GrowArrow(a2),run_time=.8); self.play(FadeIn(l2),run_time=.3)
        e=self.fix(T("1 "+MI+" 3 = "+MI+"2",56,R).move_to([-4.6,2.0,0])); self.on('One minus'); self.play(FadeIn(e,scale=1.15),run_time=.5)
        self.at(self.dur[4]+.1); self.clear_all(.35)
    def c5(self):
        self.flat(); nx=lambda v:v*2.0+1.0; y=2.7
        nl=Line([nx(-2.6),y,0],[nx(1.8),y,0],color=G,stroke_width=3); tk=VGroup(*[Line([nx(v),y-.1,0],[nx(v),y+.1,0],color=G,stroke_width=3) for v in(-2,-1,0,1)])
        tl=VGroup(*[T(s,30).move_to([nx(v),y-.42,0]) for v,s in((-2,MI+"2"),(0,"0"),(1,"1"))])
        d1=Dot([nx(1),y,0],radius=.16,color=BL); d2=Dot([nx(-2),y,0],radius=.16,color=R); dm=Dot([nx(-.5),y,0],radius=.2,color=W); ml=T(MI+"0.5",44).next_to(dm,UP,buff=.12)
        self.at(.02); self.play(Create(nl),FadeIn(tk),FadeIn(tl),FadeIn(d1),FadeIn(d2),run_time=.6)
        c1,c2=d1.copy(),d2.copy(); self.on('half of each',-.2); self.play(c1.animate.move_to(dm),c2.animate.move_to(dm),run_time=1.0); self.on('and the result'); self.play(FadeIn(dm),FadeOut(c1),FadeOut(c2),FadeIn(ml),run_time=.5)
        px=lambda t:-3.6+(t-1)*3.0; py=lambda v:-3.0+v*.95
        ax=Line([px(1)-.4,py(0),0],[px(3)+.4,py(0),0],color=G,stroke_width=3); al=VGroup(*[T(f"year {t}",28,G).move_to([px(t),py(0)-.38,0]) for t in(1,2,3)])
        P=lambda t,v:[px(t),py(v),0]
        e1=Line(P(1,0),P(2,1),color=BL,stroke_width=6); e2=Line(P(2,1),P(3,4),color=R,stroke_width=8); el=T("Early",34,R).move_to([px(3)+.8,py(4),0])
        l1=Line(P(1,0),P(2,0),color=Y,stroke_width=6); l2=Line(P(2,0),P(3,1),color=Y,stroke_width=6); ll=T("Late",34,Y).move_to([px(3)+.8,py(1),0])
        self.play(Create(ax),FadeIn(al),run_time=.4); self.play(Create(l1),Create(e1),run_time=.4); self.play(Create(l2),FadeIn(ll),run_time=.4)
        self.on('The growing'); self.play(Create(e2),FadeIn(el),run_time=.8)
        dv=DashedLine(P(2,0),P(3,3),color=R,stroke_width=5); cp=e2.copy()
        self.on('was subtracted',-.3); self.play(cp.animate.shift(DOWN*.95),run_time=.8); self.play(FadeOut(cp),FadeIn(dv),run_time=.3)
        dl=T('\u201ccommon trend\u201d',32,R).move_to([px(3)+1.75,py(3),0]); self.on('as if it were'); self.play(FadeIn(dl),run_time=.4)
        br=DoubleArrow(P(3,3),P(3,1),buff=.05,color=R,stroke_width=5,tip_length=.2); bl=T(MI+"2",44,R).move_to([px(3)+.55,py(2),0]); self.play(GrowArrow(br),FadeIn(bl),run_time=.5)
        self.at(self.dur[5]+.1); self.clear_all(.35)
    def c6(self):
        self.cam(); self.stage('ELN'); b=self.b
        for k in b: b[k].set_opacity(.95)
        nv=[b['N',t] for t in(1,2,3)]
        t0=self.fix(T("Choose the controls",40,Y).move_to([0,3.45,0]))
        self.at(.02); self.play(*[FadeIn(b[r,t]) for r in 'EL' for t in(1,2,3)],FadeIn(self.rl['E']),FadeIn(self.rl['L']),FadeIn(t0),run_time=.6)
        self.begin_ambient_camera_rotation(rate=.008)
        for m in nv: m.set_color("#B8B8B8").shift(DOWN*2.2)
        self.on('Add a third'); self.play(*[m.animate.shift(UP*2.2) for m in nv],run_time=1.0); self.play(FadeIn(self.rl['N']),*[FadeIn(l) for l in self.yl],run_time=.4)
        self.on('Compare each'); self.play(*[Indicate(m,color=W,scale_factor=1.1) for m in nv],run_time=.9)
        self.on('starting from'); w1=self.lab("start",[XP(1),YP['E'],Z0+.5],32,Y); w2=self.lab("start",[XP(2),YP['L'],Z0+.5],32,Y)
        self.play(b['E',1].animate.set_color(Y),FadeIn(w1),run_time=.6); self.play(b['L',2].animate.set_color(Y),FadeIn(w2),run_time=.6)
        for (r,t),ph,sh in((('E',2),'one, four, and one',-.1),(('E',3),'four, and one',-.1),(('L',3),'and one. Their',-.05)):
            n=self.num(r,t); self.on(ph,sh); self.play(FadeIn(n,scale=1.4),b[r,t].animate.set_color("#8FE3F5"),run_time=.4)
        p=plane(2,Y,.33,-2.6,2.8); l=self.lab("average 2",[4.7,2.0,Z0+2*U],36,Y); self.on('Their average'); self.play(FadeIn(p),FadeIn(l),FadeOut(w1),FadeOut(w2),run_time=.7)
        self.x=[t0,p,l]
    def c7(self):
        b=self.b; t=self.fix(T("Who is the control?",44,Y).move_to([0,3.4,0]))
        self.at(.1); self.play(*[FadeOut(m) for m in self.x],b['E',1].animate.set_color(GREY),b['L',2].animate.set_color(GREY),run_time=.5)
        self.on('ask who'); self.play(FadeIn(t),run_time=.5)
        c=self.lab("control?",[XP(1)-.1,YP['E'],Z0+1.5*U],40,R); self.on('A branch whose'); self.play(b['E',2].animate.set_color(RD),b['E',3].animate.set_color(RD),FadeIn(c),run_time=.7)
        g=self.lab("control",[XP(3)+1.75,YP['N'],Z0+.1],40,BL); self.on('cannot do'); self.play(FadeOut(c),b['E',2].animate.set_opacity(.25),b['E',3].animate.set_opacity(.25),run_time=.5); self.play(FadeIn(g),*[b['N',k].animate.set_color(BL) for k in(1,2,3)],run_time=.6)
        self.at(self.dur[7]+1.2); self.stop_ambient_camera_rotation(); self.clear_all(.6)
