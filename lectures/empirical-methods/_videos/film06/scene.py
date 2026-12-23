from film import *
N0,N1,F0,F1=63.693,70.619,82.517,101.308; CF=N0+F1-F0; MI="\u2212"
X=lambda t:-3.0+6.0*t
YY=lambda g:-2.0+4.0*g
Z=lambda p:(p-55)/50*5.0-2.3
P=lambda t,g,p:np.array([X(t),YY(g),Z(p)])
def sheet(tw=0,t1=1.0,op=.55):
    f=lambda t,g:N0+(F0-N0)*g+(F1-F0)*t+tw*t*(1-g)
    return Surface(lambda u,v:P(u*t1,v,f(u*t1,v)),u_range=[0,1],v_range=[0,1],resolution=(8,8),fill_opacity=op,checkerboard_colors=[Y,"#D9B92E"],stroke_width=.6,stroke_color="#7a6a1a")
class Film(Base):
    def construct(self): self.flat(); self.run()
    def L3(self,*m): self.add_fixed_orientation_mobjects(*m); self.remove(*m); return m[0] if len(m)==1 else m
    # columns, zero baseline
    def col(self,x,v,c,name,num):
        s=4.3/101.308; b=Rectangle(width=1.35,height=v*s,fill_color=c,fill_opacity=.92,stroke_width=0).move_to([x,-2.0,0],aligned_edge=DOWN)
        return b,T(name,30,c).move_to([x,-2.36,0]),T(num,30,c).next_to(b,UP,buff=.12)
    def c0(self):
        S=4.3/101.308; self.S=S
        head=T("North Andover, 1981",42).move_to(UP*3.4)
        base=Line([-2.6,-2,0],[2.6,-2,0],color=G,stroke_width=3)
        f=self.col(-1.1,F1,BL,"far away","$101,308"); n=self.col(1.1,N1,Y,"near the site","$70,619")
        cap=T("mean sale price, 1978 dollars",28,G).move_to([0,-2.85,0])
        self.at(.1); self.play(FadeIn(head),run_time=.4)
        ch=VGroup(Rectangle(width=2.6,height=1.3,fill_color=G,fill_opacity=.9,stroke_width=0).move_to([-.4,-2,0],aligned_edge=DOWN),Polygon([1.0,-2,0],[1.75,-2,0],[1.62,1.2,0],[1.13,1.2,0],fill_color=G,fill_opacity=.9,stroke_width=0))
        sm=VGroup(*[Circle(radius=.16+.09*i,fill_color="#777777",fill_opacity=.5-.08*i,stroke_width=0).move_to([1.38+.3*i,1.5+.38*i,0]) for i in range(4)])
        self.play(Create(base),run_time=.5); self.on('building',-.2); self.play(GrowFromEdge(ch,DOWN),run_time=.9); self.play(LaggedStart(*[FadeIn(c,shift=UP*.3) for c in sm],lag_ratio=.4),run_time=.9)
        self.on('and houses',-.75); self.play(FadeOut(ch),FadeOut(sm),FadeIn(cap),run_time=.6)
        self.on('houses near the site'); self.play(GrowFromEdge(n[0],DOWN),FadeIn(n[1]),run_time=1.1); self.play(FadeIn(n[2]),run_time=.4)
        self.on('less than houses',-.9); self.play(GrowFromEdge(f[0],DOWN),FadeIn(f[1]),run_time=1.1); self.play(FadeIn(f[2]),run_time=.3)
        top=-2+F1*S; bot=-2+N1*S
        g=DashedLine([-1.1+.68,top,0],[2.45,top,0],color=G,stroke_width=2.5); a=DoubleArrow([2.3,top,0],[2.3,bot,0],buff=0,color=R,stroke_width=6,tip_length=.2)
        v=T("$30,688",40,R).next_to(a,RIGHT,buff=.25)
        self.play(Create(g),GrowArrow(a),FadeIn(v),run_time=.6)
        q=T("Did the incinerator do that?",42,Y).move_to(DOWN*3.45)
        self.on('Did the'); self.play(Write(q),run_time=.9)
        self.pair=VGroup(base,cap,*f,*n,g,a,v); self.head=head; self.q=q; self.arr=(top,bot)
    def c1(self):
        S=self.S; top,bot=self.arr
        y81=T("1981",36).move_to([2.0,3.45,0])
        self.at(.1); self.play(self.pair.animate.shift(RIGHT*2.0),FadeOut(self.q),FadeOut(self.head),FadeIn(y81),run_time=1.0)
        base=Line([-6.4,-2,0],[-1.2,-2,0],color=G,stroke_width=3); y78=T("1978",36).move_to([-4.0,3.45,0])
        f=self.col(-5.1,F0,BL,"far away","$82,517"); n=self.col(-2.9,N0,Y,"near the site","$63,693")
        self.at(1.2); self.play(Create(base),FadeIn(y78),run_time=.5)
        self.play(GrowFromEdge(f[0],DOWN),FadeIn(f[1]),run_time=.8); self.play(FadeIn(f[2]),run_time=.25)
        self.on('Houses near'); self.play(GrowFromEdge(n[0],DOWN),FadeIn(n[1]),run_time=.7); self.play(FadeIn(n[2]),run_time=.25)
        t2,b2=-2+F0*S,-2+N0*S
        g=DashedLine([-5.1+.68,t2,0],[-1.6,t2,0],color=G,stroke_width=2.5); a=DoubleArrow([-1.75,t2,0],[-1.75,b2,0],buff=0,color=R,stroke_width=6,tip_length=.17)
        v=T("$18,824",34,R).next_to(a,RIGHT,buff=.15)
        self.on('much cheaper',-.4); self.play(Create(g),GrowArrow(a),FadeIn(v),run_time=.6)
        x=2.3+2.0; old=Rectangle(width=.34,height=(F0-N0)*S,fill_color=G,fill_opacity=.95,stroke_width=0).move_to([x,top,0],aligned_edge=UP)
        src=Rectangle(width=.34,height=(F0-N0)*S,fill_color=G,fill_opacity=.95,stroke_width=0).move_to([-1.75,t2,0],aligned_edge=UP)
        ol=T("old",32,"#BBBBBB").next_to(old,RIGHT,buff=.15); rest=T("?",44,R).move_to([x+.5,(top-(F0-N0)*S+bot)/2,0])
        self.on('So part'); self.play(FadeIn(src),FadeOut(self.pair[-1]),run_time=.3); self.play(src.animate.move_to(old),run_time=.8); self.play(FadeIn(ol),FadeIn(rest),run_time=.4)
        self.at(self.dur[1]+.1); self.clear_all(.35)
    # the 3D stage; seen edge-on it is a time plot
    def c2(self):
        self.set_camera_orientation(phi=90*DEGREES,theta=-90*DEGREES,zoom=1,focal_distance=400)
        z0=Z(55); k=self.k={}
        k['tax']=Line([X(0)-.5,YY(0),z0],[X(1)+.5,YY(0),z0],color=G,stroke_width=3)
        k['y78']=T("1978",32).move_to([X(0),YY(0),z0-.4]); k['y81']=T("1981",32).move_to([X(1),YY(0),z0-.4])
        for g,a,b,c,n in((0,N0,N1,Y,'n'),(1,F0,F1,BL,'f')):
            k[n+'0']=Dot3D(P(0,g,a),radius=.13,color=c); k[n+'1']=Dot3D(P(1,g,b),radius=.13,color=c)
            k[n+'l']=Line(P(0,g,a),P(1,g,b),color=c,stroke_width=6)
        k['nn']=T("near the site",32,Y).move_to(P(.5,0,0)*[1,1,0]+[0,0,Z(N0)-.12]); k['fn']=T("far away",32,BL).move_to(P(.42,1,0)*[1,1,0]+[-.3,0,Z(95.8)])
        k['nv']=T("+$6,926",40,Y).move_to([X(1)+1.45,YY(0),Z(N1)]); k['fv']=T("+$18,790",40,BL).move_to([X(1)+1.5,YY(1),Z(F1)])
        self.L3(*[k[i] for i in('y78','y81','nn','fn','nv','fv')])
        self.at(.02); self.play(Create(k['tax']),FadeIn(k['y78']),FadeIn(k['y81']),run_time=.6); self.play(FadeIn(k['n0']),FadeIn(k['f0']),run_time=.5)
        self.on('Near the site'); self.play(FadeIn(k['nn']),run_time=.4); self.play(Create(k['nl']),run_time=1.0); self.play(FadeIn(k['n1']),FadeIn(k['nv']),run_time=.4)
        self.on('But far'); self.play(FadeIn(k['fn']),run_time=.4); self.play(Create(k['fl']),run_time=1.1); self.play(FadeIn(k['f1']),FadeIn(k['fv']),run_time=.4)
    def c3(self):
        k=self.k; z0=Z(55)
        fl=VGroup(*[Line([X(t),YY(0),z0],[X(t),YY(1),z0],color="#555555",stroke_width=1.5) for t in np.linspace(0,1,5)],*[Line([X(0),YY(g),z0],[X(1),YY(g),z0],color="#555555",stroke_width=1.5) for g in np.linspace(0,1,5)])
        self.at(.1); self.play(FadeOut(k['nv']),FadeOut(k['fv']),FadeOut(k['nn']),FadeOut(k['fn']),FadeIn(fl),run_time=.5)
        self.move_camera(phi=70*DEGREES,theta=-62*DEGREES,zoom=.95,run_time=1.8)
        k['fl3']=fl
        ta=Arrow([X(0),YY(0)-.5,z0],[X(1),YY(0)-.5,z0],buff=0,color=W,stroke_width=5)
        da=Arrow([X(1)+.6,YY(0),z0],[X(1)+.6,YY(1),z0],buff=0,color=W,stroke_width=5)
        za=Arrow([X(0)-.6,YY(0),z0],[X(0)-.6,YY(0),Z(105)],buff=0,color=W,stroke_width=5).rotate(0)
        lt=T("time",32).move_to([X(.5),YY(0)-.5,z0-.45]); ld=T("distance",32).move_to([X(1)+1.75,YY(.5),z0]); lz=T("price",32).move_to([X(0)-.6,YY(0),Z(105)+.35])
        self.L3(lt,ld,lz)
        self.on('One direction'); self.play(GrowArrow(ta),FadeIn(lt),run_time=.8)
        self.on('the other is'); self.play(GrowArrow(da),FadeIn(ld),run_time=.8)
        st=VGroup(*[Line([X(t),YY(g),z0],P(t,g,p),color=c,stroke_width=3) for t,g,p,c in((0,0,N0,Y),(1,0,N1,Y),(0,1,F0,BL),(1,1,F1,BL))])
        self.on('and the height'); self.play(GrowArrow(za),FadeIn(lz),run_time=.6); self.play(LaggedStart(*[Create(s) for s in st],lag_ratio=.25),run_time=.9)
        k['st']=st; h=self.h=ValueTracker(76); ph=ValueTracker(0); ph.add_updater(lambda m,dt:m.increment_value(dt)); self.add(ph); self.ph=ph
        h.add_updater(lambda m:m.set_value(85+7*np.sin(1.9*ph.get_value()-1.3))); self.add(h)
        ring=Sphere(radius=.17,resolution=(10,10),fill_opacity=0,stroke_color=R,stroke_width=1.5); 
        ring=Circle(radius=.2,color=R,stroke_width=6); self.L3(ring); ring.add_updater(lambda m:m.move_to(P(1,0,h.get_value())))
        qm=T("?",60,R); self.L3(qm); qm.add_updater(lambda m:m.move_to(P(1,0,h.get_value())+np.array([.5,0,0])))
        dl=DashedLine(P(1,0,N1),P(1,0,96),color=R,stroke_width=2.5)
        self.on('The point we need'); self.play(FadeIn(dl),FadeIn(ring),FadeIn(qm),run_time=.6)
        self.on('a house near'); self.play(Flash(P(1,0,55),color=Y),k['nl'].animate.set_stroke(width=10),run_time=.6); self.play(k['nl'].animate.set_stroke(width=6),run_time=.4)
        cap=self.fix(T("near the site, 1981, no incinerator",34,R).move_to(UP*3.5)); self.on('without the'); self.play(FadeIn(cap),run_time=.5)
        k.update(ring=ring,qm=qm,dl=dl,cap=cap,ax=VGroup(ta,da,za),axl=[lt,ld,lz])
    def c4(self):
        k=self.k; self.move_note=None
        # equal gains
        up=Arrow(P(1,1,F0),P(1,1,F1),buff=0,color=BL,stroke_width=7); fb=DashedLine(P(0,1,F0),P(1,1,F0),color=BL,stroke_width=2.5)
        nb=DashedLine(P(0,0,N0),P(1,0,N0),color=Y,stroke_width=2.5)
        cap=self.fix(T("Assume: the same gain in both places",36,Y).move_to(UP*3.5))
        self.at(.3); self.play(FadeOut(k['cap']),FadeIn(cap),*[FadeOut(m) for m in k['axl']],FadeOut(k['ax']),run_time=.7)
        self.on('Without the'); self.play(Create(fb),Create(nb),run_time=.7)
        self.on('both groups'); self.play(GrowArrow(up),run_time=.7)
        up2=up.copy(); 
        self.play(up2.animate.shift(P(1,0,N0)-P(1,1,F0)).set_color(Y),run_time=1.1)
        self.on('three corners',-.3); self.play(*[Flash(P(*q),color=W,line_length=.25,flash_radius=.25) for q in((0,0,N0),(0,1,F0),(1,1,F1))],FadeOut(fb),FadeOut(nb),FadeOut(up),FadeOut(up2),run_time=.8)
        s=sheet(t1=.02); sf=sheet()
        self.add(s); self.play(Transform(s,sf),run_time=1.7); self.sh=s
        self.h.clear_updaters(); self.ph.clear_updaters()
        self.on('gives us'); self.play(self.h.animate.set_value(CF),run_time=.6)
        ne=DashedLine(P(0,0,N0),P(1,0,CF),color=W,stroke_width=4)
        v=T("$82,483",40,R); v.move_to(P(1,0,CF)+np.array([1.6,0,.1])); self.L3(v)
        self.play(FadeOut(k['qm']),FadeOut(k['dl']),FadeOut(k['st'][3]),Create(ne),run_time=.5); k['st'].remove(k['st'][3])
        self.on('Its height'); self.play(FadeIn(v),run_time=.5); self.play(Indicate(v,color=R),run_time=.8)
        k.update(ne=ne,cv=v,cap=cap)
    def c5(self):
        k=self.k; v=T("$70,619",40,Y).move_to(P(1,0,N1)+np.array([1.6,0,0])); self.L3(v)
        self.at(.1); self.play(FadeOut(k['cap']),run_time=.3); self.play(Flash(P(1,0,N1),color=Y,line_length=.3,flash_radius=.3),run_time=.6)
        self.on('seventy one'); self.play(FadeIn(v),run_time=.4)
        d=Line(P(1,0,CF),P(1,0,N1),color=R,stroke_width=14)
        self.move=None; self.begin_ambient_camera_rotation(rate=-.03)
        self.on('The drop'); self.play(Create(d),run_time=1.0)
        e=self.fix(T(MI+"$11,864",60,R).move_to([5.0,-3.25,0])); self.on('almost twelve'); self.play(FadeIn(e,scale=1.2),run_time=.5)
        c=self.fix(T("difference-in-differences",42,R).move_to(UP*3.5)); self.on('This is the'); self.play(FadeIn(c),run_time=.5)
        k.update(d=d,e=e,cap=c,nv1=v)
    def c6(self):
        k=self.k; self.stop_ambient_camera_rotation(); self.begin_ambient_camera_rotation(rate=-.012); tw=-12.0
        cap=self.fix(T("Suppose the trend near the site was different",36,Y).move_to(UP*3.5))
        self.at(.1); self.play(FadeOut(k['cap']),Indicate(k['ring'],color=R),run_time=.5)
        self.on('Twist it'); self.play(Transform(self.sh,sheet(-6),rate_func=there_and_back),run_time=.95)
        self.on('Suppose'); self.play(FadeIn(cap),FadeOut(k['cv']),run_time=.4)
        d2=Line(P(1,0,CF+tw),P(1,0,N1),color=R,stroke_width=14); ne2=DashedLine(P(0,0,N0),P(1,0,CF+tw),color=W,stroke_width=4)
        # first a small wobble, then the full twist
        w=T(MI+"$12,000",40,Y).move_to(P(1,0,CF)+np.array([1.8,0,0])); self.L3(w)
        self.on('twelve thousand',-.4); self.play(FadeIn(w),run_time=.4)
        self.at(self.cue('The corner comes')-.6)
        self.play(Transform(self.sh,sheet(tw)),Transform(k['d'],d2),Transform(k['ne'],ne2),self.h.animate.set_value(CF+tw),FadeOut(k['e']),run_time=2.0,rate_func=smooth)
        z=self.fix(T("effect: 0",56,R).move_to([5.0,-3.25,0])); self.on('nothing is left'); self.play(FadeIn(z,scale=1.2),run_time=.5)
        k.update(z=z,w=w,cap=cap,ne2=ne2)
    def c7(self):
        self.stop_ambient_camera_rotation()
        k=self.k; dn=Line(P(1,0,CF),P(1,0,N1),color=R,stroke_width=14); ne=DashedLine(P(0,0,N0),P(1,0,CF),color=W,stroke_width=4)
        self.at(.05); self.play(FadeOut(k['z']),FadeOut(k['w']),FadeOut(k['cap']),FadeOut(k['nv1']),Transform(self.sh,sheet(op=.35)),Transform(k['d'],dn),Transform(k['ne'],ne),self.h.animate.set_value(CF),run_time=.7)
        k['ring'].clear_updaters()
        near=[self.sh,k['d'],k['ne'],k['ring'],k['nl'],k['n0'],k['n1']]
        self.play(FadeOut(k['st']),*[m.animate.shift(IN*.55) for m in near[1:]],*[FadeOut(self.sh)],run_time=.8)
        self.play(*[m.animate.shift(OUT*.95) for m in near[1:]],run_time=.8); self.play(*[m.animate.shift(IN*.4) for m in near[1:]],run_time=.5)
        c=self.fix(T("Any two levels. One trend.",44,Y).move_to(UP*3.5))
        self.on('They must'); self.play(FadeIn(c),run_time=.4); self.play(k['fl'].animate.set_stroke(width=12),k['ne'].animate.set_stroke(width=9),run_time=.6); self.play(k['fl'].animate.set_stroke(width=6),k['ne'].animate.set_stroke(width=5),run_time=.5)
        s=sheet(t1=.02); self.on('exactly as good',-.5); self.add(s); self.play(Transform(s,sheet()),run_time=1.5)
        self.at(self.dur[7]+1.2); self.clear_all(.6)
