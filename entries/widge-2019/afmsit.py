"""Loading and measures for OpenNeuro ds001784, snapshot 1.1.2 (Widge et al. 2019, doi:10.1038/s41467-019-09557-4).

Where the parameters come from. "Criterion" is the claims file, which cites the paper; "code" is
github.com/mghneurotherapeutics/EMOTE-afMSIT at 16347125634f584175dcb16427db6a99740319fd.
- behavior: exclusions as in the criterion of fig1c-interference-slows-rt (code, Preprocessing, cell 1).
- gamma_glmm: maximum likelihood with a random intercept (Methods, Statistical analysis, behavior). The software of the
  paper is not named; adaptive quadrature with 11 nodes is a standard choice.
- stimulus_epochs, response_epochs: filter, projections, rejection, baseline and windows of code, Preprocessing, cell 15.
  The picture-to-MSIT interval is taken as 0.4 s, as there; the triggers give 0.416 s.
- head_surfaces, coregister, forward: SUBSTITUTES. The paper's head models and coregistration are not deposited (README of
  derivatives/freesurfer). The three shells are made here from the deposited brain.mgz and defaced T1w image, and the digitized
  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption; subject() makes variants of it. Source space (oct-6, patch
  statistics) and mesh (ico-4) follow that README; loose 0.2, depth 0.8 and the shrunk covariance follow the Methods.
- register_to_caps, cap_deviation: SUBSTITUTE, for sub-01 only, whose fiducials are unusable and whose cap a fit to the scalp turns by 20 degrees.
  The rotation comes from the other subjects' caps on a common brain (common_brain). Assumes a cap worn in the usual place.
- shrunk_covariance: the "shrunk" method (Methods, EEG source localization) as MNE-Python 0.12, the version the code pins, computes it (mne/cov.py).
- source_kernels, template, label_courses: dSPM, SNR 1, normal orientation, mapping to the template with 25 smoothing steps and
  pca_flip (Methods, EEG source localization; code, Primary, cell 7, and Preprocessing, cell 17). fsaverage is not in the
  dataset; its oct-6 points are taken on the deposited registration spheres and its normals as the subjects' mean normals.
- power, lowpass, cluster_test: criterion of fig3c-dbs-theta-aifg-stim and fig4c-dacc-erp-interference. Decimation by 7
  before the wavelets (207 Hz, after the 50 Hz filter) cannot change a result.
  add_one: the code adds one to both counts for the labels and not for the sensors (Primary, cell 13).
- rest_epochs: criterion of figs4b-resting-theta-unchanged (code, figures_02, cell 14). The code applies a projection file where a recording has
  one and the average reference otherwise; the snapshot has none for the resting recordings, so the average reference is used.
"""
import functools, io, os, tempfile
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
import numpy as np, pandas as pd, requests, mne
from scipy.stats import gamma
mne.set_log_level("ERROR")
DATASET, VERSION = "ds001784", "1.1.2"
EEG = ["sub-01","sub-02","sub-03","sub-04","sub-05","sub-11","sub-13","sub-14"]
SF = 1450.0
@functools.cache
def files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }' % (DATASET, VERSION))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120); r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}
def read(name):
    r = requests.get(files()[name]["urls"][0], timeout=600); r.raise_for_status()
    if len(r.content) != files()[name]["size"]: raise IOError(f"{name}: short read")
    return r.content
def tsv(name): return pd.read_csv(io.BytesIO(read(name)), sep="\t")
@functools.cache
def _beh():
    out=[]
    for n in sorted(files()):
        if n.endswith("_beh.tsv"):
            d=tsv(n); d.insert(0,"subject",n[:6]); d.insert(1,"dbs",int("dbson" in n)); out.append(d)
    return pd.concat(out).sort_values(["subject","dbs","trial"]).reset_index(drop=True)
def behavior():
    d=_beh().copy(); d["missing"]=d.responseCorrect.eq(-1); d["error"]=d.responseCorrect.eq(0)
    d["rt"]=d.responseTime.where(~d.missing)
    d["post_error"]=d.groupby("subject").error.shift(1,fill_value=False).astype(bool); d["outlier"]=False
    for s,g in d.groupby("subject"):
        x=g.rt.dropna(); a,_,sc=gamma.fit(x,floc=0); c=gamma.cdf(x,a,scale=sc); d.loc[x.index,"outlier"]=(c<.005)|(c>.995)
    d["keep"]=~d[["missing","error","post_error","outlier"]].any(axis=1)
    return d
def _tmp(b,name):
    d=tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm",os.W_OK) else None); p=os.path.join(d.name,name); open(p,"wb").write(b); return d,p
def stimulus_epochs(sub, beh):
    base=f"derivatives/eeg_derivatives/{sub}/eeg/{sub}_task-afmsit_acq-concat_"
    raw=mne.io.read_raw_fif(io.BytesIO(read(base+"eeg.fif")),preload=True)
    d,p=_tmp(read(base+"proj.fif"),"x-proj.fif"); proj=[q for q in mne.read_proj(p) if "ref" not in q["desc"]]
    ev=mne.find_events(raw,"Trig1",output="onset",min_duration=0.25); ev2=mne.find_events(raw,"Trig2",output="onset",min_duration=0.1)
    st=raw.get_data(["Trig1"])[0]; on=ev[:,0]-raw.first_samp; hi=(st[on+20]+st[on-20])/2; offs=np.array([a+np.argmax(st[a+20:a+5000]<h)+20 for a,h in zip(on,hi)])/SF
    flat=np.all(raw.get_data(["FZ","CZ","PZ"])==0,axis=0); zeros=float(flat.sum()/SF)
    raw.pick("eeg",exclude="bads"); raw.add_proj(proj,remove_existing=True); raw.set_eeg_reference(projection=True); raw.apply_proj()
    raw.filter(0.5,50,l_trans_bandwidth=.25,h_trans_bandwidth=1.,filter_length="20s",n_jobs=1)
    b=beh[beh.subject==sub].reset_index(drop=True); assert len(ev)==len(b)
    off=int(round(1.5*SF)); n=int(round(4.9*SF))+1; X=raw._data; good=[]; out=[]; rej=0
    t=(np.arange(n)-off)/SF; rw=(t>=-.5)&(t<=1.9); bl=(t>=-.5)&(t<=-.1)
    for i,e in enumerate(ev[:,0]-raw.first_samp):
        x=X[:,e-off:e-off+n]
        if x.shape[1]<n: rej+=1; continue
        pp=np.ptp(x[:,rw],axis=1)
        if pp.max()>150e-6 or pp.min()<5e-7: rej+=1; continue
        if not b.keep[i]: continue
        good.append(i); out.append((x-x[:,bl].mean(1,keepdims=True)).astype(np.float32))
    return dict(data=np.array(out),kept=np.array(good),trials=b.iloc[good].reset_index(drop=True),info=raw.info,times=t,
        log=dict(rejected=rej,kept=len(good)),soa=(ev2[:,0]-ev[:,0])/SF,onsets=on/SF,offsets=offs-on/SF,zeros=zeros)
def unit(x): return (x-x.min())/(x.max()-x.min())
def gamma_glmm(y, X, group, link="identity", nodes=11):
    """Maximum likelihood of a gamma GLMM with a random intercept, adaptive Gauss-Hermite quadrature."""
    from scipy.optimize import minimize
    from scipy.special import gammaln, logsumexp
    from scipy.stats import norm
    from statsmodels.tools.numdiff import approx_hess3
    names=["Intercept"]+list(X.columns); D=np.column_stack([np.ones(len(X)),X.to_numpy(float)]); y=np.asarray(y,float)
    g=pd.factorize(np.asarray(group))[0]; G=g.max()+1; p=D.shape[1]; z,w=np.polynomial.hermite.hermgauss(nodes); lw=np.log(w)+z**2
    S=lambda v:np.bincount(g,v,G); ly=np.log(y); sgn=1. if link=="identity" else -1.
    def parts(eta):
        # log mu and 1/mu and the derivatives of -(y/mu+log mu) with respect to eta
        if link=="identity":
            m=np.maximum(eta,1e-3); return np.log(m),1/m,(y/m**2-1/m),(-2*y/m**3+1/m**2)
        m=np.maximum(eta,1e-3); return -np.log(m),m,(1/m-y),(-1/m**2)
    state={"u":np.zeros(G)}
    def nll(th):
        b,ls,ln=th[:p],th[p],th[p+1]; s2=np.exp(2*ls); nu=np.exp(ln); e=D@b; u=state["u"].copy()
        for _ in range(50):
            _,_,d1,d2=parts(e+u[g]); g1=nu*S(d1)-u/s2; h=nu*S(d2)-1/s2; h=np.where(h<0,h,-1/s2); st=np.clip(g1/h,-.3,.3); u=u-st
            if np.abs(st).max()<1e-10: break
        state["u"]=u; _,_,_,d2=parts(e+u[g]); sd=1/np.sqrt(np.maximum(1/s2-nu*S(d2),1e-9))
        L=[]
        for zz in z:
            uu=u+np.sqrt(2)*sd*zz; lm,im,_,_=parts(e+uu[g])
            L.append(S(nu*np.log(nu)-gammaln(nu)+(nu-1)*ly-nu*(lm+y*im))-uu**2/(2*s2)-ls-.5*np.log(2*np.pi))
        return -(logsumexp(np.array(L)+lw[:,None],axis=0)+np.log(np.sqrt(2)*sd)).sum()
    t=y if link=="identity" else 1/y; b0=np.linalg.lstsq(D,t,rcond=None)[0]; r=t-D@b0; u0=S(r)/S(np.ones(len(y)))
    th=np.r_[b0,np.log(u0.std()),np.log(25.)]; state["u"]=u0
    # the search runs on parameters scaled by their rough standard errors, and is restarted until it stops improving
    sc=np.r_[r.std()*np.sqrt(np.diag(np.linalg.inv(D.T@D))),.2,.03]; sc[0]=u0.std()/np.sqrt(G); last=np.inf
    for _ in range(8):
        f=minimize(lambda x:nll(th+sc*x),np.zeros(len(th)),method="BFGS",options=dict(gtol=1e-4,maxiter=300)); th=th+sc*f.x
        if last-f.fun<1e-6: break
        last=f.fun
    f.x=th
    H=approx_hess3(np.zeros(len(th)),lambda x:nll(th+sc*x),epsilon=.02); se=(sc*np.sqrt(np.diag(np.linalg.inv(H))))[:p]; b=f.x[:p]; tt=b/se
    return dict(table=pd.DataFrame(dict(coef=b,se=se,t=tt,p=2*norm.sf(np.abs(tt)),lo=b-1.96*se,hi=b+1.96*se),index=names),
        aic=2*len(f.x)+2*f.fun,ll=-f.fun,sd=np.exp(f.x[p]),shape=np.exp(f.x[p+1]),grad=float(np.abs(f.jac).max()))
def design(q,ratings=True):
    d=dict(interference=q.interference,dbs=q.dbs)
    if ratings: d.update(valence=unit(q.valence),arousal=unit(q.arousal))
    d["trial"]=unit(q.trial); return pd.DataFrame(d).astype(float)
def mris(sub):
    import nibabel as nib, gzip
    b=nib.MGHImage.from_bytes(gzip.decompress(read(f"derivatives/freesurfer/{sub}/anat/mri/brain.mgz")))
    t=nib.Nifti1Image.from_bytes(gzip.decompress(read(f"{sub}/anat/{sub}_T1w.nii.gz")))
    return b.get_fdata(dtype=np.float32),b.affine,b.header.get_vox2ras_tkr(),t.get_fdata(dtype=np.float32),t.affine
def _sphere(grade): 
    s=mne.surface._get_ico_surface(grade); return s["rr"],s["tris"]
def _relax(r,tris,n):
    e=np.r_[tris[:,:2],tris[:,1:],tris[:,[0,2]]]
    for _ in range(n):
        a=np.bincount(e[:,0],r[e[:,1]],len(r))+np.bincount(e[:,1],r[e[:,0]],len(r)); c=np.bincount(e[:,0],minlength=len(r))+np.bincount(e[:,1],minlength=len(r)); r=.5*r+.5*a/c
    return r
def head_surfaces(m,grade=4,skull=(2.,8.),scalp=.2):
    from scipy.ndimage import map_coordinates, gaussian_filter, binary_opening
    B,ab,tk,T,at=m; mask=binary_opening(B>0,iterations=2); ijk=np.argwhere(mask); c=(tk@np.r_[(ijk.min(0)+ijk.max(0))/2,1])[:3]
    d,tris=_sphere(grade); r=np.arange(20,150,.5); P=c+d[:,None]*r[:,None]
    P=np.concatenate([P,np.ones(P.shape[:2]+(1,))],-1).reshape(-1,4); v=(P@np.linalg.inv(tk).T)
    bm=map_coordinates(mask.astype(np.float32),v[:,:3].T,order=1).reshape(len(d),-1)>.5
    zo=np.sqrt((at[:3,:3]**2).sum(0)); Ts=gaussian_filter(T,1./zo); s=(v@ab.T)@np.linalg.inv(at).T
    tv=map_coordinates(Ts,s[:,:3].T,order=1,cval=0).reshape(len(d),-1)
    ref=np.median(tv[bm]); last=lambda x:np.where(x.any(1),r[x.shape[1]-1-np.argmax(x[:,::-1],1)],0)
    edge=last(bm); brain=_relax(edge,tris,4)
    air=tv[(r[None]>edge[:,None]+40)&(d[:,2:]>0)&(tv>0)]; bg=np.median(air) if len(air)>100 else 0.   # some images have a nonzero background
    skin=last(tv>np.maximum(scalp*ref,2*bg)); thick=skull[1]-skull[0]
    inner=brain+skull[0]; skin=np.clip(skin,inner+5,inner+28); skin=_relax(skin,tris,3); skin=np.maximum(skin,inner+6)
    outer=np.minimum(inner+thick,skin-2.5)
    return dict(center=c,dirs=d,tris=tris,inner=inner,outer=outer,skin=skin,bg=bg/ref)
def coregister(info,S,rotation=None):
    """Fit of the digitized points to the scalp. With `rotation` (a rotation vector) only the position and the distance to the scalp are fitted."""
    from scipy.optimize import least_squares
    from scipy.spatial import cKDTree
    from scipy.spatial.transform import Rotation as R
    p=np.array([x["r"] for x in info["dig"] if int(x["kind"])!=1])*1e3; e=np.array([c["loc"][:3] for c in info["chs"]])*1e3
    tree=cKDTree(S["dirs"]); pc=(p.min(0)+p.max(0))/2
    def rad(q):
        q=q-S["center"]; n=np.linalg.norm(q,axis=1); k,i=tree.query(q/n[:,None],3); w=1/(k+1e-6); return n-(S["skin"][i]*w).sum(1)/w.sum(1)
    top=(S["dirs"]*S["skin"][:,None])[S["dirs"][:,2]>-.2]; mid=S["center"]+(top.min(0)+top.max(0))/2
    f=lambda x:rad((p-pc)@R.from_rotvec(x[:3]).as_matrix().T+mid+x[3:6]*50)-x[6]*10
    best=None; g=lambda y:f(np.r_[rotation,y])
    if rotation is not None:
        o=least_squares(g,np.r_[0,0,0,.3],loss="soft_l1",f_scale=2.,ftol=1e-10,xtol=1e-10,gtol=1e-10,bounds=(np.r_[-1.5,-1.5,-1.5,0],np.r_[1.5,1.5,1.5,.8])); o.x=np.r_[rotation,o.x]; best=o
    for pitch in [] if rotation is not None else np.deg2rad([-40,-20,0,20,40]):
        x0=np.r_[pitch,0,0,0,0,0,.3]; o=least_squares(f,x0,loss="soft_l1",f_scale=2.,ftol=1e-10,xtol=1e-10,gtol=1e-10,bounds=(np.r_[-1.2,-.5,-.5,-1.5,-1.5,-1.5,0],np.r_[1.2,.5,.5,1.5,1.5,1.5,.8]))
        if best is None or o.cost<best.cost-1e-6: best=o
    x=best.x.round(4); M=np.eye(4); M[:3,:3]=R.from_rotvec(x[:3]).as_matrix(); M[:3,3]=mid+x[3:6]*50-M[:3,:3]@pc; M[:3,3]/=1e3
    res=f(x); return M,dict(median=np.median(np.abs(res)),p90=np.percentile(np.abs(res),90),offset=x[6]*10,pitch=np.rad2deg(x[0]),roll=np.rad2deg(x[1]),yaw=np.rad2deg(x[2]),n=len(p),cost=best.cost)
def electrodes(sub):
    """Measurement info of the task recording (electrode positions, digitized points), from the first 3 MB of the file. In three recordings two bad channels are still among them."""
    n=f"derivatives/eeg_derivatives/{sub}/eeg/{sub}_task-afmsit_acq-concat_eeg.fif"; q=requests.get(files()[n]["urls"][0],headers={"Range":"bytes=0-2999999"},timeout=120); q.raise_for_status()
    d,p=_tmp(q.content[:3000000],"x-raw.fif"); i=mne.io.read_info(p); return mne.pick_info(i,mne.pick_types(i,eeg=True,exclude="bads"))
def register(sub):
    info=electrodes(sub); S=head_surfaces(mris(sub),4); M,fit=coregister(info,S); return dict(info=info,S=S,M=M,fit=fit)
def on_mri(info,M): return {c["ch_name"]:(M[:3,:3]@c["loc"][:3]+M[:3,3])*1e3 for c in info["chs"]}
def common_brain(anat):
    """For each subject the similarity transform (rotation, scale, shift) that takes its white surface to the group mean, by the matched template points."""
    X=[np.concatenate([h["rr"][h["vertno"]][q] for h,q in zip(k["src"],k["pts"])])*1e3 for k in anat]
    def sim(a,b):
        a0,b0=a.mean(0),b.mean(0); U,_,V=np.linalg.svd((a-a0).T@(b-b0)); Q=(U@np.diag([1,1,np.sign(np.linalg.det(U@V))])@V).T; k=((b-b0)*((a-a0)@Q.T)).sum()/((a-a0)**2).sum(); return Q,k,b0-k*Q@a0
    ref=X[0]
    for _ in range(20): ref=np.mean([(k*x@Q.T+h) for x in X for Q,k,h in [sim(x,ref)]],0)
    return [sim(x,ref) for x in X],(ref.min(0)+ref.max(0))/2
def cap_positions(regs,sims): return {s:{n:k*Q@p+h for n,p in on_mri(regs[s]["info"],regs[s]["M"]).items()} for s,(Q,k,h) in zip(EEG,sims)}
def cap_deviation(caps,centre,sub):
    """How far the cap of `sub` is from the median position of the other subjects' caps on the common brain: rotation (degrees, about the axes to the right, front and top) and mean distance (mm)."""
    from scipy.spatial.transform import Rotation as R
    o=[c for s,c in caps.items() if s!=sub]; ch=[n for n in caps[sub] if sum(n in c for c in o)>=5]; t=np.array([np.median([c[n] for c in o if n in c],0) for n in ch])-centre; x=np.array([caps[sub][n] for n in ch])-centre; u=lambda v:v/np.linalg.norm(v,axis=1)[:,None]
    return -np.rad2deg(R.align_vectors(u(t),u(x))[0].as_rotvec()),np.linalg.norm(t-x,axis=1).mean(),dict(zip(ch,t+centre))
def register_to_caps(reg,sim,target):
    """Registration of a subject whose fiducials are unusable: the rotation takes its electrodes to the median positions of the other subjects' caps, brought to its MRI; the position is then fitted to its scalp."""
    from scipy.spatial.transform import Rotation as R
    Q,k,h=sim; loc={c["ch_name"]:c["loc"][:3]*1e3 for c in reg["info"]["chs"]}; ch=list(target); a=np.array([loc[n] for n in ch]); b=(np.array([target[n] for n in ch])-h)@Q/k
    return coregister(reg["info"],reg["S"],R.align_vectors(b-b.mean(0),a-a.mean(0))[0].as_rotvec())
ROIS=[f"{r}-{h}" for r in ["racc","dacc","pcc","dmpfc","dlpfc_1","dlpfc_2","dlpfc_3","dlpfc_4","dlpfc_5","dlpfc_6"] for h in ("lh","rh")]
NAMES=dict(racc="rACC",dacc="dACC",pcc="mCC",dmpfc="SFG",dlpfc_1="pMFG 1",dlpfc_2="pMFG 2",dlpfc_3="aMFG 1",dlpfc_4="aMFG 2",dlpfc_5="aIFG",dlpfc_6="pIFG")
def label_vertices(sub,roi):
    return np.loadtxt(io.StringIO(read(f"derivatives/freesurfer/{sub}/anat/label/{roi}.label").decode()),skiprows=2,usecols=0).astype(int)
def source_space(sub):
    base=f"derivatives/freesurfer/{sub}/anat/surf/"
    tmp=tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") and os.access("/dev/shm",os.W_OK) else None); d=os.path.join(tmp.name,sub,"surf"); os.makedirs(d)
    for h in ("lh","rh"):
        for a,b in (("white","white"),("sphere.reg","sphere")): open(os.path.join(d,f"{h}.{b}"),"wb").write(read(base+f"{h}.{a}"))
    src=mne.setup_source_space(sub,spacing="oct6",surface="white",subjects_dir=tmp.name,add_dist="patch"); tmp.cleanup()
    return src
def forward(info,src,S,M):
    """Forward solution of a three-shell boundary element model."""
    from mne.io.constants import FIFF
    ids=[("skin",FIFF.FIFFV_BEM_SURF_ID_HEAD,.3),("outer",FIFF.FIFFV_BEM_SURF_ID_SKULL,.006),("inner",FIFF.FIFFV_BEM_SURF_ID_BRAIN,.3)]; surfs=[]
    for nm,i,sg in ids:
        s=dict(rr=(S["center"]+S["dirs"]*S[nm][:,None])/1e3,tris=S["tris"].copy(),coord_frame=np.array([FIFF.FIFFV_COORD_MRI]),id=i,sigma=sg,np=len(S["dirs"]),ntri=len(S["tris"]))
        surfs.append(mne.surface.complete_surface_info(s,copy=False))
    bem=mne.make_bem_solution(surfs); trans=mne.transforms.Transform("head","mri",M)
    return mne.make_forward_solution(info,trans,src,bem,meg=False,eeg=True,mindist=1.0)
_SMOOTH={}
def _smoother(src,steps,at):
    k=(src["np"],steps,src["vertno"].tobytes(),at.tobytes())
    if k not in _SMOOTH: _SMOOTH[k]=_smoothing(src,steps,at)
    return _SMOOTH[k]
def _smoothing(src,steps,at):
    """Weights that spread the values at a hemisphere's source vertices over the cortical mesh in `steps` steps and read them at the vertices `at`."""
    from scipy.sparse import coo_matrix, eye
    n=src["np"]; e=np.concatenate([src["tris"][:,[a,b]] for a,b in ((0,1),(1,2),(2,0),(1,0),(2,1),(0,2))]); A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)).tocsr(); A.data[:]=1; A=A+eye(n,format="csr")
    v=src["vertno"]; m=len(v); D=coo_matrix((np.ones(m),(v,np.arange(m))),shape=(n,m)).tocsr(); use=np.zeros(n); use[v]=1
    for _ in range(steps):
        c=A@use; D=A@D; D=D.multiply(np.where(c>0,1/np.maximum(c,1),0)[:,None]).tocsr(); use=(c>0).astype(float)
    return D[at]
def template_points(sub,src):
    """For each of the 4098 octahedral points of the registration sphere (the fsaverage oct-6 source space), the index of the subject's source vertex there."""
    from mne.surface import _tessellate_sphere_surf
    from scipy.spatial import cKDTree
    import nibabel as nib
    P=_tessellate_sphere_surf(6)["rr"]; P=P/np.linalg.norm(P,axis=1)[:,None]; out=[]
    for h,s in zip(("lh","rh"),src):
        d,q=_tmp(read(f"derivatives/freesurfer/{sub}/anat/surf/{h}.sphere.reg"),"x.sphere"); r=nib.freesurfer.read_geometry(q)[0]; r=r/np.linalg.norm(r,axis=1)[:,None]
        out.append(cKDTree(r[s["vertno"]]).query(P)[1])
    return out
def shrunk_covariance(ep,space="channels"):
    """The "shrunk" noise covariance (Methods) from -0.5 to 0 s: the shrinkage of largest likelihood on three contiguous folds, out of 30 from 1e-4 to 1.
    "channels" shrinks over all channels, as MNE-Python 0.12 (the paper's version) does; "rank" within the space the projections leave. MNE-Python 1.13
    is not used for this: with data of reduced rank it repeats a component, and its result differs between processors."""
    t=ep["times"]; x=ep["data"][:,:,(t>=-.5)&(t<=0)].astype(float); X=x.transpose(0,2,1).reshape(-1,x.shape[1]); n=len(X); w,U=np.linalg.eigh(X.T@X/n); U=U[:,w>1e-9*w[-1]]
    if space=="rank": X=X@U
    p=X.shape[1]; cut=np.array_split(np.arange(n),3); G=[X[c].T@X[c] for c in cut]; grid=np.logspace(-4,0,30); shr=lambda C,a:(1-a)*C+a*np.trace(C)/p*np.eye(p); L=[]
    for a in grid:
        S=[shr((sum(G)-g)/(n-len(c)),a) for g,c in zip(G,cut)]; L.append(-sum(np.linalg.slogdet(s)[1]+np.trace(np.linalg.solve(s,g/len(c))) for s,g,c in zip(S,G,cut)))
    a=grid[int(np.argmax(L))]; C=shr(sum(G)/n,a); C=U@C@U.T if space=="rank" else U@(U.T@C@U)@U.T     # the projections leave no noise outside their space
    return mne.Covariance((C+C.T)/2,ep["info"]["ch_names"],[],ep["info"]["projs"],n-1),float(a)
def source_kernels(ep,fwd,anat,smooths=(25,),space="channels"):
    """The dSPM kernels (normal orientation, lambda2 = 1) at the template points, one per number of smoothing steps."""
    info=ep["info"]; mn=mne.minimum_norm; cov,_=shrunk_covariance(ep,space); inv=mn.make_inverse_operator(info,fwd,cov,loose=.2,depth=.8)
    stc=mn.apply_inverse(mne.EvokedArray(np.eye(len(info["ch_names"])),info,tmin=0,nave=1),mn.prepare_inverse_operator(inv,1,1.,"dSPM"),lambda2=1.,method="dSPM",pick_ori="normal",prepared=True)
    data=[stc.lh_data,stc.rh_data]
    # the forward solution leaves out sources within 1 mm of the inner skull; the mapping reads all template points all the same
    return {n:[np.asarray(_smoother(s,n,o["vertno"][q])@d) for s,d,o,q in zip(inv["src"],data,anat["src"],anat["pts"])] for n in smooths}
def anatomy(sub):
    """Source space, its template points, and the normals and label membership there."""
    src=source_space(sub); pts=template_points(sub,src)
    member={r:np.isin(src[int(r.endswith("rh"))]["vertno"],label_vertices(sub,r))[pts[int(r.endswith("rh"))]] for r in ROIS}
    return dict(src=src,pts=pts,nn=[s["nn"][s["vertno"]][q] for s,q in zip(src,pts)],member=member)
def template(anat):
    """The template points of each label and their sign flip. A point is in a label when it is in half of the subjects' labels; the flip
    comes from the subjects' mean normals, so that it is the same for all, as with one template surface."""
    out=[]
    for r in ROIS:
        h=int(r.endswith("rh")); ix=np.flatnonzero(np.mean([k["member"][r] for k in anat],0)>=.5); nn=np.mean([k["nn"][h][ix] for k in anat],0); nn/=np.linalg.norm(nn,axis=1)[:,None]
        d=nn@np.linalg.svd(nn,full_matrices=False)[2][0]; out.append((h,ix,np.sign(d*(np.sign(d.mean()) or 1))))
    return out
def label_courses(X,ops):
    """pca_flip of every trial (trials x channels x times) for every label."""
    Y=np.empty((len(X),len(ops),X.shape[2]),np.float32)
    for i,x in enumerate(X):
        C=x@x.T
        for j,(K,flip) in enumerate(ops):
            w,U=np.linalg.eigh(K@C@K.T); u=U[:,-1]; w=np.maximum(w,0)
            sg=np.sign(u@flip) or 1.
            Y[i,j]=(sg*np.sqrt(w.sum())/np.sqrt(len(K))/np.sqrt(w[-1]))*((u@K)@x)
    return Y
def response_epochs(ep):
    n=int(round(3*SF))+1; k=np.round((1.5+.4+ep["trials"].rt.to_numpy()-1.5)*SF).astype(int)
    return np.stack([x[:,a:a+n] for x,a in zip(ep["data"],k)]),(np.arange(n)-(n-1)//2)/SF
BANDS=dict(theta=(4,8),alpha=(8,15),beta=(15,30))
TERMS=["intercept","dbs","interference","dbs_x_interference","arousal","valence","trial"]
CELLS=["dbs","interference"]
STIM_T=(np.arange(7106)-2175)/SF; RESP_T=(np.arange(4351)-2175)/SF
def _cells(df): return [np.flatnonzero((df.dbs==a)&(df.interference==b)) for a in (0,1) for b in (0,1)]
def power(stim,resp,trials,normalize="methods",avg=np.mean,remove=True):
    """Non-phase-locked band power of one subject and one signal, in dB: {(lock, band): (times, trials x times)}."""
    F=np.logspace(np.log10(2),np.log10(50),25); F=F[(F>=4)&(F<=30)]; out={}
    for lock,x,t0,(a,b) in (("stim",stim,STIM_T,(-.5,2.)),("resp",resp,RESP_T,(-1.,1.))):
        x=x.astype(float)
        if remove:
            for ix in _cells(trials): x[ix]-=avg(x[ix],axis=0)
        k=int(np.argmin(np.abs(t0-a)))%14; t=t0[k::14]
        P=mne.time_frequency.tfr_array_morlet(x[:,None,k::7],SF/7,F,n_cycles=3,output="power",decim=2,zero_mean=True)[:,0]
        if normalize=="code": P=P/np.median(P,axis=-1,keepdims=True)
        if lock=="stim":
            m=(t>=-.5-1e-9)&(t<=-.1+1e-9); f=np.mean if normalize=="methods" else np.median
            base=[f(P[trials.dbs.to_numpy()==d][:,:,m],axis=(0,2)) for d in (0,1)]
        P=10*np.log10(P/np.array(base)[trials.dbs.to_numpy()][:,:,None]); c=(t>=a-1e-9)&(t<=b+1e-9)
        for n,(lo,hi) in BANDS.items(): out[lock,n]=(t[c],P[:,(F>=lo)&(F<=hi)][:,:,c].mean(1).astype(np.float32))
    return out
def lowpass(stim,resp):
    out={}
    for lock,x,t,(a,b) in (("stim",stim,STIM_T,(-.5,2.)),("resp",resp,RESP_T,(-1.,1.))):
        y=mne.filter.filter_data(x.astype(float),SF,None,15.,n_jobs=1); c=(t>=a-1e-9)&(t<=b+1e-9); out[lock]=(t[c][::3],y[...,c][...,::3].astype(np.float32))
    return out
def eeg_design(df):
    X=np.column_stack([np.ones(len(df)),df.dbs,df.interference,df.dbs*df.interference,unit(df.arousal),unit(df.valence),unit(df.trial)]).astype(float)
    return X
def _runs(T,seg,thr):
    m=np.abs(T)>thr; m=np.pad(m,((0,0),(1,1))).astype(np.int8); dd=np.diff(m,axis=1); r,s=np.nonzero(dd==1); _,e=np.nonzero(dd==-1)
    cs=np.pad(np.cumsum(T,axis=1,dtype=np.float64),((0,0),(1,0))); return r,s,e,cs[r,e]-cs[r,s],seg[s]
def cluster_test(blocks,df,seed,n_perm=1000,add_one=True,min_len=.05,ratings=True,without=None):
    """blocks: {key: (times, trials x times)}. `ratings`: with the norms for valence and arousal in the model; `without`: a subject to leave out. Sliding regression, cluster mass permutation test, FDR within a term and a time-lock over all blocks."""
    from mne.stats import fdr_correction
    thr=1.959963984540054; use=np.ones(len(df),bool) if without is None else (df.subject!=without).to_numpy(); df=df[use]; X=eeg_design(df); names=[t for t in TERMS if ratings or t not in ("valence","arousal")]; X=X[:,[TERMS.index(t) for t in names]]; sub=pd.factorize(df.subject)[0]; keys=list(blocks); Y=[]; seg=[]; tm=[]
    for i,k in enumerate(keys):
        t,y=blocks[k]; y=y[use].astype(np.float32); y=np.concatenate([y,np.zeros((len(y),1),np.float32)],1)
        for s in np.unique(sub): y[sub==s]-=y[sub==s].mean(0)
        Y.append(y); seg.append(np.full(y.shape[1],i)); tm.append(np.r_[t,np.nan])
    Y=np.concatenate(Y,1); seg=np.concatenate(seg); tm=np.concatenate(tm); G=np.linalg.inv(X.T@X); yy=np.concatenate([(Y[:,i:i+2000].astype(np.float64)**2).sum(0) for i in range(0,Y.shape[1],2000)]); dof=X.shape[0]-X.shape[1]; gd=np.sqrt(np.diag(G))
    def tval(XY):
        XY=XY.astype(np.float64); b=G@XY; mse=(yy-(b*XY).sum(0))/dof; se=gd[:,None]*np.sqrt(np.maximum(mse,1e-30)); T=b/se; T[:,np.isnan(tm)]=0; return T
    cross=lambda Xs: (np.concatenate([x.T for x in Xs]).astype(np.float32)@Y).reshape(len(Xs),X.shape[1],-1)
    T=tval(cross([X])[0]); r,s,e,mass,sg=_runs(T,seg,thr); rng=np.random.default_rng(seed); null=np.zeros((n_perm,len(names),len(keys))); groups=[np.flatnonzero(sub==q) for q in np.unique(sub)]
    def draw():
        ix=np.arange(len(X))
        for g in groups: ix[g]=rng.permutation(g)
        return X[ix]
    for p0 in range(0,n_perm,25):   # 25 permutations per matrix product
        for p,XY in enumerate(cross([draw() for _ in range(min(25,n_perm-p0))]),p0):
            a,_,_,m,h=_runs(tval(XY),seg,thr); np.maximum.at(null[p],(a,h),np.abs(m))
    rows=[]
    for i in range(len(r)):
        c=(np.abs(mass[i])<null[:,r[i],sg[i]]).sum(); rows.append((names[r[i]],)+tuple(keys[sg[i]])+(tm[s[i]],tm[e[i]-1],mass[i],(c+1)/(n_perm+1) if add_one else c/n_perm))
    R=pd.DataFrame(rows,columns=["term","lock","label","band","start","end","mass","p"]); R=R[R.end-R.start>=min_len].reset_index(drop=True); R["q"]=1.
    for _,g in R.groupby(["term","lock"]): R.loc[g.index,"q"]=fdr_correction(g.p.to_numpy())[1]
    T={k:(blocks[k][0],T[:,seg==i][:,:-1]) for i,k in enumerate(keys)}
    return R,T
REST=["sub-01","sub-02","sub-04","sub-09","sub-14"]
def rest_epochs(sub,state,way):
    """Fz, 1 s windows of eyes-open rest. way 'methods': the first 60 windows without artifact; 'code': the 60 windows from 1 to 61 s, 0.2 s longer, minus those with artifact."""
    b=f"{sub}/eeg/{sub}_task-rest_acq-dbs{state}_"; raw=mne.io.read_raw_fif(io.BytesIO(read(b+"eeg.fif")),preload=True)
    ch=tsv(b+"channels.tsv"); bad=sorted((set(ch.name[ch.status=="bad"] if "status" in ch else [])|set(raw.info["bads"]))&set(raw.ch_names)); raw.info["bads"]=bad
    dur=raw.times[-1]; raw.pick("eeg",exclude="bads"); raw.set_eeg_reference("average",projection=False)
    raw.filter(.5,50,l_trans_bandwidth=.25,h_trans_bandwidth=1.,filter_length="20s")
    X=raw._data; pre=int(.2*SF) if way=="code" else 0; n=int(SF); E=[]; rejected=0; fz=raw.ch_names.index("FZ")
    for k in range(1,61 if way=="code" else int(dur)-1):
        x=X[:,int(k*SF)-pre:int(k*SF)+n]
        if np.ptp(x,axis=1).max()>150e-6: rejected+=1; continue
        E.append(x[fz]-(x[fz,:pre].mean() if pre else 0))
        if len(E)==60: break
    P,f=mne.time_frequency.psd_array_multitaper(np.array(E),SF,fmin=.5,fmax=30.)
    return dict(psd=P,freqs=f,n=len(E),rejected=rejected,duration=dur,bads=bad)
def topography(ep):
    """Trial-averaged Morlet power at 4, 6 and 8 Hz (3 cycles) after removing the evoked response, all channels (trial sum, count)."""
    X=ep["data"]; R,_=response_epochs(ep); out={}
    for lock,x in (("stim",X),("resp",R)):
        x=x[:,:,(8 if lock=="stim" else 11)::7].astype(float)
        for ix in _cells(ep["trials"]): x[ix]-=x[ix].mean(0)
        P=0
        for c in range(0,len(x),40): P=P+mne.time_frequency.tfr_array_morlet(x[c:c+40],SF/7,np.array([4.,6.,8.]),n_cycles=3,output="power",decim=2,zero_mean=True).sum(0)
        out[lock]=P
    return out,ep["info"]["ch_names"],len(X)
def phase_split(x,trials,avg=np.mean):
    """Power of one label with and without removing the evoked response: per DBS state the trial median, over its baseline median (code, figures_02, cells 23 to 26)."""
    F=np.logspace(np.log10(2),np.log10(50),25); F=F[(F>=4)&(F<=8)]; t=STIM_T[8::14]; m=(t>=-.5)&(t<=-.1); out=[]
    for remove in (True,False):
        y=x.astype(float)
        if remove:
            for ix in _cells(trials): y[ix]-=avg(y[ix],axis=0)
        P=mne.time_frequency.tfr_array_morlet(y[:,None,8::7],SF/7,F,n_cycles=3,output="power",decim=2,zero_mean=True)[:,0]
        a=[np.median(P[trials.dbs.to_numpy()==d],0) for d in (0,1)]; out.append([q/np.median(q[:,m],-1,keepdims=True) for q in a])
    return t,np.array(out)          # (removed or not, state, frequency, time)
HEADS=["coarse","thin skull","thick skull","scalp threshold","cap to front","cap to back","rank covariance","first registration"]
def _tilt(M,S,deg):
    """The registration M turned by `deg` about the left-right axis through the middle of the brain; positive takes the cap to the back."""
    a=np.deg2rad(deg); T=np.eye(4); T[:3,:3]=[[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]; T[:3,3]=(S["center"]-T[:3,:3]@S["center"])/1e3; return T@M
def subject(sub,beh,anat,tmpl,reg,first=None):
    """Everything the notebook needs from one subject's task EEG. `reg`: the registration (register, or register_to_caps); `first`: another one to show beside it.
    Models: 'main' (5120 triangles per shell), 'unmapped' (no template smoothing) and, on shells of 1280 triangles, those of HEADS: 'coarse' (as main), a skull of 3 or 9 mm
    in place of 6, the scalp cut at 0.35 of the brain's intensity in place of 0.2 (and registered again), the cap turned 10 degrees to the front or back, the covariance shrunk
    in the rank space, and the other registration. The variants are kept in half precision (steps below 0.01 dB and 0.004 dSPM).
    'first registration main mesh' is the other registration on the shells of 'main', so that it differs from 'main' in the registration alone."""
    from scipy.spatial.transform import Rotation
    M=reg["M"]; fine=forward(reg["info"],anat["src"],reg["S"],M); other=None if first is None else forward(reg["info"],anat["src"],reg["S"],first)     # first, as they need most memory
    ep=stimulus_epochs(sub,beh); tr=ep["trials"]; info=ep["info"]; n=info["ch_names"]; fine=mne.pick_channels_forward(fine,n,ordered=True); R,_=response_epochs(ep); m=mris(sub)
    out=dict(trials=tr,log=ep["log"],soa=ep["soa"],onsets=ep["onsets"],offsets=ep["offsets"],zeros=ep["zeros"],channels=n,shrinkage=(shrunk_covariance(ep)[1],shrunk_covariance(ep,"rank")[1]),amp=float(np.median(ep["data"].std(-1))*1e6))
    out["topo"]=topography(ep)[0]; z,c=n.index("FZ"),n.index("FCZ")
    out["fz"]={w:power(ep["data"][:,z],R[:,z],tr,w) for w in ("methods","code")}; out["fcz"]=lowpass(ep["data"][:,c]*1e6,R[:,c]*1e6)
    def courses(k): ops=[(k[h][ix].astype(float),f) for h,ix,f in tmpl]; return label_courses(ep["data"],ops),label_courses(R,ops)
    def measures(Y,Yr,norm="methods"): return [power(Y[:,j],Yr[:,j],tr,norm) for j in range(len(tmpl))]
    k=source_kernels(ep,fine,anat,(25,0)); del fine; j=ROIS.index("dlpfc_5-lh")
    Y=courses(k[25]); out["main"]=dict(methods=measures(*Y),code=measures(*Y,"code"),erp=lowpass(*Y)); out["phase"]={"mean":phase_split(Y[0][:,j],tr),"median":phase_split(Y[0][:,j],tr,np.median)}
    if other is not None: Y=courses(source_kernels(ep,mne.pick_channels_forward(other,n,ordered=True),anat)[25]); out["first registration main mesh"]=dict(methods=measures(*Y),erp=lowpass(*Y)); del other
    Y=courses(k[0]); out["unmapped"]=dict(methods=measures(*Y),erp=lowpass(*Y)); S=head_surfaces(m,3); T=head_surfaces(m,3,scalp=.35)
    models={"coarse":(S,M),"thin skull":(head_surfaces(m,3,skull=(2.,5.)),M),"thick skull":(head_surfaces(m,3,skull=(2.,11.)),M),"scalp threshold":(T,coregister(info,T,Rotation.from_matrix(M[:3,:3]).as_rotvec() if first is not None else None)[0]),
        "cap to front":(S,_tilt(M,S,-10)),"cap to back":(S,_tilt(M,S,10)),"rank covariance":(S,M)}
    if first is not None: models["first registration"]=(S,first)
    half=lambda d:{a:(t,x.astype(np.float16)) for a,(t,x) in d.items()}; F=None
    for name,(s,q) in models.items():
        if name=="rank covariance": f=F
        else: f=forward(info,anat["src"],s,q)
        if name=="coarse": F=f
        Y=courses(source_kernels(ep,f,anat,space="rank" if name=="rank covariance" else "channels")[25]); out[name]=dict(methods=[half(x) for x in measures(*Y)],erp=half(lowpass(*Y)))
    return out
def pool(n):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    return ProcessPoolExecutor(n,mp_context=mp.get_context("fork"))
_SHARED={}
def _job(j):
    name,seed=j; b,df,o=_SHARED[name]; return cluster_test(b,df,seed=seed,**o)
def run_tests(data,jobs,workers=4):
    """jobs: (key of data, seed). data: {key: (blocks, trials, options of cluster_test)}, shared with the workers by fork."""
    _SHARED.clear(); _SHARED.update(data)
    with pool(workers) as ex: return dict(zip(jobs,ex.map(_job,jobs)))
def seeds(claim):
    import zlib
    s=zlib.crc32(f"widge-2019/{claim}".encode()); return [s+k*1000 for k in range(5)]
