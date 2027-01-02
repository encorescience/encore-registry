"""Loading and analysis for Park et al. (2022) on OpenNeuro ds004228, snapshot 1.0.1.

Everything is streamed: the phenotype table, the events file, and for each child one T1w and one BOLD
image. `run_child` does the preprocessing and the subject-level models for one child and returns the
effect and variance maps on the 2 mm MNI grid; `flame1`, `smoothness` and `clusters` are the group stage.

Where each parameter comes from (section names are those of the paper, doi:10.1016/j.dcn.2022.101152):
- Preprocessing, paragraph 2: outlier volumes are over 1 mm of composite motion between volumes, or over
  3 SD from the mean global signal.
- Preprocessing, paragraph 3: the confounds (6 realignment parameters, first derivatives, one regressor per
  outlier, composite motion, linear and quadratic trends, five components from CSF and white matter).
- Preprocessing, paragraph 4: 100 s high-pass filter, 6 mm FWHM smoothing, registration in two steps
  (functional to T1 by its boundary, T1 to an MNI152 2 mm template with ANTs), one interpolation.
- Whole-brain analyses, paragraphs 1 and 2: one event regressor and its derivative per model, FSL's
  double-gamma response, FLAME 1, voxels covered in every child, z = 3.1, 26 neighbours, FWE p < .05.
- The readings O1 to O11 are those of claims/park-2022.yaml.

Substitutes for software that cannot be installed from a Python lock file (FSL, FreeSurfer), and for
Nipy's joint realignment, which took 15 to 19 minutes per scan when tried (not run here):
- realignment: least squares rigid alignment to the mean image; slice times by cubic interpolation to the
  start of each volume, before the rigid resampling;
- brain masks: the template's mask brought to the child, in place of BET; white matter and ventricles:
  Harvard-Oxford labels brought to the child and cut by T1 intensity, in place of FreeSurfer's;
- the functional image that is registered is the median over every third volume (the paper's is the median);
- bbregister: the same boundary-based cost (Greve and Fischl, 2009), written here;
- the OASIS-30 Atropos template in MNI152 space was not found at a public address, so the MNI152NLin6Asym
  template (FSL's MNI152, the space of the Harvard-Oxford atlas) is the target;
- FLAME 1, smoothest and cluster: rewritten here from Woolrich et al. (2004) and FSL's formulas.
The regressor is read at the volume times, the standard choice named in claims/park-2022.yaml; reading it 1, 2 and 3 s
later are readings added here. OpenNeuro lists fMRIPrep output for this dataset (ds004228-fmriprep); it is not used, as it
is not the paper's preprocessing and the claims file names no outside data.
Standard choices that the paper does not give: the realignment's 4 mm smoothing and 8 mm sampling grid, the
ANTs iterations, and the components taken from the series left after the other confounds are removed.
"""
import os
# OpenBLAS picks its routines by processor. They round differently, and the boundary registration then stops elsewhere, so
# the same seed gave other maps on another machine. One type is set for all (before numpy is imported).
os.environ.setdefault("OPENBLAS_CORETYPE","Haswell");os.environ.setdefault("OPENBLAS_L2_SIZE","2048")
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ.setdefault(_k,"1")
import gzip,io,json,time,zlib
from math import gamma,pi,exp,log
import numba as nb
import numpy as np
import pandas as pd
import requests
import nibabel as nib
from scipy import ndimage as ndi, stats
from scipy.interpolate import CubicSpline

DATASET,VERSION="ds004228","1.0.1"  # OPENNEURO:ds004228, snapshot 1.0.1, doi:10.18112/openneuro.ds004228.v1.0.1
TF="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
# object versions of the TemplateFlow files: the template and FSL's Harvard-Oxford atlases
TEMPLATES={"T1w":"wP4Tq34fGSO9geHNnPvjHqyakULe6puk","desc-brain_mask":"EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
 "atlas-HOCPA_desc-th0_dseg":"w3XBVjtzU7wyleTATucKFevxMAJlByD6","atlas-HOCPA_desc-th25_dseg":"QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ",
 "atlas-HOSPA_desc-th0_dseg":"9pQ__3pNzel08k8odNA4AkaqpFU64roF","atlas-HOSPA_desc-th25_dseg":"Be4MAF6.SzINzGTZaaw9Me8xnbpdH.VP",
 "atlas-HOSPA_desc-th50_dseg":"xws3sAzLJjLYj4wqt.NKOu7uRRhaUN0T"}
SEED=zlib.crc32(b"park-2022/fig4a-positive-affect-average")%2**31  # ANTs takes a signed 32-bit seed; it sets only the jitter of the metric sampling
EVENTS=["pos_affect","neg_affect","parent_child"]
N,TR=150,2.0
# imaging readings: (components, confounds filtered too, regressor filtered, seconds added to the volume times)
READINGS={"base":("5+5",0,0,0.),"O1b":("5",0,0,0.),"O2b":("5+5",1,0,0.),"O3b":("5+5",0,1,0.),"O4b":("5+5",0,0,10.),
          "+1 s":("5+5",0,0,1.),"+1 s, O1b":("5",0,0,1.),"+1 s, O2b":("5+5",1,0,1.),"+1 s, O3b":("5+5",0,1,1.),
          "+2 s":("5+5",0,0,2.),"+3 s":("5+5",0,0,3.)}

def _get(url,tries=5):
    for k in range(tries):
        try:
            r=requests.get(url,timeout=300);r.raise_for_status();return r.content
        except requests.RequestException:
            if k==tries-1: raise
            time.sleep(3*(k+1))

def list_files():
    """The snapshot's files, name -> {size, id, url}, from OpenNeuro's API. Each url is pinned to the snapshot."""
    q='{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'%(DATASET,VERSION)
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120);r.raise_for_status()
    return {f["filename"]:dict(size=f["size"],id=f["id"],url=f["urls"][0]) for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}
def table(files,name): return pd.read_csv(io.BytesIO(_get(files[name]["url"])),sep="\t",na_values="n/a")
def bold_name(s): return f"{s}/ses-01/func/{s}_ses-01_task-piper_run-01_bold"
def t1_name(s): return f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w"
def nii(url):
    b=_get(url);return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2]==b"\x1f\x8b" else b)
def template(k): return nii(TF+k+".nii.gz?versionId="+TEMPLATES[k])

# --- preprocessing
def rot(p):
    # translation mm p[:3], rotation vector p[3:] 
    th=np.linalg.norm(p[3:]);K=np.array([[0,-p[5],p[4]],[p[5],0,-p[3]],[-p[4],p[3],0]])
    R=np.eye(3)+(np.sin(th)/th*K+(1-np.cos(th))/th**2*K@K if th>0 else 0)
    M=np.eye(4);M[:3,:3]=R;M[:3,3]=p[:3];return M
def realign(d,aff,step=4,fwhm=4.0,iters=8,passes=1):
    """World transforms T_t: point of the reference -> point of volume t. Least squares, Gauss-Newton."""
    n=d.shape[3];sig=fwhm/2.3548/2.0
    sm=np.empty(d.shape,np.float32,order='F')
    for t in range(n): ndi.gaussian_filter(d[...,t],sig,output=sm[...,t],truncate=3)
    ref=sm[...,0];inv=np.linalg.inv(aff);T=[np.eye(4)]*n;c0=None
    for ps in range(passes+1):
        m=ref>0.25*np.percentile(ref,98)
        g=np.zeros_like(m);g[2:-2:step,2:-2:step,2:-2:step]=True
        ijk=np.argwhere(m&g);xyz=ijk@aff[:3,:3].T+aff[:3,3];c=xyz.mean(0)
        G=np.stack(np.gradient(ref),-1)[tuple(ijk.T)]@inv[:3,:3]
        XH=np.column_stack([xyz,np.ones(len(xyz))]);x=xyz-c;J=np.column_stack([G,np.cross(x,G),np.ones(len(x))*ref.mean()])
        r0=ref[tuple(ijk.T)]
        C=np.eye(4);C[:3,3]=c;Ci=np.eye(4);Ci[:3,3]=-c
        H=np.linalg.pinv(J)
        new=[]
        for t in range(n):
            M=T[t] if ps else (new[-1] if new else np.eye(4))
            for it in range(iters):
                q=(inv@M)[:3];v=ndi.map_coordinates(sm[...,t],(XH@q.T).T,order=1,mode="nearest")
                s=(v@r0)/(v@v);dp=H@(s*v-r0)
                M=M@C@np.linalg.inv(rot(dp[:6]))@Ci
                if np.abs(dp[:3]).max()<1e-3 and np.abs(dp[3:6]).max()<1e-5: break
            new.append(M)
        T=new
        if ps<passes:
            acc=np.zeros(ref.shape)
            for t in range(0,n,3):
                q=inv@T[t]@aff;acc+=ndi.affine_transform(sm[...,t],q[:3,:3],q[:3,3],order=1,mode="nearest")
            ref=acc/len(range(0,n,3))
    return np.array(T)
def composite(T,pts):
    h=np.column_stack([pts,np.ones(len(pts))]);p=np.einsum("tij,kj->tki",T[:,:3],h)
    return np.r_[0,np.sqrt((np.diff(p,axis=0)**2).sum(-1)).max(1)]

def bbr(epi,aff,wm_img,wm_aff,init):
    """Boundary-based registration (Greve and Fischl 2009, the method of bbregister). Returns T1 world -> EPI world."""
    from skimage.measure import marching_cubes
    from scipy.optimize import minimize
    v,_,nr,_=marching_cubes(ndi.gaussian_filter(wm_img.astype(np.float32),.6),.5)
    G=np.stack(np.gradient(ndi.gaussian_filter(wm_img.astype(np.float32),1.)),-1)
    n=np.stack([ndi.map_coordinates(G[...,k],v.T,order=1) for k in range(3)],-1)
    A=wm_aff[:3,:3];x=v@A.T+wm_aff[:3,3];n=n@np.linalg.inv(A);l=np.linalg.norm(n,axis=1);ok=l>0;x,n=x[ok],n[ok]/l[ok,None]
    k=max(1,len(x)//12000);x,n=x[::k],n[::k];c=x.mean(0);inv=np.linalg.inv(aff)
    C=np.eye(4);C[:3,3]=c;Ci=np.eye(4);Ci[:3,3]=-c
    def mat(p): return init@C@rot(np.r_[p[:3],np.radians(p[3:])])@Ci
    sub=slice(None)
    def cost(p,sub=slice(None)):
        q=(inv@mat(p))[:3];f=lambda y:ndi.map_coordinates(epi,(y@q[:,:3].T+q[:,3]).T,order=1,mode="constant")
        w=f((x+2*n)[sub]);g=f((x-2*n)[sub]);u=(w>0)&(g>0);Q=200*(g[u]-w[u])/(g[u]+w[u])
        return (1+np.tanh(-.5*Q)).sum()/len(w)+(~u).mean()*1.0
    s=slice(None,None,6);best=(cost(np.zeros(6)),np.zeros(6))
    rng=[np.r_[a,b] for a in np.array(np.meshgrid([-4,0,4],[-4,0,4],[-4,0,4])).reshape(3,-1).T for b in np.vstack([np.zeros(3),4*np.eye(3),-4*np.eye(3)])]
    top=sorted(rng,key=lambda p:cost(p,s))[:4]+[np.zeros(6)]
    for p in top:
        o=minimize(cost,p,args=(s,),method="Powell",options=dict(xtol=.05,ftol=1e-3,maxiter=6))
        v_=cost(o.x)
        if v_<best[0]: best=(v_,o.x)
    o=minimize(cost,best[1],method="Powell",options=dict(xtol=.01,ftol=1e-4,maxiter=8))
    return mat(o.x),o.x,cost(np.zeros(6)),o.fun

def toants(a,aff):
    """RAS array and affine to an ANTs image."""
    import ants
    L=np.diag([-1,-1,1,1])@aff;sp=np.linalg.norm(L[:3,:3],axis=0)
    return ants.from_numpy(np.asarray(a,np.float32),origin=L[:3,3].tolist(),spacing=sp.tolist(),direction=L[:3,:3]/sp)
def hp_matrix(sig=100/(2*TR)):
    """FSL's high-pass filter (local Gaussian-weighted line) as a matrix; 100 s is a sigma of 25 volumes."""
    F=np.zeros((N,N));h=int(3*sig)
    for t in range(N):
        tt=np.arange(max(t-h,0),min(t+h,N-1)+1);dt=tt-t;w=np.exp(-.5*(dt/sig)**2)
        A,C,S=(w*dt).sum(),(w*dt*dt).sum(),w.sum();F[t,tt]=(C*w-A*w*dt)/(C*S-A*A)
    return np.eye(N)-F
def design(ev,shift=0.0,dt=0.1):
    """Event boxcars convolved with FSL's double gamma (means 6 and 16 s, SDs 2.449 and 4, ratio 6), and the derivative."""
    k=np.arange(0,28,dt);h=stats.gamma.pdf(k,(6/2.449)**2,scale=2.449**2/6)-stats.gamma.pdf(k,16,scale=1)/6;h/=h.sum()
    T=np.arange(-20,N*TR+1,dt);b=np.zeros(len(T))
    for o,d in ev: b[(T>=o-1e-6)&(T<o+d-1e-6)]=1
    c=np.convolve(b,h)[:len(T)];g=np.gradient(c,dt);t=np.arange(N)*TR+shift
    return np.column_stack([np.interp(t,T,c),np.interp(t,T,g)])

def _tp(k): return toants(np.asarray(_TP[k].dataobj,np.float32),_TP[k].affine)
_TP={}
def run_child(s,files,ev,seed=SEED,readings=None):
    """One child under one seed; see `run_seeds`."""
    return run_seeds(s,files,ev,(seed,),readings)[0]
def run_seeds(s,files,ev,seeds,readings=None):
    """One child: for each seed of the registrations, the maps {(reading, event): (effect, variance)} in the template's
    brain mask, the coverage, and quality measures. What does not depend on the seed is done once."""
    import ants
    readings={k:READINGS[k] for k in readings or READINGS}
    if not _TP: _TP.update({k:template(k) for k in ("T1w","desc-brain_mask","atlas-HOSPA_desc-th50_dseg","atlas-HOCPA_desc-th25_dseg")})
    t0=time.time()
    b=bold_name(s)
    im=nii(files[b+".nii.gz"]["url"]);aff=im.affine;st=np.array(json.loads(_get(files[b+".json"]["url"]))["SliceTiming"]);d=np.asarray(im.dataobj).astype(np.float32);del im
    a=nii(files[t1_name(s)+".nii.gz"]["url"])
    hdr=dict(shape=d.shape,zooms=[round(float(x),2) for x in np.linalg.norm(aff[:3,:3],axis=0)],slices=len(st),last_slice=float(st.max()),t1_shape=a.shape,t1_zoom=round(float(np.linalg.norm(a.affine[:3,0])),2))
    T=realign(d,aff)
    ti=np.arange(N)*TR
    for u in np.unique(st):
        W=CubicSpline(ti+u,np.eye(N),axis=0)(np.maximum(ti,u)).astype(np.float32);z=np.where(st==u)[0]
        d[:,:,z]=d[:,:,z]@W.T
    inv=np.linalg.inv(aff);g=np.indices(d.shape[:3]).reshape(3,-1)
    # the median functional image, as in Preprocessing, paragraph 4 (over every third volume, to save memory)
    med=np.empty(d.shape[:3]+(50,),np.float32)
    for k,t in enumerate(range(0,N,3)):
        q=inv@T[t]@aff;med[...,k]=ndi.affine_transform(d[...,t],q[:3,:3],q[:3,3],order=1)
    med=np.median(med,axis=3,overwrite_input=True).astype(np.float32);cover=(d.min(-1)>0).astype(np.float32)
    for t in range(N): d[...,t]=ndi.spline_filter(d[...,t],3,output=np.float32)
    # anatomy
    A=toants(np.asarray(a.dataobj,np.float32),a.affine);A=ants.resample_image(A,(2,2,2),False,0)
    A=ants.n4_bias_field_correction(A,shrink_factor=4,convergence={"iters":[30,30],"tol":1e-5})
    TP=_tp("T1w");TB=_tp("desc-brain_mask");msk=TB.numpy()>0
    M=toants(med,aff);M=ants.n4_bias_field_correction(M,shrink_factor=4,convergence={"iters":[40,40],"tol":1e-6})
    native=dict(aff=aff,inv=inv,g=g,d=d,T=T,cover=cover,med=med,A=A,M=M,TP=TP,TB=TB,msk=msk,hdr=hdr);out=[]
    for seed in seeds:
        ants.config.set_ants_deterministic(on=True,seed_value=int(seed))  # the seed that ants.registration passes on
        out.append(_seeded(ev,readings,**native))
        out[-1][2]["seconds"]=time.time()-t0
    return out
def _seeded(ev,readings,aff,inv,g,d,T,cover,med,A,M,TP,TB,msk,hdr):
    """Registration, masks, confounds, smoothing, normalization and the subject-level models."""
    import ants
    r=ants.registration(TP,A,"SyN",reg_iterations=(40,20,0))
    bm=ants.apply_transforms(A,TB,r["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]);ab=A*bm
    r2=ants.registration(TP*TB,ab,"SyN",initial_transform=r["fwdtransforms"][1],syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,0))
    w=ants.apply_transforms(TP,ab,r2["fwdtransforms"]);qc={"t1_r":np.corrcoef(w.numpy()[msk],(TP*TB).numpy()[msk])[0,1]}
    Ta=np.eye(4);Ta[:3,:3]=A.direction*np.array(A.spacing);Ta[:3,3]=A.origin;Ta=np.diag([-1,-1,1,1])@Ta
    ho=_tp("atlas-HOSPA_desc-th50_dseg")
    lT=ants.apply_transforms(A,ho,r2["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]).numpy()
    va=ab.numpy();bmn=bm.numpy()>0
    wref=np.median(va[np.isin(lT,[1,12])]);gref=np.median(va[np.isin(lT,[2,13])&bmn]);cref=np.percentile(va[np.isin(lT,[3,14])],10)
    wT=(va>(wref+gref)/2)&(va<1.35*wref)&bmn&(np.isin(lT,[1,12])|ndi.binary_dilation(np.isin(lT,[1,12]),iterations=2))&~np.isin(lT,[4,5,6,7,8,15,16,17,18])
    lb,nl=ndi.label(wT);wT=lb==np.argmax(np.bincount(lb.ravel())[1:])+1
    e=ants.registration(ab,M,"Rigid",mask=ants.iMath(bm,"MD",2),aff_metric="mattes")
    X=ants.read_transform(e["fwdtransforms"][0]);P=X.parameters;c=np.array(X.fixed_parameters);L=np.diag([-1,-1,1,1.])
    E0=np.eye(4);E0[:3,:3]=P[:9].reshape(3,3);E0[:3,3]=P[9:]+c-E0[:3,:3]@c;E0=L@E0@L
    E,px,c0,c1_=min((bbr(M.numpy(),aff,wT,Ta,z) for z in (E0,np.eye(4))),key=lambda v:v[3]);qc.update(bbr=[round(c0,3),round(c1_,3)],bbr_p=np.round(px,1).tolist())
    # functional voxel coordinates of each template voxel: template -> T1 (warp) -> EPI (rigid)
    I=np.indices(A.shape).astype(np.float32);mk=lambda x:A.new_image_like(x)
    wc=np.array([ants.apply_transforms(TP,mk(I[k]+10),r2["fwdtransforms"]).numpy()[msk] for k in range(3)])-10
    q=inv@E@Ta;co=q[:3,:3]@wc+q[:3,3:]
    cov=ndi.map_coordinates(cover,co,order=1)>.5
    w2=np.zeros(msk.shape,np.float32);w2[msk]=ndi.map_coordinates(M.numpy(),co,order=1);qc["epi_img"]=w2[msk]
    qc["epi_raw"]=ndi.map_coordinates(med,co,order=1)  # before the bias field is taken out, to see signal loss
    q=np.linalg.inv(Ta)@np.linalg.inv(E)@aff;cf=q[:3,:3]@g+q[:3,3:]
    inF=lambda x:ndi.map_coordinates(x.astype(np.float32),cf,order=0).reshape(d.shape[:3])
    fm=ndi.binary_dilation(inF(bmn)>0)
    wm=inF(ndi.binary_erosion(wT))>0;csf=inF(np.isin(lT,[3,14])&(va<(cref+gref)/2))>0
    csfe=ndi.binary_erosion(csf);csf=csfe if csfe.sum()>=30 else csf
    qc.update(wm=int(wm.sum()),csf=int(csf.sum()))
    # resample (cubic) inside mask
    ix=np.argwhere(fm);h=np.column_stack([ix@aff[:3,:3].T+aff[:3,3],np.ones(len(ix))])
    Y=np.empty((len(ix),N),np.float32)
    for t in range(N):
        q=(inv@T[t])[:3];Y[:,t]=ndi.map_coordinates(d[...,t],(h@q.T).T,order=3,prefilter=False,mode="nearest")
    qc['gm']=float(Y.mean())
    # ART
    bb=h[:,:3];lo,hi=bb.min(0),bb.max(0);mid=(lo+hi)/2
    pts=np.array([[hi[0],mid[1],mid[2]],[mid[0],hi[1],mid[2]],[mid[0],mid[1],hi[2]],[lo[0],mid[1],mid[2]],[mid[0],lo[1],mid[2]],[mid[0],mid[1],lo[2]]])
    spm=np.array([[70,0,0],[0,70,0],[0,0,75],[-70,0,0],[0,-110,0],[0,0,-45]],float)
    cn=composite(T,spm);gs=Y.mean(0);gz=(gs-gs.mean())/gs.std();out=np.where((cn>1)|(np.abs(gz)>3))[0]
    p=np.einsum("tij,kj->tki",T[:,:3],np.column_stack([spm,np.ones(6)]));pd_=p-p.mean(0);rms=np.sqrt((pd_**2).mean((1,2)))
    qc.update(motion=cn.mean(),motion_bb=composite(T,pts).mean(),motion_ref=np.sqrt(((p-spm)**2).sum(-1)).max(1).mean(),outliers=len(out),out=out.tolist())
    par=np.array([np.r_[x[:3,3],0.5*(x[2,1]-x[1,2]),.5*(x[0,2]-x[2,0]),.5*(x[1,0]-x[0,1])] for x in T])
    l=np.linspace(-1,1,N);C=np.column_stack([np.ones(N),l,l**2,par,np.vstack([np.zeros(6),np.diff(par,axis=0)]),cn,np.eye(N)[:,out]])
    C=(C-np.r_[0,C[:,1:].mean(0)]);sd=C.std(0);sd[0]=1;C=C[:,sd>0]/sd[sd>0]
    R=lambda X:np.eye(N)-X@np.linalg.pinv(X)
    R1=R(C);mm=lambda m:m[tuple(ix.T)]
    def pcs(m,k=5):
        v=(Y[m].astype(float))@R1;v/=np.maximum(v.std(1,keepdims=True),1e-9);return np.linalg.eigh(v.T@v)[1][:,::-1][:,:k]
    c2=np.column_stack([C,pcs(mm(csf)),pcs(mm(wm))]);c1=np.column_stack([C,pcs(mm(csf)|mm(wm))])
    # smooth in native space, normalise: one linear operator for all volumes
    sig=6/2.3548/2;vol=np.zeros(fm.shape,np.float32);Z=np.empty((msk.sum(),N),np.float32)
    for t in range(N):
        vol[fm]=Y[:,t];Z[:,t]=ndi.map_coordinates(ndi.gaussian_filter(vol,sig,truncate=3.5),co,order=1)
    F=hp_matrix();res={}
    D0=np.eye(N)-1/N
    for nm,(comp,filtC,filtX,sh) in readings.items():
        Cf=c2 if comp=="5+5" else c1
        Am=D0@(R(np.column_stack([np.ones(N),F@Cf]))@F if filtC else F@R(Cf));V=Z@Am.T.astype(np.float32);tot=(V**2).sum(1)
        for e_ in EVENTS:
            x=design(ev[ev.trial_type==e_][["onset","duration"]].values,sh);x=D0@(F@x if filtX else x)
            G=np.linalg.inv(x.T@x);B=V@(x@G);rss=tot-np.einsum("ij,jk,ik->i",B,x.T@x,B)
            res[nm,e_]=(B[:,0].astype(np.float32),(np.maximum(rss,0)/(N-2)*G[0,0]).astype(np.float32))
    lab=np.asarray(_TP['atlas-HOCPA_desc-th25_dseg'].dataobj)[msk];V=Z@(F@R(c2)).T.astype(np.float32)
    qc.update(hdr=hdr,gs=gs,disp=cn,regions=np.array([V[lab==k].mean(0) for k in range(1,49)],np.float32))
    for f_ in {*r['fwdtransforms'],*r['invtransforms'],*r2['fwdtransforms'],*r2['invtransforms'],*e['fwdtransforms']}:
        if os.path.exists(f_): os.remove(f_)
    return res,cov,qc

# --- group stage
@nb.njit(cache=False,fastmath=True)
def _chol_solve(A,b,p):
    L=np.zeros((p,p));ld=0.
    for i in range(p):
        for j in range(i+1):
            s=A[i,j]
            for k in range(j): s-=L[i,k]*L[j,k]
            if i==j: L[i,i]=np.sqrt(s);ld+=2*np.log(L[i,i])
            else: L[i,j]=s/L[j,j]
    y=np.zeros(p)
    for i in range(p):
        s=b[i]
        for k in range(i): s-=L[i,k]*y[k]
        y[i]=s/L[i,i]
    return L,y,ld
@nb.njit(cache=False,fastmath=True)
def _obj(s2,y,v,X,XX,Xy,w,A,b):
    """Log marginal posterior of the between-child variance s2. XX and Xy hold the products of columns, one row each."""
    n,p=X.shape;yy=0.;lw=0.
    for i in range(n): w[i]=1/(v[i]+s2)
    for a in range(0,n,8):
        q=1.
        for i in range(a,min(a+8,n)): q*=w[i]
        lw+=np.log(q)
    for i in range(n): yy+=w[i]*y[i]*y[i]
    c=0
    for j in range(p):
        q=0.
        for i in range(n): q+=w[i]*Xy[j,i]
        b[j]=q
        for k in range(j+1):
            q=0.
            for i in range(n): q+=w[i]*XX[c,i]
            A[j,k]=q;c+=1
    L,z,ld=_chol_solve(A,b,p)
    return .5*lw-.5*ld-.5*(yy-(z*z).sum())
@nb.njit(parallel=True,cache=False,fastmath=True)
def flame1(Y,S,X):
    """Mixed effects of Woolrich et al. (2004), FLAME stage 1: the between-child variance at the mode of its marginal posterior."""
    V,n=Y.shape;p=X.shape[1];XX=np.zeros((p*(p+1)//2,n));c=0
    for j in range(p):
        for k in range(j+1): XX[c]=X[:,j]*X[:,k];c+=1
    B=np.zeros((V,p));SE=np.zeros((V,p));S2=np.zeros(V)
    for r in nb.prange(V):
        y=Y[r].astype(np.float64);v=S[r].astype(np.float64);A=np.zeros((p,p));b=np.zeros(p)
        sc=y.var()+1e-30;y=y/np.sqrt(sc);v=v/sc;w=np.zeros(n);Xy=np.zeros((p,n))
        for j in range(p): Xy[j]=X[:,j]*y
        g=np.zeros(12)
        for k in range(1,12): g[k]=10**(-3+k*(3.6/11))
        best=-1e300;ib=0
        for k in range(12):
            f=_obj(g[k],y,v,X,XX,Xy,w,A,b)
            if f>best: best=f;ib=k
        lo=g[max(ib-1,0)];hi=g[min(ib+1,11)];gr=0.6180339887
        cc=hi-gr*(hi-lo);d=lo+gr*(hi-lo);fc=_obj(cc,y,v,X,XX,Xy,w,A,b);fd=_obj(d,y,v,X,XX,Xy,w,A,b)
        for _ in range(11):
            if fc>fd: hi=d;d=cc;fd=fc;cc=hi-gr*(hi-lo);fc=_obj(cc,y,v,X,XX,Xy,w,A,b)
            else: lo=cc;cc=d;fc=fd;d=lo+gr*(hi-lo);fd=_obj(d,y,v,X,XX,Xy,w,A,b)
        s=.5*(lo+hi)
        if _obj(0.,y,v,X,XX,Xy,w,A,b)>=_obj(s,y,v,X,XX,Xy,w,A,b): s=0.
        _obj(s,y,v,X,XX,Xy,w,A,b);M=np.zeros((p,p))
        for i in range(p):
            for j in range(i+1): M[i,j]=A[i,j];M[j,i]=A[i,j]
        C=np.linalg.inv(M);bb=C@b;S2[r]=s*sc
        for j in range(p): B[r,j]=bb[j]*np.sqrt(sc);SE[r,j]=np.sqrt(C[j,j]*sc)
    return B,SE,S2
def t2z(t,df): 
    a=np.abs(t);return np.sign(t)*-stats.norm.ppf(np.clip(stats.t.sf(a,df),1e-300,1))
LUT={5:1.5423138,6:1.3757105,7:1.2842680,8:1.2272151,9:1.1885232,10:1.1606988,11:1.1398000,12:1.1235677,13:1.1106196,14:1.1000651,15:1.0913060,16:1.0839261,17:1.0776276,18:1.0721920,19:1.0674553,20:1.0632924,25:1.0483053,30:1.0390117,40:1.0281339,50:1.0219834,60:1.0180339,70:1.0152850,80:1.0132621,90:1.0117115,100:1.0104851}
def smoothness(res,mask,df):
    """FSL smoothest: roughness from the residuals, each voxel standardized; the three backward neighbours."""
    R=res-res.mean(1,keepdims=True);R=R/np.maximum(R.std(1,ddof=1,keepdims=True),1e-20)
    ix=np.full(mask.shape,-1);ix[mask]=np.arange(mask.sum());i=np.argwhere(mask);i=i[(i>0).all(1)]
    c=ix[tuple(i.T)];nb_=[ix[tuple((i-e).T)] for e in np.eye(3,dtype=int)];ok=np.all([q>=0 for q in nb_],0);c=c[ok]
    sg=[]
    for q in nb_:
        q=q[ok];a=(R[c]*R[q]).sum(dtype=float);b=.5*((R[c]**2).sum(dtype=float)+(R[q]**2).sum(dtype=float));sg.append(-1/(4*log(abs(a/b))))
    k=sorted(LUT);j=next(a for a in k if a>=df);i=k[k.index(j)-1];f=((LUT[j]-LUT[i])/(j-i)*(df-i)+LUT[j])**.5  # as in FSL's smoothest.cc
    return (sg[0]*sg[1]*sg[2])**-.5*8**-.5*f,[ (8*log(2)*s)**.5 for s in sg]
def clusters(z,mask,d,aff,zt=3.1,alpha=.05):
    V=int(mask.sum());Em=V*(2*pi)**-2*d*(zt*zt-1)*exp(-zt*zt/2);B=(gamma(2.5)*Em/(V*stats.norm.sf(zt)))**(2/3)
    lab,n=ndi.label((z>zt)&mask,np.ones((3,3,3)));out=[]
    sz=np.bincount(lab.ravel(),minlength=n+1)
    for k in range(1,n+1):
        p=-np.expm1(-Em*exp(-B*sz[k]**(2/3)))
        if p<alpha:
            w=np.where(lab==k,z,-9);pk=np.unravel_index(w.argmax(),z.shape);out.append(dict(k=k,size=int(sz[k]),p=p,z=float(z[pk]),peak=tuple(int(v) for v in (aff@np.r_[pk,1])[:3])))
    kmin=next(s for s in range(1,5000) if -np.expm1(-Em*exp(-B*s**(2/3)))<alpha)
    return sorted(out,key=lambda c:-c["size"]),lab,kmin

# --- the group models, and the claims they decide
MODELS={"average":["piper_outliers","dataset"],"age and gender":["age_scan","male","piper_outliers","dataset"],"SES":["ses","age_scan","male","piper_outliers","dataset"],
 "stress":["les_1y_sum","age_scan","male","piper_outliers","dataset"],"positive parenting":["pos_parent","age_scan","male","piper_outliers"],"negative parenting":["neg_parent","age_scan","male","piper_outliers"]}
TESTED={"average":{"mean":0},"age and gender":{"age":1,"gender (male)":2},"SES":{"SES":1},"stress":{"stress":1},"positive parenting":{"positive parenting":1},"negative parenting":{"negative parenting":1}}
PEAKS={"OFC":(-4,32,-22),"VTA":(12,-6,-14),"cerebellum":(-34,-44,-42)}  # the paper's printed peaks, MNI mm
REGIONS={"pos_affect":{"precuneus":[31],"angular/TPJ":[21,20],"middle temporal":[11,12,13],"medial prefrontal":[25,28],"orbitofrontal":[33],"lateral prefrontal":[4,5,6],"somatomotor":[7,17]},
 "neg_affect":{"precuneus":[31],"angular/TPJ":[21,20],"medial prefrontal":[25,28],"middle temporal":[11,12,13],"lingual":[36]},
 "parent_child":{"superior temporal":[9,10],"middle temporal":[11,12,13],"temporal pole":[8],"postcentral":[17],"lateral occipital":[22,23],"fusiform (FFA)":[39,40]}}  # Harvard-Oxford labels, as the criteria map them
def group_fit(b,v,d,model,mask,aff,cols=None):
    """One group model. b, v: effect and variance, voxels of `mask` by children; d: the children's table.
    Returns {effect: (z map, {direction: clusters}, n, df, smallest significant volume)}."""
    cv=cols or MODELS[model];i=np.where(d[cv].notna().all(axis=1))[0];D=d.iloc[i][cv].astype(float);X=np.column_stack([np.ones(len(i)),D-D.mean()])
    y,w=np.ascontiguousarray(b[:,i]),np.ascontiguousarray(v[:,i]);B,SE,_=flame1(y,w,X);df=len(i)-X.shape[1]
    dl,_=smoothness(y-(B@X.T).astype(np.float32),mask,df);out={}
    for n,k in TESTED[model].items():
        z=np.zeros(mask.shape,np.float32);z[mask]=t2z(B[:,k]/SE[:,k],df);c={}
        for sg in (1,-1): c[sg],_,km=clusters(sg*z,mask,dl,aff)
        out[n]=(z,c,len(i),df,km)
    return out
def label(z): return ndi.label(z,np.ones((3,3,3)))[0]
def significant(z,cl,mask): return np.isin(label((z>3.1)&mask),[c["k"] for c in cl])
def voxel(xyz,aff): return tuple(int(v) for v in np.round(np.linalg.inv(aff)@np.r_[xyz,1])[:3])
def at_place(z,cl,mask,aff,xyz):
    """The clusters of z > 3.1 that contain the printed voxel or peak within 6 mm of it (the criteria's rule)."""
    L=label((z>3.1)&mask);return [c for c in cl if L[voxel(xyz,aff)]==c["k"] or np.linalg.norm(np.array(c["peak"])-np.array(xyz))<=6]
def outlying(v): v=v.dropna();a,b=v.quantile([.25,.75]);return v[v>b+1.5*(b-a)]
def reg(y,score,d,drop=()):
    """Linear regression of y on a score and the covariates; returns coefficient, t, p, df."""
    import statsmodels.api as sm
    d=d.assign(y=np.asarray(y));d=d[~d.index.isin(list(drop))].dropna(subset=[score]);cv=[score,"age_scan","male","piper_outliers"]+(["dataset"] if d.dataset.nunique()>1 else [])
    m=sm.OLS(d.y.astype(float),sm.add_constant(d[cv].astype(float))).fit();return m.params[score],m.tvalues[score],m.pvalues[score],int(m.df_resid)
def seed_outcomes(B,S,cov,q,bm,aff,hoc,amy,readings=("base","O3b","+1 s")):
    """The whole-brain claims under one seed of the registrations, for each reading: {reading: {claim: (outcome, what it rests on)}}."""
    ca=cov.all(1);mk=bm.copy();mk[bm]=ca;xyz=np.argwhere(mk)@aff[:3,:3].T+aff[:3,3];T={};w={True:"reproduced",False:"not_reproduced"}
    txt=lambda c:"; ".join(f"{x['size']} voxels, z {x['z']:.2f} at {x['peak']}" for x in c)
    for r in readings:
        G={(n,e):g for m in MODELS for e in EVENTS for n,g in group_fit(B[r,e][ca],S[r,e][ca],q,m,mk,aff).items()};o={}
        for e,c in zip(EVENTS,("fig4a-positive-affect-average","fig4b-negative-affect-average","fig4c-interaction-average")):
            g=G["mean",e];sig=significant(g[0],g[1][1],mk);n=sum((sig&np.isin(hoc,v)).any() for v in REGIONS[e].values());k=len(REGIONS[e])
            o[c]=("reproduced" if n==k else "partially_reproduced" if n>=k/2 else "not_reproduced",f"{n} of {k} regions, {int(sig.sum())} voxels")
        both=lambda ns,es,ss:[(n,e,s) for n in ns for e in es for s in ss]
        for c,ks in (("no-age-gender-stress-effects",both(["age","gender (male)","stress"],EVENTS,(1,-1))),("ses-no-other-effects",both(["SES"],EVENTS,(-1,))+both(["SES"],EVENTS[:2],(1,))),
                     ("negative-parenting-no-other-events",both(["negative parenting"],EVENTS[1:],(1,-1))),("positive-parenting-no-effects",both(["positive parenting"],EVENTS,(1,-1)))):
            h=[k for k in ks if G[k[:2]][1][k[2]]];o[c]=(w[not h],f"{len(h)} of {len(ks)} maps with a cluster"+"".join(f" | {n}, {e}, {'+' if s>0 else '-'}: {txt(G[n,e][1][s])} ({G[n,e][4]} needed)" for n,e,s in h))
        for c,pk,k in (("fig5-ses-medial-ofc","OFC",("SES","parent_child",1)),("fig6a-negative-parenting-vta","VTA",("negative parenting","pos_affect",-1)),("fig6b-negative-parenting-cerebellum","cerebellum",("negative parenting","pos_affect",-1))):
            z,cl=k[2]*G[k[:2]][0],G[k[:2]][1][k[2]];h=at_place(z,cl,mk,aff,PEAKS[pk]);near=np.linalg.norm(xyz-np.array(PEAKS[pk]),axis=1)<=6
            o[c]=(w[bool(h)],(txt(h) or "no cluster there")+f", best |z| within 6 mm {z[mk][near].max():.2f}, all clusters of the map: {txt(cl) or 'none'} ({G[k[:2]][4]} voxels needed)")
        s=q[q.neg_parent.notna()];i=np.where(q.neg_parent.notna())[0];drop=outlying(s.neg_parent).index;ps={}
        for pk in ("VTA","cerebellum"):
            z,cl=-G["negative parenting","pos_affect"][0],G["negative parenting","pos_affect"][1][-1];h=at_place(z,cl,mk,aff,PEAKS[pk])
            sel=np.isin(label((z>3.1)&mk),[c["k"] for c in h])[mk] if h else np.linalg.norm(xyz-np.array(PEAKS[pk]),axis=1)<=6
            ps[pk]=reg(B[r,"pos_affect"][ca][sel].mean(0)[i],"neg_parent",s,drop)
        n=sum(x[1]<0 and x[2]<.05 for x in ps.values());o["vta-cerebellum-robust-to-outliers"]=(("not_reproduced","partially_reproduced","reproduced")[n],", ".join(f"{k} t({x[3]}) = {x[1]:.2f}, p = {x[2]:.3f}" for k,x in ps.items()))
        a={e:t2z(B[r,e][amy]/np.sqrt(np.maximum(S[r,e][amy],1e-20)),148).mean(0) for e in EVENTS}
        o["(amygdala, mean Z against the deposited values)"]=("mean r = "+f"{np.mean([np.corrcoef(a[e],q[e+'_HO_amyg'])[0,1] for e in EVENTS]):.3f}","interaction and stress: t(%d) = %.2f, p = %.3f"%tuple(np.array(reg(a["parent_child"],"les_1y_sum",q))[[3,1,2]]))
        T[r]=o
    return T
def seed_plot(T):
    """The largest |z| at the paper's three places, for {name of a seed: seed_outcomes of it}; the axes are the same in every notebook."""
    import matplotlib.pyplot as plt
    cs=["fig5-ses-medial-ofc","fig6a-negative-parenting-vta","fig6b-negative-parenting-cerebellum"];fig,ax=plt.subplots(figsize=(7.5,3.4))
    for j,(a,o) in enumerate(T.items()):
        for k,r in enumerate(o): ax.plot(np.arange(3)+(k-1)*.2+j*.07,[float(o[r][c][1].split("6 mm ")[1].split(",")[0]) for c in cs],"os"[j],color=["#0072B2","#009E73","#D55E00"][k],mfc="none" if j else None,label=f"{'volume times' if r=='base' else r}, {a}")
    ax.axhline(3.1,color="k",ls="--",lw=.8,label="cluster-forming 3.1");ax.plot(np.arange(3)+.38,[4.23,5.32,4.25],"k_",ms=12,label="paper's maximum")
    ax.set_xticks(range(3),["medial OFC","VTA","left cerebellum"]);ax.set(ylim=(2,5.6),xlim=(-.4,2.6),ylabel="largest |z| within 6 mm",title="The paper's three places, "+" and ".join(T));ax.legend(fontsize=7,loc="center left",bbox_to_anchor=(1,.5));fig.tight_layout();return ax
