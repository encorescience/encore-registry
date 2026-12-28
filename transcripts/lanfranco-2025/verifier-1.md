# lanfranco-2025 · verifier-1 · run 50735925611

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; wc -c *
```

```
Exit code 1
total 188
drwxr-xr-x 6 runner runner   4096 Dec 21 05:43 .
drwxr-xr-x 8 runner runner   4096 Dec 21 05:43 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 05:31 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 05:31 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 21 05:43 .claude
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.development
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.local
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.production
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.test
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .env.test.local
drwx------ 2 runner runner   4096 Dec 21 05:43 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 05:31 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 05:31 .github
-rw-r--r-- 1 runner runner      0 Dec 21 05:43 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 05:31 .idea
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat lanfranco-2025.yaml
```

```
<persisted-output>
Output too large (57.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/acbb28c2-fac0-432e-a9c5-927fe9652cd9/tool-results/b9tpl1e0c.txt

Preview (first 2KB):
# Claims for Lanfranco, Katyal, Hagerdal, Luan, Nos and Ehrsson (2025), PNAS 122,
# "Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception",
# doi:10.1073/pnas.2503629122, tested on OSF:fm96c (relation primary).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its title and description on the archive were read.
#
# Text read: the version of record as open access JATS from Europe PMC (PMC12704745), with main
# text, figure legends, Materials and Methods, and its one supplement, the SI Appendix
# (pnas.2503629122.sapp.pdf: SI Materials and Methods, Figs. S1 to S5, Tables S1 and S2), read as
# extracted text. SI pages 9 to 11 (Figs. S3 to S5) were opened as images to read axis labels the
# text does not give: the asynchrony levels of Experiments 2 and 3, and which experiment is higher
# in Fig. S3A. The main-text figures were not available as images; their legends were read.
#
# Code. The paper gives one place for code, "The data along with custom code can be accessed
# through the Open Science Framework (https://osf.io/fm96c/)", which is the dataset itself. It was
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/acbb28c2-fac0-432e-a9c5-927fe9652cd9/tool-results/b9tpl1e0c.txt"
}
```

```
1	# Claims for Lanfranco, Katyal, Hagerdal, Luan, Nos and Ehrsson (2025), PNAS 122,
2	# "Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception",
3	# doi:10.1073/pnas.2503629122, tested on OSF:fm96c (relation primary).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
6	# files; only its title and description on the archive were read.
7	#
8	# Text read: the version of record as open access JATS from Europe PMC (PMC12704745), with main
9	# text, figure legends, Materials and Methods, and its one supplement, the SI Appendix
10	# (pnas.2503629122.sapp.pdf: SI Materials and Methods, Figs. S1 to S5, Tables S1 and S2), read as
11	# extracted text. SI pages 9 to 11 (Figs. S3 to S5) were opened as images to read axis labels the
12	# text does not give: the asynchrony levels of Experiments 2 and 3, and which experiment is higher
13	# in Fig. S3A. The main-text figures were not available as images; their legends were read.
14	#
15	# Code. The paper gives one place for code, "The data along with custom code can be accessed
16	# through the Open Science Framework (https://osf.io/fm96c/)", which is the dataset itself. It was
17	# not opened, under the rule that a reader does not look at the dataset's files, so no choice below
18	# is settled from the paper's code. The author may read that code and should follow it where the
19	# claims below name a detail as open, citing it. The SI names the published toolboxes the analysis
20	# adapted, Maniscalco and Lau's type-2 SDT code (columbia.edu/~bsm2105/type2sdt) for meta-d' by
[... 911 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" lanfranco-2025.yaml; python3 -c "
import json
nb=json.load(open('reproduce_lanfranco_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print('=====',i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            print('--OUT--');print(''.join(d.get('text/plain','')))
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
35
976 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	===== 0 markdown
2	# Reproducing Lanfranco et al. (2025) from OSF:fm96c
3	
4	**Paper.** Lanfranco RC, Katyal S, Hägerdal A, Luan X, Nos V, Ehrsson HH (2025). Conscious awareness,
5	sensory integration, and evidence accumulation in bodily self-perception. *PNAS* 122.
6	[doi:10.1073/pnas.2503629122](https://doi.org/10.1073/pnas.2503629122). The claims file
7	(`claims/lanfranco-2025.yaml`) was written from the version of record (open access JATS, PMC12704745)
8	and its SI Appendix; this attempt read the same text under `paper/`.
9	
10	**Dataset.** [OSF:fm96c](https://osf.io/fm96c/), the project the paper's Data Availability statement
11	names. OSF does not version a project; each file in OSF Storage has its own versions. Every file of the
12	project is at version 1 (the API's `current_version`, checked against the registry's target list on
13	2026-12-21), so version 1 of each file is pinned: it is the only published version, and the paper cites
14	none. The project was last modified 2025-11-20T00:22:42.583151 (the target list's `published_version`),
15	after the paper's publication. Each file is read into memory at `?version=1` with its size given to
16	fsspec, and its SHA-256 is checked against the target list (the next cell prints them). The project has
17	no components, one storage provider (OSF Storage) and a one-paragraph wiki that says it holds "the
18	aggregated data from the experiments described in the paper".
19	
20	**What the project holds.** One CSV per experiment and measure, one row per participant, no participant
[... 685 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 706
}
```

```
706	--OUT--
707	 asynchrony  mean_1  mean_2  mean_3  share_1  share_2  share_3  participants_with_1_most
708	         18  44.500  14.594   0.906    0.742    0.243    0.015                        26
709	         31  44.875  14.156   0.969    0.748    0.236    0.016                        27
710	         52  44.812  14.594   0.594    0.747    0.243    0.010                        26
711	         88  44.781  14.125   1.094    0.746    0.235    0.018                        27
712	        150  46.000  13.125   0.875    0.767    0.219    0.015                        28
713	reading a (1 most frequent at every asynchrony): True
714	reading b (1 more than half at every asynchrony): True
715	
716	===== 40 markdown
717	## Experiment 2: number of touches by asynchrony
718	
719	A two-way repeated-measures ANOVA (touches 3 by asynchrony 4) on the deposited d' and meta-d' (Methods,
720	Experiment 2, Analyses: "Conducted as in Experiment 1 with the addition of 'number of touches' as a
721	within-subject factor"), Greenhouse-Geisser corrected per effect when Mauchly's test is significant.
722	Post hoc comparisons of touch levels: (a) Tukey HSD on the touch means with the ANOVA's error term for
723	touches, (b) paired t-tests without correction (claims file, opening comment).
724	===== 41 code
725	d2 = rhi.exp2_long(E2["dprime"])
[... 252 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "rhi.py"
}
```

```
1	"""Loading and statistics for the aggregated rubber hand illusion data of OSF:fm96c.
2	
3	Lanfranco, Katyal, Hagerdal, Luan, Nos & Ehrsson (2025), PNAS 122,
4	doi:10.1073/pnas.2503629122.
5	
6	The project holds one CSV per experiment and measure, one row per participant and one column
7	per condition: the participants' d', meta-d', rubber hand bias and metacognitive bias for
8	Experiment 1; d' and meta-d' per touch level and asynchrony for Experiment 2; mean decision
9	response times and v-ratios per asynchrony for Experiment 3; d' and PAS rating counts per
10	asynchrony for one control experiment. There are no trial-level data and no participant
11	identifiers. Files are read into memory from OSF Storage at the version the registry's target
12	list gives, with the size given to fsspec (docs/archives/osf.md), and their SHA-256 is checked.
13	
14	Where the parameters come from:
15	
16	- The analyses use the deposited per-participant indices as they are. How they were computed
17	  from trials (edge correction, the 1/sqrt 2 of the 2AFC formula, padding of the meta-d' fit)
18	  cannot be repeated without trial data.
19	- Greenhouse-Geisser correction when Mauchly's test is significant (alpha 0.05): SI Methods,
20	  Statistical analyses ("In instances where Mauchly's test indicated a violation of
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
which R Rscript python3; python3 -c "import pingouin, scipy; print(pingouin.__version__, scipy.__version__)"; Rscript -e 'library(BayesFactor)' 2>&1 | head -3
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pingouin, scipy; print(pingouin.__version__, scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pingouin'
/bin/bash: line 1: Rscript: command not found
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/stub; echo "" > $TMPDIR/stub/pingouin.py; echo "" > $TMPDIR/stub/fsspec.py; PYTHONPATH=$TMPDIR/stub:. python3 -c "
import numpy as np, rhi
from scipy import integrate, stats
# Rouder 2009 g-form, one-sided via sampling? two-sided g-form check
def bf_g(t,n,r):
    v=n-1
    f=lambda g:(1+n*g*r**2)**-0.5*(1+t**2/((1+n*g*r**2)*v))**(-(v+1)/2)*(2*np.pi)**-0.5*g**-1.5*np.exp(-1/(2*g))
    return integrate.quad(f,0,np.inf)[0]/(1+t**2/v)**(-(v+1)/2)
for t,n in [(4.788,32),(2.287,32),(1.014,32),(2.823,32)]:
    print(t, rhi.bf_ttest(t,n,0.707,'two-sided'), bf_g(t,n,0.707), rhi.bf_ttest(t,n,0.707,'greater'))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, rhi
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /opt/hostedtoolcache/Python/; for p in /usr/bin/python3 /opt/hostedtoolcache/Python/*/x64/bin/python3; do $p -c "import numpy,scipy,pandas;print('$p ok')" 2>/dev/null; done; pip download --help >/dev/null 2>&1 && echo pip
```

```
3.11.18
3.12.16
3.13.18
3.14.11
3.15.3
pip
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip install -q numpy scipy pandas 2>&1 | tail -2; v/bin/python -c "import scipy;print(scipy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1.18.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  PYTHONPATH=$TMPDIR/stub:. $TMPDIR/v/bin/python -c "
import numpy as np, rhi
from scipy import integrate, stats
def bf_g(t,n,r):
    v=n-1
    f=lambda g:(1+n*g*r**2)**-0.5*(1+t**2/((1+n*g*r**2)*v))**(-(v+1)/2)*(2*np.pi)**-0.5*g**-1.5*np.exp(-1/(2*g))
    return integrate.quad(f,0,np.inf)[0]/(1+t**2/v)**(-(v+1)/2)
for t,n in [(4.788,32),(2.287,32),(1.014,32),(2.823,32)]:
    print(t, rhi.bf_ttest(t,n,0.707,'two-sided'), bf_g(t,n,0.707), rhi.bf_ttest(t,n,0.707,'greater'))
"
```

```
4.788 596.4713913111673 596.4713913117074 1192.901793693369
2.287 1.8033821553854399 1.8033821553855445 3.5432417733938397
1.014 0.30256416601819164 0.3025641660181531 0.5035015868919931
2.823 5.196730068267338 5.196730068267308 10.337869725707936
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/chk.py <<'EOF'
import numpy as np, pandas as pd, rhi
from scipy import special
rng=np.random.default_rng(1)
n,k=6,3
y=rng.normal(size=(n,k))+np.array([0,0.5,1.0])+rng.normal(size=(n,1))
N=n*k
yv=y.reshape(-1)  # row-major: participant-major
subj=np.repeat(np.arange(n),k); cond=np.tile(np.arange(k),n)
Zs=np.eye(n)[subj]
Zc=np.eye(k)[cond]
# orthonormal sum-to-zero contrasts
C=np.eye(k)-1/k; w,V=np.linalg.eigh(C); Q=V[:,w>0.5]
Xc=Zc@Q
P=np.eye(N)-np.ones((N,N))/N
def logml(Sig):
    # flat mu, Jeffreys sigma: ml ∝ |Sig|^-1/2 (1'S^-1 1)^-1/2 (y' M y)^{-(N-1)/2}
    Si=np.linalg.inv(Sig); one=np.ones(N)
    a=one@Si@one
    M=Si-np.outer(Si@one,Si@one)/a
    s,ld=np.linalg.slogdet(Sig)
    return -0.5*ld-0.5*np.log(a)-(N-1)/2*np.log(yv@M@yv)
u=np.linspace(-12,12,161); g=np.exp(u); du=u[1]-u[0]
lps=rhi._log_ig_density(g,1.0)+u; lpc=rhi._log_ig_density(g,0.5)+u
ls=np.array([logml(np.eye(N)+gs*Zs@Zs.T) for gs in g])+lps
lcs=np.array([[logml(np.eye(N)+gc*Xc@Xc.T+gs*Zs@Zs.T) for gs in g] for gc in g])+lpc[:,None]+lps[None,:]
bf=np.exp(special.logsumexp(lcs)+2*np.log(du)-special.logsumexp(ls)-np.log(du))
print('brute',bf,'rhi',rhi.bf_rm_anova(pd.DataFrame(y),0.5,1.0,grid=801)['BF10'])
EOF
PYTHONPATH=$TMPDIR/stub:. $TMPDIR/v/bin/python $TMPDIR/chk.py
```

```
brute 19.294341414563206 rhi 19.294341792276203
```

**Agent calls Bash**

```bash
cd paper; ls -la; grep -n -i "r scale\|rscale\|0.354\|Cauchy\|JASP\|MATLAB\|Tukey\|v-ratio\|41 \|first 24\|Kruskal" 10.1073-pnas.2503629122.txt | head -50; which pdftotext
```

```
Exit code 1
total 1384
drwxr-xr-x 2 runner runner    4096 Dec 21 05:43 .
drwxr-xr-x 7 runner runner    4096 Dec 21 05:44 ..
-rw-r--r-- 1 runner runner 1294130 Dec 21 05:43 10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf
-rw-r--r-- 1 runner runner  113096 Dec 21 05:43 10.1073-pnas.2503629122.txt
21:Body ownership clearly involves conscious perception, as the RHI is vivid and can be described by most participants; it is typically recorded by having participants fill out a questionnaire ( 30 , 39 , 40 ). However, this does not mean that unconscious processes are not also involved or that they do not make a significant contribution. Indeed, a few studies have investigated how unconscious multisensory interactions can influence visual awareness and various indirect body ownership measures. It has been shown that the illusory sensation of ownership over a fake hand during the RHI boosts visual conscious processing in a binocular rivalry task ( 41 ). In a similar vein, continuous flash suppression experiments have revealed that visually suppressed stimuli break suppression and become visible faster when combined with congruent tactile ( 42 ) or proprioceptive ( 43 ) stimuli than when combined with incongruent stimuli in bodily illusion paradigms. It has also been reported that unconscious visual signals rendered invisible through continuous flash suppression influence indirect behavioral measures of a full-body illusion when paired with congruent consciously perceivable tactile stimuli ( 44 ). These studies support the unconscious processing of multisensory signals, echoing the common assumption that some bodily processing occurs outside awareness. This view dates back at least to the early conceptualization of a “body schema”: a representation of the body’s position in space used for action, believed to be constructed at least partially unconsciously ( 45 – 48 ). However, rigorous methods for objectively quantifying conscious versus unconscious processes in body own
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 400,450p 10.1073-pnas.2503629122.txt; sed -n 500,570p 10.1073-pnas.2503629122.txt; sed -n 660,700p 10.1073-pnas.2503629122.txt
```

```
reflecting greater perceptual awareness sensitivity. 
 
Perceptual awareness efficiency analysis. To assess the level of conscious access that each 
participant had across visuotactile asynchrony conditions, while controlling for task 
performance, we quantified perceptual awareness efficiency (also referred to as metacognitive 
efficiency or M-ratio) using a Bayesian hierarchical framework (18) that employs Markov chain 
Monte Carlo (MCMC) sampling to compute posterior distributions. We used three chains of 
10,000 iterations with 1000 burn-in samples, with default parameters from JAGS, ensuring that 
convergence of the model’s MCMC chains was achieved (see Fig. S1D). Theoretically, M-ratio 
adopts values from 0 to 1, indicating the extent to which perceptual awareness ratings 
discriminate between the feeling of ownership induced by synchronously touched and 
asynchronously touched rubber hands (19). M-ratio controls for differences in first-order 
performance (body ownership d’) and bias. To test whether M-ratio differed between degrees of 
visuotactile asynchrony, group-level M-ratio posterior distributions (in log units) were 
calculated; we assessed whether their 95% high-density intervals (HDIs) encompassed zero or 
not (20), wherein intervals that encompass zero are interpreted as evidence for the absence of a 
difference (18). 
 
Statistical analyses. Data analyses were conducted via MATLAB (R2023b, The MathWorks, Inc.) 
with customised code, incorporating methods adapted from Maniscalco and Lau (16) 
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd  curl -s "https://api.osf.io/v2/nodes/fm96c/" | head -c 1500; echo; curl -s "https://api.osf.io/v2/nodes/fm96c/files/" | $TMPDIR/v/bin/python -c "import json,sys; d=json.load(sys.stdin); [print(x['attributes']['name']) for x in d['data']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/walk.py <<'EOF'
import json,urllib.request
def get(u):
    return json.load(urllib.request.urlopen(u))
def walk(u,pre=""):
    while u:
        d=get(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder':
                print(pre+a['name']+'/'); walk(x['relationships']['files']['links']['related']['href'],pre+'  ')
            else:
                print(pre+a['name'], a['size'], a.get('date_modified'), a.get('current_version'))
        u=d['links'].get('next')
walk("https://api.osf.io/v2/nodes/fm96c/files/osfstorage/")
for rel in ['children','linked_nodes','registrations','wikis']:
    d=get(f"https://api.osf.io/v2/nodes/fm96c/{rel}/")
    print(rel, len(d['data']), [x['attributes'].get('title') or x['attributes'].get('name') for x in d['data']])
print(get("https://api.osf.io/v2/nodes/fm96c/")['data']['attributes']['date_modified'])
EOF
$TMPDIR/v/bin/python $TMPDIR/walk.py
```

```
Experiment 1/
  metacognitive_bias.csv 2040 2025-11-19T23:52:26.765657 1
  body_ownership_sensitivity.csv 1016 2025-11-19T23:52:26.775939 1
  perceptual_awareness_sensitivity.csv 1034 2025-11-19T23:52:26.779041 1
  rubber_hand_bias.csv 1949 2025-11-19T23:52:26.823815 1
Experiment 2/
  body_ownership_sensitivity.csv 3413 2025-11-19T23:52:41.910303 1
  perceptual_awareness_sensitivity.csv 3503 2025-11-19T23:52:41.910589 1
Experiment 3/
  2AFC_meanRT.csv 1699 2025-11-19T23:52:59.779413 1
  vratio.csv 1004 2025-11-19T23:52:59.797315 1
Control Experiment/
  body_ownership_sensitivity.csv 948 2025-11-19T23:53:21.880285 1
  PAS_ratings.csv 1437 2025-11-19T23:53:21.970075 1
Inclusion Test/
  Questionnaire.docx 16605 2025-11-20T00:11:47.007379 1
  Exclusion Criteria.docx 15255 2025-11-20T00:13:41.352274 1
children 0 []
linked_nodes 0 []
registrations 0 []
[... 2 more lines not kept]
```

**Agent**

**Verifier report, round 1: Lanfranco et al. (2025), OSF:fm96c**

The claims file holds 35 claims. The notebook tests 21 and marks 14 blocked. Through the OSF API I confirmed the archive holds exactly the 12 files the notebook reads: no components, no other storage, one wiki page, every file at version 1, project modified 2025-11-20T00:22:42.583151. Python lacked the notebook's libraries (numpy, scipy, pandas), so I installed them in a temporary environment. There I checked two helpers on synthetic inputs:
- **`rhi.bf_ttest` (two-sided):** matches an independent integration over g (Rouder 2009) to about 1e-12. The one-sided BF+0 is the same integral over δ>0 doubled, which is correct.
- **`rhi.bf_rm_anova`:** matches a brute-force matrix integration of the Rouder 2012 model (orthonormal sum-to-zero contrasts, random participant effect, flat intercept, Jeffreys prior on σ): 19.29434 against 19.29434.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| exp1-dprime-increases | reproduced | Cell 20: F(4,124)=56.195, partial η²=0.644, p_GG=5.8e-16. |
| exp1-dprime-above-chance-from-31ms | reproduced | Cell 22: at 31 ms t=4.788, d=0.847. All four p<1e-4; BF+0 ranges from 1,194 to 5.5e8. The 31 ms BF+0 of 1,194 is inside the Fig. 2C range. The 52, 88 and 150 ms BF+0 fall below the Fig. 2C ranges, but the criterion only reports these. |
| exp1-dprime-chance-at-18ms | reproduced | Cell 22: t=1.014, p=0.159, d=0.179, BF0+=1.99 (anecdotal support for the null). |
| exp1-metad-increases | reproduced | Cell 24: F=10.004, partial η²=0.244, p_GG=1.6e-5. |
| exp1-metad-above-chance-from-31ms | partially_reproduced | Cell 26: at 31 ms t=2.823, d=0.499, and all four p<0.015. But BF+0 at 52 ms is 3.54, outside 4.5±0.45. The criterion makes this partial. 3.54 is inside the Fig. 2F range of 2.18 to 4.53. |
| exp1-metad-chance-at-18ms | reproduced | Cell 26: t=−0.346, p=0.634, d=−0.061. |
| exp1-table-s2-means | reproduced | Cell 28: all 10 means within tolerance, and the SDs match too. These are the deposited per-participant values. |
| exp1-table-s2-mratio | reproduced | Cell 29: all 5 means within tolerance; SDs within 0.004 of Table S2. |
| exp1-mratio-bayes-anova | not_reproduced | Cell 31: BF01=1.430 with the stated priors (0.5 fixed, 1 random). That is ≤3, and the helper is verified. Only the variant with a fixed scale of 1 gives 6.382, which would be in tolerance, but the paper states 0.5. |
| exp1-bias-left | reproduced | Cell 33: F=0.375, p=0.826, matching the paper exactly. All five means are positive. Largest p is 0.0019 one-sided and 0.0038 two-sided. |
| exp1-pas-bias-none | reproduced | Cell 35: the GG-corrected F(2.28, 70.53) gives p=0.0913, matching the paper exactly. Smallest t-test p is 0.0565 two-sided (paper: all p>0.057) and 0.134 one-sided ("greater"). |
| ce1-dprime-chance | reproduced | Cell 37: F=0.027, p=0.999; smallest one-sided p is 0.3287. Largest BF+0 is 0.276, just over the paper's bound of 0.27, which the criterion only reports. |
| ce1-pas-unclear | reproduced | Cell 39: under both readings, rating 1 is 74 to 77% of ratings at every asynchrony. |
| ce2-simultaneity-dprime | blocked (data_missing) | No Control Experiment 2 data in the archive (confirmed by API). Cells 7 and 13 show the one control folder is Control Experiment 1: d'≈0 everywhere, 60 trials per cell. |
| ce2-metad-flat | blocked (data_missing) | Same reason. |
| ce2-metad-above-chance-52-88 | blocked (data_missing) | Same reason. |
| ce2-mratio-88-above-52 | blocked (data_missing) | Same reason. |
| exp1-vs-ce2-mratio | blocked (data_missing) | Needs Control Experiment 2 values. |
| exp1-vs-ce2-dprime | blocked (data_missing) | Same reason. |
| exp1-vs-ce2-metad-same | blocked (data_missing) | Same reason. |
| exp1-mratio-constant | blocked (data_missing) | HMeta-d needs per-participant counts of stimulus × response × PAS rating. Only summary indices are deposited. |
| exp2-dprime-touches | reproduced | Cells 41/43: F=22.323 on GG df (1.615, 69.442), partial η²=0.342. Six touches above three: Tukey p=2.9e-5, paired t-test p=6e-6. |
| exp2-dprime-asynchrony | reproduced | Cell 45: F=43.179 on GG df (1.955, 84.044), partial η²=0.501, matching the paper exactly. |
| exp2-dprime-no-interaction | reproduced | Cell 47: F(6,258)=1.631, p=0.139. |
| exp2-metad-touches | reproduced | Cell 49: F=4.202 (within 4.02±0.402), partial η²=0.089, p=0.018. Six above three: Tukey p=0.014, paired t-test p=0.002. |
| exp2-metad-asynchrony | reproduced | Cell 51: F=22.004, partial η²=0.3385; GG df (2.022, 86.951) on 44 participants. |
| exp2-metad-no-interaction | reproduced | Cell 53: F=1.027, p=0.408. |
| exp2-above-zero-each-touch | reproduced | Cell 55, under reading b: all 6 tests have p<3e-5. Reading a cannot be run without trials. |
| exp2-mratio-touches-constant | blocked (data_missing) | The HDI part needs trial counts. Per-touch maximum likelihood M-ratio under reading a also needs pooled trials, and 34 of the 528 d' cells are exactly zero, so per-cell ratios are undefined. |
| exp2-mratio-asynchrony-constant | blocked (data_missing) | The hierarchical fit needs trial counts. |
| exp3-drift-increases | blocked (data_missing) | HDDM needs trial choices and response times; only per-participant mean decision times are deposited. |
| exp3-boundary-increases | blocked (data_missing) | Same as exp3-drift-increases. |
| exp3-vratio-constant | reproduced | Cell 57: between-groups F(3,156)=0.313, p=0.816; repeated measures p=0.794. The inverse ratio is also not significant. 40 participants, not 41. |
| exp3-vratio-drift-increases | blocked (data_missing) | Per-participant drift rates are not deposited. |
| exp3-rt-no-asynchrony-effect | blocked (data_missing) | Post-decision times are missing. The decision-time half can be tested and splits by reading; see B1. |

### B. Problems

1. **[affects a conclusion] Cells 58–59, exp3-rt-no-asynchrony-effect.** The notebook marks the claim blocked, yet runs the decision-time half and leaves the result unjudged. The result is not neutral:
   - Between-groups (reading a): p=0.053, 0.119 and 0.382 for the three subsets, so the decision-time part holds.
   - Repeated measures (reading b): F(3,120) is 26.7 on rows 25–65 and 20.4 on rows 1–41, with p_GG≤4e-6. Reading b is the design whose degrees of freedom match the paper's printed F(3,120). Mean decision time falls from 8.26 to 7.13 s, and 53 of 65 participants are faster at 144 than at 18 ms.

   The decision-time part is therefore not reproduced under the reading the printed degrees of freedom fit. This should be stated, not folded into "blocked". A between-groups design with 31 per group would also give 120, so the reading is not certain. Using rows 25–65 as "the 41" is an unverified assumption, though both subsets agree.
2. **[affects a conclusion] Cell 31, exp1-mratio-bayes-anova.** The computation is correct under the paper's stated scales (helper verified on synthetic data). It is worth recording that only a fixed-effect scale of 1 reproduces 6.199. The paper ran Experiment 1 in MATLAB, so its toolbox's defaults may differ from the stated 0.5. The outcome stays not_reproduced under the criterion.
3. **[does not affect a conclusion] Readings not run.** The edge-correction, 1/√2 and fit-padding readings (cells 19, 23, 27) and the two metacognitive-bias definitions (cell 34) cannot be run without trial data. The notebook states this as a deviation, and it is justified: the deposited d', meta-d' and their ratio match Table S2 to the third decimal (cell 5), and the bias ANOVAs match the paper's F and GG degrees of freedom exactly.
4. **[does not affect a conclusion] Cell 6 understates row alignment.** It says the weak correlations "neither confirm nor refute" that rows are the same participants across files. In fact, the match of the M-ratio SDs (2.191 against 2.194, 3.085 against 3.086) is only possible if the d' and meta-d' rows are aligned. That confirms alignment for Experiment 1.
5. **[does not affect a conclusion] Cell 35, sidedness of the bias tests.** The notebook chose "greater" as the one-sided direction for the metacognitive bias. The "less" variant is significant at 31, 88 and 150 ms. The two-sided reading reproduces the paper's minimum p (0.0565 against ">0.057"), so the outcome holds either way.
6. **[does not affect a conclusion] Claims-file misreadings (reported, not corrected).**
   - **exp2-metad-asynchrony:** the claims file says the printed degrees of freedom (2.22, 86.95) do not fit 44 participants. The recomputed denominator, 86.951, matches exactly, so "2.22" is a typo for 2.02, and 44 participants fit.
   - **exp2-metad-touches:** the printed F=4.02 is inconsistent with the printed partial η²=0.089 on (2, 86), which implies F≈4.20, the value found.
7. **[does not affect a conclusion] `rm_anova_2way`, interaction sphericity.** Mauchly's test is applied to the 3×4 interaction via pingouin, which I could not run. Both interaction outcomes stay non-significant with or without the GG correction (p_GG=0.147 and 0.405).
8. **[does not affect a conclusion] Cell 57, v-ratio direction.** The file does not say which way the ratio is taken, and it has 40 rows against the paper's 41. The notebook runs both directions, and both are non-significant.

### C. What I could not check

- **Execution of the notebook's statistics.** Pingouin was not installed and the dataset was not downloaded, so I did not re-run `rm_anova_1way`, `rm_anova_2way` or the SHA-256 checks. The exact agreement of many F values and GG degrees of freedom with the paper makes errors unlikely.
- **Which rows of the response-time file are the v-ratio participants.** Neither file carries identifiers, so this cannot be resolved from the data.
- **The Bayes factor software the paper used for its MATLAB analyses.** The paper does not name it.

Outputs that would have helped:
- An explicit per-reading verdict for the decision-time half of exp3-rt-no-asynchrony-effect.
- A grid of BF01 over fixed-effect scales from 0.3 to 1.5 for exp1-mratio-bayes-anova.
- Mauchly's p for the Experiment 2 interaction, with the pingouin version printed.

## End of run

18 turns, 4 minutes, $1.40 at API prices, result: success.
