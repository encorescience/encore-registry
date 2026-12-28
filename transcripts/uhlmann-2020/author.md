# uhlmann-2020 · author · run 52030358029

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs docs/* entries tools; cat docs/protocol.md
```

```
<persisted-output>
Output too large (70.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d85eef6-9112-4b83-82df-4c0667ed1729/tool-results/b1mmgkfd6.txt

Preview (first 2KB):
Sun Dec 27 00:41:41 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/uhlmann-2020.yaml; cat README.md docs/design.md docs/archives/zenodo.md; grep -rl 2621302 --include=* . | head
```

```
<persisted-output>
Output too large (71.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d85eef6-9112-4b83-82df-4c0667ed1729/tool-results/by4is36ql.txt

Preview (first 2KB):
# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
# its title and description on the archive ("Data supporting the findings of the publication", with
# details said to be in a readme file).
#
# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
# seen. No claim rests on a value read from a plot.
#
# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/uhlmann-2020.yaml"
}
```

```
1	# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
2	# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
3	# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
4	#
5	# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
7	# its title and description on the archive ("Data supporting the findings of the publication", with
8	# details said to be in a readme file).
9	#
10	# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
11	# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
12	# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
13	# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
14	# seen. No claim rests on a value read from a plot.
15	#
16	# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
17	# below refers to the defaults of Psignifit4, they were read in that toolbox's own repository
18	# (https://github.com/wichmann-lab/psignifit, commit 5f7241f6288c7dd3e1b34353118ca919ad28e51b,
19	# psignifit.m and getThreshold.m). That is third-party software, not the paper's code, and the
20	# paper does not state its version or options.
[... 775 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/zenodo.md; cat README.md docs/design.md | head -330; ls paper targets papers papers/author-notes 2>/dev/null| head -40; grep -rl 2621302 papers targets paper questions queue 2>/dev/null
```

```
# Zenodo

- **Datasets.** A record on Zenodo (`zenodo.org`), CERN's general-purpose
  repository, named by its record id: `https://zenodo.org/records/3924718`,
  DOI `10.5281/zenodo.3924718`, is `ZENODO:3924718`, in folders
  `zenodo-3924718`. Zenodo holds every GitHub release archived through its
  integration, posters and slides as well as data, so the registry's list,
  `targets/zenodo.json`, is built from chosen record ids by
  `tools/build_zenodo_targets.py`, which reads each record's metadata, files
  and versions from Zenodo's public REST API and keeps records whose
  `resource_type` is a dataset. The papers are the record's related
  identifiers marked `isSupplementTo`, `isDescribedBy` or `isCitedBy` that
  are journal articles or preprints; otherwise give the paper's DOI to the
  builder (`<record id>=<paper DOI>`), from the paper's data statement.
  Related identifiers marked `isSupplementTo` a GitHub repository are listed
  under `code`.
- **Versions.** Each version of a deposit is a record of its own, with its
  own id and DOI, and a deposit's concept record (`conceptrecid`, with its
  concept DOI) resolves to the latest version. A record id therefore pins a
  version, and `published_version` is the record id. The target list also
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/2621302 | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d['metadata']);print(d.get('links',{}).get('versions'),d.get('conceptdoi'))
for f in d['files']:print(f['key'],f['size'],f['checksum'])"
ls -R entries/fouke-2025 | head -40; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat paper/*24958*.txt | cut -c1-6000 | sed -n '1,400p' | grep -v '^$' | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s.py <<'E'
import fsspec,zipfile,io,hashlib
B='https://zenodo.org/api/records/2621302/files/%s/content'
for k in ['1_preparatory_session.zip','3_questionnaire_data.zip','2_fMRI_session.zip','4_video_demonstration.zip']:
    with fsspec.open(B%k,block_size=2**20) as f:
        if k[0]!='4':
            b=f.read();print(k,hashlib.md5(b).hexdigest());f=io.BytesIO(b)
        z=zipfile.ZipFile(f)
        for i in z.infolist():
            print(i.filename,i.file_size)
b=fsspec.open(B%'readme.pdf').open().read()
import pypdf
r=pypdf.PdfReader(io.BytesIO(b));print(r.metadata)
for p in r.pages: print('---',p.extract_text())
E
uv run -q --with fsspec,aiohttp,requests,pypdf python s.py
```

**Agent calls Bash**

```bash
P=paper/*24958*.txt; grep -n "Behavioral data analysis" $P; awk '/In the fMRI session, participants lay/{f=1} /^## DISCUSSION/{f=0} f' $P | cut -c1-5000 | head -c 28000
```

**Agent calls Bash**

```bash
P=$(ls paper/*24958*.txt); grep -n -i "supp-\|Supplementary\|Appendix S1" $P | cut -c1-160; cat papers/datasets/uhlmann-2020.yaml papers/match/zenodo-2621302.yaml; grep -A30 -i uhlmann papers/triage.yaml | head -40; ls questions | head -3; ls questions/uhl*; head -30 $(ls questions/*.yaml | head -1)
```

```
1_preparatory_session.zip 0482fe6b41e7742b23eff8904ebf9874
behavioral_raw_data_preparatory_session.txt 20738
PF_thresholds_slopes_preparatory_session.txt 3567
3_questionnaire_data.zip f11f42bee37d29fd25fbeeb9bbb3adf3
hand_identity_questionnaire.txt 341
2_fMRI_session.zip 868822ab798fa0b04e87fa42b853f827
behavioral_data/behavioral_raw_data_fMRI_session.txt 76195
behavioral_data/PF_thresholds_slopes_fMRI_session.txt 3570
fMRI_data/baseline_contrasts/ 0
fMRI_data/baseline_contrasts/2nd_level_images/ 0
fMRI_data/baseline_contrasts/2nd_level_images/act-baseline.nii 2371932
fMRI_data/baseline_contrasts/2nd_level_images/pas-baseline.nii 2371932
fMRI_data/interaction_agency_hand_identity/ 0
fMRI_data/interaction_agency_hand_identity/2nd_level_images/ 0
fMRI_data/interaction_agency_hand_identity/2nd_level_images/interaction_agency_x_hand_identity.nii 2371932
fMRI_data/interaction_agency_hand_identity/eigenvariates/ 0
fMRI_data/interaction_agency_hand_identity/eigenvariates/AG_left.txt 1288
fMRI_data/interaction_agency_hand_identity/eigenvariates/AG_right.txt 1286
fMRI_data/interaction_agency_hand_identity/eigenvariates/MedFG_left.txt 1280
fMRI_data/interaction_agency_hand_identity/eigenvariates/MFG_left.txt 1284
[... 104 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=$(ls paper/*24958*.txt); sed -n '741,1100p' $P | grep -v '^$' | paste -sd'|' | sed 's/|\([A-Za-z0-9−.,-]\{1,12\}\)\b/ ; \1/g' | tr '|' '\n' | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s2.py <<'E'
import fsspec,zipfile,io,numpy as np,nibabel as nib
B='https://zenodo.org/api/records/2621302/files/%s/content'
for k in ['1_preparatory_session.zip','3_questionnaire_data.zip','2_fMRI_session.zip']:
    z=zipfile.ZipFile(io.BytesIO(fsspec.open(B%k).open().read()))
    for i in z.infolist():
        b=z.read(i)
        if i.filename.endswith('txt'):
            t=b.decode('latin1'); L=t.splitlines(); print('=====',i.filename,len(L)); print('\n'.join(repr(x) for x in (L[:6] if 'raw' in i.filename else L)))
        elif b:
            im=nib.Nifti1Image.from_bytes(b); d=np.asanyarray(im.dataobj); h=im.header
            print('=====',i.filename,d.shape,d.dtype,h['descrip'],h['intent_code'],h['intent_p1'],h['cal_max'],h['scl_slope'],'nan',np.isnan(d).sum(),'zero',(d==0).sum(),'min/max',np.nanmin(d),np.nanmax(d),'n<0',(d<0).sum(),'npos',(d>0).sum(),'min pos',d[d>0].min()); print(im.affine)
E
uv run -q --with fsspec,aiohttp,requests,nibabel,numpy python s2.py
```

```
===== behavioral_raw_data_preparatory_session.txt 1153
'subjectID,trialNr,delay,agency,handIdentity,delayResponse,excludedTrials'
'1,1,0,1,1,0,0'
'1,2,334,1,0,1,0'
'1,3,334,1,1,1,0'
'1,4,417,1,1,1,0'
'1,5,250,1,1,0,0'
===== PF_thresholds_slopes_preparatory_session.txt 24
'subjectID,actSelfTh,pasSelfTh,actOtherTh,pasOtherTh,actSelfSl,pasSelfSl,actOtherSl,pasOtherSl'
'1,292.438190997307,166.828701414657,294.733371562088,249.402275366589,0.00524100379893102,0.00819413327030827,0.00321475080270753,0.00821924459740348'
'2,249.402275366589,246.003761561132,303.746132586199,261.495678981117,0.00821924459740348,0.00454576221704674,0.0032139743049788,0.00257055363254854'
'3,208.495626629761,249.402275366589,208.495626629761,303.746132586199,0.00849626477405675,0.00821924459740348,0.00849626477405675,0.0032139743049788'
'4,297.284964746111,292.438190997307,422.539986551054,255.240966245498,0.00339019093371287,0.00524100379893102,0.00803254055106135,0.00449205513322831'
'5,208.489438126636,124.871579188023,166.828701414657,166.828701414657,0.00533841911331642,0.00849900805707141,0.00819413327030827,0.00819413327030827'
'6,124.871579188023,120.943179488877,255.240966245498,249.402275366589,0.00849900805707141,0.00341782171217865,0.00449205513322831,0.00821924459740348'
'7,124.871579188023,124.871579188023,124.51425647032,82.9746270295486,0.00849900805707141,0.00849900805707141,0.00524379451831224,0.00820360042954446'
'8,291.793493723796,166.828701414657,334.58312332064,166.828701414657,0.0085052937334411,0.00819413327030827,0.00814168336215352,0.00819413327030827'
'9,82.9746270295486,124.871579188023,-34.2638325367822,40.6564149368726,0.00820360042954446,0.00849900805707141,0.00304493141045836,0.00848263631854979'
'10,291.793493723796,208.514538956371,291.793493723796,291.793493723796,0.0085052937334411,0.0076107994034161,0.0085052937334411,0.0085052937334411'
'11,388.003896714264,249.402275366589,246.003761561132,203.105537152858,0.00429089324177123,0.00821924459740348,0.00454
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s3.py <<'E'
import fsspec,zipfile,io,numpy as np,pandas as pd
from scipy import stats
B='https://zenodo.org/api/records/2621302/files/%s/content'
Z={k:zipfile.ZipFile(io.BytesIO(fsspec.open(B%k).open().read())) for k in ['1_preparatory_session.zip','3_questionnaire_data.zip','2_fMRI_session.zip']}
rd=lambda k,n:pd.read_csv(Z[k].open(n))
f=rd('2_fMRI_session.zip','behavioral_data/behavioral_raw_data_fMRI_session.txt');p=rd('1_preparatory_session.zip','behavioral_raw_data_preparatory_session.txt')
F=rd('2_fMRI_session.zip','behavioral_data/PF_thresholds_slopes_fMRI_session.txt');P=rd('1_preparatory_session.zip','PF_thresholds_slopes_preparatory_session.txt');q=rd('3_questionnaire_data.zip','hand_identity_questionnaire.txt')
def an(a):
    a=np.asarray(a,float) # aS pS aO pO
    out={}
    for n,w in dict(ag=[1,-1,1,-1],hi=[1,1,-1,-1],ix=[1,-1,-1,1],s=[1,-1,0,0],o=[0,0,1,-1]).items():
        t,pp=stats.ttest_1samp(a@np.array(w),0);F_=t*t;out[n]=(round(F_,3),round(pp,4),round((F_-1)/(F_+23),4))
    return out
for n,D in (('fmri',F),('prep',P)):
    T=D.iloc[:,1:5].values;S=D.iloc[:,5:9].values
    print(n,T.mean(0),T.std(0,ddof=1)/23**.5,'act',T[:,[0,2]].mean(),T[:,[0,2]].mean(1).std(ddof=1)/23**.5,'pas',T[:,[1,3]].mean(),T[:,[1,3]].mean(1).std(ddof=1)/23**.5)
    print(' th',an(T));print(' sl',an(S));print(' 1/sl',an(1/S/np.sqrt(2*np.pi)), (1/S/np.sqrt(2*np.pi)).mean(0))
for n,d in (('f',f),('p',p)):
    print(n,d.shape,d.describe().T,d.isna().sum());print(d.groupby('subjectID').size().value_counts(),d.groupby(['agency','handIdentity','delay']).size().unstack())
    g=d.groupby(['subjectID','agency','handIdentity','delay']).size();print(g.value_counts()); print('excl',d.excludedTrials.sum(),d[d.subjectID<24].excludedTrials.sum(), d[d.excludedTrials==1].groupby('subjectID').size().to_dict())
    print('dup subj',d.duplicated().sum())
print(pd.crosstab([f.excludedTrials,f.delayResponse.isna()],f.movementDuration.isna()))
print(pd.crosstab(p.excludedTrials,p.delayResponse,dropna=False))
print(f[(f.excludedTrials==1)&f.delayResponse.notna()])
for lab,d in (('valid',f[(f.subjectID<24)&(f.excludedTrials==0)]),('all',f[f.subjectID<24]),('w/24',f[f.excludedTrials==0])):
    m=d.groupby(['subjectID','agency']).movementDuration.mean().unstack();t=stats.ttest_rel(m[0],m[1]);x=m[0]-m[1];print(lab,m.mean().values*1e3,m.sem().values*1e3,t.statistic,t.pvalue,x.mean()/x.std())
print(f.movementDuration.describe());print(f[f.subjectID==24].groupby(['agency','handIdentity']).delayResponse.mean())
m=q.iloc[:,1:];print(len(q),m.mean(),m.sem(),stats.ttest_rel(q.ownHandSelf,q.otherHandSelf),(q.ownHandSelf-q.otherHandSelf).mean()/(q.ownHandSelf-q.otherHandSelf).std())
import re
z=Z['2_fMRI_session.zip']
for n in z.namelist():
    if 'eigen' in n and n.endswith('txt'):
        e=pd.read_csv(z.open(n));a=e.iloc[:,1:].values;print(n.split('/')[-1],a.mean(0).round(3),(a.std(0,ddof=1)/23**.5).round(3),an(a)['ag'],an(a)['hi'],an(a)['ix'],an(a)['s'],an(a)['o'])
# movement within run blocks
print(f[f.subjectID==1].agency.values)
E
uv run -q --with fsspec,aiohttp,requests,pandas,scipy python s3.py
```

**Agent calls Bash**

```bash
ls schemas; cat schemas/attempt*.json | head -330; python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=0)[:9000])"; wc -l tools/entry.py; grep -n "error\|problem" tools/entry.py | head -90
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://api.github.com/search/repositories?q=aal+atlas" "https://api.github.com/repos/neurolabusc/MRIcroGL" "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.zip" "https://www.gin.cnrs.fr/AAL_files/aal_for_SPM12.tar.gz" "https://zenodo.org/api/records?q=%22automated+anatomical+labeling%22+AAL&size=15"; do echo "== $u"; curl -sL -m 30 -o o -w '%{http_code} %{size_download}\n' "$u"; head -c 300 o; python3 -c "
import json
try: d=json.load(open('o'))
except Exception: raise SystemExit
for i in d.get('items',[])[:20]: print(i['full_name'],i['description'])
h=d.get('hits')
if h:
  for i in h['hits']: print(i['id'],i['metadata']['title'],[f['key'] for f in i['files']][:6])
"; done
```

```
fmri [222.87620161 184.63305132 234.72381753 181.56040175] [17.65466764 16.6598825  17.08234073 20.68071342] act 228.80000956830057 16.1300937101483 pas 183.09672653260876 17.718973264545266
 th {'ag': (np.float64(20.762), np.float64(0.0002), np.float64(0.4516)), 'hi': (np.float64(0.185), np.float64(0.6712), np.float64(-0.0351)), 'ix': (np.float64(0.986), np.float64(0.3316), np.float64(-0.0006)), 's': (np.float64(7.524), np.float64(0.0119), np.float64(0.2137)), 'o': (np.float64(23.599), np.float64(0.0001), np.float64(0.485))}
 sl {'ag': (np.float64(0.744), np.float64(0.3978), np.float64(-0.0108)), 'hi': (np.float64(2.541), np.float64(0.1252), np.float64(0.0603)), 'ix': (np.float64(1.036), np.float64(0.3198), np.float64(0.0015)), 's': (np.float64(1.713), np.float64(0.2041), np.float64(0.0288)), 'o': (np.float64(0.0), np.float64(0.9844), np.float64(-0.0435))}
 1/sl {'ag': (np.float64(0.128), np.float64(0.724), np.float64(-0.0377)), 'hi': (np.float64(2.425), np.float64(0.1337), np.float64(0.0561)), 'ix': (np.float64(1.619), np.float64(0.2165), np.float64(0.0252)), 's': (np.float64(1.389), np.float64(0.2512), np.float64(0.0159)), 'o': (np.float64(0.163), np.float64(0.6905), np.float64(-0.0361))} [71.30086115 63.74462702 78.03596184 81.32369302]
prep [201.88311039 171.67041985 200.77572787 196.50159519] [16.82747019 15.41710634 20.99381557 19.26852307] act 201.32941913003052 17.366412520709407 pas 184.0860075222932 15.166399248140284
 th {'ag': (np.float64(1.737), np.float64(0.2011), np.float64(0.0298)), 'hi': (np.float64(0.769), np.float64(0.39), np.float64(-0.0097)), 'ix': (np.float64(1.941), np.float64(0.1774), np.float64(0.0377)), 's': (np.float64(4.393), np.float64(0.0478), np.float64(0.1239)), 'o': (np.float64(0.059), np.float64(0.8098), np.float64(-0.0408))}
 sl {'ag': (np.float64(0.868), np.float64(0.3616), np.float64(-0.0055)), 'hi': (np.float64(2.142), np.float64(0.1574), np.float64(0.0454)), 'ix': (np.float64(1.88), np.float64(0.1842), np.float64(0.0354)), 's'
[... 123 more lines not kept]
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
[... 756 more lines not kept]
```

```
== https://api.github.com/search/repositories?q=aal+atlas
200 153308
{
  "total_count": 23,
  "incomplete_results": false,
  "items": [
    {
      "id": 107840863,
      "node_id": "MDEwOlJlcG9zaXRvcnkxMDc4NDA4NjM=",
      "name": "aal116",
      "full_name": "brainspaces/aal116",
      "private": false,
      "owner": {
        "login": "brainspaces",
        "id":brainspaces/aal116 Automated anatomical labelling atlas with 116 nodes
alexandershaw4/PyBP-Py-BrainPlotter-for-AAL90 Visualisation & processing of MEG data and networks on meshes. A bunch of functions, examples and a gui.
muschellij2/aal Automated Anatomical Labeling ('AAL') Atlas
ggsegverse/ggsegAal AAL Atlases for the ggsegverse ecosystem
tsbinns/mni_to_atlas A simple Python-based tool for finding brain atlas regions based on MNI coordinates.
wonhee-lee/aal512_atlas Automated anatomical labeling (AAL) template to subdivide the brain into 512 cortical and subcortical regions
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s4.py <<'E'
exec(open('s3.py').read().split("def an")[0])
import psignifit as ps,time,warnings
from joblib import Parallel,delayed
warnings.filterwarnings('ignore')
print(getattr(ps,'__version__',0))
def fit(d,fixed):
    r=ps.psignifit(d,experiment_type='yes/no',sigmoid='norm',fixed_parameters=fixed) if fixed else ps.psignifit(d,experiment_type='yes/no',sigmoid='norm')
    pe=r.parameter_estimate
    th=r.threshold(0.5,unscaled=True,return_ci=False)
    try: sl=r.slope_at_proportion_correct([.5],unscaled=True)
    except Exception as e: sl=r.slope(th)
    return pe['threshold'],pe['width'],pe['gamma'],pe['lambda'],pe['eta'],float(th),float(np.ravel(sl)[0])
d=f[(f.subjectID<24)&(f.excludedTrials==0)]
def tab(d,s,a,h):
    x=d[(d.subjectID==s)&(d.agency==a)&(d.handIdentity==h)];g=x.groupby('delay').delayResponse.agg(['sum','size']);return np.c_[g.index.values,g.values].astype(float)
t0=time.time();col={(0,0):'actSelf',(1,0):'pasSelf',(0,1):'actOther',(1,1):'pasOther'}
for s in (1,2,3,6):
  for (a,h),c in col.items():
    y=tab(d,s,a,h);r=fit(y,None);r2=fit(y,{'gamma':0.,'lambda':0.});r0=F.set_index('subjectID').loc[s]
    print(s,c,y[:,1],'dep %.1f %.5f'%(r0[c+'Th'],r0[c+'Sl']),'a',np.round(r,5),'b',np.round(r2,5))
print(time.time()-t0)
E
uv run -q --with fsspec,aiohttp,requests,pandas,scipy,psignifit,joblib python s4.py 2>&1 | tail -30
mkdir -p aal && cd aal && curl -sL -o off.zip https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.zip && unzip -l off.zip; curl -s "https://api.github.com/repos/muschellij2/aal/git/trees/master?recursive=1" | grep '"path"\|"sha"' | head -60; curl -s https://api.github.com/repos/muschellij2/aal/commits/master | head -3;  curl -s "https://api.github.com/repos/brainspaces/aal116/git/trees/HEAD?recursive=1" | grep '"path"' | head -40
```

**Agent calls Bash**

```bash
sed -n 210,480p tools/entry.py; sed -n 480,500p tools/entry.py; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps({k:d['properties'][k] for k in d['properties'] if k in('findings','inputs')},indent=0)[:6500])
print(json.dumps(json.load(open('schemas/entry.schema.json')))[:3500])"
```

Result: the fetched text is not kept.

```
report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
                         f"says {entry['python']}; run `tools/entry.py lock`")
        pinned = {re.split(r"[=<>!~\[ ]", line, maxsplit=1)[0].lower().replace("_", "-")
                  for line in lock.read_text().splitlines() if line and not line.startswith((" ", "#"))}
        for line in requirements.read_text().splitlines():
            name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; cat > s5.py <<'E'
src=open('s4.py').read().split("t0=time.time()")[0]; exec(src)
import time
col={(0,0):'actSelf',(1,0):'pasSelf',(0,1):'actOther',(1,1):'pasOther'}
# non-monotone, or yes at 0 delay / no at the longest: patterns where the asymptote options differ
J=[];seen=set()
for s in range(1,24):
  for (a,h),c in col.items():
    y=tab(d,s,a,h);p_=y[:,1]/y[:,2]
    k=tuple(y[:,1:].ravel())
    if (p_[0]>0 or p_[-1]<1 or (np.diff(p_)<0).any()) and k not in seen: seen.add(k);J.append((s,c,y))
print(len(J),'distinct odd patterns');J=J[:16]
V={'free':None,'both0':{'gamma':0.,'lambda':0.},'lam0':{'lambda':0.}}
def one(j,v):
    exec(src.split('def fit')[0].split('import psignifit')[0]) if 0 else None
    r=ps.psignifit(j[2],experiment_type='yes/no',sigmoid='norm',**({'fixed_parameters':V[v]} if V[v] else {}))
    th=float(r.threshold(.5,unscaled=True,return_ci=False));pe=r.parameter_estimate
    return th,pe['threshold'],pe['width'],float(np.ravel(r.slope(th))[0]),pe['gamma'],pe['lambda']
t0=time.time()
R=Parallel(4)(delayed(one)(j,v) for j in J for v in V);print('s',time.time()-t0)
i=0;FF=F.set_index('subjectID')
for j in J:
    print(j[0],j[1],j[2][:,1].astype(int),'n',j[2][:,2].astype(int),'DEP %.1f %.5f'%(FF.loc[j[0],j[1]+'Th'],FF.loc[j[0],j[1]+'Sl']))
    for v in V: print('    ',v,np.round(R[i],5));i+=1
E
(time uv run -q --with fsspec,aiohttp,requests,pandas,scipy,psignifit,joblib python s5.py) 2>&1 | tail -80 &
(curl -s "https://api.github.com/repos/muschellij2/aal/git/trees/master?recursive=1" | grep '"path"' | tail -n +36
cd aal; unzip -qo off.zip; C=6611840216c2ef5358bf856852357265687a12a5
for n in inst/ROI_MNI_V4.nii.gz inst/extdata/ROI_MNI_V4.nii.gz data-raw/ROI_MNI_V4.nii data-raw/ROI_MNI_V4.nii.gz inst/AAL.nii.gz; do curl -s -o t -w "$n %{http_code} %{size_download}\n" https://raw.githubusercontent.com/muschellij2/aal/$C/$n; done
head -5 aal_for_SPM12/ROI_MNI_V4.txt; md5sum aal_for_SPM12/*.nii aal_for_SPM12/atlas/*; grep -n -i "aal2\|version\|2015" aal_for_SPM12/readme*.txt | head)
wait
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in n['cells'][:9]: print('##',c['cell_type'],c['metadata']);print(''.join(c['source'])[:2500])
E
grep -n "LOCAL_PATH =\|LONG_LITERAL =\|MAX_LITERAL\|READS_A" tools/entry.py; grep -n "remove\|summary\|Result" tools/entry.py | sed -n 1,30p; sed -n 150,420p attempts/fouke-2025-01.yaml | grep -n -A12 "^findings"
```

Result: the fetched text is not kept.

```
Sun Dec 27 00:46:07 UTC 2026
## markdown {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s6.py <<'E'
import fsspec,zipfile,io,gzip,numpy as np,nibabel as nib,pandas as pd,requests
from scipy import ndimage as ndi, stats
z=zipfile.ZipFile(io.BytesIO(fsspec.open('https://zenodo.org/api/records/2621302/files/2_fMRI_session.zip/content').open().read()))
M={}
for n in z.namelist():
    if n.endswith('.nii'):
        im=nib.Nifti1Image.from_bytes(z.read(n));M[n.split('/')[-1][:-4]]=np.asarray(im.dataobj,float)
A=im.affine;C='6611840216c2ef5358bf856852357265687a12a5';R='https://raw.githubusercontent.com/muschellij2/aal/'+C+'/'
ab=nib.Nifti1Image.from_bytes(gzip.decompress(requests.get(R+'inst/extdata/ROI_MNI_V4.nii.gz').content));at=np.asarray(ab.dataobj);print(ab.affine,at.shape,at.dtype)
off=nib.load('aal/aal_for_SPM12/ROI_MNI_V4.nii');print('same as official',np.array_equal(np.asarray(off.dataobj),at),np.allclose(off.affine,ab.affine))
T=requests.get(R+'data-raw/ROI_MNI_V4.txt').text;L={int(l.split('\t')[2]):l.split('\t')[1] for l in T.splitlines() if l.strip()};print(len(L))
print(sorted(L.values()))
ijk=np.indices(M['other-self'].shape).reshape(3,-1);xyz=(A[:3,:3]@ijk+A[:3,3:])
q=np.rint(np.linalg.inv(ab.affine)@np.vstack([xyz,np.ones(xyz.shape[1])]))[:3].astype(int)
ok=((q>=0)&(q<np.array(at.shape)[:,None])).all(0);lab=np.zeros(xyz.shape[1],int);lab[ok]=at[tuple(q[:,ok])];lab=lab.reshape(M['other-self'].shape)
S=ndi.generate_binary_structure(3,2)
def mm(i): return tuple((A[:3,:3]@np.array(i)+A[:3,3]).astype(int))
for k,m in M.items():
    for con in(1,2,3):
        print(k,con,ndi.label(~np.isnan(m),ndi.generate_binary_structure(3,con))[1],end=' ')
    m0=np.nan_to_num(m);l,n=ndi.label(m0>0,S);mx=(ndi.maximum_filter(m0,footprint=S)==m0)&(m0>0)
    print('\n==',k,n)
    for c in range(1,n+1):
        idx=np.argwhere((l==c)&mx);t=m0[tuple(idx.T)];o=np.argsort(-t);idx=idx[o]
        sel=[]
        for i in idx:
            if all(np.linalg.norm(2*(i-j))>8 for j in sel): sel.append(i)
            if len(sel)==3: break
        print(' ',(l==c).sum(),len(idx),[(mm(i),round(m0[tuple(i)],2),L.get(lab[tuple(i)],'-')) for i in sel])
        reg=pd.Series(lab[l==c]).map(lambda v:L.get(v,'-')).value_counts()
        if (l==c).sum()<2000: print('     ',reg.head(9).to_dict()); 
        if k.startswith('inter'): print('     all max',[(mm(i),round(m0[tuple(i)],2),L.get(lab[tuple(i)],'-')) for i in idx]); print('     overlap pa %.1f'%(100*(~np.isnan(M['passive-active']))[l==c].mean()),'os',(~np.isnan(M['other-self']))[l==c].sum())
vis=['Lingual','Occipital_Mid','Calcarine','Fusiform','Occipital_Sup','Cuneus','Occipital_Inf'];inv={v:k for k,v in L.items()}
l,n=ndi.label(~np.isnan(M['passive-active']),S);big=l==np.argmax(np.bincount(l.ravel())[1:])+1
print({r+h:(int((big&(lab==inv[r+h])).sum()),int((lab==inv[r+h]).sum())) for r in vis for h in('_L','_R')})
I=np.nan_to_num(M['interaction_agency_x_hand_identity']);print({r+h:(int(((I>0)&(lab==inv[r+h])).sum()),I[lab==inv[r+h]].max()) for r in vis+['Postcentral'] for h in('_L','_R')})
print([stats.t.isf(.001,x) for x in(88,66)])
E
uv run -q --with fsspec,aiohttp,requests,pandas,scipy,nibabel python s6.py
```

```
[[  -2.    0.    0.   90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]] (91, 109, 91) >i2
same as official True True
116
['Amygdala_L', 'Amygdala_R', 'Angular_L', 'Angular_R', 'Calcarine_L', 'Calcarine_R', 'Caudate_L', 'Caudate_R', 'Cerebelum_10_L', 'Cerebelum_10_R', 'Cerebelum_3_L', 'Cerebelum_3_R', 'Cerebelum_4_5_L', 'Cerebelum_4_5_R', 'Cerebelum_6_L', 'Cerebelum_6_R', 'Cerebelum_7b_L', 'Cerebelum_7b_R', 'Cerebelum_8_L', 'Cerebelum_8_R', 'Cerebelum_9_L', 'Cerebelum_9_R', 'Cerebelum_Crus1_L', 'Cerebelum_Crus1_R', 'Cerebelum_Crus2_L', 'Cerebelum_Crus2_R', 'Cingulum_Ant_L', 'Cingulum_Ant_R', 'Cingulum_Mid_L', 'Cingulum_Mid_R', 'Cingulum_Post_L', 'Cingulum_Post_R', 'Cuneus_L', 'Cuneus_R', 'Frontal_Inf_Oper_L', 'Frontal_Inf_Oper_R', 'Frontal_Inf_Orb_L', 'Frontal_Inf_Orb_R', 'Frontal_Inf_Tri_L', 'Frontal_Inf_Tri_R', 'Frontal_Med_Orb_L', 'Frontal_Med_Orb_R', 'Frontal_Mid_L', 'Frontal_Mid_Orb_L', 'Frontal_Mid_Orb_R', 'Frontal_Mid_R', 'Frontal_Sup_L', 'Frontal_Sup_Medial_L', 'Frontal_Sup_Medial_R', 'Frontal_Sup_Orb_L', 'Frontal_Sup_Orb_R', 'Frontal_Sup_R', 'Fusiform_L', 'Fusiform_R', 'Heschl_L', 'Heschl_R', 'Hippocampus_L', 'Hippocampus_R', 'Insula_L', 'Insula_R', 'Lingual_L', 'Lingual_R', 'Occipital_Inf_L', 'Occipital_Inf_R', 'Occipital_Mid_L', 'Occipital_Mid_R', 'Occipital_Sup_L', 'Occipital_Sup_R', 'Olfactory_L', 'Olfactory_R', 'Pallidum_L', 'Pallidum_R', 'ParaHippocampal_L', 'ParaHippocampal_R', 'Paracentral_Lobule_L', 'Paracentral_Lobule_R', 'Parietal_Inf_L', 'Parietal_Inf_R', 'Parietal_Sup_L', 'Parietal_Sup_R', 'Postcentral_L', 'Postcentral_R', 'Precentral_L', 'Precentral_R', 'Precuneus_L', 'Precuneus_R', 'Putamen_L', 'Putamen_R', 'Rectus_L', 'Rectus_R', 'Rolandic_Oper_L', 'Rolandic_Oper_R', 'Supp_Motor_Area_L', 'Supp_Motor_Area_R', 'SupraMarginal_L', 'SupraMarginal_R', 'Temporal_Inf_L', 'Temporal_Inf_R', 'Temporal_Mid_L', 'Temporal_Mid_R', 'Temporal_Pole_Mid_L', 'Temporal_Pole_Mid_R', 'Temporal_Pole_Sup_L', 'Temporal_Pole_Sup_R',
[... 82 more lines not kept]
```

**Agent**

All deposited-map numbers match the paper's tables so far. Before writing the notebook I'm loading the chart guidance and checking which cells the entry tool expects.

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/cbc33744737729bd68e0ecb4dc169d25/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
sed -n 685,745p tools/entry.py; sed -n 1,60p tools/entry.py; cat questions/README.md | head -30; date -u
```

```
"sha256": file_hash(output_dir / r["notebook"])} for r in results]}, indent=1) + "\n")
    return 1 if failed else 0


# --- handover -----------------------------------------------------------------

def strip_conclusions(nb):
    """The notebook without the author's conclusions, for a verifier's first round."""
    kept = []
    for cell in nb.cells:
        text = cell.source.lstrip()
        if cell.cell_type == "markdown" and text.startswith("## Summary"):
            break
        if cell.cell_type == "markdown" and text.startswith("**Result:"):
            continue
        kept.append(cell)
    nb.cells = kept
    return nb


[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "slot\|#2a78\|series-1\|series-2" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -12
mkdir -p entries/uhlmann-2020; cat > entries/uhlmann-2020/uhlmann.py <<'E'
"""Loading and measures for Zenodo record 2621302 (Uhlmann et al. 2020, doi:10.1002/hbm.24958).

Where the parameters come from:

- Column codes: the record's readme.pdf (agency 0 active, 1 passive; hand identity 0 own, 1 other).
- Psychometric fit, ANOVA, voxel threshold (u = 3.185 in the files, 3.19 in the paper), 83 voxels,
  18-neighbour clusters, the 8 mm rule for finding a reported cluster: the claims file
  (claims/uhlmann-2020.yaml, opening comment), which cites the paper's Methods.
- Local maxima: a voxel at least as high as its 18 neighbours. `spaced_maxima` keeps the highest
  three more than 8 mm apart, SPM's default table, which is the layout of the paper's tables
  (standard choice).
- AAL atlas: Tzourio-Mazoyer et al. 2002, as the paper cites, in the "AAL for SPM12" release
  (ROI_MNI_V4). The paper does not state the release (assumption: the SPM12 toolbox version that
  carries the 2002 parcellation).
"""

import gzip
import hashlib
import io
import os
import zipfile

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_name, "1")

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, stats

RECORD = "2621302"  # zenodo:2621302/2621302, DOI 10.5281/zenodo.2621302
URL = f"https://zenodo.org/api/records/{RECORD}/files/{{}}/content"
MD5 = {
    "1_preparatory_session.zip": "0482fe6b41e7742b23eff8904ebf9874",
    "2_fMRI_session.zip": "868822ab798fa0b04e87fa42b853f827",
    "3_questionnaire_data.zip": "f11f42bee37d29fd25fbeeb9bbb3adf3",
}
AAL_COMMIT = "6611840216c2ef5358bf856852357265687a12a5"
AAL_URL = f"https://raw.githubusercontent.com/muschellij2/aal/{AAL_COMMIT}/"

CONDITIONS = ["actSelf", "pasSelf", "actOther", "pasOther"]
CODES = {(0, 0): "actSelf", (1, 0): "pasSelf", (0, 1): "actOther", (1, 1): "pasOther"}
WEIGHTS = {
    "agency": [1, -1, 1, -1],
    "hand identity": [1, 1, -1, -1],
    "agency x hand identity": [1, -1, -1, 1],
    "agency, self": [1, -1, 0, 0],
    "agency, other": [0, 0, 1, -1],
}
NEIGHBOURS = ndimage.generate_binary_structure(3, 2)  # 18-connectivity, SPM's


def read_bytes(url):
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()


def open_zip(key):
    """A zip of the record, read whole into memory, its MD5 checked against the record's."""
    content = read_bytes(URL.format(key))
    found = hashlib.md5(content).hexdigest()
    if found != MD5[key]:
        raise ValueError(f"{key}: MD5 {found}, the record gives {MD5[key]}")
    return zipfile.ZipFile(io.BytesIO(content))


def load():
    """Every table, T map and eigenvariate file of the record, by short name."""
    prep, fmri, quest = (open_zip(k) for k in MD5)
    csv = lambda z, name: pd.read_csv(z.open(name))
    d = {
        "raw_prep": csv(prep, "behavioral_raw_data_preparatory_session.txt"),
        "fits_prep": csv(prep, "PF_thresholds_slopes_preparatory_session.txt").set_index("subjectID"),
        "raw_fmri": csv(fmri, "behavioral_data/behavioral_raw_data_fMRI_session.txt"),
        "fits_fmri": csv(fmri, "behavioral_data/PF_thresholds_slopes_fMRI_session.txt").set_index("subjectID"),
        "questionnaire": csv(quest, "hand_identity_questionnaire.txt").set_index("subjectID"),
        "maps": {}, "eigenvariates": {}, "files": fmri.namelist() + prep.namelist() + quest.namelist(),
    }
    for name in fmri.namelist():
        short = name.split("/")[-1].rsplit(".", 1)[0]
        if name.endswith(".nii"):
            image = nib.Nifti1Image.from_bytes(fmri.read(name))
            d["maps"][short] = {"t": np.asarray(image.dataobj, float), "affine": image.affine,
                                "description": image.header["descrip"].item().decode()}
        elif "/eigenvariates/" in name and name.endswith(".txt"):
            e = csv(fmri, name).set_index("subjectID")
            e.columns = CONDITIONS  # the precuneus file spells the same four columns out
            d["eigenvariates"][short] = e
    return d


# --- behaviour ----------------------------------------------------------------

def effect(table, name):
    """F(1, n - 1), p, partial omega squared and mean contrast of one within-subject effect.

    `table` has one row per participant and the columns CONDITIONS. For a 2 x 2 repeated-measures
    ANOVA each F is the square of the one-sample t of the contrast. Partial omega squared is
    (F - 1) / (F + n), the claims file's formula (n = 23)."""
    w = np.array(WEIGHTS[name], float)
    contrast = table[CONDITIONS].to_numpy(float) @ w
    t, p = stats.ttest_1samp(contrast, 0)
    n = len(contrast)
    scale = 1 if "self" in name or "other" in name else 2
    return {"F": t**2, "p": p, "partial omega2": (t**2 - 1) / (t**2 + n), "mean difference": contrast.mean() / scale}


def anova(table, names=("agency", "hand identity", "agency x hand identity")):
    return pd.DataFrame({n: effect(table, n) for n in names}).T


def sem(x):
    return np.std(x, ddof=1, axis=0) / np.sqrt(len(x))


def fits(table, suffix):
    """The deposited thresholds ('Th') or slopes ('Sl'), one column per condition."""
    out = table[[c + suffix for c in CONDITIONS]].copy()
    out.columns = CONDITIONS
    return out


def counts(raw):
    """Yes answers and valid trials at each delay, for the 23 participants of the final sample."""
    valid = raw[(raw.excludedTrials == 0) & (raw.subjectID != 24)]
    out = {}
    for (s, a, h), g in valid.groupby(["subjectID", "agency", "handIdentity"]):
        n = g.groupby("delay").delayResponse.agg(["sum", "size"])
        out[s, CODES[a, h]] = tuple((float(d), int(k), int(m)) for d, k, m in n.itertuples())
    return out


def fit_one(rows, reading):
    """One Psignifit 4 fit. Reading 'a': both asymptotes free, default priors. 'b': both fixed at 0."""
    import warnings
    import psignifit
    fixed = {"fixed_parameters": {"gamma": 0.0, "lambda": 0.0}} if reading == "b" else {}
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = psignifit.psignifit(np.array(rows, float), experiment_type="yes/no", sigmoid="norm", **fixed)
        threshold = float(r.threshold(0.5, unscaled=True, return_ci=False))
        slope = float(np.ravel(r.slope(threshold))[0])
    e = r.parameter_estimate
    return {"threshold": threshold, "midpoint": e["threshold"], "sd": e["width"] / (2 * stats.norm.ppf(0.95)),
            "slope": slope, "gamma": e["gamma"], "lambda": e["lambda"]}


def refit(tables, jobs=4):
    """Refits of all count tables under both readings; equal tables are fitted once."""
    from joblib import Parallel, delayed
    unique = sorted({(rows, r) for t in tables.values() for rows in t.values() for r in "ab"})
    done = dict(zip(unique, Parallel(jobs)(delayed(fit_one)(*u) for u in unique)))
    rows = [{"session": k, "reading": r, "subjectID": s, "condition": c, **done[x, r]}
            for k, t in tables.items() for (s, c), x in t.items() for r in "ab"]
    return pd.DataFrame(rows), len(unique)


def wide(refits, session, reading, value):
    x = refits[(refits.session == session) & (refits.reading == reading)]
    return x.pivot(index="subjectID", columns="condition", values=value)[CONDITIONS]


# --- maps ---------------------------------------------------------------------

def load_aal(like):
    """AAL labels on the grid of a T map (both grids are 2 mm with voxel centres that coincide)."""
    image = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(AAL_URL + "inst/extdata/ROI_MNI_V4.nii.gz")))
    names = {}
    for line in read_bytes(AAL_URL + "data-raw/ROI_MNI_V4.txt").decode().splitlines():
        if line.strip():
            _, name, code = line.split("\t")
            names[int(code)] = name
    shape = like["t"].shape
    index = np.vstack([np.indices(shape).reshape(3, -1), np.ones(np.prod(shape))])
    q = (np.linalg.inv(image.affine) @ like["affine"] @ index)[:3]
    if not np.allclose(q, np.rint(q)):
        raise ValueError("the grids do not coincide")
    q = np.rint(q).astype(int)
    if (q < 0).any() or (q >= np.array(image.shape)[:, None]).any():
        raise ValueError("the T map reaches outside the atlas")
    codes = np.asarray(image.dataobj)[tuple(q)].reshape(shape)
    label = np.vectorize(lambda v: names.get(int(v), "unlabelled"))(codes)
    return label.astype(object), sorted(names.values())


def mni(map_, ijk):
    return tuple(int(v) for v in np.rint(map_["affine"][:3, :3] @ np.asarray(ijk) + map_["affine"][:3, 3]))


def voxel(map_, xyz):
    return tuple(int(v) for v in np.rint(np.linalg.inv(map_["affine"]) @ np.array([*xyz, 1]))[:3])


def clusters(map_, structure=NEIGHBOURS):
    """Clusters of a thresholded map, largest first: mask, size, local maxima (MNI, T) by falling T."""
    t = np.nan_to_num(map_["t"])
    labels, n = ndimage.label(t > 0, structure)
    peak = (ndimage.maximum_filter(t, footprint=NEIGHBOURS) == t) & (t > 0)
    out = []
    for c in range(1, n + 1):
        mask = labels == c
        maxima = sorted(((mni(map_, i), float(t[tuple(i)])) for i in np.argwhere(mask & peak)), key=lambda m: -m[1])
        out.append({"mask": mask, "size": int(mask.sum()), "maxima": maxima})
    return sorted(out, key=lambda c: -c["size"])


def spaced_maxima(cluster, distance=8, number=3):
    kept = []
    for xyz, t in cluster["maxima"]:
        if all(np.linalg.norm(np.subtract(xyz, k)) > distance for k, _ in kept):
            kept.append((xyz, t))
    return kept[:number]


def find(map_, found, xyz):
    """The cluster that holds the reported peak voxel or has a local maximum within 8 mm of it, with
    the nearest local maximum (MNI, T, distance in mm)."""
    v = voxel(map_, xyz)
    for number, c in enumerate(found):
        near = min(((np.linalg.norm(np.subtract(m, xyz)), m, t) for m, t in c["maxima"]))
        if c["mask"][v] or near[0] <= 8:
            return {"cluster": number, "size": c["size"], "peak": c["maxima"][0][0], "peak T": c["maxima"][0][1],
                    "nearest maximum": near[1], "T": near[2], "distance": near[0]}
    return None
E
cat > $TMPDIR/r.py <<'E'
import sys,time;sys.path.insert(0,sys.argv[1]);import uhlmann as u,pandas as pd,numpy as np
d=u.load();T={'fmri':u.counts(d['raw_fmri']),'prep':u.counts(d['raw_prep'])}
print(len({r for t in T.values() for r in t.values()}))
t0=time.time();R,n=u.refit(T);print(n,time.time()-t0);R.to_pickle(sys.argv[2])
for s in T:
  dt=u.fits(d['fits_'+s],'Th');ds=u.fits(d['fits_'+s],'Sl')
  for r in 'ab':
    x=u.wide(R,s,r,'threshold');y=u.wide(R,s,r,'slope');q=(x-dt).abs()
    print(s,r,'within1ms',(q<1).sum().sum(),'within 5',(q<5).sum().sum(),'max',q.max().max(),'slope 2%',((y/ds-1).abs()<.02).sum().sum());print([(i,c,round(dt.loc[i,c],1),round(x.loc[i,c],1),T[s][i,c]) for i in q.index for c in q if q.loc[i,c]>5][:12])
    for v in('threshold','midpoint','sd','slope'):
        w=u.wide(R,s,r,v);print(v,w.mean().round(2).tolist(),u.anova(w,u.WEIGHTS)[['F','p']].round(3).values.tolist())
E
time uv run -q --with fsspec,aiohttp,requests,pandas,scipy,nibabel,psignifit,joblib python $TMPDIR/r.py entries/uhlmann-2020 $TMPDIR/R.pkl
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
21:  --series-1:       #257de0;   /* categorical slot 1 */
30:    --series-1:       #338ced;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
94
188 225.3269612789154
fmri a within1ms 81 within 5 86 max 68.87573586278927 slope 2% 83
[(2, 'actOther', np.float64(412.0), np.float64(421.3), ((0.0, 1, 4), (83.0, 1, 4), (167.0, 0, 4), (250.0, 0, 4), (334.0, 1, 4), (417.0, 2, 4))), (4, 'pasOther', np.float64(226.1), np.float64(259.5), ((0.0, 1, 4), (83.0, 0, 4), (167.0, 1, 4), (250.0, 2, 4), (334.0, 3, 4), (417.0, 4, 4))), (5, 'actSelf', np.float64(138.3), np.float64(187.1), ((0.0, 1, 4), (83.0, 1, 4), (167.0, 1, 4), (250.0, 4, 4), (334.0, 4, 4), (417.0, 4, 4))), (5, 'pasSelf', np.float64(138.3), np.float64(187.1), ((0.0, 1, 4), (83.0, 1, 4), (167.0, 1, 4), (250.0, 4, 4), (334.0, 4, 4), (417.0, 4, 4))), (6, 'pasSelf', np.float64(213.7), np.float64(185.9), ((0.0, 0, 4), (83.0, 0, 4), (167.0, 1, 4), (250.0, 4, 4), (334.0, 3, 4), (417.0, 4, 4))), (13, 'actSelf', np.float64(193.1), np.float64(124.2), ((0.0, 0, 4), (83.0, 0, 4), (167.0, 4, 4), (250.0, 2, 4), (334.0, 4, 4), (417.0, 3, 4)))]
threshold [222.1, 185.6, 234.92, 183.25] [[19.63, 0.0], [0.27, 0.608], [0.97, 0.335], [6.91, 0.015], [21.595, 0.0]]
midpoint [222.1, 185.6, 234.92, 183.25] [[19.63, 0.0], [0.27, 0.608], [0.97, 0.335], [6.91, 0.015], [21.595, 0.0]]
sd [64.3, 59.21, 77.32, 78.46] [[0.148, 0.70
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p.py <<'E'
import cProfile,pstats,warnings,time,numpy as np,psignifit as ps
warnings.simplefilter('ignore')
y=np.array([[0,1,4],[83,1,4],[167,0,4],[250,0,4],[334,1,4],[417,2,4.]])
for fx in ({}, {'fixed_parameters':{'gamma':0.,'lambda':0.}}):
    p=cProfile.Profile();p.enable();r=ps.psignifit(y,experiment_type='yes/no',sigmoid='norm',**fx);p.disable()
    pstats.Stats(p).sort_stats('cumtime').print_stats(14)
    print(r.parameter_estimate)
E
cat > q.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import uhlmann as u,pandas as pd,numpy as np
from scipy.stats import norm
R=pd.read_pickle(sys.argv[2]);d=u.load();z=norm.ppf((.5-R.gamma)/(1-R.gamma-R['lambda']));R['threshold']=R.midpoint+R.sd*z;R['slope']=(1-R.gamma-R['lambda'])*norm.pdf(z)/R.sd
for s in('fmri','prep'):
    dt=u.fits(d['fits_'+s],'Th');ds=u.fits(d['fits_'+s],'Sl');X={r:(u.wide(R,s,r,'threshold')-dt).abs() for r in'ab'};Y={r:(u.wide(R,s,r,'slope')/ds-1).abs() for r in'ab'}
    m=pd.concat(X).groupby(level=1).min()
    print(s,{r:((X[r]<2).sum().sum(),((X[r]<2)&(Y[r]<.03)).sum().sum(),X[r].max().max()) for r in X},'either',(((X['a']<2)&(Y['a']<.03))|((X['b']<2)&(Y['b']<.03))).sum().sum(),m.max().max())
    for r in'ab':
        for v in('threshold','sd','slope'):
            w=u.wide(R,s,r,v);print(r,v,w.mean().round(4).tolist(),w[['actSelf','actOther']].mean(axis=1).mean(),w[['pasSelf','pasOther']].mean(axis=1).mean(),u.anova(w,u.WEIGHTS)[['F','p']].round(3).values.tolist())
E
uv run -q --with fsspec,aiohttp,requests,pandas,scipy,nibabel python q.py $OLDPWD/entries/uhlmann-2020 R.pkl & OMP_NUM_THREADS=1 uv run -q --with psignifit python p.py | cut -c1-120; wait
```

```
fmri {'a': (np.int64(87), np.int64(84), np.float64(60.97272696925913)), 'b': (np.int64(86), np.int64(86), np.float64(31.610952726236235))} either 89 1.3796198585842774
a threshold [222.1432, 185.4096, 234.8475, 182.7198] 228.49538454888744 184.06472974728806 [[19.979, 0.0], [0.255, 0.618], [1.039, 0.319], [7.097, 0.014], [22.365, 0.0]]
a sd [64.2964, 59.2117, 77.317, 78.4557] 70.80669468371563 68.83368127415268 [[0.148, 0.704], [3.233, 0.086], [0.543, 0.469], [1.187, 0.288], [0.02, 0.89]]
a slope [0.0068, 0.0075, 0.0062, 0.0062] 0.006487551916654717 0.006850122020641024 [[0.939, 0.343], [3.915, 0.061], [0.794, 0.383], [2.089, 0.162], [0.025, 0.876]]
b threshold [222.9103, 184.6298, 237.6985, 180.5694] 230.30438324028054 182.5995825084695 [[24.059, 0.0], [0.284, 0.599], [1.704, 0.205], [8.251, 0.009], [28.172, 0.0]]
b sd [71.3134, 69.3876, 88.8011, 87.1218] 80.0572583778869 78.2547391233574 [[0.096, 0.759], [4.391, 0.048], [0.001, 0.979], [0.086, 0.772], [0.043, 0.838]]
b slope [0.0064, 0.0067, 0.0057, 0.0059] 0.006063141798983686 0.0063299133541394 [[0.504, 0.485], [4.012, 0.058], [0.004, 0.95], [0.314, 0.581], [0.272, 0.607]]
prep {'a': (np.int64(90), np.int64(90), np.float64(8.720704710797293)), 'b': (np.int64(90), np.int64(90), np.float64(54.09370352514904))} either 90 8.720704710797293
a threshold [202.0421, 171.8444, 200.7962, 196.3045] 201.4191502007804 184.0744415484358 [[1.746, 0.2], [0.736, 0.4], [1.874, 0.185], [4.394, 0.048], [0.064, 0.802]]
a sd [59.6491, 62.8726, 77.2394, 66.5564] 68.44425865854745 64.71447327335936 [[0.389, 0.539], [3.082, 0.093], [1.39, 0.251], [0.237, 0.631], [1.175, 0.29]]
a slope [0.0073, 0.0071, 0.0061, 0.007] 0.006666328418921169 0.007061080006399692 [[0.821, 0.375], [2.242, 0.149], [1.762, 0.198], [0.095, 0.761], [1.925, 0.179]]
b threshold [202.061, 174.163, 200.7025, 196.3714] 201.38173432202004 185.2671778575668 [[1.518, 0.231], [0.602, 0.446], [1.612, 0.217], [3.87, 0.062], [0.06, 0.809]]
b sd [59.6243, 66.4139, 77.048, 66.4
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,68p /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md
cat > $TMPDIR/patch.py <<'E'
p='entries/uhlmann-2020/uhlmann.py';s=open(p).read()
a=s.index("        threshold = float(r.threshold(0.5");b=s.index("def refit(")
s=s[:a]+'''    e = r.parameter_estimate
    mid, sd = e["threshold"], e["width"] / (2 * stats.norm.ppf(0.95))  # the width is 5% to 95% of the sigmoid
    # The delay at which the whole function, asymptotes included, is .50, and its derivative there.
    span = 1 - e["gamma"] - e["lambda"]
    z = stats.norm.ppf((0.5 - e["gamma"]) / span)
    return {"threshold": mid + sd * z, "midpoint": mid, "sd": sd, "slope": span * stats.norm.pdf(z) / sd,
            "gamma": e["gamma"], "lambda": e["lambda"]}


'''+s[b:]
s=s.replace('''def counts(raw):
    """Yes answers and valid trials at each delay, for the 23 participants of the final sample."""
    valid = raw[(raw.excludedTrials == 0) & (raw.subjectID != 24)]
''','''def counts(raw, keep_excluded=False):
    """Yes answers and valid trials at each delay, for the 23 participants of the final sample."""
    valid = raw[((raw.excludedTrials == 0) | keep_excluded) & (raw.subjectID != 24)]
''')
s+='''

# --- the paper's printed tables, for comparison only -----------------------------

# Contrast | region as printed | hemisphere | x y z | T | voxels (on the first row of a cluster).
# Table 1, Table 2 and Supplementary Table 2. Self > Other is left out: its map is not deposited.
REPORTED = """
passive-active|Precuneus|R|18 -48 42|6.79|29552
passive-active|Superior frontal gyrus|L|-8 34 44|6.57|
passive-active|Superior parietal lobule|R|18 -46 58|6.41|
passive-active|Superior temporal gyrus|R|44 -16 -6|5.51|321
passive-active|Superior temporal gyrus|R|52 0 -8|4.12|
passive-active|Cerebellum lobule VIII|R|20 -58 -50|4.07|124
passive-active|Postcentral gyrus|R|62 -8 22|3.78|178
passive-active|Postcentral gyrus|R|62 -10 32|3.65|
passive-active|Postcentral gyrus|R|54 -10 36|3.52|
other-self|Hippocampus|L|-14 -6 -18|4.40|140
other-self|Middle temporal gyrus|R|64 -42 -2|3.98|179
other-self|Middle temporal gyrus|R|70 -32 -4|3.95|
other-self|Middle temporal gyrus|L|-56 -46 -10|3.73|87
other-self|Middle temporal gyrus|L|-62 -38 -4|3.51|
other-self|Inferior temporal gyrus|L|-52 -54 -14|3.43|
interaction_agency_x_hand_identity|Middle frontal gyrus|L|-46 24 44|4.71|243
interaction_agency_x_hand_identity|Middle frontal gyrus|L|-34 22 50|3.71|
interaction_agency_x_hand_identity|Middle frontal gyrus|L|-38 18 44|3.60|
interaction_agency_x_hand_identity|Superior frontal gyrus|L|-12 26 60|4.38|269
interaction_agency_x_hand_identity|Superior frontal gyrus|L|-14 42 48|4.03|
interaction_agency_x_hand_identity|Superior frontal gyrus|L|-8 34 42|3.49|
interaction_agency_x_hand_identity|Middle temporal gyrus|R|64 -20 -18|4.17|89
interaction_agency_x_hand_identity|Middle temporal gyrus|R|64 -10 -20|3.56|
interaction_agency_x_hand_identity|Superior temporal gyrus|R|64 -4 -10|3.34|
interaction_agency_x_hand_identity|Superior frontal gyrus|R|10 30 62|3.98|106
interaction_agency_x_hand_identity|Superior frontal gyrus|R|18 26 62|3.85|
interaction_agency_x_hand_identity|Superior frontal gyrus|R|14 36 58|3.49|
interaction_agency_x_hand_identity|Angular gyrus|L|-42 -68 50|3.95|367
interaction_agency_x_hand_identity|Angular gyrus|L|-44 -60 34|3.67|
interaction_agency_x_hand_identity|Angular gyrus|L|-50 -70 34|3.48|
interaction_agency_x_hand_identity|Angular gyrus|R|58 -62 30|3.82|173
interaction_agency_x_hand_identity|Angular gyrus|R|52 -64 42|3.77|
interaction_agency_x_hand_identity|Inferior parietal lobule|R|62 -50 38|3.68|
interaction_agency_x_hand_identity|Precuneus|L|-2 -56 34|3.75|155
interaction_agency_x_hand_identity|Precuneus|L|0 -64 42|3.60|
interaction_agency_x_hand_identity|Precuneus|R|8 -54 36|3.43|
interaction_agency_x_hand_identity|Medial frontal gyrus|R|4 54 -14|3.71|98
act-baseline|Middle occipital gyrus|L|-22 -98 10|13.42|17699
act-baseline|Middle occipital gyrus|L|-44 -76 -2|13.41|
act-baseline|Superior occipital gyrus|L|-12 -96 4|13.24|
act-baseline|Postcentral gyrus|L|-54 -22 50|13.25|5641
act-baseline|Precentral gyrus|L|-42 -22 64|12.77|
act-baseline|Precentral gyrus|L|-28 -22 74|11.64|
act-baseline|Precentral gyrus|R|48 8 30|7.93|1942
act-baseline|Inferior frontal gyrus|R|50 10 18|6.61|
act-baseline|Middle frontal gyrus|R|44 -2 56|5.92|
act-baseline|Thalamus|L|-20 -28 -2|7.64|924
act-baseline|Thalamus|R|20 -28 0|6.42|
act-baseline|Thalamus|L|-6 -20 -10|4.40|
act-baseline|Insula|L|-40 -2 12|6.83|271
act-baseline|Rolandic operculum|R|48 -22 20|6.36|1443
act-baseline|Postcentral gyrus|R|48 -22 20|6.28|
act-baseline|Inferior parietal lobule|R|34 -44 48|5.08|
act-baseline|Precentral gyrus|L|-60 8 26|4.93|192
act-baseline|Precentral gyrus|L|-52 2 46|4.42|
act-baseline|Precentral gyrus|L|-58 8 34|4.17|
act-baseline|Insula|L|-34 16 6|4.25|112
act-baseline|Insula|L|-28 26 0|3.83|
pas-baseline|Postcentral gyrus|L|-52 -22 52|15.81|11493
pas-baseline|Postcentral gyrus|L|-46 -26 60|15.66|
pas-baseline|Precentral gyrus|L|-40 -12 62|12.95|
pas-baseline|Middle temporal gyrus|R|46 -70 -2|14.99|20814
pas-baseline|Middle occipital gyrus|L|-48 -72 2|14.67|
pas-baseline|Calcarine sulcus|L|-10 -92 0|14.02|
pas-baseline|Superior temporal gyrus|R|60 -32 22|9.17|7209
pas-baseline|Rolandic operculum|R|46 -26 22|8.83|
pas-baseline|Inferior frontal gyrus|R|50 8 28|8.57|
pas-baseline|Thalamus|L|-14 -20 6|7.71|898
pas-baseline|Thalamus|L|-18 -28 0|7.49|
pas-baseline|Pallidum|L|-22 -8 4|4.22|
pas-baseline|Insula|R|34 24 4|6.87|405
pas-baseline|Thalamus|R|18 -28 2|5.97|373
pas-baseline|Thalamus|R|12 -18 6|5.15|
"""

# The AAL names that a printed region name can stand for.
PRINTED_TO_AAL = {
    "Precuneus": ["Precuneus"], "Superior frontal gyrus": ["Frontal_Sup", "Frontal_Sup_Medial"],
    "Superior parietal lobule": ["Parietal_Sup"], "Superior temporal gyrus": ["Temporal_Sup"],
    "Cerebellum lobule VIII": ["Cerebelum_8"], "Postcentral gyrus": ["Postcentral"], "Hippocampus": ["Hippocampus"],
    "Middle temporal gyrus": ["Temporal_Mid"], "Inferior temporal gyrus": ["Temporal_Inf"],
    "Middle frontal gyrus": ["Frontal_Mid"], "Angular gyrus": ["Angular"], "Inferior parietal lobule": ["Parietal_Inf"],
    "Medial frontal gyrus": ["Frontal_Med_Orb", "Frontal_Sup_Medial"], "Middle occipital gyrus": ["Occipital_Mid"],
    "Superior occipital gyrus": ["Occipital_Sup"], "Precentral gyrus": ["Precentral"],
    "Inferior frontal gyrus": ["Frontal_Inf_Oper", "Frontal_Inf_Tri", "Frontal_Inf_Orb"], "Thalamus": ["Thalamus"],
    "Insula": ["Insula"], "Rolandic operculum": ["Rolandic_Oper"], "Calcarine sulcus": ["Calcarine"],
    "Pallidum": ["Pallidum"],
}


def reported():
    rows = []
    for line in REPORTED.strip().splitlines():
        contrast, region, side, xyz, t, size = line.split("|")
        rows.append({"contrast": contrast, "region": region, "side": side, "xyz": tuple(int(v) for v in xyz.split()),
                     "T": float(t), "voxels": int(size) if size else None})
    return pd.DataFrame(rows)
'''
open(p,'w').write(s)
E
python3 $TMPDIR/patch.py
cat > entries/uhlmann-2020/requirements.in <<'E'
aiohttp
fsspec
joblib
matplotlib
nibabel
numpy
pandas
psignifit
requests
scipy
E
cat > entries/uhlmann-2020/entry.yaml <<'E'
schema_version: 1
name: uhlmann-2020
type: reproduction
title: Agency and the identity of a seen hand, behaviour and fMRI (Uhlmann et al. 2020)
description: Tests the findings of Uhlmann et al. (2020) on Zenodo record 2621302, which holds the delay
  detection answers of 24 participants, their psychometric thresholds and slopes, a questionnaire, five
  thresholded group T maps and the eigenvariates of the interaction clusters. It repeats the ANOVAs and
  t-tests, refits the psychometric functions as a check, and compares the clusters of the deposited maps
  with the paper's tables. The images behind the maps are not in the record, so the group model is not rerun.
license: Apache-2.0
notebooks:
- path: reproduce_uhlmann_2020.ipynb
  title: Reproducing Uhlmann et al. (2020) from Zenodo record 2621302
  runtime_minutes: 6
helpers:
- uhlmann.py
related:
- id: zenodo:2621302/2621302
  relation: uses_data
- id: doi:10.1002/hbm.24958
  relation: reproduces
E
python tools/entry.py lock entries/uhlmann-2020 2>&1 | tail -3
```

```
dark surface, not a separate palette:

| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |

This order passes every hard gate in both modes on the default *adjacent*
pairlist (stacks, bars, lines): worst adjacent CVD Delta E 11.8 light / 10.1 dark
(OKLab ×100, >=8 target), worst adjacent normal-vision Delta E 20.5 light / 21.1
dark (>=15 floor). Under `--pairs all` (scatter, bubble, choropleth, small
multiples) the full eight cannot clear the floors - with all 28 pairs in
play no ordering can (the pairlist no longer depends on order), and
wrote uhlmann-2020/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import nbformat as nf, yaml, sys
C=yaml.safe_load(open('claims/uhlmann-2020.yaml'));cl={c['id']:c for c in C['claims']}
nb=nf.v4.new_notebook();cells=nb.cells
nb.metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}}
def md(t): cells.append(nf.v4.new_markdown_cell(t.strip()))
def code(t,*tags):
    c=nf.v4.new_code_cell(t.strip()); 
    if tags:c.metadata['tags']=list(tags)
    cells.append(c)
def claim(*ids):
    md('\n\n'.join(f"### {i}\n\n> {cl[i]['statement'].strip()}\n\nSource: {cl[i]['source'].strip()}." for i in ids))
BL={'table1-active-over-passive-none','table1-self-over-other'}
status='\n'.join(f"| {i} | {'blocked: data missing' if i in BL else 'tested'} |" for i in cl)
md(f"""
# Reproducing Uhlmann et al. (2020) from Zenodo record 2621302

**Paper.** Uhlmann L, Pazen M, van Kemenade BM, Steinsträter O, Harris LR, Kircher T, Straube B (2020).
Seeing your own or someone else's hand moving in accordance with your action: The neural interaction of
agency and hand identity. *Human Brain Mapping*. [doi:10.1002/hbm.24958](https://doi.org/10.1002/hbm.24958).
The claims file was written from the published open-access article (PMC7268012) and its supplement.

**Dataset.** [Zenodo 2621302](https://zenodo.org/records/2621302), DOI 10.5281/zenodo.2621302. This is the
record the paper cites, and the only version of the deposit. Files read, with the MD5 the record gives:

| File | MD5 |
|---|---|
| 1_preparatory_session.zip | 0482fe6b41e7742b23eff8904ebf9874 |
| 2_fMRI_session.zip | 868822ab798fa0b04e87fa42b853f827 |
| 3_questionnaire_data.zip | f11f42bee37d29fd25fbeeb9bbb3adf3 |

`readme.pdf` (MD5 e8ce4d2e33df792ff3960dac701a51fe) was read for the column definitions. The video,
`4_video_demonstration.zip`, is not used.

**What the maps are.** The record holds five group T maps, already thresholded by the authors, and no
image of any participant. The map claims below therefore compare the authors' own statistical maps with
the tables of the paper. They do not rerun the preprocessing or the group model, so an agreement shows that
the deposited maps are the ones reported, not that the images lead to them.

**Outside input.** The AAL atlas (Tzourio-Mazoyer et al. 2002, which the paper cites), in the "AAL for
SPM12" release, from the repository `muschellij2/aal` at commit 6611840.

No random numbers are drawn in this notebook.

| Claim | Status |
|---|---|
{status}
""")
code("""
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import uhlmann as u

pd.set_option("display.width", 180)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)

started = time.time()
data = u.load()
print(f"read record {u.RECORD} in {time.time() - started:.0f} s; MD5 of each zip matches the record's")
""")
md("## Data check")
code("""
for name in ("raw_fmri", "raw_prep"):
    raw = data[name]
    print(f"== {name}: {len(raw)} trials, {raw.subjectID.nunique()} participants, "
          f"trials per participant {sorted(raw.groupby('subjectID').size().unique())}")
    print("delays (ms):", sorted(raw.delay.unique()))
    cell = raw.groupby(["subjectID", "agency", "handIdentity", "delay"]).size()
    print("trials per participant, condition and delay:", sorted(cell.unique()))
    print("missing values:", raw.isna().sum()[lambda x: x > 0].to_dict())
    print("excluded trials per participant:", raw.groupby("subjectID").excludedTrials.sum()[lambda x: x > 0].to_dict())
    final = raw[raw.subjectID != 24]
    print(f"excluded among the 23: {final.excludedTrials.sum()} of {len(final)} "
          f"({100 * final.excludedTrials.mean():.2f}%; the paper gives 0.8%)")
    s24 = raw[raw.subjectID == 24].groupby(["agency", "handIdentity"]).delayResponse.mean()
    print("participant 24, share of yes answers:", {u.CODES[k]: round(v, 3) for k, v in s24.items()})
    # A participant deposited twice would show the same answers in the same trial order.
    strings = final.groupby("subjectID")[["delay", "agency", "handIdentity", "delayResponse"]].apply(
        lambda g: g.to_csv(index=False))
    print("participants with identical trial sequences and answers:", int(strings.duplicated().sum()))
    blocks = raw.groupby(["subjectID"] + (["runNr"] if "runNr" in raw else [])).agency.apply(
        lambda a: int((np.diff(a) != 0).sum()))
    print("changes of agency within a run (one active and one passive block gives 1):", sorted(blocks.unique()), "\\n")
print("movement duration, s:", data["raw_fmri"].movementDuration.describe().round(3).to_dict())
for name in ("fits_fmri", "fits_prep"):
    t, s = u.fits(data[name], "Th"), u.fits(data[name], "Sl")
    print(f"{name}: {len(t)} participants; thresholds {t.min().min():.1f} to {t.max().max():.1f} ms, "
          f"{int((t > 417).sum().sum())} above the longest delay (417), {int((t < 0).sum().sum())} below 0; "
          f"slopes {s.min().min():.5f} to {s.max().max():.5f}; missing {int(t.isna().sum().sum() + s.isna().sum().sum())}")
q = data["questionnaire"]
print("questionnaire:", len(q), "participants; range of answers", q.min().min(), "to", q.max().max())
print("eigenvariate files:", {k: v.shape for k, v in data["eigenvariates"].items()})
""","sanity")
code("""
for name, m in data["maps"].items():
    t = m["t"]
    inside = ~np.isnan(t)
    print(f"{name}: {t.shape}, voxel size {np.abs(np.diag(m['affine'])[:3])} mm, header '{m['description']}', "
          f"{inside.sum()} voxels with a value, T {np.nanmin(t):.4f} to {np.nanmax(t):.4f}")
print("\\none-sided p = .001 is T =", {df: round(stats.t.isf(0.001, df), 4) for df in (88, 66)}, "for 88 and 66 degrees of freedom")
print("\\nClusters under each definition of a neighbour (6, 18 or 26):")
for name, m in data["maps"].items():
    sizes = [[c["size"] for c in u.clusters(m, u.ndimage.generate_binary_structure(3, k))] for k in (1, 2, 3)]
    print(f"  {name}: {[len(s) for s in sizes]}; sizes with 18 neighbours {sizes[1]}")
""","sanity")
md("""
The design matches the paper: 24 participants, 2 runs of 48 trials in the fMRI session and 1 in the
preparatory one, four or two trials per condition and delay. Participant 24 gave no yes answer in the active
self condition and has no fits, as the paper says. The files give the fourth non-zero delay as 334 ms, where
the paper prints 333 (20 frames at 60 Hz are 333.3 ms).

The maps say in their headers that they are thresholded at T = 3.185 with 83 voxels. That T is p = .001 for
88 degrees of freedom, which is a group model without a subject factor (reading (a) of GROUP MAPS), and not
for 66 (reading (b), T = 3.218). With 18 neighbours, SPM's definition, every cluster has at least 83 voxels.
Reading (b) cannot be run, as it needs the participants' images.
""")
code("""
label, regions = u.load_aal(data["maps"]["passive-active"])
found = {name: u.clusters(m) for name, m in data["maps"].items()}
table = u.reported()
rows = []
for r in table.itertuples():
    m, hit = data["maps"][r.contrast], u.find(data["maps"][r.contrast], found[r.contrast], r.xyz)
    spaced = [(x, round(t, 2)) for c in found[r.contrast] for x, t in u.spaced_maxima(c)]
    at = label[u.voxel(m, r.xyz)]
    rows.append({"contrast": r.contrast[:14], "printed": f"{r.region} {r.side}", "xyz": r.xyz, "T printed": r.T,
                 "T in map": round(float(m["t"][u.voxel(m, r.xyz)]), 2), "voxels printed": r.voxels,
                 "voxels in map": hit["size"], "listed maximum": (r.xyz, r.T) in spaced, "AAL": at,
                 "AAL agrees": at in [f"{a}_{r.side}" for a in u.PRINTED_TO_AAL[r.region]]})
rows = pd.DataFrame(rows)
print(rows.to_string(index=False))
sized = rows["voxels printed"].notna()
print(f"\\nrows: {len(rows)}; T at the printed voxel equals the printed T: {(rows['T in map'] == rows['T printed']).sum()}")
print(f"cluster sizes printed: {sized.sum()}; equal in the map: {(rows['voxels printed'] == rows['voxels in map'])[sized].sum()}")
print(f"rows that are one of the three highest maxima more than 8 mm apart: {rows['listed maximum'].sum()}")
print(f"rows where the atlas gives the printed region and side: {rows['AAL agrees'].sum()}; others:")
print(rows[~rows["AAL agrees"]][["contrast", "printed", "xyz", "AAL"]].to_string(index=False))
""","sanity")
md("""
This compares every row of Table 1, Table 2 and Supplementary Table 2 for which a map is deposited. It also
checks that the maps and the atlas share a space: the atlas gives the printed region at nearly every
printed peak, and the exceptions are voxels it leaves without a label.
""")
md("## Findings about the files")
md("""### The maps are thresholded, and those of two reported contrasts are missing

All values below the threshold are blank, so the reverse contrasts (active over passive, self over other) cannot
be read from the deposited maps, and no participant's contrast image is in the record.""")
code("""
import io, re
images = [f for f in data["files"] if f.endswith(".nii")]
print("images in the record:", *images, sep="\\n  ")
for name, m in data["maps"].items():
    t = m["t"]
    print(f"{name}: smallest value {np.nanmin(t):.3f}, negative values {int((t < 0).sum())}, blank voxels {int(np.isnan(t).sum())} of {t.size}")
""".replace("import io, re\n",""),"finding-thresholded-maps")
md("""### The medial frontal eigenvariate file is named for the left side

The paper's Table 2 puts this cluster's peak in the right hemisphere. The interaction map has one medial frontal cluster.""")
code("""
print([f for f in data["files"] if "MedFG" in f])
for c in found["interaction_agency_x_hand_identity"]:
    xyz, t = c["maxima"][0]
    if label[u.voxel(data["maps"]["other-self"], xyz)].startswith("Frontal_Med"):
        x = np.array([u.mni(data["maps"]["other-self"], i)[0] for i in np.argwhere(c["mask"])])
        print(f"peak {xyz}, T {t:.2f}, {c['size']} voxels; right (x > 0) {int((x > 0).sum())}, "
              f"left (x < 0) {int((x < 0).sum())}, midline {int((x == 0).sum())}")
""","finding-medfg-side")
md("## Refits of the psychometric functions")
md("""
The record gives the paper's own thresholds and slopes, and the claims file says the ANOVAs are run on them, with
refits as a check. The refits use Psignifit 4 in Python on the raw answers, under the two readings the claims
file names: (a) both asymptotes free with default priors, (b) both fixed at 0. The threshold is the delay at
which the whole fitted function is .50; "midpoint" is the middle of its sigmoid, the variant the claims file asks for.
""")
code("""
started = time.time()
tables = {"fmri": u.counts(data["raw_fmri"]), "prep": u.counts(data["raw_prep"])}
refits, n_unique = u.refit(tables)
print(f"{len(refits)} fits ({n_unique} distinct) in {time.time() - started:.0f} s; "
      f"without a threshold: {int(refits.threshold.isna().sum())}")
for session in tables:
    th, sl = u.fits(data["fits_" + session], "Th"), u.fits(data["fits_" + session], "Sl")
    off = {r: (u.wide(refits, session, r, "threshold") - th).abs() for r in "ab"}
    rel = {r: (u.wide(refits, session, r, "slope") / sl - 1).abs() for r in "ab"}
    sd_rel = {r: (u.wide(refits, session, r, "sd") / sl - 1).abs() for r in "ab"}
    best = np.minimum(off["a"], off["b"])
    print(f"\\n{session}: {th.size} deposited thresholds")
    for r in "ab":
        print(f"  reading ({r}): within 2 ms {int((off[r] < 2).sum().sum())}, largest difference {off[r].max().max():.1f} ms; "
              f"derivative at the threshold within 3% of the deposited slope {int((rel[r] < 0.03).sum().sum())}; "
              f"standard deviation within 3% of it {int((sd_rel[r] < 0.03).sum().sum())}")
    print(f"  under the nearer reading: largest difference {best.max().max():.1f} ms")
    for (s, c), v in best.stack().items():
        if (off["a"].loc[s, c] > 2) != (off["b"].loc[s, c] > 2) or v > 2:
            print(f"    participant {s} {c}: deposited {th.loc[s, c]:.1f}, (a) {th.loc[s, c] and u.wide(refits, session, 'a', 'threshold').loc[s, c]:.1f}, "
                  f"(b) {u.wide(refits, session, 'b', 'threshold').loc[s, c]:.1f}; yes answers {[k for _, k, _ in tables[session][s, c]]} "
                  f"of {[n for _, _, n in tables[session][s, c]]}")
""".replace("{th.loc[s, c] and u.wide","{u.wide"),"refits")
md("""
The deposited slopes are the derivative of the fitted function at the threshold (per ms), as the readme says
("slope of the psychometric function at the 50% detection threshold"), and not its standard deviation, as the
Methods say ("slopes (standard deviations)"). The slope claims are tested on both.

Neither reading alone gives all the deposited fits. In the fMRI session each of them agrees with one reading or the other,
and the fits where the two part have answers that do not rise steadily with delay. The options the authors used cannot be told from this.
""")
md("### One deposited preparatory fit counts a trial that is marked as excluded")
code("""
raw = data["raw_prep"]
print(raw[(raw.subjectID != 24) & (raw.excludedTrials == 1)].to_string(index=False))
with_excluded = u.counts(raw, keep_excluded=True)
key = (4, "pasOther")
for name, t in (("without the excluded trial", tables["prep"][key]), ("with it, as a no answer", with_excluded[key])):
    f = {r: u.fit_one(t, r) for r in "ab"}
    print(f"{name}: yes {[k for _, k, _ in t]} of {[n for _, _, n in t]}; threshold (a) {f['a']['threshold']:.2f}, (b) {f['b']['threshold']:.2f}")
print("deposited:", round(data["fits_prep"].loc[4, "pasOtherTh"], 2))
""","finding-excluded-trial-fitted")
md("## Behaviour in the fMRI session")
code("""
def describe(table):
    active, passive = table[["actSelf", "actOther"]].mean(axis=1), table[["pasSelf", "pasOther"]].mean(axis=1)
    out = {c: table[c] for c in u.CONDITIONS} | {"active": active, "passive": passive}
    return pd.DataFrame({k: {"mean": v.mean(), "SEM": u.sem(v)} for k, v in out.items()})

ALL = list(u.WEIGHTS)
thresholds = u.fits(data["fits_fmri"], "Th")
print("Deposited thresholds, ms"); print(describe(thresholds).round(2).to_string())
print(u.anova(thresholds, ALL).round(4).to_string())
diff = {h: thresholds["act" + h] - thresholds["pas" + h] for h in ("Self", "Other")}
print("participants with a higher active threshold:", {h: f"{int((d > 0).sum())} of {len(d)}" for h, d in diff.items()})
print("interaction (active minus passive, self minus other):", round((diff["Self"] - diff["Other"]).mean(), 2), "ms")
""","claim:fig3b-threshold-agency","claim:fig3b-threshold-agency-self","claim:fig3b-threshold-agency-other","claim:threshold-no-hand-identity-effect","claim:threshold-no-interaction")
code("""
for r in "ab":
    for value in ("threshold", "midpoint"):
        t = u.wide(refits, "fmri", r, value)
        print(f"Refit, reading ({r}), {value}, ms"); print(describe(t).round(1).to_string())
        print(u.anova(t, ALL).round(4).to_string(), "\\n")
inside = thresholds[(thresholds <= 417).all(axis=1)]
print(f"Deposited thresholds, only the {len(inside)} participants with every threshold inside the tested delays")
print(describe(inside).round(1).to_string()); print(u.anova(inside, ALL).round(4).to_string())
""")
code("""
BLUE, ORANGE, INK = "#257de0", "#f47230", "#444444"
fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
for ax, (title, t) in zip(axes, (("fMRI session", thresholds), ("Preparatory session", u.fits(data["fits_prep"], "Th")))):
    for pair, (a, p) in enumerate((("actSelf", "pasSelf"), ("actOther", "pasOther"))):
        x = np.array([0, 1]) + 2.5 * pair
        ax.plot(x, t[[a, p]].T, color="#c9c9c9", lw=0.8, zorder=1)
        for xi, c, col, lab in ((x[0], a, BLUE, "active"), (x[1], p, ORANGE, "passive")):
            ax.errorbar(xi, t[c].mean(), u.sem(t[c]), fmt="o", ms=9, color=col, lw=2, label=lab if pair == 0 else None, zorder=3)
            ax.annotate(f"{t[c].mean():.0f}", (xi, t[c].mean()), xytext=(8, 6), textcoords="offset points", color=INK, zorder=4)
    ax.set_xticks([0.5, 3], ["own hand", "other hand"]); ax.set_title(title, fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    print(f"{title}: plotted range {t.min().min():.1f} to {t.max().max():.1f} ms")
axes[0].set_ylabel("detection threshold (ms)"); axes[0].legend(frameon=False, fontsize=9)
fig.suptitle("Deposited thresholds: mean and SEM; one grey line per participant", fontsize=10)
plt.tight_layout(); plt.show()
""")
claim('fig3b-threshold-agency')
md("""**Result: reproduced.** On the deposited thresholds the active mean is 228.8 ms and the passive mean 183.1 ms, F(1, 22) = 20.762,
p = .0002, all as printed. The refits from the raw answers also give the effect, F = 19.98 under reading (a) and 24.06 under
(b); the last is outside the 10% tolerance on F, the means are inside theirs.""")
claim('fig3b-threshold-agency-self')
md("""**Result: reproduced.** Active self 222.9 ms, passive self 184.6 ms, F(1, 22) = 7.524, p = .012. The refits give F = 7.10 (a) and 8.25 (b), both with p < .05.""")
claim('fig3b-threshold-agency-other')
md("""**Result: reproduced.** Active other 234.7 ms, passive other 181.6 ms, F(1, 22) = 23.599, p < .001. The refits give F = 22.37 (a) and 28.17 (b).""")
claim('threshold-no-hand-identity-effect')
md("""**Result: reproduced.** The main effect of hand identity is not significant: F(1, 22) = 0.185, p = .671. The refits agree (p = .618 and .599).""")
claim('threshold-no-interaction')
md("""**Result: reproduced.** The interaction is not significant: F(1, 22) = 0.986, p = .332, and the effect of agency is 14.9 ms smaller for the own
hand than for the other hand. The refits agree (p = .319 and .205).""")
claim('slope-no-effects')
code("""
def slope_tables(session):
    deposited = u.fits(data["fits_" + session], "Sl")
    yield "deposited slopes (derivative at the threshold, per ms)", deposited
    yield "deposited slopes as standard deviations, 1 / (slope x sqrt(2 pi)), exact only with both asymptotes at 0, ms", 1 / (deposited * np.sqrt(2 * np.pi))
    for r in "ab":
        yield f"refit, reading ({r}), standard deviation, ms", u.wide(refits, session, r, "sd")
        yield f"refit, reading ({r}), derivative at the threshold, per ms", u.wide(refits, session, r, "slope")

for name, t in slope_tables("fmri"):
    print(name); print("  means:", {c: float(f"{v:.4g}") for c, v in t.mean().items()})
    print(u.anova(t).round(4).to_string(), "\\n")
""","claim:slope-no-effects")
md("""**Result: reproduced.** On the deposited slopes, F(1, 22) = 0.744 for agency, 2.541 for hand identity and 1.036 for the interaction (p = .398, .125 and .320),
as printed. Converted to standard deviations they give p = .724, .134 and .217. The result is not stable to the fit for hand
identity: the standard deviations of the refits give p = .086 under reading (a) and p = .048 under reading (b).""")
claim('movement-duration-no-difference')
code("""
raw = data["raw_fmri"]
print("columns of the preparatory file:", list(data["raw_prep"].columns))
final = raw[raw.subjectID != 24]
print("trials of the 23 without a logged duration:", int(final.movementDuration.isna().sum()), "of", len(final),
      final.groupby("agency").movementDuration.apply(lambda x: int(x.isna().sum())).rename({0: "active", 1: "passive"}).to_dict())
for name, x in (("valid trials of the 23", final[final.excludedTrials == 0]), ("every logged duration of the 23", final)):
    m = 1000 * x.groupby(["subjectID", "agency"]).movementDuration.mean().unstack()
    d = m[0] - m[1]
    t = stats.ttest_rel(m[0], m[1])
    print(f"{name}: active {m[0].mean():.0f} ms (SEM {u.sem(m[0]):.0f}), passive {m[1].mean():.0f} ms (SEM {u.sem(m[1]):.0f}), "
          f"t({len(m) - 1}) = {t.statistic:.3f}, p = {t.pvalue:.3f}, d = {d.mean() / d.std(ddof=1):.3f}, "
          f"active longer in {int((d > 0).sum())}")
""","claim:movement-duration-no-difference")
md("""**Result: reproduced.** Durations are deposited for the fMRI session only, reading (b). Active 1,229 ms and passive 1,240 ms on valid trials, t(22) = -0.230, p = .820.
With every logged duration, the excluded trials included, the values are the printed ones: 1,228 and 1,239 ms, t = -0.214, p = .833.""")
md("## Questionnaire")
claim('ownership-rating-self-higher','tables1-hands-distinguishable')
code("""
q = data["questionnaire"]
print(pd.DataFrame({"mean": q.mean(), "SEM": u.sem(q), "median": q.median()}).round(3).to_string())
d = q.ownHandSelf - q.otherHandSelf
t = stats.ttest_rel(q.ownHandSelf, q.otherHandSelf)
print(f"own against other: t({len(q) - 1}) = {t.statistic:.3f}, p = {t.pvalue:.4f}, d = {d.mean() / d.std(ddof=1):.3f}; "
      f"higher for own in {int((d > 0).sum())}, equal in {int((d == 0).sum())}, lower in {int((d < 0).sum())}")
""","claim:ownership-rating-self-higher","claim:tables1-hands-distinguishable")
md("""**Result: both reproduced.** The displayed hand felt like the own hand with a mean of 7.61 in self and 4.83 in other trials, t(22) = 3.959, p = .0007.
Similarity has a mean of 2.74 and difficulty of telling the hands apart 1.70.""")
md("## Preparatory session")
claim('prep-threshold-no-effects','figs1-prep-threshold-direction','prep-slope-no-effects')
code("""
prep = u.fits(data["fits_prep"], "Th")
for name, t in (("deposited thresholds", prep), ("refit, reading (a)", u.wide(refits, "prep", "a", "threshold")),
                ("refit, reading (b)", u.wide(refits, "prep", "b", "threshold")), ("deposited, without the participant with a threshold below 0", prep[(prep >= 0).all(axis=1)])):
    print(name, f"({len(t)} participants), ms"); print(describe(t).round(1).to_string()); print(u.anova(t).round(4).to_string(), "\\n")
""","claim:prep-threshold-no-effects","claim:figs1-prep-threshold-direction")
code("""
for name, t in slope_tables("prep"):
    print(name); print(u.anova(t).round(4).to_string(), "\\n")
""","claim:prep-slope-no-effects")
md("""**Result: all three reproduced.** Thresholds show no effect of agency (F = 1.737, p = .201), hand identity (0.769, .390) or interaction (1.941, .177), and neither do the
refits. The active mean, 201.3 ms, is above the passive one, 184.1 ms; the paper prints 200 and 184. Slopes show no effect
(p = .362, .157 and .184), nor do the standard deviations, deposited or refitted.""")
md("## Maps: main effects")
code("""
def compare(claim_rows):
    \"\"\"Printed against deposited, with the 10% tolerance of the claims file.\"\"\"
    out = []
    for contrast, xyz in claim_rows:
        r = table[(table.contrast == contrast) & (table.xyz == xyz)].iloc[0]
        hit = u.find(data["maps"][contrast], found[contrast], xyz)
        ok_t = abs(hit["T"] - r["T"]) <= 0.1 * r["T"]
        ok_v = None if pd.isna(r.voxels) else bool(abs(hit["size"] - r.voxels) <= 0.1 * r.voxels)
        out.append({"region": f"{r.region} {r.side}", "printed": xyz, "nearest maximum": hit["nearest maximum"], "distance mm": hit["distance"],
                    "cluster": hit["cluster"], "T printed": r["T"], "T": round(hit["T"], 2), "T ok": ok_t, "voxels printed": r.voxels, "voxels": hit["size"], "size ok": ok_v})
    return pd.DataFrame(out)

def covered(mask, names):
    rows = [{"region": n, "voxels": int((mask & (label == n)).sum()), "of": int((label == n).sum())} for n in names]
    out = pd.DataFrame(rows); out["% of region"] = (100 * out.voxels / out.of).round(1)
    return out

print("clusters in the map:", len(found["passive-active"]))
print(compare([("passive-active", x) for x in ((18, -48, 42), (-8, 34, 44), (18, -46, 58), (44, -16, -6), (20, -58, -50), (62, -8, 22))]).to_string(index=False))
""","claim:table1-passive-over-active")
claim('table1-passive-over-active')
md("""**Result: reproduced in the deposited map.** It has the four clusters of the table and no other, with the printed peaks, T values and sizes. The large cluster holds the
three printed maxima. This compares the authors' map with their table; the group model could not be rerun.""")
claim('passive-over-active-visual-areas')
code("""
VISUAL = [f"{a}_{h}" for a in ("Lingual", "Occipital_Mid", "Calcarine", "Fusiform", "Occipital_Sup", "Cuneus", "Occipital_Inf") for h in "LR"]
large = found["passive-active"][0]["mask"]
visual = covered(large, VISUAL)
print(visual.to_string(index=False))
print("regions with at least 1, 5, 10, 50 voxels:", [int((visual.voxels >= k).sum()) for k in (1, 5, 10, 50)], "of", len(visual))
print("\\nRight superior and middle temporal regions, in the same cluster:")
print(covered(large, ["Temporal_Sup_R", "Temporal_Mid_R"]).to_string(index=False))
for n in ("Temporal_Sup_R", "Temporal_Mid_R"):
    xyz = np.array([u.mni(data["maps"]["passive-active"], i) for i in np.argwhere(large & (label == n))])
    if len(xyz):
        print(f"  {n}: x {xyz[:, 0].min()} to {xyz[:, 0].max()}, y {xyz[:, 1].min()} to {xyz[:, 1].max()}, z {xyz[:, 2].min()} to {xyz[:, 2].max()}")
""","claim:passive-over-active-visual-areas")
md("""**Result: reproduced.** The cluster has voxels in all 14 regions. The coverage is thin in some: 1 voxel in the left cuneus, 7 in the left superior occipital and 9 in the left inferior
occipital region.""")
claim('table1-active-over-passive-none','table1-self-over-other')
md("""**Result: both blocked, data missing.** The record holds maps for passive over active and other over self only, with every value under the threshold left blank (cell
`finding-thresholded-maps`), so neither reverse contrast can be examined.""")
claim('table1-other-over-self')
code("""
print("clusters in the map:", len(found["other-self"]))
print(compare([("other-self", x) for x in ((-14, -6, -18), (64, -42, -2), (-56, -46, -10))]).to_string(index=False))
hippocampal = found["other-self"][u.find(data["maps"]["other-self"], found["other-self"], (-14, -6, -18))["cluster"]]
print(covered(hippocampal["mask"], ["Hippocampus_L", "Amygdala_L", "ParaHippocampal_L"]).to_string(index=False))
print("voxels of the cluster without an AAL label:", int((hippocampal["mask"] & (label == "unlabelled")).sum()), "of", hippocampal["size"])
""","claim:table1-other-over-self")
md("""**Result: reproduced in the deposited map.** The three clusters have the printed peaks, T values and sizes, and the first has voxels in the left hippocampus (52), amygdala (12) and parahippocampal region (7).""")
md("## Maps: interaction")
claim('table2-interaction-parietal','table2-interaction-frontal','table2-interaction-temporal')
code("""
INTERACTION = "interaction_agency_x_hand_identity"
PARIETAL = {"AG_left": (-42, -68, 50), "AG_right": (58, -62, 30), "Precuneus_left": (-2, -56, 34)}
FRONTAL = {"MFG_left": (-46, 24, 44), "SFG_left": (-12, 26, 60), "SFG_right": (10, 30, 62), "MedFG_left": (4, 54, -14)}
TEMPORAL = {"MTG_right": (64, -20, -18)}
print("clusters in the map:", len(found[INTERACTION]))
for name, group in (("parietal", PARIETAL), ("frontal", FRONTAL), ("temporal", TEMPORAL)):
    print(f"\\n{name}"); print(compare([(INTERACTION, x) for x in group.values()]).to_string(index=False))
""","claim:table2-interaction-parietal","claim:table2-interaction-frontal","claim:table2-interaction-temporal")
md("""**Result: all three reproduced in the deposited map.** It has the eight clusters of Table 2 and no other, each with the printed peak, T and size.""")
claim('interaction-not-in-sensory-areas')
code("""
SENSORY = VISUAL + ["Postcentral_L", "Postcentral_R"]
m = data["maps"][INTERACTION]
maxima = [(n, x, t, label[u.voxel(m, x)]) for n, c in enumerate(found[INTERACTION]) for x, t in c["maxima"]]
print(f"local maxima, all: {len(maxima)}; in a sensory region: {[v for v in maxima if v[3] in SENSORY]}")
print("in the right superior temporal gyrus (does not enter the outcome):", [(x, round(t, 2)) for _, x, t, r in maxima if r == "Temporal_Sup_R"])
reach = covered(~np.isnan(m["t"]), SENSORY)
print("\\nsuprathreshold voxels in the sensory regions:"); print(reach.to_string(index=False))
for n in reach[reach.voxels > 0].region:
    inside = (label == n) & ~np.isnan(m["t"])
    print(f"largest T in {n}: {m['t'][inside].max():.3f} (values below 3.185 are not in the file)")
""","claim:interaction-not-in-sensory-areas")
md("""**Result: reproduced.** None of the local maxima of the interaction clusters lies in a sensory region. Two voxels of one cluster reach into the right middle occipital
region, with a largest T of 3.298. The one maximum in the right superior temporal gyrus is the one Table 2 lists (64, -4, -10, T = 3.34).""")
claim('fig5b-interaction-pattern')
code("""
rows = []
for name in {**PARIETAL, **FRONTAL, **TEMPORAL}:
    e = data["eigenvariates"][name]
    self_, other = e.pasSelf - e.actSelf, e.pasOther - e.actOther
    # The same contrast in a model without a subject factor (88 degrees of freedom), to compare with the cluster's peak T.
    pooled = e.var(ddof=1).mean()
    rows.append({"cluster": name, **{c: f"{e[c].mean():.2f} ({u.sem(e[c]):.2f})" for c in u.CONDITIONS},
                 "passive - active, self": self_.mean(), "other": other.mean(), "self > 0": int((self_ > 0).sum()), "self > other": int((self_ > other).sum()),
                 "T interaction": (self_ - other).mean() / np.sqrt(4 * pooled / len(e)), "p self": stats.ttest_1samp(self_, 0).pvalue, "p other": stats.ttest_1samp(other, 0).pvalue,
                 "holds": self_.mean() > 0 and self_.mean() > other.mean()})
pattern = pd.DataFrame(rows)
print("means (SEM) per condition; counts are participants of 23"); print(pattern.round(4).to_string(index=False))
print("clusters where the pattern holds:", int(pattern.holds.sum()), "of", len(pattern))
""","claim:fig5b-interaction-pattern")
code("""
fig, axes = plt.subplots(2, 4, figsize=(11, 5), sharey=True)
for ax, name in zip(axes.flat, pattern.cluster):
    e = data["eigenvariates"][name]
    for k, (a, p) in enumerate((("actSelf", "pasSelf"), ("actOther", "pasOther"))):
        for x, c, col, lab in ((k - 0.12, a, BLUE, "active"), (k + 0.12, p, ORANGE, "passive")):
            ax.errorbar(x, e[c].mean(), u.sem(e[c]), fmt="o", ms=8, lw=2, color=col, label=lab if k == 0 else None)
    ax.axhline(0, color="#c9c9c9", lw=0.8, zorder=0); ax.set_xticks([0, 1], ["own", "other"]); ax.set_xlim(-0.5, 1.5)
    ax.set_title(name.replace("_", " "), fontsize=10); ax.spines[["top", "right"]].set_visible(False)
axes[0, 0].legend(frameon=False, fontsize=8); axes[0, 0].set_ylabel("eigenvariate (mean, SEM)"); axes[1, 0].set_ylabel("eigenvariate (mean, SEM)")
means = pd.concat([data["eigenvariates"][n].mean() for n in pattern.cluster])
print(f"plotted means range from {means.min():.2f} to {means.max():.2f}")
fig.suptitle("Deposited eigenvariates of the eight interaction clusters", fontsize=11); plt.tight_layout(); plt.show()
""")
md("""**Result: reproduced.** In all eight clusters passive minus active is positive for the own hand and larger than for the other hand. The comparison between hands follows from how the clusters were
selected; the positive sign for the own hand does not. For the other hand the mean difference is near zero or negative.""")
claim('figs2-overlap-with-agency')
code("""
main = ~np.isnan(data["maps"]["passive-active"]["t"])
printed = {"SFG_left": 90, "Precuneus_left": 86, "AG_left": 67, "MedFG_left": 36, "AG_right": 29, "MFG_left": 9, "SFG_right": 3, "MTG_right": None}
peaks = {**PARIETAL, **FRONTAL, **TEMPORAL}
rows = []
for name, value in printed.items():
    c = found[INTERACTION][u.find(m, found[INTERACTION], peaks[name])["cluster"]]
    shared = int((c["mask"] & main).sum())
    share = 100 * shared / c["size"]
    tolerance = None if value is None else 0.5 if value == 3 else 0.1 * value
    rows.append({"cluster": name, "voxels": c["size"], "shared": shared, "% shared": round(share, 2), "printed %": value,
                 "within tolerance": None if value is None else abs(share - value) <= tolerance})
print(pd.DataFrame(rows).to_string(index=False))
""","claim:figs2-overlap-with-agency")
md("""**Result: reproduced.** All seven shares are within tolerance (90.0, 86.5, 66.8, 35.7, 28.9, 8.6 and 2.8%). The right middle temporal cluster, which the supplement does not list, shares no voxel.""")
claim('figs2-no-overlap-with-other-over-self')
code("""
a, b = ~np.isnan(m["t"]), ~np.isnan(data["maps"]["other-self"]["t"])
print(f"interaction {a.sum()} voxels, other over self {b.sum()} voxels, in both {int((a & b).sum())}")
""","claim:figs2-no-overlap-with-other-over-self")
md("**Result: reproduced.** No voxel is in both maps.")
md("## Maps: baseline contrasts")
claim('tables2-precentral-over-baseline')
code("""
rows = []
for contrast, xyz, printed_t in (("act-baseline", (-42, -22, 64), 12.77), ("pas-baseline", (-40, -12, 62), 12.95)):
    mb = data["maps"][contrast]
    near = [(x, t) for c in found[contrast] for x, t in c["maxima"]
            if label[u.voxel(mb, x)] == "Precentral_L" and np.linalg.norm(np.subtract(x, xyz)) <= 8]
    x, t = max(near, key=lambda v: v[1])
    region = label == "Precentral_L"
    rows.append({"contrast": contrast, "printed": xyz, "maximum in Precentral_L within 8 mm": x, "T printed": printed_t, "T": round(t, 2),
                 "T ok": abs(t - printed_t) <= 0.1 * printed_t, "voxels in Precentral_L": int((region & ~np.isnan(mb["t"])).sum()), "of": int(region.sum())})
print(pd.DataFrame(rows).to_string(index=False))
""","claim:tables2-precentral-over-baseline")
md("""**Result: reproduced in the deposited maps.** Both contrasts have a maximum in the left precentral region at the printed place, T = 12.77 for active and 12.95 for passive.""")
md("### A coordinate printed twice in Supplementary Table 2")
code("""
for r in table[(table.contrast == "act-baseline") & (table.xyz == (48, -22, 20))].itertuples():
    print("printed:", r.region, r.side, r.xyz, r.T)
c = found["act-baseline"][u.find(data["maps"]["act-baseline"], found["act-baseline"], (48, -22, 20))["cluster"]]
print("in the map:", [(x, round(t, 2), label[u.voxel(data["maps"]["act-baseline"], x)]) for x, t in u.spaced_maxima(c)])
""","finding-duplicate-coordinate")
n_rep=len(cl)-2
rows='\n'.join(f"| {i} | {'blocked: data missing' if i in BL else 'reproduced'} |" for i in cl)
md(f"""
## Summary

| Claim | Outcome |
|---|---|
{rows}

{n_rep} claims are reproduced and 2 are blocked.

**How the analysis differs from the paper's.** The behavioural tests are repeated on the deposited thresholds and
slopes, with refits from the raw answers as a check. The maps are the authors' own thresholded results: the clusters, tables and overlaps
are checked against them, and the preprocessing, the first-level models and the group model are not rerun. The eigenvariates are
the deposited ones. AAL labels come from the SPM12 release, which the paper does not state.

**What was found about the dataset and the paper.**

- The record has no image of any participant, only thresholded group maps, and none for the two reverse contrasts of Table 1.
- The deposited slopes are derivatives at the threshold, as the readme says; the paper calls them standard deviations. The test of hand identity on
  slopes is close to the limit when standard deviations of refits are used (p = .086 or .048, by the treatment of the asymptotes).
- The paper does not say how the asymptotes of the psychometric functions were treated. In the fMRI session every deposited threshold agrees with one of two readings within 1.4 ms, but neither gives them all.
- One preparatory fit (participant 4, passive other) counts a trial that is marked as excluded.
- `MedFG_left.txt` belongs to a cluster that peaks on the right.
- Supplementary Table 2 prints one coordinate twice; the map has the postcentral maximum elsewhere.
""")
for i,c in enumerate(cells): c['id']=f'c{i:02d}'
nf.write(nb,'entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb')
E
cat > $TMPDIR/dev.py <<'E'
import sys,json;sys.path.insert(0,'entries/uhlmann-2020');import matplotlib;matplotlib.use('Agg')
import uhlmann as u,pandas as pd,os
from scipy.stats import norm
R=pd.read_pickle(os.environ['TMPDIR']+'/R.pkl');sp=1-R.gamma-R['lambda'];z=norm.ppf((.5-R.gamma)/sp);R['threshold']=R.midpoint+R.sd*z;R['slope']=sp*norm.pdf(z)/R.sd
u.refit=lambda t:(R,188)
import matplotlib.pyplot as plt;k=[0]
def show(): k[0]+=1;plt.savefig(f"{os.environ['TMPDIR']}/fig{k[0]}.png",dpi=80);plt.close()
plt.show=show
for c in json.load(open('entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))['cells']:
    if c['cell_type']=='code': print('\n#####',c['metadata'].get('tags'));exec(''.join(c['source']),globals())
E
uv run -q --with nbformat,pyyaml python $TMPDIR/build.py && time uv run -q --with-requirements entries/uhlmann-2020/requirements.lock.txt python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; tail -5 $TMPDIR/dev.txt; head -c 29000 $TMPDIR/dev.txt
```

```
real	0m19.727s
user	0m16.683s
sys	0m1.604s
  File "<string>", line 12, in <module>
  File "/tmp/claude-1001/dev.py", line 7, in show
    def show(): k[0]+=1;plt.savefig(f"{os.environ['TMPDIR']}/fig{k[0]}.png",dpi=80);plt.close()
                ~^^^
TypeError: 'int' object is not subscriptable

##### None
read record 2621302 in 2 s; MD5 of each zip matches the record's

##### ['sanity']
== raw_fmri: 2304 trials, 24 participants, trials per participant [np.int64(96)]
delays (ms): [np.int64(0), np.int64(83), np.int64(167), np.int64(250), np.int64(334), np.int64(417)]
trials per participant, condition and delay: [np.int64(4)]
missing values: {'delayResponse': 12, 'movementDuration': 121}
excluded trials per participant: {1: 6, 8: 1, 10: 7, 12: 1, 15: 1, 20: 1, 23: 1, 24: 96}
excluded among the 23: 18 of 2208 (0.82%; the paper gives 0.8%)
participant 24, share of yes answers: {'actSelf': 0.0, 'actOther': 0.042, 'pasSelf': 0.208, 'pasOther': 0.125}
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/;k=\[0\]/;_FIG=[0]/; s/def show(): k\[0\]+=1;/def show(): _FIG[0]+=1;/; s/fig{k\[0\]}/fig{_FIG[0]}/' $TMPDIR/dev.py
uv run -q --with-requirements entries/uhlmann-2020/requirements.lock.txt python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; awk "/claim:prep-slope-no-effects/{f=1} f" $TMPDIR/dev.txt
```

```
##### ['claim:prep-slope-no-effects']
deposited slopes (derivative at the threshold, per ms)
                             F       p  partial omega2  mean difference
agency                  0.8681  0.3616         -0.0055          -0.0004
hand identity           2.1422  0.1574          0.0454           0.0006
agency x hand identity  1.8801  0.1842          0.0354           0.0006 

deposited slopes as standard deviations, 1 / (slope x sqrt(2 pi)), exact only with both asymptotes at 0, ms
                             F       p  partial omega2  mean difference
agency                  0.4331  0.5173         -0.0242           3.9328
hand identity           2.9142  0.1019          0.0739         -10.3611
agency x hand identity  1.5398  0.2277          0.0220          -7.2251 

refit, reading (a), standard deviation, ms
                             F       p  partial omega2  mean difference
agency                  0.3893  0.5391         -0.0261           3.7298
hand identity           3.0823  0.0931          0.0798         -10.6370
agency x hand identity  1.3898  0.2510          0.0160          -6.9532 

refit, reading (a), derivative at the threshold, per ms
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p2.py <<'E'
p='entries/uhlmann-2020/uhlmann.py';s=open(p).read()
s=s.replace('def load_aal(like):\n    """AAL labels','def load_aal(like, release="V4"):\n    """AAL labels')
s=s.replace('''voxel centres that coincide)."""''','''voxel centres that coincide).
    Release V4 is the 2002 parcellation in the SPM12 toolbox; V5 is AAL2 (Rolls et al. 2015)."""''')
s=s.replace('AAL_URL + "inst/extdata/ROI_MNI_V4.nii.gz"','AAL_URL + f"inst/extdata/ROI_MNI_{release}.nii.gz"').replace('AAL_URL + "data-raw/ROI_MNI_V4.txt"','AAL_URL + f"data-raw/ROI_MNI_{release}.txt"')
open(p,'w').write(s)
b=__import__('os').environ['TMPDIR']+'/build.py';t=open(b).read()
def r(a,c):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,c)
r('''print("\\nRight superior and middle temporal regions''','''label2, _ = u.load_aal(data["maps"]["passive-active"], "V5")
second = np.array([(large & (label2 == n)).sum() for n in VISUAL])
print("\\nwith AAL2 (Rolls et al. 2015), voxels per region:", dict(zip(VISUAL, second.tolist())), "; regions covered:", int((second > 0).sum()))
print("\\nRight superior and middle temporal regions''')
r('''occipital and 9 in the left inferior
occipital region.""")''','''occipital and 9 in the left inferior
occipital region. The later AAL2 release gives the same counts, so the outcome does not depend on which of the two the authors used.""")''')
r("For the other hand the mean difference is near zero or negative.","For the other hand the mean difference lies between -0.29 and 0.12.")
r("both with p < .05.\"","both with p < .05 and within the tolerance on F.\"")
r("F = 22.37 (a) and 28.17 (b).\"","F = 22.37 (a), within tolerance, and 28.17 (b), outside it.\"")
r('''    print(name); print(u.anova(t).round(4).to_string(), "\\n")
""","claim:prep-slope''','''    print(name); print(u.anova(t).round(4).to_string(), "\\n")
f = u.anova(u.fits(data["fits_prep"], "Sl")).loc["hand identity"]
print(f"hand identity, deposited slopes: partial omega squared {f['partial omega2']:.3f}, partial eta squared {f['F'] / (f['F'] + 22):.3f}; "
      "the supplement prints 0.089 as partial omega squared")
""","claim:prep-slope''')
r("- Supplementary Table 2 prints one coordinate twice;","- The supplement's partial omega squared for hand identity on preparatory slopes (0.089) is the partial eta squared of its F; the partial omega squared is 0.045.\n- Supplementary Table 2 prints one coordinate twice;")
open(b,'w').write(t)
E
python3 $TMPDIR/p2.py && uv run -q --with nbformat,pyyaml python $TMPDIR/build.py && uv run -q --with-requirements entries/uhlmann-2020/requirements.lock.txt python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; tail -3 $TMPDIR/dev.txt; grep -n "AAL2\|omega squared 0" $TMPDIR/dev.txt; ls $TMPDIR/*.png
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/p2.py", line 11, in <module>
    r('''print("\\nRight superior and middle temporal regions''','''label2, _ = u.load_aal(data["maps"]["passive-active"], "V5")
    ~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    second = np.array([(large & (label2 == n)).sum() for n in VISUAL])
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print("\\nwith AAL2 (Rolls et al. 2015), voxels per region:", dict(zip(VISUAL, second.tolist())), "; regions covered:", int((second > 0).sum()))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print("\\nRight superior and middle temporal regions''')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/p2.py", line 10, in r
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,c)
           ^^^^^^^^^^^^^
AssertionError: (0, 'print("\\nRight superior and middle temporal regions')
printed: Rolandic operculum R (48, -22, 20) 6.36
printed: Postcentral gyrus R (48, -22, 20) 6.28
in the map: [((48, -22, 20), 6.36, 'Rolandic_Oper_R'), ((54, -22, 48), 6.28, 'Postcentral_R'), ((34, -44, 48), 5.08, 'Parietal_Inf_R')]
/tmp/claude-1001/fig1.png
/tmp/claude-1001/fig2.png
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s/^r('''/r(r'''/; s/''','''/''',r'''/" p2.py && cd - >/dev/null && python3 $TMPDIR/p2.py && uv run -q --with nbformat,pyyaml python $TMPDIR/build.py && uv run -q --with-requirements entries/uhlmann-2020/requirements.lock.txt python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; tail -3 $TMPDIR/dev.txt; grep -n "AAL2\|omega squared 0" $TMPDIR/dev.txt; git diff --stat; grep -n "V5\|release" entries/uhlmann-2020/uhlmann.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

```
printed: Rolandic operculum R (48, -22, 20) 6.36
printed: Postcentral gyrus R (48, -22, 20) 6.28
in the map: [((48, -22, 20), 6.36, 'Rolandic_Oper_R'), ((54, -22, 48), 6.28, 'Postcentral_R'), ((34, -44, 48), 5.08, 'Parietal_Inf_R')]
392:hand identity, deposited slopes: partial omega squared 0.045, partial eta squared 0.089; the supplement prints 0.089 as partial omega squared
422:with AAL2 (Rolls et al. 2015), voxels per region: {'Lingual_L': 163, 'Lingual_R': 487, 'Occipital_Mid_L': 466, 'Occipital_Mid_R': 142, 'Calcarine_L': 66, 'Calcarine_R': 351, 'Fusiform_L': 37, 'Fusiform_R': 145, 'Occipital_Sup_L': 7, 'Occipital_Sup_R': 57, 'Cuneus_L': 1, 'Cuneus_R': 40, 'Occipital_Inf_L': 9, 'Occipital_Inf_R': 32} ; regions covered: 14
12:- AAL atlas: Tzourio-Mazoyer et al. 2002, as the paper cites, in the "AAL for SPM12" release
13:  (ROI_MNI_V4). The paper does not state the release (assumption: the SPM12 toolbox version that
168:def load_aal(like, release="V4"):
170:    Release V4 is the 2002 parcellation in the SPM12 toolbox; V5 is AAL2 (Rolls et al. 2015)."""
171:    image = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(AAL_URL + f"inst/extdata/ROI_MNI_{release}.nii.gz")))
173:    for line in read_bytes(AAL_URL + f"data-raw/ROI_MNI_{release}.txt").decode().splitlines():
```

Result: no output.

Result: no output.

**Agent**

Figures are fine, and AAL2 gives the same counts, so that detail doesn't matter. Writing the README and attempt record, then the full clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
C=yaml.safe_load(open('claims/uhlmann-2020.yaml'));ids=[c['id'] for c in C['claims']]
NB='reproduce_uhlmann_2020.ipynb'
FIT="Run on the thresholds and slopes the authors deposited, as the claims file directs. The refits from the raw answers use the Python version of Psignifit 4, where the paper used the MATLAB one."
MAP="The deposited T map, thresholded by the authors, is compared with the paper's table. The group model is not rerun, because the record holds no image of any participant."
AAL='AAL labels come from the "AAL for SPM12" release (ROI_MNI_V4). The paper cites Tzourio-Mazoyer et al. (2002) and does not state the release (Methods, Functional and anatomical data preprocessing and analysis, last paragraph).'
MODEL="Reading (b), a group model with a subject factor, cannot be run without the participants' images. The map headers give a threshold of T = 3.185, which is p = .001 for 88 degrees of freedom, reading (a)."
O={
'fig3b-threshold-agency':([228.8,183.1,20.762],"p = .0002, partial omega squared 0.452. Refits, reading (a), 228.5 and 184.1 ms, F = 19.98, p = .0002; reading (b), 230.3 and 182.6 ms, F = 24.06, p = .0001, which is outside the tolerance on F. With the sigmoid midpoint in place of the .50 point, reading (a) gives F = 19.63. Without the one participant with a threshold above the longest delay, F(1, 21) = 23.44.",[FIT]),
'fig3b-threshold-agency-self':([222.9,184.6,7.524],"p = .012; the active threshold is higher in 16 of 23 participants. Refits, F = 7.10 (a) and 8.25 (b), both with p < .05 and within tolerance.",[FIT]),
'fig3b-threshold-agency-other':([234.7,181.6,23.599],"p = .0001; the active threshold is higher in 20 of 23 participants. Refits, F = 22.37 (a), within tolerance, and 28.17 (b), outside it, both with p < .001.",[FIT]),
'threshold-no-hand-identity-effect':(None,"F(1, 22) = 0.185, p = .671, partial omega squared -0.035; self minus other -4.4 ms. Refits, p = .618 (a) and .599 (b).",[FIT]),
'threshold-no-interaction':(None,"F(1, 22) = 0.986, p = .332, partial omega squared -0.0006; interaction (active minus passive, self minus other) -14.9 ms. Refits, p = .319 (a) and .205 (b).",[FIT]),
'slope-no-effects':(None,"Deposited slopes, agency F = 0.744, p = .398, partial omega squared -0.011; hand identity F = 2.541, p = .125, 0.060; interaction F = 1.036, p = .320, 0.001. These slopes are derivatives at the threshold. Converted to standard deviations they give p = .724, .134 and .217. For hand identity the standard deviations of the refits give p = .086 under reading (a) and F = 4.39, p = .048 under reading (b), so with both asymptotes fixed at 0 the refit would find an effect. The deposited fits decide the outcome, as the claims file directs. Question for the authors, how were the asymptotes treated in Psignifit4, and with which options.",[FIT,"The deposited slopes are the derivative of the function at the threshold (readme), and not the standard deviation the Methods name. The conversion, 1 / (slope x sqrt(2 pi)), is exact only when both asymptotes are 0. Both forms are tested and neither shows an effect."]),
'movement-duration-no-difference':(None,"Valid trials, active 1,229 ms (SEM 29), passive 1,240 ms (SEM 45), t(22) = -0.230, p = .820, d = -0.048. With every logged duration of the 23 participants, excluded trials included, active 1,228 and passive 1,239 ms, t(22) = -0.214, p = .833, d = -0.045, which are the printed values. 120 of 2,208 trials have no logged duration.",["Durations are deposited for the fMRI session only, so reading (b) is tested and reading (a), the preparatory session, cannot be. The readme says the fMRI file is the one behind the durations of the paper's section 2.4."]),
'ownership-rating-self-higher':([7.61,4.83,3.959],"p = .0007, d = 0.83; the self rating is higher in 14 participants, equal in 4 and lower in 5.",[]),
'tables1-hands-distinguishable':([2.74,1.70],"SEM 0.42 and 0.25; medians 2 and 1.",[]),
'prep-threshold-no-effects':(None,"Agency F = 1.737, p = .201, partial omega squared 0.030; hand identity F = 0.769, p = .390, -0.010; interaction F = 1.941, p = .177, 0.038. Neither refit reading finds an effect. One deposited fit (participant 4, passive other) includes a trial marked as excluded.",[FIT]),
'prep-slope-no-effects':(None,"Agency F = 0.868, p = .362, partial omega squared -0.006; hand identity F = 2.142, p = .157, 0.045; interaction F = 1.880, p = .184, 0.035. As standard deviations p = .517, .102 and .228. The standard deviations of the refits find no effect (smallest p = .093, reading (a), hand identity).",[FIT,"The deposited slopes are the derivative at the threshold (readme), and not the standard deviation the Methods name. Both forms are tested."]),
'figs1-prep-threshold-direction':([201.3,184.1],"SEM 17.4 and 15.2. The paper prints 200 for the active mean. Refits, 201.4 and 184.1 ms (a), 201.4 and 185.3 ms (b).",[FIT]),
'table1-passive-over-active':([6.79,29552,6.57,6.41,5.51,321,4.07,124,3.78,178],"The map has these four clusters and no other. Every peak is at the printed voxel, and the large cluster holds the three printed maxima.",[MAP,MODEL]),
'passive-over-active-visual-areas':(None,"All 14 regions have voxels in the cluster, from 1 (left cuneus), 7 (left superior occipital) and 9 (left inferior occipital) to 487 (right lingual). 11 regions have at least 10. The later AAL2 release gives the same counts. In the right superior and middle temporal regions the cluster has 754 and 887 voxels.",[MAP,AAL]),
'table1-active-over-passive-none':'All values below T = 3.185 are blank in the passive over active map, so its negative side is not in the file, and no map of the reverse contrast is deposited. The images needed to compute it are not deposited either.',
'table1-other-over-self':([4.40,140,3.98,179,3.73,87],"The map has these three clusters and no other, with the peaks at the printed voxels. The first has 52 voxels in the left hippocampus, 12 in the amygdala and 7 in the parahippocampal region; 69 of its 140 voxels have no AAL label.",[MAP,MODEL,AAL]),
'table1-self-over-other':'All values below T = 3.185 are blank in the other over self map, so its negative side is not in the file, and no map of the reverse contrast is deposited. The images needed to compute it are not deposited either.',
'table2-interaction-parietal':([3.95,367,3.82,173,3.75,155],"The peaks are at the printed voxels. The map has the eight clusters of Table 2 and no other.",[MAP,MODEL]),
'table2-interaction-frontal':([4.71,243,4.38,269,3.98,106,3.71,98],"The peaks are at the printed voxels.",[MAP,MODEL]),
'table2-interaction-temporal':([4.17,89],"The peak is at the printed voxel.",[MAP,MODEL]),
'interaction-not-in-sensory-areas':(None,"None of the 39 local maxima of the eight clusters lies in the 16 sensory regions. Two voxels of one cluster reach into the right middle occipital region, with a largest T of 3.298. The largest T elsewhere in the sensory regions is below 3.185 and not in the file. One local maximum is in the right superior temporal gyrus (64, -4, -10, T = 3.34), as Table 2 lists.",[MAP,MODEL,AAL]),
'fig5b-interaction-pattern':(None,"Passive minus active for the own hand is 0.46 to 1.41 across the eight clusters (p = .010 or lower in each), and for the other hand -0.29 to 0.12. In the right middle temporal cluster the other hand shows the reverse, more signal for active movements (p = .026).",["The eigenvariates are the authors' own, as deposited. The record does not say which images they were extracted from or whether they were adjusted, so the two assumptions of the claims file are not needed and not tested."]),
'figs2-overlap-with-agency':([89.96,86.45,66.76,35.71,28.90,8.64,2.83],"The right middle temporal cluster, which the supplement does not list, shares no voxel with the passive over active map.",[MAP]),
'figs2-no-overlap-with-other-over-self':(None,"0 voxels in both maps, of 1,500 (interaction) and 406 (other over self).",[MAP]),
'tables2-precentral-over-baseline':([12.77,12.95],"Both maxima are at the printed voxels. The left precentral region has 978 suprathreshold voxels for active and 1,868 for passive movements, of 3,526.",[MAP,MODEL,AAL]),
}
assert set(O)==set(ids)
outs=[]
for i in ids:
    v=O[i]
    if isinstance(v,str): outs.append(dict(claim=i,outcome='blocked',blocked_by='data_missing',notebook=NB,output='finding-thresholded-maps',notes=v));continue
    d=dict(claim=i,outcome='reproduced',notebook=NB,output='claim:'+i)
    if v[0]: d['measured']=v[0]
    d['notes']=v[1]
    if v[2]: d['deviations']=v[2]
    outs.append(d)
F=[
dict(kind='data_missing',severity='major',statement="The record holds five group T maps, thresholded at T = 3.185 and 83 voxels with every other value blank, and no image of any participant (neither the contrast images that enter the group model nor the functional data). The maps of the two reverse contrasts of Table 1 (active over passive, self over other) are not deposited. The group analysis cannot be repeated, and two of the paper's findings cannot be tested.",notebook=NB,output='finding-thresholded-maps'),
dict(kind='metadata_error',severity='minor',statement="The eigenvariate file MedFG_left.txt is named for the left hemisphere. The one medial frontal cluster of the interaction map peaks on the right (4, 54, -14) and has 82 voxels right of the midline, 3 left and 13 on it, and Table 2 lists it as right.",notebook=NB,output='finding-medfg-side'),
dict(kind='other',about='data',severity='minor',statement="The deposited preparatory fit of participant 4, passive other, counts trial 1, which the raw file marks as excluded, as a no answer. The deposited threshold is 255.2 ms; a refit gives 255.1 with the trial and 246.5 without it.",notebook=NB,output='finding-excluded-trial-fitted'),
dict(kind='methods_unavailable',statement="The paper does not say how the asymptotes of the psychometric functions were treated in Psignifit4, or with which options and version it was run. With both asymptotes free, 87 of the 92 thresholds of the fMRI session are within 2 ms of the deposited ones, and with both fixed at 0, 86 are; each deposited threshold is within 1.4 ms of one of the two, and neither gives them all. The test of hand identity on the standard deviations of the refits gives p = .086 or .048 by this choice. Question for the authors, which options were used, and did they differ between fits.",notebook=NB,output='refits'),
dict(kind='paper_inconsistency',statement="The Methods call the slopes standard deviations of the fitted functions. The deposited slopes, whose ANOVAs give the printed F values, are the derivative of the function at the threshold, in 1/ms, as the record's readme says.",notebook=NB,output='claim:slope-no-effects'),
dict(kind='paper_inconsistency',statement="The supplement prints a partial omega squared of 0.089 for hand identity on the preparatory slopes. The F it prints with it gives 0.045; 0.089 is the partial eta squared.",notebook=NB,output='claim:prep-slope-no-effects'),
dict(kind='paper_inconsistency',statement="Supplementary Table 2 gives the same coordinate (48, -22, 20) for the right Rolandic operculum (T = 6.36) and the right postcentral gyrus (T = 6.28). In the deposited map the maximum with T = 6.28 is at (54, -22, 48).",notebook=NB,output='finding-duplicate-coordinate'),
]
R=dict(schema_version=3,id='uhlmann-2020-01',datasets=[dict(archive='zenodo',id='2621302',version='2621302',doi='10.5281/zenodo.2621302',relation='primary')],paper='doi:10.1002/hbm.24958',date='2026-12-27',entry='uhlmann-2020',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52030358029')),
inputs=[dict(what='The AAL atlas, releases ROI_MNI_V4 (the one in "AAL for SPM12", used for the outcomes) and ROI_MNI_V5 (AAL2, run as a variant), as images and region names. The paper labels its clusters with AAL.',source='https://github.com/muschellij2/aal at commit 6611840216c2ef5358bf856852357265687a12a5')],
outcomes=outs,findings=F)
import datetime;R['date']=datetime.date(2026,12,27)
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
open('attempts/uhlmann-2020-01.yaml','w').write(yaml.dump(R,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
rows='\n'.join(f"| {i} | {'Blocked: data missing' if isinstance(O[i],str) else 'Reproduced'} |" for i in ids)
open('entries/uhlmann-2020/README.md','w').write(f"""# Uhlmann et al. (2020) from Zenodo record 2621302

Tests the findings of [Uhlmann et al. (2020)](https://doi.org/10.1002/hbm.24958) on
[Zenodo 2621302](https://zenodo.org/records/2621302). The record holds the delay detection answers of 24
participants in two sessions, the psychometric thresholds and slopes of the 23 analysed, a questionnaire, five
thresholded group T maps and the eigenvariates of the eight interaction clusters.

The claims about brain maps compare the authors' own thresholded maps with the paper's tables. The images of the
participants are not in the record, so the group model could not be rerun, and these outcomes do not test it.

| Claim | Outcome |
|---|---|
{rows}

Checks made on the files, in the notebook's data check: the design and trial counts against the paper, the share of
excluded trials, participants deposited twice, the ranges of all variables, the threshold in the map headers
against the degrees of freedom, and every row of Tables 1, 2 and S2 against the maps and the AAL atlas.

The attempt record, with the numbers, the differences from the paper's method and the problems found, is
[`attempts/uhlmann-2020-01.yaml`](../../attempts/uhlmann-2020-01.yaml).

- `reproduce_uhlmann_2020.ipynb`: the analysis. It takes about five minutes, nearly all of it the 188 refits.
- `uhlmann.py`: loading the record, the ANOVAs, the psychometric fits, and the clusters and atlas labels of the maps.
""")
E
uv run -q --with pyyaml python $TMPDIR/rec.py; grep -n "rather\|—" entries/uhlmann-2020/* attempts/uhlmann-2020-01.yaml | grep -v lock; python tools/entry.py check entries/uhlmann-2020 && time python tools/entry.py all entries/uhlmann-2020 2>&1 | tail -8; date -u
```

```
grep: entries/uhlmann-2020/__pycache__: Is a directory
0 error(s)
Installed kernelspec registry-uhlmann-2020 in executed/uhlmann-2020/.venv/share/jupyter/kernels/registry-uhlmann-2020
0 error(s)
pass  reproduce_uhlmann_2020.ipynb  (250 s)

real	4m23.939s
user	13m42.994s
sys	1m37.634s
Sun Dec 27 01:01:29 UTC 2026
```

**Agent**

The clean run passed in 250 s. Checking the executed copy against the conclusions before handover.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
n=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
ex=[]
for c in n['cells']:
    if c['cell_type']=='code':
        ex.append(''.join(''.join(o.get('text',[])) for o in c['outputs'] if o['output_type']=='stream' and o.get('name')=='stdout'))
        if any(o.get('name')=='stderr' or o['output_type']=='error' for o in c['outputs']): print('STDERR',c['id'],str(c['outputs'])[:300])
import os
a='\n'.join(ex); d=open(os.environ['TMPDIR']+'/dev.txt').read()
A=[l.strip() for l in a.splitlines() if l.strip()]; D={l.strip() for l in d.splitlines()}
print(len(A)); print('\n'.join(l for l in A if l not in D))
i=a.index('refit, reading (b) (23'); print(a[i:i+900])
E
git status --short; git check-ignore entries/uhlmann-2020/__pycache__ executed
```

```
438
read record 2621302 in 2 s; MD5 of each zip matches the record's
368 fits (188 distinct) in 225 s; without a threshold: 0
refit, reading (b) (23 participants), ms
      actSelf  pasSelf  actOther  pasOther  active  passive
mean    202.1    174.2     200.7     196.4   201.4    185.3
SEM      16.8     15.8      21.0      19.2    17.3     15.4
                             F       p  partial omega2  mean difference
agency                  1.5181  0.2309          0.0211          16.1146
hand identity           0.6022  0.4460         -0.0169         -10.4250
agency x hand identity  1.6120  0.2175          0.0249          11.7834 

deposited, without the participant with a threshold below 0 (22 participants), ms
      actSelf  pasSelf  actOther  pasOther  active  passive
mean    207.3    173.8     211.5     203.6   209.4    188.7
SEM      16.7     16.0      18.9      18.8    16.1     15.1
                             F       p  partial omega2  mean difference
agency                  2.4512  0.1324          0.0593 
?? .bash_profile
?? .bashrc
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p3.py <<'E'
import os
def sub(p,L):
    t=open(p).read()
    for a,c in L:
        assert t.count(a)==1,a; t=t.replace(a,c)
    open(p,'w').write(t)
sub(os.environ['TMPDIR']+'/build.py',[
("and the fits where the two part have answers that do not rise steadily with delay.","and where the two part, the yes answers do not rise steadily from none at the shortest delay to all at the longest."),
("printed peak, and the exceptions are voxels it leaves without a label.","printed peak. The exceptions are four voxels it leaves without a label, and one row of Supplementary\nTable 2 whose T is not the one at its printed coordinate (see the end of the notebook)."),
])
sub('entries/uhlmann-2020/uhlmann.py',[("""The paper does not state the release (assumption: the SPM12 toolbox version that
  carries the 2002 parcellation).""","""The paper does not state the release. AAL2 (ROI_MNI_V5) is run as a variant
  where the outcome could depend on it, and gives the same counts.""")])
E
python3 $TMPDIR/p3.py && uv run -q --with nbformat,pyyaml python $TMPDIR/build.py && python tools/entry.py all entries/uhlmann-2020 2>&1 | tail -2 && python tools/entry.py handover entries/uhlmann-2020 && ls executed/uhlmann-2020/handover && python tools/entry.py check entries/uhlmann-2020; rm -rf entries/uhlmann-2020/__pycache__; git status --short claims attempts entries questions; git diff --stat; date -u
```

```
0 error(s)
pass  reproduce_uhlmann_2020.ipynb  (250 s)
wrote executed/uhlmann-2020/handover
reproduce_uhlmann_2020.ipynb
uhlmann-2020.yaml
uhlmann.py
0 error(s)
?? attempts/uhlmann-2020-01.yaml
?? entries/uhlmann-2020/
Sun Dec 27 01:06:48 UTC 2026
```

**Agent**

The attempt on Uhlmann et al. (2020) is finished: 23 of 25 claims are reproduced and 2 are blocked for missing data. The entry passes its checks and a clean run, and the handover package is built. Nothing is committed.

**The map claims are a limited test.** Zenodo 2621302 holds only the authors' own thresholded group T maps, with no participant images. Those outcomes show that the deposited maps match the paper's tables, but the group model was not rerun.

## 1. Outcomes

| Claims | Outcome | Main numbers |
|---|---|---|
| fig3b-threshold-agency, -self, -other | reproduced | F = 20.762, 7.524, 23.599, as printed |
| threshold-no-hand-identity-effect, threshold-no-interaction | reproduced | p = .671, .332 |
| slope-no-effects | reproduced | p = .398, .125, .320; sensitive to the fit (see section 2) |
| movement-duration-no-difference | reproduced | 1,229 and 1,240 ms, p = .820 |
| ownership-rating-self-higher, tables1-hands-distinguishable | reproduced | 7.61 and 4.83, t = 3.959; 2.74 and 1.70 |
| prep-threshold-no-effects, prep-slope-no-effects, figs1-prep-threshold-direction | reproduced | all p ≥ .157; 201 and 184 ms |
| table1-passive-over-active, table1-other-over-self, table2-interaction-parietal, -frontal, -temporal | reproduced (deposited maps) | every peak, T and cluster size as printed |
| passive-over-active-visual-areas | reproduced | 14 of 14 regions, the left cuneus by a single voxel |
| interaction-not-in-sensory-areas | reproduced | 0 of 39 local maxima in a sensory region |
| fig5b-interaction-pattern | reproduced | 8 of 8 clusters |
| figs2-overlap-with-agency, figs2-no-overlap-with-other-over-self | reproduced | 7 of 7 shares within tolerance; 0 shared voxels |
| tables2-precentral-over-baseline | reproduced (deposited maps) | T = 12.77 and 12.95 |
| table1-active-over-passive-none, table1-self-over-other | blocked, `data_missing` | no map of either reverse contrast |

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Missing images (major):** there are no participant images and no maps of the two reverse contrasts.
- **Wrong side in a file name (minor):** `MedFG_left.txt` belongs to a cluster that peaks on the right.
- **Excluded trial counted (minor):** participant 4's preparatory passive-other fit includes a trial marked as excluded. A refit gives 255.1 ms with it and 246.5 without; the deposited value is 255.2.

**Problems in the paper**
- The "slopes (standard deviations)" are derivatives at the threshold, as the dataset's readme says.
- One effect size in the supplement (0.089) is the partial eta squared, not the partial omega squared.
- Supplementary Table 2 prints one coordinate twice.

**Assumptions:** no outcome is marked as resting on one.

**Question for the paper's authors:** how were the asymptotes treated in Psignifit4, and did the options differ between fits? Every deposited fMRI threshold is within 1.4 ms of one of the two readings, but neither reading gives them all. It matters for the slopes: for hand identity, the standard deviations of my refits give p = .086 with free asymptotes and p = .048 with both fixed at 0. The deposited fits decide the outcome, as the claims file directs.

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Authors' own results as data.** The protocol does not say whether a deposited group map can test a claim whose criterion describes the full pipeline. I tested against the maps and recorded the limit as a deviation on each claim that uses them.
2. **Atlas as outside data.** The criteria need the AAL atlas, but the claims are marked `data: dataset`. The `with_labels` rules (a link claim and a missing-names finding) do not fit a standard atlas. I listed it under `inputs`, pinned to a commit, and checked it against every printed peak instead of adding a link claim.
3. **Refits that disagree with deposited fits.** The claims file makes the deposited fits decide, while the protocol asks for the outcome that all readings give. I followed the claims file and reported the disagreement.
4. **Slope definition.** The criterion asks for standard deviations, but the deposited slopes are derivatives. I tested both, and neither shows an effect.
5. **Assumptions written into a criterion.** The fig5b criterion states two assumptions about how the eigenvariates were extracted. The deposited eigenvariates made them unnecessary, so I did not set `assumed`.
6. **Finding kind.** No kind fits "a fit includes an excluded trial", so I used `other`.

## 4. Runtime and failures

The notebook takes 250 s, of which about 225 s is the 188 refits. The work finished at 01:06 UTC, and no claim was cut for time. The final notebook run had no failures. During development, one test script and one patch script failed and were fixed. I ran the full notebook twice, because I corrected two sentences after the first run.

The files are `entries/uhlmann-2020/` and `attempts/uhlmann-2020-01.yaml`; the handover package is in `executed/uhlmann-2020/handover/`.

## End of run

36 turns, 25 minutes, $3.81 at API prices, result: success.
