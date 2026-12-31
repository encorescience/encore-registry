"""Behaviour of ds003764: the mixed model, the perceptual RDMs and the decision-bound strategy models.

Where the methods come from:
- lme: fixed effects group, block (factor of six levels) and interaction, F tests with 348 residual degrees of
  freedom (claims file, Behavioural LME). REML. The random effects are open (O2): an intercept, or an intercept and
  a block slope, per participant. numeric=True takes the block as the centred number 1 to 6, the Methods' coding, with
  356 residual degrees of freedom.
- perceptual_rdm: standardized Euclidean distance on the two modulation frequencies. log=True is the Methods'
  (Behavioral data modeling, paragraph 2); log=False is what the deposited RDM_II.mat and RDM_RB.mat hold.
- strategies: Methods, Model-Based Analyses. Each trial's percept is the stimulus plus isotropic Gaussian noise
  (one SD, the last parameter), and the response is the region of the decision bounds it falls in. Maximum
  likelihood by Nelder-Mead from several starts, BIC = r ln N - 2 ln L.
  Assumptions, for the paper does not give them (the diagrams are in Figure S3, not supplied): the unidimensional
  models put three criteria on one dimension. The response orders along a dimension are those of the category means,
  with the two categories that share a mean in either order (temporal 1234 or 2134, spectral 3142 or 3412). CC* puts
  two criteria on one dimension and one on the other. The optimal CC and LC have their bounds at the centre of the
  space. The MDC has four response units with one unit and one coordinate of a second fixed, which leaves five
  locations and the noise: the six parameters of the Methods.
  Space (O4): stretch=1 fits on the normalized 0 to 1 coordinates, stretch=log(1.33/0.25)/log(10/4) on the log
  modulation frequencies (the spectral axis is then that much longer in units of the temporal one).
No random numbers are used."""
import math
import numpy as np
from numba import njit
from scipy import stats
from scipy.optimize import minimize
from scipy.spatial.distance import pdist

STRETCH = math.log(1.33/.25)/math.log(10/4)
ORDERS = {"t": [[1,2,3,4],[2,1,3,4]], "s": [[3,1,4,2],[3,4,1,2]]}
CLASS = {"LC": "II", "LCopt": "II", "MDC": "II", "ERF": "random", "BRF": "random"}   # every other model is rule-based
NOT_IN_LEGEND = ("LC", "CC*t", "CC*s")   # Figure 3 legend: II is "optimal II or MDC", RB is "UC or CC"

def perceptual_rdm(sounds, log=True):
    """Condensed distances (780 pairs) between a structure's 40 sounds."""
    x = sounds[["spectral", "temporal"]].values; return pdist(np.log(x) if log else x, "seuclidean")

def lme(Y,g,slope=False,coding="sum",numeric=False):
    """Y sub x 6, g 0/1. REML LME, F with 348 residual df."""
    n,k=Y.shape; t=np.arange(1,k+1)-(k+1)/2
    Z=np.c_[np.ones(k),t] if slope else np.ones((k,1))
    C=np.eye(k)[:,1:].copy()
    if numeric: C=t[:,None]
    elif coding=="sum": C=np.vstack([np.eye(k-1),-np.ones(k-1)])
    G=(np.where(g==1,-1.,1.) if coding=="sum" else (g==1).astype(float))
    X=np.stack([np.c_[np.ones(k),np.full(k,a),C,a*C] for a in G]); p=X.shape[2]
    def parts(th):
        if slope: L=np.array([[np.exp(th[0]),0],[th[1],np.exp(th[2])]]); V=Z@L@L.T@Z.T
        else: V=np.exp(2*th[0])*np.ones((k,k))
        V=V+np.eye(k); Vi=np.linalg.inv(V)
        A=np.einsum("nki,kl,nlj->ij",X,Vi,X); b=np.einsum("nki,kl,nl->i",X,Vi,Y); be=np.linalg.solve(A,b)
        r=Y-np.einsum("nki,i->nk",X,be); q=np.einsum("nk,kl,nl->",r,Vi,r); s2=q/(n*k-p)
        ll=(n*k-p)*np.log(s2)+n*np.linalg.slogdet(V)[1]+np.linalg.slogdet(A)[1]
        return ll,be,A,s2
    best=min((minimize(lambda th:parts(th)[0],x0,method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-7,fatol=1e-9)) for x0 in (([-.5,0,-1.5],[0,0,-3],[0,-.1,-1]) if slope else ([-.5],[0.]))),key=lambda r:r.fun)
    _,be,A,s2=parts(best.x); cov=np.linalg.inv(A)*s2; out={}
    for nme,ix in (("group",[1]),("block",range(2,2+C.shape[1])),("inter",range(2+C.shape[1],p))):
        ix=list(ix); F=be[ix]@np.linalg.solve(cov[np.ix_(ix,ix)],be[ix])/len(ix); out[nme]=(F,stats.f.sf(F,len(ix),n*k-p))
    return out

@njit(cache=True)
def Phi(z): return 0.5*math.erfc(-z/1.4142135623730951)
@njit(cache=True)
def nll_uc(x,r,c,s):          # r = rank position 0..3 of the response along the dimension
    t=0.
    for i in range(len(x)):
        k=r[i]; hi=1. if k==3 else Phi((c[k]-x[i])/s); lo=0. if k==0 else Phi((c[k-1]-x[i])/s)
        t-=math.log(max(hi-lo,1e-10))
    return t
@njit(cache=True)
def nll_cc(x,y,r,cx,cy,s):    # 1 low x high y, 2 high/high, 3 low/low, 4 high x low y
    t=0.
    for i in range(len(x)):
        px=Phi((x[i]-cx)/s); py=Phi((y[i]-cy)/s)
        if r[i]==1: p=(1-px)*py
        elif r[i]==2: p=px*py
        elif r[i]==3: p=(1-px)*(1-py)
        else: p=px*(1-py)
        t-=math.log(max(p,1e-10))
    return t
@njit(cache=True)
def nll_h(x,y,r,c1,c2,d,s,lo,hi,mlo,mhi): # x in 3 regions: lo resp, middle split on y, hi resp
    t=0.
    for i in range(len(x)):
        a=Phi((c1-x[i])/s); b=1-Phi((c2-x[i])/s); m=max(1-a-b,0.); q=Phi((y[i]-d)/s)
        if r[i]==lo: p=a
        elif r[i]==hi: p=b
        elif r[i]==mhi: p=m*q
        else: p=m*(1-q)
        t-=math.log(max(p,1e-10))
    return t
@njit(cache=True)
def nll_poly(x,y,r,A,B,C,s,GX,GW):
    """response k region = intersection of half planes A[k,j]*x+B[k,j]*y<=C[k,j]; isotropic noise s."""
    t=0.
    for i in range(len(x)):
        k=r[i]-1; p=0.
        for g in range(len(GX)):
            u=x[i]+s*GX[g]; lo=-1e9; hi=1e9; ok=True
            for j in range(A.shape[1]):
                b=B[k,j]; c=C[k,j]-A[k,j]*u
                if abs(b)<1e-9:
                    if c<0: ok=False
                elif b>0: hi=min(hi,c/b)
                else: lo=max(lo,c/b)
            if ok and hi>lo: p+=GW[g]*(Phi((hi-y[i])/s)-Phi((lo-y[i])/s))
        t-=math.log(max(p,1e-10))
    return t
GX=np.linspace(-3.6,3.6,25); GW=np.exp(-GX**2/2); GW/=GW.sum(); Q=math.pi/4
@njit(cache=True)
def likelihood(m,p,x,y,r,GX,GW,K):
    if m==0: return nll_uc(x,r,np.sort(p[:3]),math.exp(p[3]))          # r = rank of the response
    if m==1: return nll_cc(x,y,r,p[0],p[1]*K,math.exp(p[2]))
    if m==2: return nll_cc(x,y,r,.505,.505*K,math.exp(p[0]))
    if m==3: return nll_h(x,y,r,min(p[0],p[1]),max(p[0],p[1]),p[2]*K,math.exp(p[3]),1,4,3,2)
    if m==4: return nll_h(y,x,r,min(p[0],p[1])*K,max(p[0],p[1])*K,p[2],math.exp(p[3]),3,2,1,4)
    if m in(5,6):
        if m==5: a1=1.;a2=-1.;b1=0.;b2=1.01;s=math.exp(p[0])
        else:
            a1=math.tan(min(max(p[0],.02),1.55)); a2=-math.tan(min(max(p[1],.02),1.55)); s=math.exp(p[4])
            b1=.505+p[2]-a1*.505; b2=.505+p[3]-a2*.505
        a1*=K;a2*=K;b1*=K;b2*=K
        A=np.array([[a1,-a2],[a1,a2],[-a1,-a2],[-a1,a2]]); B=np.array([[-1.,1.],[-1.,-1.],[1.,1.],[1.,-1.]]); C=np.array([[-b1,b2],[-b1,-b2],[b1,b2],[b1,-b2]])
        return nll_poly(x,y,r,A,B,C,s,GX,GW)
    if m==7: U=np.array([[p[0],p[1]],[p[2],p[3]],[p[4],p[5]],[p[6],p[7]]]); s=math.exp(p[8])
    elif m==10: U=np.array([[.26,.505],[p[0],p[1]],[p[2],p[3]],[.76,.505]]); s=math.exp(p[4])
    elif m==11: U=np.array([[.33,.68],[p[0],p[1]],[p[2],p[3]],[.68,.33]]); s=math.exp(p[4])
    elif m==8: U=np.array([[.26,.505],[p[0],p[1]],[p[2],p[3]],[.76,p[4]]]); s=math.exp(p[5])
    else: U=np.array([[.33,.68],[p[0],p[1]],[p[2],p[3]],[.68,p[4]]]); s=math.exp(p[5])
    U[:,1]*=K
    A=np.zeros((4,3));B=np.zeros((4,3));C=np.zeros((4,3))
    for k in range(4):
        j=0
        for q in range(4):
            if q!=k:
                A[k,j]=2*(U[q,0]-U[k,0]);B[k,j]=2*(U[q,1]-U[k,1]);C[k,j]=(U[q]**2).sum()-(U[k]**2).sum(); j+=1
    return nll_poly(x,y,r,A,B,C,s,GX,GW)
@njit(cache=True)
def nm(m,x0,x,y,r,GX,GW,K,n,step=.12):
    d=len(x0); S=np.zeros((d+1,d)); f=np.zeros(d+1); S[0]=x0
    for i in range(d): S[i+1]=x0; S[i+1,i]+=step*(1. if i%2==0 else -1.)
    S[1:,d-1]-=0; 
    for i in range(d+1): f[i]=likelihood(m,S[i],x,y,r,GX,GW,K)
    e=d+1
    while e<n:
        o=np.argsort(f); f=f[o]; S=S[o]
        if f[d]-f[0]<1e-4: break
        c=np.zeros(d)
        for i in range(d): c+=S[i]/d
        xr=c+(c-S[d]); fr=likelihood(m,xr,x,y,r,GX,GW,K); e+=1
        if fr<f[0]:
            xe=c+2*(c-S[d]); fe=likelihood(m,xe,x,y,r,GX,GW,K); e+=1
            if fe<fr: S[d]=xe;f[d]=fe
            else: S[d]=xr;f[d]=fr
        elif fr<f[d-1]: S[d]=xr;f[d]=fr
        else:
            xc=c+.5*((xr if fr<f[d] else S[d])-c); fc=likelihood(m,xc,x,y,r,GX,GW,K); e+=1
            if fc<min(fr,f[d]): S[d]=xc;f[d]=fc
            else:
                for i in range(1,d+1): S[i]=S[0]+.5*(S[i]-S[0]); f[i]=likelihood(m,S[i],x,y,r,GX,GW,K)
                e+=d
    return f.min(),S[np.argmin(f)]
def best(m,starts,x,y,r,n=600,K=1.):
    b=(1e9,None)
    for s in starts:
        a=nm(m,np.array(s,float),x,y,r,GX,GW,K,n); a=nm(m,a[1],x,y,r,GX,GW,K,n)   # restart from the optimum
        if a[0]<b[0]: b=a
    return 2*b[0]
SG=[math.log(.1),math.log(.3)]; s0=SG[0]
def uc(v,r,perm):
    rk=np.array([perm.index(k) for k in r]); q=np.clip(np.cumsum([np.mean(rk==k) for k in range(3)]),.02,.98)
    return best(0,[[*np.quantile(v,q),s] for s in SG]+[[.35,.5,.65,s] for s in SG],v,v,rk)
def fit_all(x,y,r,perms,struct='ii',K=1.):
    y0=y; y=y*K; n=len(r); c=np.bincount(r,minlength=5)[1:]; o={"ERF":(2*n*math.log(4),0),"BRF":(-2*sum(k*math.log(k/n) for k in c if k),3)}
    for d,v,ps in(("t",x,perms["t"]),("s",y0,perms["s"])):
        for p in ps: o[f"UC{d}{''.join(map(str,p))}"]=(uc(v,r,p),4)
    o["CC"]=(best(1,[[a,b,s] for a in(.4,.6) for b in(.4,.6) for s in SG],x,y,r,K=K),3); o["CCopt"]=(best(2,[[s] for s in SG],x,y,r,K=K),1)
    S=[[a,b,d,s] for a,b in((.35,.65),(.25,.5),(.5,.75)) for d in(.5,) for s in SG]
    o["CC*t"]=(best(3,S,x,y,r,K=K),4); o["CC*s"]=(best(4,S,x,y,r,K=K),4); o["LCopt"]=(best(5,[[s] for s in SG],x,y,r,K=K),1)
    o["LC"]=(best(6,[[a,b,0,0,s] for a,b in((Q,Q),(.3,1.2),(1.2,.3)) for s in SG[1:]]+[[Q,Q,.15,-.15,s0],[Q,Q,-.15,.15,s0]],x,y,r,K=K),5)
    cen=np.array([[np.mean(x[r==k]),np.mean(y[r==k])] if (r==k).any() else [.5,.5] for k in(1,2,3,4)])
    ii=np.array([[.2,.5],[.5,.8],[.5,.2],[.8,.5]]); rb=np.array([[.33,.68],[.68,.68],[.33,.33],[.68,.33]])
    ii=np.array([[.26,.505],[.505,.75],[.505,.26],[.76,.505]])
    o["MDC"]=(best(8 if struct=='ii' else 9,[[*U.ravel()[2:6],U[3,1],s] for U in(ii if struct=='ii' else rb,cen) for s in SG]+[[.6,.6,.6,.4,.5,s0],[.4,.6,.4,.4,.5,s0]],x,y,r,700,K),6)
    return {k:(v,m,v+m*math.log(n)) for k,(v,m) in o.items()}

def fit_block(x, y, r, group, stretch):
    """Every model's (-2 ln L, parameters, BIC) for one learner and block. x temporal and y spectral coordinates (0 to
    1), r responses 1 to 4. `group` only sets the unit that the MDC holds fixed and its starting points."""
    return fit_all(x, y, r, ORDERS, "rb" if group else "ii", stretch)
def mdc(x, y, r, unit, stretch=1., five=False):
    """Variants of the minimum distance model, (-2 ln L, parameters, BIC). unit "ii" or "rb": the structure whose category
    means place the fixed unit. five: two units fixed, which leaves five parameters, as many as the deposited fit table
    gives its Grid/SPC model."""
    U = {"ii": np.array([[.26,.505],[.505,.75],[.505,.26],[.76,.505]]), "rb": np.array([[.33,.68],[.68,.68],[.33,.33],[.68,.33]])}[unit]
    cen = np.array([[np.mean(x[r==k]), np.mean(y[r==k])] if (r==k).any() else [.5,.5] for k in (1,2,3,4)]); y = y*stretch
    S = [[*u.ravel()[2:6], *([] if five else [u[3,1]]), s] for u in (U, cen) for s in SG]+[[.6,.6,.6,.4,*([] if five else [.5]),s0],[.4,.6,.4,.4,*([] if five else [.5]),s0]]
    v = best((10 if five else 8)+(unit == "rb"), S, x, y, r, 700, stretch); k = 5 if five else 6; return v, k, v+k*math.log(len(r))
def strategy(fit, legend=False):
    k = min((k for k in fit if not (legend and k in NOT_IN_LEGEND)), key=lambda k: fit[k][2]); return CLASS.get(k, "RB"), k
def multinomial(counts):
    """Multinomial logit of strategy on group from the counts [II, RB, random] of each group. With group as the only
    term the coefficients are log odds ratios. Returns {contrast: (b, SE, p)}, II learners against RB learners."""
    c = np.asarray(counts, float); o = {}
    for n, i, j in (("II:RB", 0, 1), ("II:random", 0, 2), ("RB:random", 1, 2)):
        b = math.log(c[0, i]/c[0, j])-math.log(c[1, i]/c[1, j]); se = math.sqrt((1/c[:, [i, j]]).sum()); o[n] = (b, se, 2*stats.norm.sf(abs(b/se)))
    return o
