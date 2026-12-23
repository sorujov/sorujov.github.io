# false-alarm rates of the one-variance chi-square test (5%, upper tail) under Student t data with excess kurtosis k; also the t test for a mean
import numpy as np, os
from scipy.stats import chi2, t as T
from scipy.ndimage import gaussian_filter1d
rng=np.random.default_rng(2027); K=[0,.5,1,2,3,4.5,6]; N=[16,30,60,100,160]; REP=200000
F=np.zeros((7,5)); M=np.zeros((7,5)); g=np.linspace(0,120,1201); D={}
for i,k in enumerate(K):
    for j,n in enumerate(N):
        c=0;m=0;qs=[]
        for _ in range(REP//10000):
            if k==0: x=rng.standard_normal((10000,n))
            else: v=4+6/k; x=rng.standard_t(v,(10000,n))/np.sqrt(v/(v-2))
            a=x.mean(1); s2=x.var(1,ddof=1); q=(n-1)*s2; c+=(q>chi2.ppf(.95,n-1)).sum(); m+=(a/np.sqrt(s2/n)>T.ppf(.95,n-1)).sum(); qs.append(q)
        F[i,j]=c/REP; M[i,j]=m/REP
        if n==16: h,_=np.histogram(np.concatenate(qs),bins=g,density=False); D[str(k)]=gaussian_filter1d(h/REP/.1,6)
print(F.round(4)); print(M.round(4))
np.savez(os.path.dirname(os.path.abspath(__file__))+'/sim.npz',F=F,M=M,K=K,N=N,x=(g[1:]+g[:-1])/2,**{'d'+a:b for a,b in D.items()})
