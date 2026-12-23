from film import *
J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/data.json')); LL=-np.log10(np.array(J['L'])); A=np.array(J['A']); ER=np.array(J['err']); TEN=np.array(J['ten'])
def err(l,a):
    k=np.clip(np.searchsorted(A,a)-1,0,len(A)-2); t=(a-A[k])/(A[k+1]-A[k]); return (1-t)*np.interp(l,LL,ER[k])+t*np.interp(l,LL,ER[k+1])
def P(l,a=None,e=.1): return np.array([(l-2.65)*2.15+.3,0 if a is None else (a/.12-.5)*6.2,np.log(e/.1)*3.7-2.2])
LMIN=LL[np.argmin(ER.mean(0))]
def house(s=1.,c=BL,op=.85,ac=None):
    b=Rectangle(width=2.2*s,height=1.5*s,fill_color=c,fill_opacity=op,stroke_width=0); r=Polygon([-1.4*s,.75*s,0],[1.4*s,.75*s,0],[0,1.75*s,0],fill_color=c,fill_opacity=op*.75,stroke_width=0); d=Rectangle(width=.42*s,height=.8*s,fill_color=BG,fill_opacity=1,stroke_width=0).move_to([-.45*s,-.35*s,0]); w=Square(.45*s,fill_color=BG,fill_opacity=1,stroke_width=0).move_to([.5*s,.05*s,0]); return VGroup(b,r,d,w)
def unit(s=1.,c=Y,dash=False):
    b=RoundedRectangle(width=.62*s,height=.46*s,corner_radius=.06*s,color=c,stroke_width=4,fill_color=c,fill_opacity=0 if dash else .35); f=VGroup(*[Line([-.2*s,q*s,0],[.2*s,q*s,0],color=c,stroke_width=3) for q in(-.09,.03)]); return VGroup(DashedVMobject(b,num_dashes=16) if dash else b,f)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def fo(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m
    def c0(self):
        h=house(1.35).move_to([0,1.35,0]); self.play(FadeIn(h,shift=UP*.2),run_time=.9); u=unit(1.35,Y,True).move_to(h[0].get_right()+RIGHT*.55+DOWN*.45); self.on('without air'); self.play(FadeIn(u),run_time=.6); x=Cross(u,stroke_color=R,stroke_width=5); self.play(Create(x),run_time=.5)
        def card(a,b,c,xx): 
            t=VGroup(T(a,38,c,4.9),T(b,32,W)).arrange(DOWN,buff=.25); return VGroup(RoundedRectangle(width=5.4,height=1.75,corner_radius=.15,color=c,stroke_width=3),t).move_to([xx,-2.35,0])
        a=card("What will it sell for?","prediction",BL,-3.3); b=card("What would cooling add?","effect",Y,3.3); self.on('two questions'); self.play(Create(a[0]),Create(b[0]),run_time=.7); self.on('What will this'); self.play(FadeIn(a[1][0]),run_time=.6); self.on('And how much',.1); self.play(FadeOut(x),FadeIn(b[1][0]),run_time=.5); self.play(u.animate(rate_func=there_and_back).scale(1.5),run_time=1.0)
        self.on('They sound'); self.play(FadeIn(a[1][1]),FadeIn(b[1][1]),run_time=.6); self.on('different evidence'); self.play(Indicate(a[1][1],color=BL,scale_factor=1.4),Indicate(b[1][1],color=Y,scale_factor=1.4),run_time=1.0); self.end(); self.clear_all()
    def c1(self):
        X=lambda v:-5.6+(v-.7)/2.25*8.2; Z=lambda v:-2.6+v/520*5.6; ax=VGroup(Line([X(.7),Z(0),0],[X(2.95),Z(0),0],color=G,stroke_width=3),Line([X(.7),Z(0),0],[X(.7),Z(530),0],color=G,stroke_width=3)); lx=T("living area",32,G).move_to([X(2.6),Z(0)-.4,0]); lz=T("price",32,G).move_to([X(.7)+.7,3.3,0])
        self.play(Create(ax),FadeIn(lx),FadeIn(lz),run_time=.6); new=VGroup(*[Dot([X(a),Z(b),0],radius=.055,color=R,fill_opacity=.75) for a,b in zip(J['nx'],J['ny'])]); self.on('houses the model'); self.play(FadeIn(new),run_time=.5); self.play(FadeOut(new),run_time=.7)
        old=VGroup(*[Dot([X(a),Z(b),0],radius=.09,color=BL) for a,b in zip(J['x'],J['y'])]); self.on('Fit a curve'); self.play(LaggedStart(*[FadeIn(d,scale=2) for d in old],lag_ratio=.03),run_time=.7)
        def cv(k):
            m=VMobject(color=W,stroke_width=5); seg=[]
            for a,b in [(q,np.interp(q,J['gx'],J['f'][k-1])) for q in np.linspace(J['gx'][0],J['gx'][-1],1500)]+[(0,-1)]:
                if 0<=b<=525: seg.append(np.array([X(a),Z(b),0]))
                elif len(seg)>1: m.start_new_path(seg[0]); m.add_points_as_corners(seg[1:]); seg=[]
                else: seg=[]
            return m
        c=cv(1); self.play(Create(c),run_time=.6); t1=T("error on the thirty",32,BL).move_to([4.75,2.9,0]); t2=T("error on other houses",32,R).move_to([4.75,.7,0]); n1=[T(f"${J['e1'][k-1]:.0f},000",48,BL).move_to([4.75,2.25,0]) for k in(1,9)]; n2=[T(f"${J['e2'][k-1]:.0f},000",48,R).move_to([4.75,.05,0]) for k in(1,9)]
        self.on('Let it bend'); self.play(FadeIn(t1),FadeIn(n1[0]),run_time=.35)
        for k in(3,6,9): self.play(Transform(c,cv(k)),run_time=.55)
        self.on('closer to these',.0); self.play(FadeOut(n1[0],run_time=.15),FadeIn(n1[1],scale=1.2),run_time=.5); self.on('On the other houses'); self.play(old.animate.set_opacity(.25),FadeIn(new),FadeIn(t2),FadeIn(n2[0]),run_time=.6); self.on('almost doubles',-.1); self.play(FadeOut(n2[0],run_time=.15),FadeIn(n2[1],scale=1.3),run_time=.6); self.end(); self.clear_all()
    def curve(self,a=None,aa=.05,c=BL,w=7): return VMobject(color=c,stroke_width=w).set_points_as_corners([P(l,a,err(l,aa)) for l in np.linspace(LL[0],LL[-1],70)])
    def c2(self):
        self.set_camera_orientation(phi=90*DEGREES,theta=-90*DEGREES,zoom=1); l0,l1=LL[0],LL[-1]; ax=VGroup(Line(P(l0,None,.09),P(l1,None,.09),color=G,stroke_width=3),Line(P(l0,None,.09),P(l0,None,.42),color=G,stroke_width=3)); lb=VGroup(*[T(f"{v}%",28,G).move_to([P(l0)[0]-.55,P(0,None,v/100)[2],0]) for v in(10,15,20,30,40)]); ly=T("error on new houses",32).move_to([P(l0)[0]+2.6,3.45,0]); s=T("strong penalty",32,G).move_to([P(l0)[0]+1.3,-3.1,0]); w=T("weak penalty",32,G).move_to([P(l1)[0]-1.2,-3.1,0]); self.fix(lb,ly,s,w)
        q=ValueTracker(l0); E=lambda l:err(l,.05); d=Dot(radius=.17,color=Y).rotate(PI/2,RIGHT); d.add_updater(lambda m:m.move_to(P(q.get_value(),None,E(q.get_value()))+OUT*.17)); tr=always_redraw(lambda:VMobject(color=BL,stroke_width=7).set_points_as_corners([P(l,None,E(l)) for l in np.linspace(l0,q.get_value()+1e-3,60)]))
        self.play(Create(ax),FadeIn(lb),FadeIn(ly),run_time=.7); self.on('penalty'); self.play(FadeIn(s),FadeIn(w),run_time=.5); self.on('Too strong',-.1); self.add(tr); self.play(FadeIn(d,scale=2),run_time=.4); self.play(Indicate(s,color=Y),run_time=.7); self.on('the model ignores',.4); self.play(q.animate.set_value(1.6),run_time=1.0); self.on('Too weak',-.2); self.play(q.animate.set_value(l1),run_time=1.8,rate_func=linear); self.play(Indicate(w,color=Y),run_time=.5)
        self.on('In between',-.1); tr.clear_updaters(); self.play(q.animate.set_value(LMIN),run_time=1.2); v=DashedLine(P(LMIN,None,.09),P(LMIN,None,E(LMIN)),color=Y); t=T("lowest error",36,Y).move_to([P(LMIN)[0],P(0,None,E(LMIN))[2]+.75,0]); self.fix(t); self.on('the lowest error'); self.play(Create(v),FadeIn(t),run_time=.5); self.end(); d.clear_updaters(); self.k=dict(ax=ax,lb=lb,ly=ly,s=s,w=w,d=d,tr=tr,v=v,t=t)
    CAM=dict(phi=68*DEGREES,theta=-54*DEGREES,zoom=.69,frame_center=np.array([.4,0,-.7]))
    def c3(self):
        k=self.k; self.play(FadeOut(k['t']),FadeOut(k['v']),FadeOut(k['d']),run_time=.4); n=T("number for air conditioning",38,Y).move_to([1.6,2.4,0]); u=unit(1.5).move_to([1.6,1.5,0]); self.fix(n,u); self.on('a number for'); self.play(FadeIn(n),FadeIn(u),run_time=.7); self.on('Give that number',-.2); l0,l1=LL[0],LL[-1]
        fl=VGroup(*[Line(P(l0,a,.09),P(l1,a,.09),color=G,stroke_width=1.2) for a in np.linspace(0,.12,5)],*[Line(P(l,0,.09),P(l,.12,.09),color=G,stroke_width=1.2) for l in np.linspace(l0,l1,7)]); c=self.curve(0,.0)
        self.play(*[FadeOut(k[z]) for z in('lb','ly','s','w','ax')],FadeOut(n),FadeOut(u),run_time=.3); self.move_camera(**self.CAM,run_time=1.8,added_anims=[FadeIn(fl),Transform(k['tr'],c)])
        ar=Arrow(P(l1+.12,0,.09),P(l1+.12,.12,.09),buff=0,color=Y,stroke_width=8); t=VGroup(T("number for air",30,Y),T("conditioning",30,Y)).arrange(DOWN,buff=.12).move_to(P(l1+1.0,.045,.082)); t0=T("0",30,Y).move_to(P(l1+.35,.0,.09)); t1=T("0.12",30,Y).move_to(P(l1+.5,.12,.09)); t2=T("penalty",30,G).move_to(P(2.4,-.018,.085)); self.fo(t,t0,t1,t2); self.play(GrowArrow(ar),FadeIn(t),FadeIn(t0),FadeIn(t1),FadeIn(t2),run_time=.6)
        self.on('Fix it wherever'); q=ValueTracker(0); mv=always_redraw(lambda:self.curve(q.get_value(),q.get_value(),Y,8)); self.remove(k['tr']); self.add(mv); self.play(q.animate.set_value(.12),run_time=1.3); self.play(q.animate.set_value(.04),run_time=.8); self.on('the rest of',-.1); self.play(q.animate.set_value(.08),run_time=.8); self.end(); self.k=dict(fl=fl,ar=ar,t0=t0,t1=t1,t2=t2,mv=mv,q=q)
    def canal(self,op=.7):
        s=Surface(lambda l,a:P(l,a,err(l,a)),u_range=[LL[0],LL[-1]],v_range=[0,.12],resolution=(18,8),fill_opacity=op,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G); return s
    def c4(self):
        k=self.k; s=self.canal(); self.play(FadeIn(s),run_time=1.0); k['mv'].clear_updaters(); self.begin_ambient_camera_rotation(rate=.004); self.on('Across',-.1); self.play(FadeOut(k['mv']),run_time=.2); c=self.curve(.06,.06,W,9); self.play(Create(c),run_time=1.2)
        lo=lambda a:P(LMIN,a,err(LMIN,a))+OUT*.1; fl=VMobject(color=Y,stroke_width=9).set_points_as_corners([lo(a) for a in np.linspace(0,.12,20)]); self.on('Along the floor',-.1); self.play(FadeOut(c),Create(fl),run_time=1.2)
        q=ValueTracker(0); d=Dot(radius=.18,color=R).move_to(lo(0)); d.add_updater(lambda m:m.move_to(lo(q.get_value())+OUT*.12)); self.add_fixed_orientation_mobjects(d); self.remove(d)
        a1=T("adds nothing",36,Y).move_to([-4.6,3.4,0]); a2=T("adds ten percent",36,Y).move_to([-4.3,3.4,0]); e=T("error on new houses",34).move_to([3.9,3.4,0]); v0=T(f"{100*err(LMIN,0):.1f}%",46).move_to([3.9,2.75,0]); v1=T(f"{100*err(LMIN,.1):.1f}%",46).move_to([3.9,2.75,0]); self.fix(a1,a2,e,v0,v1); print('floor',err(LMIN,0),err(LMIN,.1))
        self.on('adds nothing',-.2); self.play(FadeIn(d,scale=2),FadeIn(a1),FadeIn(e),FadeIn(v0),run_time=.5); self.on('ten percent',-.6); self.play(FadeOut(a1),run_time=.15); self.play(q.animate.set_value(.10),FadeIn(a2),run_time=1.1); self.play(FadeOut(v0,run_time=.2),FadeIn(v1),run_time=.4)
        self.on('equally good'); self.play(Indicate(v1,color=Y,scale_factor=1.3),run_time=.8); f=T("age and heating adjust",34,G).move_to([-4.4,-3.3,0]); self.fix(f); self.on('because the age',.1); self.play(FadeIn(f),run_time=.5); self.play(q.animate.set_value(0),run_time=1.5); self.play(q.animate.set_value(.1),run_time=1.5); self.end(); self.play(FadeOut(d),FadeOut(a2),FadeOut(v1),FadeOut(f),run_time=.3); d.clear_updaters(); k.update(s=s,fl=fl,e=e)
    def c5(self):
        k=self.k; pt=lambda r:P(-np.log10(r[0]),r[1],r[2])+OUT*.12; ds=VGroup(*[Dot(radius=.15,color=W).move_to(pt(r)) for r in TEN]); self.fo(*ds); t=T("ten models, ten random halves",36).move_to([-3.4,3.4,0]); self.fix(t); self.play(FadeIn(t),k['s'].animate.set_opacity(.45),run_time=.5)
        st=[P(-np.log10(r[0]),r[1],.33) for r in TEN]; self.on('each trained',-.3)
        for d,p in zip(ds,st): d.move_to(p)
        self.play(LaggedStart(*[Succession(FadeIn(d,run_time=.25),d.animate(run_time=.7,rate_func=rate_functions.ease_in_quad).move_to(pt(r))) for d,r in zip(ds,TEN)],lag_ratio=.13),run_time=2.5)
        v=T("10% to 13%",46).move_to([3.9,2.75,0]); self.fix(v); self.on('all predict well'); self.play(FadeIn(v),run_time=.5); self.on('scattered'); self.play(LaggedStart(*[Indicate(d,color=Y,scale_factor=1.6) for d in ds[:]],lag_ratio=.08),run_time=1.4)
        lo,hi=int(TEN[:,1].argmin()),int(TEN[:,1].argmax()); T1=T("adds 0.2%",38,Y).move_to([-5.2,-1.3,0]); T2=T("adds 11%",38,R).move_to([2.7,.7,0]); self.fix(T1,T2); self.on('In one'); self.play(ds[lo].animate.set_color(Y).scale(1.5),FadeIn(T1),run_time=.6); self.on('In another'); self.play(ds[hi].animate.set_color(R).scale(1.5),FadeIn(T2),run_time=.6); self.end(); k.update(ds=ds,t=t,v=v,T1=T1,T2=T2)
    def c6(self):
        k=self.k; q=T("which one?",44,W).move_to([-4.8,2.5,0]); self.fix(q); self.on('does not choose'); self.play(FadeIn(q),run_time=.4); self.play(LaggedStart(*[Indicate(d,color=W,scale_factor=1.4) for d in k['ds']],lag_ratio=.05),run_time=1.1); self.on('The effect concerns',-.6); self.stop_ambient_camera_rotation(); self.clear_all(.5); self.set_camera_orientation(phi=0,theta=-90*DEGREES,zoom=1,frame_center=ORIGIN)
        a=house(1.35,BL).move_to([-3.3,.3,0]); b=VGroup(*[DashedVMobject(m.copy().set_fill(opacity=0).set_stroke(Y,4),num_dashes=n) for m,n in zip(house(1.35),(36,36,12,12))]).move_to([3.0,.3,0]); u=unit(1.35).move_to(b[0].get_right()+RIGHT*.55+DOWN*.45); ta=T("observed",40,BL).move_to([-3.3,-2.0,0]); tb=T("never observed",40,Y).move_to([3.0,-2.0,0]); self.play(FadeIn(a),run_time=.5)
        self.on('nobody has observed',-.1); self.play(FadeIn(ta),Create(b),run_time=.9); self.play(FadeIn(tb),run_time=.4); self.on('this same house'); l=DashedLine([-1.2,.5,0],[.9,.5,0],color=W); self.play(Create(l),run_time=.7); d=T("same day",36).move_to([-.15,.95,0]); self.on('on the same day'); self.play(FadeIn(d),run_time=.5); self.on('with air'); self.play(FadeIn(u,scale=1.6),run_time=.6); self.end(); self.clear_all()
    def c7(self):
        rg=np.random.default_rng(3); st=VGroup(*[house(.42,BL,.5+.4*rg.random()) for _ in range(9)]).arrange_in_grid(3,3,buff=(.5,.5)).move_to([-3.5,.2,0]); sp=Line([0,-2.6,0],[0,3.4,0],color=G,stroke_width=2); t1=T("prediction: new houses",38,BL).move_to([-3.5,3.1,0]); self.on('A prediction',0); self.play(FadeIn(t1),LaggedStart(*[FadeIn(h,shift=LEFT*.4) for h in st],lag_ratio=.08),run_time=1.3)
        t2=T("effect: the same house twice",38,Y).move_to([3.5,3.1,0]); a=house(.75,BL).move_to([2.0,.2,0]); b=VGroup(*[DashedVMobject(m.copy().set_fill(opacity=0).set_stroke(Y,4),num_dashes=n) for m,n in zip(house(.75),(30,30,10,10))]).move_to([4.9,.2,0]); u=unit(.75).move_to(b[0].get_right()+RIGHT*.32+DOWN*.3); self.on('An effect needs',-.1); self.play(Create(sp),FadeIn(t2),FadeIn(a),run_time=.6); self.on('twice',-.4); self.play(Create(b),FadeIn(u),run_time=.8)
        z=T("For that we need a design.",46).move_to([0,-3.2,0]); self.on('we need a design',-.2); self.play(FadeIn(z),run_time=.5); self.end(); self.wait(1.3)
