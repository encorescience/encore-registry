# semenov-2025 · author · run 51756464139

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries attempts claims paper docs | head -80; wc docs/*.md README.md claims/semenov-2025.yaml; cat docs/protocol.md
```

```
<persisted-output>
Output too large (51.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/bu6qx2tza.txt

Preview (first 2KB):
Fri Dec 25 08:54:00 UTC 2026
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/semenov-2025.yaml; cat README.md | head -150
```

```
<persisted-output>
Output too large (80.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/bu384ps9k.txt

Preview (first 2KB):
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
# 001271 to 001274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
# files used several ids for one finding, one of them was kept. The attempts, questions and
# transcripts made on those files were not read.
#
# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c docs/*.md docs/*/*.md README.md claims/semenov-2025.yaml; head -c 28000 docs/protocol.md
```

```
<persisted-output>
Output too large (52.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/bwxgpbisf.txt

Preview (first 2KB):
   4700 docs/archives.md
   4613 docs/author-responses.md
  14402 docs/badges.md
     65 docs/conversion-tracker.md
  14077 docs/design.md
   4613 docs/encore.md
   4031 docs/fixing-conversions.md
  10324 docs/outside-runs.md
   6434 docs/paper-first.md
     65 docs/pilot-notes.md
  11482 docs/pipeline.md
  50016 docs/protocol.md
   5158 docs/queue.md
   2467 docs/replicates.md
   1621 docs/agents/answer.md
   3557 docs/agents/author-again.md
[... 42 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
2	# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
3	# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
4	# 001271 to 001274.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
7	# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
8	# files used several ids for one finding, one of them was kept. The attempts, questions and
9	# transcripts made on those files were not read.
10	#
11	# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
12	# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
13	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
14	# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
15	# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
16	# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
17	# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
18	#
19	# CODE. The paper says "This paper does not report original code" and links none, so nothing below is
20	# settled by code. Software named in it are Fiji ImageJ 1.53C or MetaMorph 7.7 (emission), Grapher 16
[... 1006 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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

**Agent calls Bash**

```bash
cat docs/archives/dandi.md docs/design.md | head -330; head -120 README.md; ls -la entries/fouke-2025 entries/semenov-2025 paper papers papers/author-notes questions 2>&1 | grep -iv "^-.*attempt" | grep -i -E "semenov|fouke|total|paper|note|yaml$|ipynb|py$|in$|txt|pdf|md" | head -80; cat papers/datasets/semenov-2025.yaml
```

```
# DANDI

- **Datasets.** A dandiset, identified by six digits (`000003`). Targets are the
  public dandisets whose metadata names a paper (`targets/dandisets.json`, built
  by `tools/build_targets.py` and refreshed daily by the Track DANDI workflow).
- **Versions.** A published version (`0.220126.1855`) is fixed and has a DOI,
  `10.48324/dandi.<id>/<version>`. The draft can change. Pin the version the
  paper cites, or the latest published one. For a draft, record its
  modification time under `dataset: modified` in the attempt.
- **Reading.** List the assets and read metadata with the DANDI REST API
  (`https://api.dandiarchive.org/api/dandisets/<id>/versions/<version>/` and its
  `assets/` endpoint). Read NWB files by streaming them: open each asset's S3
  URL with `remfile` and `h5py`, and read it with `pynwb`. Do not download files
  to disk.
- **In an entry.** The entry names the dataset as `dandi:<id>/<version>` under
  `related`. The helper module keeps the version in one constant.
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

[... 520 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; python tools/entry.py --help; wc entries/fouke-2025/*; nproc; free -g; which uv; cat tools/blind.sh | head -60
```

```
<persisted-output>
Output too large (46.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/bzrf2ow9i.txt

Preview (first 2KB):
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; fold -s -w 2000 paper/10.1016-j.xcrp.2025.102660.txt | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 1500 paper/10.1016-j.xcrp.2025.102660.txt > $TMPDIR/p.txt; wc $TMPDIR/p.txt; echo $TMPDIR; head -c 28500 $TMPDIR/p.txt | tail -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 56000 $TMPDIR/p.txt | tail -c 27500
```

```
c field primarily polarized membrane portions facing the electrodes. The exact location of polarized regions would be difficult to predict without measurements, particularly in randomly shaped cells such as in Figure 4C . Unexpectedly, even large neurites showed little to no polarization and did not seem to impact the charging of cell soma. In elongated cells ( Figure 4A ), charging was about 2-fold faster when the 
electric field was orthogonal to the long cell axis. Charging kinetics and the respective time constants at the anode- and cathode-facing poles could be different and depended on the cell orientation in the field ( Figures 4B and 4C ). The maximum optical TMP change that would be induced by infinitely long pulses (predicted from the exponential fits, Δ F max ) and charging and discharging time constants ( τ ) have been analyzed in 19 experiments and grouped for the cathode- and anode-facing poles of the cell ( Figures 4D and 4E ). Averaging has been done separately for parallel, perpendicular, and random cell soma orientations to the field, as well as for all orientations pooled together. The designation “random” was used when the “long” and “short” cross-sections of the cell could not be clearly identified. Δ F max did not differ at the cathodic and anodic cell poles, indicating the lack of rectification of the applied electric field. Charging and discharging time constants did not differ between the two poles either. Aligning elongated cells with the electric field doubled the time constants, as compared to either the same cells oriented perpendicular to the field ( p < 0.001, paired t test) or to randomly shaped cells ( p < 0.01, unpaired t test). Interestingly, discharging time constants were always larger than the charging ones in the same cell ( p < 0.001, paired t test), with the exception of elongated cells aligned with the field. The time constants pooled together 
for all cells averaged 0.7 ± 0.08 (charging) and 0.91 ± 0.08 (discharging) μs for
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Supplement\|supplement" $TMPDIR/p.txt | cut -c1-200 | head -20;  tail -c 14000 $TMPDIR/p.txt
```

```
5:Extracted: as fetched; with 1 supplement file(s) from the PMC Open Access cloud data (PMC12320893), PDFs extracted with PyMuPDF (dehyphenated, NFKC), Word files with textutil
50:neuron after multiple trials. Other controls included sham stimulations (when all procedures and protocols were followed but the signal amplitude was set to zero) and vehicle controls in experiment
97:12, 1763. 10.1038/s41598-022-04868-x. Associated Data Supplementary Materials 1
414:##### Supplement: NIHMS2098259-supplement-1.pdf
418:Supplemental information 
cros Generator with Advanced Control of Pulse and Burst Protocols for Biomedical and Biotechnological Applications&author=A Kandratsyeu&author=U Sabaleuski&author=L Redondo&author=AG Pakhomov&volume=11&publication_year=2021&pages=11782&
10.3390/ijms22137051
PMC8269031
34208945
journal=Int. J. Mol. Sci&title=Peculiarities of Neurostimulation by Intense Nanosecond Pulsed Electric Fields: How to Avoid Firing in Peripheral Nerve Fibers&author=V Kim&author=E Gudvangen&author=O Kondratiev&author=L Redondo&author=S Xiao&volume=22&publication_year=2021&pages=7051&pmid=34208945&doi=10.3390/ijms22137051&
10.1038/s41598-022-04868-x
PMC8811018
35110567
journal=Sci. Rep&title=Electroporation and cell killing by milli- to nanosecond pulses and avoiding neuromuscular stimulation in cancer ablation&author=E Gudvangen&author=V Kim&author=V Novickij&author=F Battista&author=AG Pakhomov&volume=12&publication_year=2022&pages=1763&pmid=35110567&doi=10.1038/s41598-022-04868-x&

Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation

[1] Effects of neuromuscular electrical stimulation in patients with Parkinson's disease and dysphagia: A randomized, single-blind, placebo-controlled trial. NeuroRehabilitation. 2018. 10.3233/NRE-172306

[2] Electrical stimulation of the dorsal columns of the spinal cord for Parkinson's disease. Mov. Disord.. 2017. 10.1002/mds.27033
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,sys
for d in "001048 001271 001272 001273 001274 001030 001031 001032 001033 001034 001035".split():
    vs=requests.get(f"https://api.dandiarchive.org/api/dandisets/{d}/versions/?page_size=100").json()["results"]
    print("=====",d,[(v["version"],v["asset_count"],round(v["size"]/1e9,2),v["created"][:10]) for v in vs])
    v=[x for x in vs if x["version"]!="draft"]
    v=(v or vs)[0]["version"]
    m=requests.get(f"https://api.dandiarchive.org/api/dandisets/{d}/versions/{v}/").json()
    print(m["name"]);print(m.get("description"))
    print([(r.get("identifier"),r.get("name"),r.get("relation")) for r in m.get("relatedResource",[])])
    a=requests.get(f"https://api.dandiarchive.org/api/dandisets/{d}/versions/{v}/assets/?page_size=1000").json()
    print(a["count"]); 
    for x in a["results"][:4]+a["results"][-2:]: print("  ",x["path"],round(x["size"]/1e6,1))
E
python3 $TMPDIR/ls.py || python3 -c "import requests"
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,sys
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
head -c 63000 $TMPDIR/p.txt | tail -c 7200; which python uv; python --version; grep -n "def \|uv " tools/entry.py | head -60; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
```

```
) was fired in synchrony with stimuli (either sine waves or 2-μs square pulses) using custom LabVIEW software and a DG645 delay generator (Stanford Research Systems, Sunnyvale, CA). Both the 
1,064 (a primary wavelength for a Nd:YAG laser) and 532 (the second harmonic) nm lights were emitted from the laser (~6-ns flash at up to 250 mJ, approximately 40 MW) onto a nonlinear crystal to generate the 355-nm light flash via sum frequency generation. This light was directed via three beamsplitters (CVI BSR-35-1025, CVI, Albuquerque, NM) and focused into a cuvette containing Coumarin 440 laser dye (Luxottica Exciton, Lockbourne, OH) dissolved in methanol to generate a ~6-ns flash centered around 440 nm. The beamsplitters served to remove any residual 1,064-nm light from the optical system. The 440-nm light was captured by a 600-μm core fiber optic (Thorlabs, Newton, NJ) and coupled into the microscope via the rear port to excite FluoVolt dye. The excitation light was additionally cleaned up with a 533-nm notch filter (NF533-17, Thorlabs), which replaced the excitation filter in a standard FITC cube and removed any residual 532-nm laser light collected by the optical fiber. To visualize membrane polarization by external electric fields, cells were exposed to 2-μs electric pulses of subthreshold amplitude, as described below. Strobe images were collected at 50-ns intervals, starting 1 μs before the pulse and continuing for 5 μs after it (8 μs total, 160 images). Images collected before the pulse and late after the pulse (when the membrane was fully discharged) were averaged with MetaMorph (Molecular Devices) into a single image named “CONTROL.” Images taken during the 
last 0.5 μs of the pulse, when the membrane reached nearly complete polarization, were averaged into a single image named “POLARIZED.” Both the POLARIZED and CONTROL images were low-pass filtered, with a filter setting of 12 × 12 pixels. The filtered POLARIZED image was multiplied by 1,000 and divided by the f
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv --python 3.12 v -q; uv pip install -q --python v/bin/python requests remfile h5py pynwb numpy scipy pandas matplotlib nbformat pyyaml 2>&1 | tail -3; v/bin/python ls.py
```

```
===== 001048 [('draft', 7, 4.79, '2024-06-05'), ('0.250701.1624', 7, 4.79, '2025-07-01')]
Plasma membrane conductance changes in response to supraphysiological hyperpolarization
This study aimed to visualize and characterize membrane lesions caused by hyperpolarization and their protective roles against membrane overcharging. We identified three types of lesions in HEK cells, each with distinct characteristics. Hyperpolarization to specific voltages created diffuse zonal electropermeabilization, focal pores, and high-conductance pores, with adaptive conductance changes preventing membrane rupture. This study was partially supported by NIH grants 1R21EY034258 and 5R21EY034803.
[('doi.org/10.1016/j.xcrp.2025.102660', 'Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation', 'dcite:IsPublishedIn')]
7
   sub-Cell11/sub-Cell11_ses-session-11_image.nwb 673.7
   sub-Cell03/sub-Cell03_ses-session-03_image.nwb 673.5
   sub-Cell07/sub-Cell07_ses-session-07_image.nwb 687.9
   sub-Cell12/sub-Cell12_ses-session-12_image.nwb 684.4
   sub-Cell16/sub-Cell16_ses-session-16_image.nwb 668.5
   sub-Cell13/sub-Cell13_ses-session-13_image.nwb 650.5
===== 001271 [('draft', 287, 0.2, '2024-12-04'), ('0.250701.1624', 287, 0.2, '2025-07-01'), ('0.250805.1352', 287, 0.2, '2025-08-05')]
Tetrodotoxin Blockade of Sodium Channels Abolishes Action Potential Formation During Intense Sinewave Stimulation
This dataset explores whether blocking sodium channels with tetrodotoxin (TTX) can prevent action potential formation during intense sinewave stimulation. Applying 1 µM TTX suppressed action potentials, as expected, and completely prevented sustained depolarization. This study was partially supported by the NIH Brain Initiative (NEI R21EY034803).


[('doi.org/10.1016/j.xcrp.2025.102660', 'Excitation and polarization of isolated neurons by high-frequency sine waves in the context of temporal interference stimulation', 'dcite:IsPublishedIn')]
[... 107 more lines not kept]
```

**Agent**

The data are small except for the strobe sets (36 GB). Next I'll look at the file structure and all the metadata.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > meta.py <<'E'
import requests,h5py,remfile,json,sys
from concurrent.futures import ThreadPoolExecutor
V={"001048":"0.250701.1624","001271":"0.250805.1352","001272":"0.250805.1358","001273":"0.250805.1356","001274":"0.250805.1401","001030":"0.240520.1924","001031":"0.240520.1924","001032":"0.240527.1432","001033":"0.240527.1432","001034":"0.240527.1431","001035":"0.240527.1432"}
def assets(d,v=None):
    out=[];u=f"https://api.dandiarchive.org/api/dandisets/{d}/versions/{v or V[d]}/assets/?page_size=1000&metadata=true"
    while u:
        r=requests.get(u).json();out+=r["results"];u=r["next"]
    return out
def url(a): return [c for c in a["metadata"]["contentUrl"] if "s3" in c][0]
def scal(x):
    if isinstance(x,bytes): return x.decode()
    return x
def dump(a):
    f=h5py.File(remfile.File(url(a)),"r");o={}
    def vis(n,x):
        if isinstance(x,h5py.Dataset):
            if x.shape==(): o[n]=scal(x[()])
            else: o[n]=(x.shape,str(x.dtype),x.chunks,x.compression, [scal(q) for q in x[:].ravel()[:5]] if x.size<3000 else None)
        for k,v in x.attrs.items():
            if k not in("namespace","object_id","neurodata_type",".specloc") and not isinstance(v,h5py.Reference): o[n+"@"+k]=scal(v)
    f.visititems(vis);return o
if __name__=="__main__":
    for d in V:
        a=assets(d); print("=======",d,len(a),a[0]["path"])
        for k,v in dump(a[0]).items():
            if "help" not in k and not k.startswith("specifications"): print("  ",k,"=",str(v)[:400])
E
v/bin/python meta.py
```

```
======= 001048 7 sub-Cell11/sub-Cell11_ses-session-11_image.nwb
   acquisition/TIRFImaging@comments = no comments
   acquisition/TIRFImaging@description = TIRFImaging - Total Internal Reflection Fluorescent mode, cellTIRF MITICO unit (Olympus) Recordings contain 1202 frames in total. Recording speed 5.65 ms/frame. 1st and 2nd frames are artefacts. Scale: 64.9 x 64.9 nm per pixel. Pulse application: Patch clamp, voltage clamp mode, whole cell configuration with 0mV command voltage interrupted by 16 command voltage steps, 25 ms per step, applied at 35
   acquisition/TIRFImaging/data = ((1202, 800, 800), 'uint16', (38, 50, 50), 'gzip', None)
   acquisition/TIRFImaging/data@conversion = 1.0
   acquisition/TIRFImaging/data@offset = 0.0
   acquisition/TIRFImaging/data@resolution = 15.384615
   acquisition/TIRFImaging/data@unit = n.a.
   acquisition/TIRFImaging/dimension = ((3,), 'int32', None, None, [np.int32(1202), np.int32(800), np.int32(800)])
   acquisition/TIRFImaging/starting_time = 1675227600.0
   acquisition/TIRFImaging/starting_time@rate = 177.0
   acquisition/TIRFImaging/starting_time@unit = seconds
   file_create_date = ((1,), 'object', None, None, ['2024-06-10T15:50:54.513400-04:00'])
   general/experimenter = ((1,), 'object', None, None, ['Mantas, Silkunas'])
   general/institution = Old Dominion University
   general/lab = Pakhomov Lab
   general/session_id = session_11
   general/subject/age = P1D
   general/subject/age@reference = birth
   general/subject/description = Grown on Indium Tin Oxide (ITO) coated coverslip
[... 287 more lines not kept]
```

**Agent**

Files carry volts, partly as peak-to-peak, and the images are 16 x 16 pixels. I'll fetch all the small files in memory in parallel and tabulate every session.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > pull.py <<'E'
import io,requests,h5py,numpy as np,pickle,time,sys
from concurrent.futures import ProcessPoolExecutor
from meta import assets,url
S="001271 001272 001030 001031 001032 001033 001034 001035".split()
def one(t):
    d,p,u=t
    for k in range(4):
        try: b=requests.get(u,timeout=60).content; f=h5py.File(io.BytesIO(b),"r"); break
        except Exception as e: time.sleep(1); err=e
    a=f["acquisition"]; k=list(a)[0]; g=a[k]; x=g["data"][:]
    dd=lambda q:(f[q][()].decode() if q in f else None)
    return dict(ds=d,path=p,keys=list(a),desc=dd("session_description"),adesc=g.attrs["description"],sid=dd("general/session_id"),subj=dd("general/subject/subject_id"),
      species=dd("general/subject/species"),strain=dd("general/subject/strain"),start=dd("session_start_time"),rate=float(g["starting_time"].attrs["rate"]),x=x.astype(np.uint16),
      top=[n for n in f if n not in("acquisition",)], notes=dd("general/notes"))
if __name__=="__main__":
    t=time.time(); T=[(d,a["path"],url(a)) for d in S for a in assets(d)]
    print(len(T),time.time()-t)
    with ProcessPoolExecutor(12) as ex: R=list(ex.map(one,T,chunksize=8))
    print(time.time()-t); pickle.dump(R,open("small.pkl","wb"))
E
v/bin/python pull.py; date -u
v/bin/python - <<'E'
import pickle,os
from collections import Counter
R=pickle.load(open(os.environ.get("TMPDIR")+"/small.pkl","rb"))
for d in sorted({r["ds"] for r in R}):
    Q=[r for r in R if r["ds"]==d]
    print("=====",d,len(Q),"subjects",len({r["subj"] for r in Q}),Counter(r["x"].shape for r in Q),Counter(r["rate"] for r in Q),Counter((r["species"],r["strain"]) for r in Q))
    print(Q[0]["desc"]);print("--A--",Q[0]["adesc"]); print(Q[0]["top"],Q[0]["keys"],Q[0]["notes"])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > pullbig.py <<'E'
import h5py,remfile,pickle,time
from concurrent.futures import ProcessPoolExecutor
from meta import assets,url
def one(t):
    d,p,u,s=t
    f=h5py.File(remfile.File(u),"r"); g=f["acquisition"]; k=list(g)[0]; g=g[k]
    dd=lambda q:(f[q][()].decode() if q in f else None)
    return dict(ds=d,path=p,url=u,size=s,desc=dd("session_description"),adesc=g.attrs["description"],sid=dd("general/session_id"),subj=dd("general/subject/subject_id"),start=dd("session_start_time"),shape=g["data"].shape,chunks=g["data"].chunks,rate=float(g["starting_time"].attrs["rate"]))
if __name__=="__main__":
    t=time.time(); T=[(d,a["path"],url(a),a["size"]) for d in("001273","001274","001048") for a in assets(d)]
    with ProcessPoolExecutor(16) as ex: R=list(ex.map(one,T,chunksize=4))
    print(time.time()-t); pickle.dump(R,open("big.pkl","wb"))
E
timeout 900 v/bin/python pullbig.py
v/bin/python - <<'E'
import pickle,re
from collections import Counter
R=pickle.load(open("big.pkl","rb"))
for d in ("001273","001274","001048"):
    Q=[r for r in R if r["ds"]==d]
    print("=====",d,len(Q),Counter(r["shape"] for r in Q),Counter(r["chunks"] for r in Q))
    print(Q[0]["desc"]);print("--A--",Q[0]["adesc"])
    for r in sorted(Q,key=lambda r:(r["subj"],r["start"])): print(r["subj"],r["start"][5:19],r["shape"][0],r["path"].split("obj-")[-1][:7],"|",re.sub(r"\s+"," ",r["desc"].split(". ",1)[1])[:330] if d!="001048" else r["desc"][-300:])
E
```

```
1182 3.318753719329834
59.48602890968323
Fri Dec 25 08:56:30 UTC 2026
===== 001030 17 subjects 17 Counter({(7000, 16, 16): 15, (6000, 16, 16): 2}) Counter({3134.8: 17}) Counter({('Mus musculus', 'C57BL/6'): 17})
2 kHz stimulation of hippocampal neurons under 1.25V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitude is gradually increased during the initial 0.25 s, then stays constant at the indicated voltage. Sine wave stimulation begins at 25 ms and lasts 2 s. For the employed electrode configuration, 1V translates into 36 V/cm. All experiments were performed in a low-conductance physiological solution containing (in mM): 140 NaGluconate, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg, 0.8 S/m).
--A-- TimeLapseImaging method utilizes fluorescence microscopy.Cells are loaded with a voltage-sensitive FluoVolt dye, which responds to Transmembrane Membrane Potential (TMP)changes within nanoseconds and that alowes Optical recording of induced action potentials.Images (16 x16 pixel) are recorded at 3134.8 frames/s
['analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time'] ['TimeLapseImaging'] None
===== 001031 10 subjects 10 Counter({(600, 16, 16): 10}) Counter({3134.8: 10}) Counter({('Mus musculus', 'C57BL/6'): 10})
100 kHz stimulation of hippocampal neurons under 4.5V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Rectangular bipolar pulses were applied continuously for 2 seconds, beginning at 25 ms, with a 50% duty cycle. The pulse amplitude was constant at the indicated voltage. For the employed electrode configuration, 1V translates into 36 V/cm. Neuron action potentials were visualized using the voltage-sensitive fluorescent dye, FluoVolt. All experiments were performed in a low-conductance physiological solution containing (in mM): 140 
[... 27 more lines not kept]
```

```
<persisted-output>
Output too large (157.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/buy57965w.txt

Preview (first 2KB):
29.604111671447754
===== 001273 181 Counter({(160, 512, 512): 181}) Counter({(10, 64, 64): 181})
Subject ID: 1_20240117. Stimulation was applied with 2 µs long rectangular pulse at 80,0V amplitude . The recording was performed in a backward manner, starting after pulse application and proceeding in reverse to ensure repeated pulses did not alter the cell's response. Electrode position not specified. Note: For 40V pulse amplitude, the actual measured amplitude was 25V; for 80V, the actual measured was 62V; for 100V, the actual measured was 79V; and for 130V, the actual measured was 102V. Distance between electrodes 1.4 mm, electrode diameter 0.5 mm. Neuron action potentials were visualized using the voltage-sensitive fluorescent dye FluoVolt FITC filter cube. All experiments were performed in standard physiological solution containing (in mM): 140 NaCl, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg). More method details in the related manuscript.
--A-- Optical time-lapse (strobe imaging) recording of plasma membrane (PM) polarization performed at 6 Hz (Image frames were taken at this rate, but the data represent events occurring at a 40 MHz rate). Exposures began 1 µs after the start of the recording. The strobe imaging method utilizes pulsed laser fluorescence microscopy, where a single short-pulse laser flash is delivered at a precise time interval before, during, or after the event (application of electric pulse (EP)). Cells are pre-loaded with a voltage-sensitive FluoVolt dye, which responds to transmembrane potential (TMP) changes within nanoseconds. The camera shutter opens before and closes after the laser flash, capturing one TMP image per event (EP exposure). Multiple EP and laser flash combin
[... 3 more lines not kept]
```

**Agent**

001032 and 001034 have identical file counts and shapes, so they may be duplicates. I'll check that and table the sessions.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > dup.py <<'E'
import pickle,hashlib,re
from collections import defaultdict,Counter
R=pickle.load(open("small.pkl","rb"))
h=defaultdict(list)
for i,r in enumerate(R): h[hashlib.md5(r["x"].tobytes()).hexdigest()].append(r)
D=[v for v in h.values() if len(v)>1]
print(len(R),len(h),len(D),Counter(tuple(sorted(r["ds"] for r in v)) for v in D))
seen=Counter()
for v in D:
    k=tuple(sorted(r["ds"] for r in v)); seen[k]+=1
    diff=len({(r["sid"] if k[0]!='001271' else r["desc"][:140]) for r in v})>1
    if len(set(k))==1 or diff or seen[k]<4: print([(r["ds"],r["subj"],r["sid"],r["start"][5:19],re.findall(r"[\d.,]+ ?V[^/]",r["desc"])[:1]) for r in v])
E
v/bin/python dup.py
```

```
1182 1004 178 Counter({('001032', '001034'): 178})
[('001032', '1_1', '20Hz_sine_stimulation_6V', '05-09T20:32:24', ['6V ']), ('001034', '1_3', '20Hz_sine_stimulation_6V', '05-09T20:32:24', ['6V '])]
[('001032', '1_1', '20Hz_sine_stimulation_7.5V', '05-09T20:33:27', ['7.5V ']), ('001034', '1_3', '20Hz_sine_stimulation_7.5V', '05-09T20:33:27', ['7.5V '])]
[('001032', '1_1', '20Hz_sine_stimulation_3V', '05-09T20:30:59', ['3V ']), ('001034', '1_3', '20Hz_sine_stimulation_3V', '05-09T20:30:59', ['3V '])]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tab.py <<'E'
import pickle,re,sys
R=pickle.load(open("small.pkl","rb"))
from itertools import groupby
for d in sys.argv[1:]:
    Q=sorted([r for r in R if r["ds"]==d],key=lambda r:(r["subj"],r["start"]))
    for s,g in groupby(Q,key=lambda r:r["subj"]):
        g=list(g); print("##",d,s,g[0]["start"][:19],"-",g[-1]["start"][11:19],len(g))
        for r in g:
            if d in("001271","001272"):
                m=r["desc"]; a=re.search(r"with (.*?) amplitude",m).group(1); t=re.search(r"The experiment was (.*?)[,.]",m); print("   ",r["start"][11:19],a[-60:],"|",t.group(1)[:90] if t else None, "gluc" if "luconate" in m else "")
            else: print("   ",r["start"][5:19],r["sid"],"|",r["desc"].split("Note")[0][:150][12:],"| NaGlu" if "luconate" in r["desc"] else "|",r["x"].shape[0], "path" if r["sid"].replace("_","-").replace(".","-").replace(",","-") not in r["path"] else "")
E
v/bin/python tab.py 001030 001031 001032 > t32.txt; v/bin/python tab.py 001033  > t33.txt;v/bin/python tab.py 001035  > t35.txt; v/bin/python tab.py 001271 001272 > t71.txt; wc t*.txt; cut -c1-190 t32.txt
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/bkypxsczz.txt

Preview (first 2KB):
   246   4205  33368 t32.txt
   203   3571  29016 t33.txt
   269   4424  36011 t35.txt
   375   5933  40685 t71.txt
  1093  18133 139080 total
## 001030 c5_1,0V 2024-03-21T22:18:08 - 22:18:08 1
    03-21T22:18:08 2kHz_stimulation_1,0V | ation of hippocampal neurons under 1.0V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitud | NaGlu 
## 001030 c5_1,5V 2024-03-21T22:10:45 - 22:10:45 1
    03-21T22:10:45 2kHz_stimulation_1,5V | ation of hippocampal neurons under 1.5V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitud | NaGlu 
## 001030 c5_2,0V 2024-03-21T22:09:19 - 22:09:19 1
    03-21T22:09:19 2kHz_stimulation_2,0V | ation of hippocampal neurons under 2.0V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitud | NaGlu 
## 001030 c6_1,0V 2024-03-21T22:22:43 - 22:22:43 1
    03-21T22:22:43 2kHz_stimulation_1,0V | ation of hippocampal neurons under 1.0V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitud | NaGlu 
## 001030 c6_1,25V 2024-03-21T22:23:46 - 22:23:46 1
    03-21T22:23:46 2kHz_stimulation_1,25V | ation of hippocampal neurons under 1.25V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitu | NaGlu
## 001030 c6_1,45V 2024-03-21T22:24:47 - 22:24:47 1
[... 7 more lines not kept]
```

**Agent**

001034 is a byte-for-byte copy of 001032's 178 recordings, a major finding. Next, a compact table of the stimuli.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tab2.py <<'E'
import pickle,re,sys
from itertools import groupby
from collections import Counter
R=pickle.load(open("small.pkl","rb"))
print(Counter((r["ds"],re.sub(r"_[\d.,]+V.*$","",r["sid"])) for r in R))
C=Counter()
for r in R: C[(r["ds"],re.sub(r"[\d.,]+","#",r["desc"].split(". ",1)[1])[:170])]+=1
for k,v in C.items(): print(v,k)
for d in ("001030","001031","001032","001033","001035"):
    Q=sorted([r for r in R if r["ds"]==d],key=lambda r:(int(re.findall(r"\d+",r["subj"])[0]),r["start"]))
    for s,g in groupby(Q,key=lambda r:r["subj"].split("_")[0] if d in("001030","001031") else r["subj"]):
        g=list(g); print("##",d,s,g[0]["start"][:19],"-",g[-1]["start"][11:19],len(g))
        for k,gg in groupby(g,key=lambda r:(re.sub(r"_[\d.,]+V.*$","",r["sid"]),"luconate" in r["desc"])): 
            gg=list(gg);print("    ",k[0],"NaGlu" if k[1] else "","|"," ".join(re.sub(r"^.*?stimulation_","",r["sid"])+("("+str(r["x"].shape[0])+")" if r["x"].shape[0]!=1200 else "") for r in gg))
E
v/bin/python tab2.py
```

```
Counter({('001271', 'Inhibition of sodium channels with tetrodotoxin'): 287, ('001035', '20kHz_sine_stimulation'): 81, ('001032', '2kHz_sine_stimulation'): 80, ('001034', '2kHz_sine_stimulation'): 80, ('001035', '2kHz_sine_stimulation'): 73, ('001272', 'Di-8-ANEPPS instead of FluoVolt'): 65, ('001035', '20Hz_sine_stimulation'): 63, ('001033', '2kHz_sine_stimulation'): 56, ('001033', '20kHz_sine_stimulation'): 47, ('001032', '2kHz_spindle_stimulation'): 40, ('001034', '2kHz_spindle_stimulation'): 40, ('001032', '20kHz_sine_stimulation'): 33, ('001033', '20Hz_sine_stimulation'): 33, ('001034', '20kHz_sine_stimulation'): 33, ('001033', '2kHz_spindle_stimulation'): 31, ('001032', '20Hz_sine_stimulation'): 25, ('001034', '20Hz_sine_stimulation'): 25, ('001030', '2kHz_stimulation'): 17, ('001033', '20kHz_spindle_stimulation'): 13, ('001031', '100kHz_stimulation'): 10, ('001035', '2560Hz_sine_stimulation'): 6, ('001035', '10kHz_sine_stimulation'): 5, ('001035', '5120Hz_sine_stimulation'): 5, ('001033', '50Hz_sine_stimulation'): 4, ('001035', '160Hz_sine_stimulation'): 4, ('001035', '80Hz_sine_stimulation'): 4, ('001033', '40kHz_sine_stimulation'): 3, ('001035', '40Hz_sine_stimulation'): 3, ('001035', '640Hz_sine_stimulation'): 3, ('001035', '1280Hz_sine_stimulation'): 2, ('001035', '320Hz_sine_stimulation'): 2, ('001035', '100kHz_sine_stimulation'): 2, ('001033', '100Hz_sine_stimulation'): 1, ('001033', '500Hz_sine_stimulation'): 1, ('001033', '160Hz_sine_stimulation'): 1, ('001033', '1280Hz_sine_stimulation'): 1, ('001033', '320Hz_sine_stimulation'): 1, ('001033', '640Hz_sine_stimulation'): 1, ('001035', 'long_sham_session'): 1})
71 ('001271', 'Stimulation was applied with a #ms-long sine wave at #kHz with #V amplitude# The experiment was performed in the presence of the sodium channel inhibitor # µM tetrodotoxi')
211 ('001271', 'Stimulation was applied with a #ms-long sine wave at #kHz with #V amplitude# The experiment was performed without tetrodotoxin (vehicle control)
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tab3.py <<'E'
import pickle,re
from itertools import groupby
from collections import Counter
R=pickle.load(open("small.pkl","rb"))
C=Counter()
for r in R:
    if r["ds"] in("001271","001272"): C[(r["ds"],r["sid"],re.sub(r"[\d.,]+","#",r["desc"].split(". ",1)[1])[:560])]+=1
for k,v in C.items(): print(v,k)
for d in ("001271","001272"):
    Q=sorted([r for r in R if r["ds"]==d],key=lambda r:(r["subj"].split("_")[1],int(r["subj"].split("_")[0]),r["start"]))
    for s,g in groupby(Q,key=lambda r:r["subj"]):
        g=list(g); print("##",d,s,g[0]["start"][:19],"-",g[-1]["start"][11:19],len(g))
        f=lambda r:("TTX" if "in the presence" in r["desc"] else "without" if "without tetro" in r["desc"] else re.search(r"The experiment was (.{60})",r["desc"]).group(1) if "The experiment was" in r["desc"] else "?")
        for k,gg in groupby(g,key=f):
            gg=list(gg); print("    ",k,gg[0]["start"][11:19],gg[-1]["start"][11:19],"|"," ".join(re.search(r"([\d.,]+) ?V",r["desc"]).group(1) for r in gg))
E
v/bin/python tab3.py
```

```
71 ('001271', 'Inhibition of sodium channels with tetrodotoxin', 'Stimulation was applied with a #ms-long sine wave at #kHz with #V amplitude# The experiment was performed in the presence of the sodium channel inhibitor # µM tetrodotoxin# which abolished the action potentials and caused sustained depolarization during application of stimulating waves# Note: Actual amplitude measured on the oscilloscope may be smaller due to calibration factors# For the employed electrode configuration# #V translates to # V/cm at the location of neurons# Neuron action potentials were visualized using the voltage-sensitive fluorescent dy')
211 ('001271', 'Inhibition of sodium channels with tetrodotoxin', 'Stimulation was applied with a #ms-long sine wave at #kHz with #V amplitude# The experiment was performed without tetrodotoxin (vehicle control)# Note: Actual amplitude measured on the oscilloscope may be smaller due to calibration factors# For the employed electrode configuration# #V translates to # V/cm at the location of neurons# Neuron action potentials were visualized using the voltage-sensitive fluorescent dye FluoVolt# All experiments were performed in standard physiological solution containing (in mM): # NaCl# # KCl# # CaCl# # MgCl# # D-glucose# ')
5 ('001271', 'Inhibition of sodium channels with tetrodotoxin', 'Stimulation was applied with a sham recording where no stimulation was applied (# Hz# # V)# The experiment was performed without tetrodotoxin (vehicle control)# Note: Actual amplitude measured on the oscilloscope may be smaller due to calibration factors# For the employed electrode configuration# #V translates to # V/cm at the location of neurons# Neuron action potentials were visualized using the voltage-sensitive fluorescent dye FluoVolt# All experiments were performed in standard physiological solution containing (in mM): # NaCl# # KCl# # CaCl# # MgCl')
65 ('001272', 'Di-8-ANEPPS instead of FluoVolt', 'Stimulation was applied with a #ms-long sine wave at #kHz with 
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tab4.py <<'E'
import pickle,re
from itertools import groupby
from collections import Counter
R=pickle.load(open("big.pkl","rb"))
C=Counter()
def short(r): 
    m=r["desc"].split(". ",1)[1]; return m
for r in R:
    if r["ds"]!="001048":
        C[(r["ds"],re.sub(r"[\d.,]+V","#V",short(r)))]+=1
for k,v in C.items(): print(v,k)
for d in ("001273","001274"):
    Q=sorted([r for r in R if r["ds"]==d],key=lambda r:(r["subj"].split("_")[1],int(r["subj"].split("_")[0]),r["start"]))
    for s,g in groupby(Q,key=lambda r:r["subj"]):
        g=list(g); print("##",d,s,len(g))
        def key(r):
            m=short(r); return (m.split(" amplitude")[0].replace("Stimulation was applied with ",""), "fwd" if "forward" in m else "back" if "backward" in m else "?", (re.search(r"Electrode position[^.]*",m) or [""])[0], r["shape"][0])
        for k,gg in groupby(g,key=key): gg=list(gg); print("    ",k,len(gg),gg[0]["start"][11:19],gg[-1]["start"][11:19])
E
v/bin/python tab4.py
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/brhlrtmo6.txt

Preview (first 2KB):
32 ('001273', "Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a backward manner, starting after pulse application and proceeding in reverse to ensure repeated pulses did not alter the cell's response. Electrode position not specified. Note: For #V pulse amplitude, the actual measured amplitude was #V; for #V, the actual measured was #V; for #V, the actual measured was #V; and for #V, the actual measured was #V. Distance between electrodes 1.4 mm, electrode diameter 0.5 mm. Neuron action potentials were visualized using the voltage-sensitive fluorescent dye FluoVolt FITC filter cube. All experiments were performed in standard physiological solution containing (in mM): 140 NaCl, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg). More method details in the related manuscript.")
31 ('001273', 'Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a forward manner, following the sequence of pulse application to mimic the real-time progression of events. Electrode position not specified. Note: For #V pulse amplitude, the actual measured amplitude was #V; for #V, the actual measured was #V; for #V, the actual measured was #V; and for #V, the actual measured was #V. Distance between electrodes 1.4 mm, electrode diameter 0.5 mm. Neuron action potentials were visualized using the voltage-sensitive fluorescent dye FluoVolt FITC filter cube. All experiments were performed in standard physiological solution containing (in mM): 140 NaCl, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg). More method details in the related manuscript.')
...
</persisted-output>
Shell cwd was reset
[... 1 more lines not kept]
```

**Agent**

Main facts so far: only 3 of the 8 Di-8-ANEPPS neurons are present, and none of the 250-ms sessions used NaGlu. Now the strobe sessions.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python tab4.py > t4.txt; grep -n "^[0-9]* (" t4.txt | cut -c1-420; grep -v "^[0-9]* (" t4.txt | sed 's/ long rectangular pulse//; s/Electrode position/EP/' | cut -c1-260
```

```
1:32 ('001273', "Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a backward manner, starting after pulse application and proceeding in reverse to ensure repeated pulses did not alter the cell's response. Electrode position not specified. Note: For #V pulse amplitude, the actual measured amplitude was #V; for #V, the actual measured was #V; for #V, the actual m
2:31 ('001273', 'Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a forward manner, following the sequence of pulse application to mimic the real-time progression of events. Electrode position not specified. Note: For #V pulse amplitude, the actual measured amplitude was #V; for #V, the actual measured was #V; for #V, the actual measured was #V; and for #V, the
3:40 ('001273', "Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a backward manner, starting after pulse application and proceeding in reverse to ensure repeated pulses did not alter the cell's response. Electrodes positioned above (Up) and below (Bottom) the neuron. Note: For #V pulse amplitude, the actual measured amplitude was #V; for #V, the actual measure
4:16 ('001273', "Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a backward manner, starting after pulse application and proceeding in reverse to ensure repeated pulses did not alter the cell's response. Electrodes positioned Right and Left of the neuron. Note: For #V pulse amplitude, the actual measured amplitude was #V; for #V, the actual measured was #V; fo
5:19 ('001273', 'Stimulation was applied with 2 µs long rectangular pulse at #V amplitude . The recording was performed in a forward manner, following the sequence of pulse application to mimic the real-time progression of events.Electrodes positioned Right and Left of the neuron. Note: For #V pulse amplitude, the 
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tab5.py <<'E'
import pickle,re
R=pickle.load(open("small.pkl","rb"))
from itertools import groupby
Q=sorted([r for r in R if r["ds"] in("001271",)],key=lambda r:(r["subj"].split("_")[1],int(r["subj"].split("_")[0]),r["start"]))
import datetime as D
for s,g in groupby(Q,key=lambda r:r["subj"]):
    p=None;o=[]
    for r in g:
        t=D.datetime.fromisoformat(r["start"]); 
        if p: o.append(f"-{int((t-p).total_seconds())}-")
        o.append(re.search(r"([\d.,]+) ?V",r["desc"]).group(1)+("T" if "in the presence" in r["desc"] else "")); p=t
    print(s," ".join(o))
E
v/bin/python tab5.py
v/bin/python - <<'E'
import subprocess
E
uv pip install -q --python v/bin/python pymupdf; v/bin/python - <<'E'
import fitz,glob
d=fitz.open("paper/10.1016-j.xcrp.2025.102660.supp.pdf")
for i in (1,2,3): d[i].get_pixmap(dpi=90).save(f"s{i}.png")
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t6.py <<'E'
import pickle,re
from itertools import groupby
from collections import Counter
R=pickle.load(open("big.pkl","rb"))
C=Counter()
for r in R:
    if r["ds"]=="001274": C[re.sub(r"Subject ID: \S+ ","",r["desc"])[ -900:]]+=1
print(Counter(re.sub(r"^.*?(Electrode position|Electrodes positioned)",r"\1",r["desc"],flags=re.S) for r in R if r["ds"]=="001274"))
print(Counter(r["adesc"][:3000] for r in R if r["ds"]=="001274"))
print(Counter(re.search(r"Note: For.*?\. ",r["desc"]).group(0) for r in R if r["ds"]=="001273"))
Q=sorted([r for r in R if r["ds"]=="001273"],key=lambda r:(r["subj"].split("_")[1],int(r["subj"].split("_")[0]),r["start"]))
for s,g in groupby(Q,key=lambda r:(r["subj"],re.search(r"([\d,]+)V",r["desc"]).group(1),(re.search(r"Electrodes positioned.*?neuron",r["desc"]) or [None])[0])): g=list(g);print(s,len(g))
for s,g in groupby(sorted([r for r in R if r["ds"]=="001274"],key=lambda r:(r["subj"].split("_")[1],int(r["subj"].split("_")[0]),r["start"])),key=lambda r:(r["subj"],"TTX" if "in the presence" in r["desc"] else "noTTX")): print(s,len(list(g)))
E
v/bin/python t6.py
```

```
Counter({'Electrode position not specified. Distance between electrodes 0.12 mm, electrode diameter 0.1 mm. Neuron action potentials were visualized using the voltage-sensitive fluorescent dye FluoVolt and a FITC filter cube. All experiments were performed in standard physiological solution containing (in mM): 140 NaCl, 5.4 KCl, 2 CaCl2, 1.5 MgCl2, 10 D-glucose, and 10 HEPES (pH 7.3, 290-300 mOsm/kg). More method details in the related manuscript.': 232})
Counter({'Optical time-lapse (strobe imaging) recordings of plasma membrane (PM) polarization were performed at 6 Hz (image frames were taken at this rate, but the data represent events occurring at MHz rates). Exposures began 1 µs after the start of recording for single pulse exposures and immediately at the start of the recordings for sine wave exposures. The strobe imaging method utilizes pulsed laser fluorescence microscopy, where a single short-pulse laser flash is delivered at a precise time interval before, during, or after the event (application of an electric pulse (EP)). Cells were pre-loaded with a voltage-sensitive FluoVolt dye, which responds to transmembrane potential changes within nanoseconds.': 232})
Counter({'Note: For 40V pulse amplitude, the actual measured amplitude was 25V; for 80V, the actual measured was 62V; for 100V, the actual measured was 79V; and for 130V, the actual measured was 102V. ': 181})
('1_20240117', '40,0', None) 7
('1_20240117', '80,0', None) 8
('2_20240117', '40,0', None) 8
('2_20240117', '80,0', None) 8
('3_20240117', '40,0', None) 8
('3_20240117', '80,0', None) 8
('4_20240117', '40,0', None) 8
('4_20240117', '80,0', None) 8
('1_20240119', '40,0', 'Electrodes positioned above (Up) and below (Bottom) the neuron') 8
('1_20240119', '40,0', 'Electrodes positioned Right and Left of the neuron') 8
('2_20240119', '40,0', 'Electrodes positioned Right and Left of the neuron') 8
('2_20240119', '40,0', 'Electrodes positioned above (Up) and below (Bottom) the neuron') 8
('2_20240119', 
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
mkdir -p entries/semenov-2025; cat > entries/semenov-2025/membrane.py <<'E'
"""Loading and measures for Semenov et al. (2025), DANDI:001030 to 001035, 001048 and 001271 to 001274.

Where each parameter comes from. "F1 to F9" and "O1 to O12" are the items of the header of
claims/semenov-2025.yaml, which cite the paper. Anything else is marked in the docstrings as taken
from a passage of the paper, as an assumption, or as a standard choice.

Files are streamed: the small ones (under 4 MB) are fetched whole into memory, the strobe movies
(about 50 to 180 MB) are read by remfile and h5py, one per process, and reduced to a small image
and a few traces before the next is read. Nothing is written to disk.
"""
import datetime
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
import requests
from scipy import ndimage, optimize, signal, stats

API = "https://api.dandiarchive.org/api"
VERSIONS = {
    "001030": "0.240520.1924", "001031": "0.240520.1924", "001032": "0.240527.1432",
    "001033": "0.240527.1432", "001034": "0.240527.1431", "001035": "0.240527.1432",
    "001048": "0.250701.1624", "001271": "0.250805.1352", "001272": "0.250805.1358",
    "001273": "0.250805.1356", "001274": "0.250805.1401"}
SMALL = ["001030", "001031", "001032", "001033", "001034", "001035", "001271", "001272"]
V_PER_CM = 36.0        # V/cm per V of one polarity (O6; description of 001030)
STIM_MS = 250.0        # F3
PRE_MS = 50.0          # F3


def assets(dandiset):
    """Every asset of the pinned version, with its metadata."""
    out = []
    url = f"{API}/dandisets/{dandiset}/versions/{VERSIONS[dandiset]}/assets/?page_size=1000&metadata=true"
    while url:
        page = requests.get(url, timeout=60).json()
        out += page["results"]
        url = page["next"]
    return [dict(ds=dandiset, path=a["path"], size=a["size"],
                 url=[u for u in a["metadata"]["contentUrl"] if "s3" in u][0]) for a in out]


def _text(f, name):
    return f[name][()].decode() if name in f else ""


def _meta(f, item):
    group = f["acquisition"][list(f["acquisition"])[0]]
    return group, dict(
        ds=item["ds"], path=item["path"], url=item["url"], desc=_text(f, "session_description"),
        method=str(group.attrs.get("description", "")), session=_text(f, "general/session_id"),
        subject=_text(f, "general/subject/subject_id"), species=_text(f, "general/subject/species"),
        strain=_text(f, "general/subject/strain"), about=_text(f, "general/subject/description"),
        start=_text(f, "session_start_time"), shape=group["data"].shape,
        rate=float(group["starting_time"].attrs["rate"]))


def _retry(function, *args, tries=5):
    for k in range(tries):
        try:
            return function(*args)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(1 + 2 * k)


# ---------------------------------------------------------------- fast imaging, 16 x 16 pixels

def parse(meta):
    """Stimulus of a fast-imaging session, from its description and session id."""
    d, s = meta["desc"], meta["session"]
    out = dict(sham=False, mod=0.0, ttx="in the presence of the sodium channel inhibitor" in d,
               solution="NaGlu" if "NaGluconate" in d else "NaCl",
               dye="Di-8-ANEPPS" if "Di-8-ANEPPS" in d else "FluoVolt")
    if "sham" in d:
        return dict(out, sham=True, carrier=0.0, volts=0.0)
    if meta["ds"] in ("001271", "001272"):
        f, unit = re.search(r"at ([\d.]+) ?(k?Hz)", d).groups()
        v = re.search(r"with ([\d.,]+) ?V amplitude", d).group(1)
    else:
        f, unit = re.match(r"([\d.]+)(k?Hz)", s).groups()
        v = re.search(r"([\d.,]+) ?V$", s).group(1)
        if "spindle" in s:
            out["mod"] = float(re.search(r"modulated at ([\d.]+) ?Hz", d).group(1))
    return dict(out, carrier=float(f) * (1000 if unit == "kHz" else 1), volts=float(v.replace(",", ".")))


def soma_masks(image):
    """O1. (a) Component nearest the image centre of an Otsu threshold, (b) the same eroded by 2 pixels."""
    counts, edges = np.histogram(image, 256)
    mid = (edges[1:] + edges[:-1]) / 2
    w0, w1 = np.cumsum(counts), counts.sum() - np.cumsum(counts)
    s = np.cumsum(counts * mid)
    with np.errstate(all="ignore"):
        between = w0 * w1 * (s / w0 - (s[-1] - s) / w1) ** 2
    level = mid[np.nanargmax(between[:-1])]
    labels, n = ndimage.label(image > level)
    centre = (np.array(image.shape) - 1) / 2
    yy, xx = np.indices(image.shape)
    distance = np.hypot(yy - centre[0], xx - centre[1])
    best = min(range(1, n + 1), key=lambda k: distance[labels == k].min())
    a = labels == best
    return a, ndimage.binary_erosion(a, iterations=2)


def _small(item):
    def get():
        return h5py.File(io.BytesIO(requests.get(item["url"], timeout=90).content), "r")
    with _retry(get) as f:
        group, meta = _meta(f, item)
        x = group["data"][:].astype(np.float32)
    meta.update(parse(meta))
    onset = 0.025 if meta["ds"] in ("001030", "001031") else PRE_MS / 1000
    meta["on"] = int(np.ceil(onset * meta["rate"]))
    image = x[:meta["on"]].mean(0)
    a, b = soma_masks(image)
    meta["pixels"] = (int(a.sum()), int(b.sum()))
    meta["emission"] = {"a": x[:, a].mean(1), "b": x[:, b].mean(1) if b.any() else None}
    meta["image"] = image
    meta["checksum"] = hash(x.tobytes()) if False else __import__("hashlib").md5(x.tobytes()).hexdigest()
    meta["saturated"] = float((x >= 65535).mean())
    return meta


def load_fast(dandisets=SMALL, workers=12):
    """Every fast-imaging session, reduced to its two soma traces and mean pre-stimulus image."""
    items = [i for d in dandisets for i in assets(d)]
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(_small, items, chunksize=6))
    for s in out:
        s["when"] = datetime.datetime.fromisoformat(s["start"])
        # 001030 gives volts of one polarity; 001032 to 001035 say peak-to-peak; for 001271 and
        # 001272, which do not say, the fields printed in Figures S1 and S2 fit peak-to-peak only.
        peak = s["volts"] if s["ds"] in ("001030", "001031") else s["volts"] / 2
        s["field"] = peak * V_PER_CM
        # 001030 and 001031 name a "subject" per neuron and voltage: the neuron is the part before "_"
        s["neuron"] = s["subject"].split("_")[0] if s["ds"] in ("001030", "001031") else s["subject"]
    return sorted(out, key=lambda s: (s["ds"], s["neuron"], s["when"]))


def dff(session, mask="a", base="a", sign=1):
    """F1, O1, O2. dF in percent, before any correction. `sign` -1 inverts Di-8-ANEPPS traces."""
    f = session["emission"][mask]
    if f is None:
        return None
    on = session["on"]
    first = 0 if base == "a" else max(0, on - int(round(0.020 * session["rate"])))
    f0 = f[first:on].mean()
    return sign * 100 * (f - f0) / f0


def find_aps(y, rate, on, off, rule="b", level=5.0, low=1.0, high=20.0, apart=5.0):
    """O3. Action potentials between frames `on` and `off`.

    A local maximum, at least 5 ms from a larger one, with a width at half height of 1 to 20 ms and
    (a) a peak above `level` over F0, the half height taken from F0, or (b) a rise of at least
    `level` above the lowest point since the previous AP (or onset), the half height taken from that
    point. Returns arrays of peak frame, height over F0, rise, width (ms)."""
    ms = 1000 / rate
    seg = y[on:off]
    peaks, _ = signal.find_peaks(seg, distance=max(1, int(np.ceil(apart / ms))))
    out, start = [], 0
    for p in peaks:
        trough = start + int(np.argmin(seg[start:p + 1]))
        base = seg[trough] if rule == "b" else 0.0
        rise = seg[p] - base
        if rise < level:
            continue
        half = base + rise / 2
        left = p
        while left > 0 and seg[left] > half:
            left -= 1
        right, end = on + p, len(y) - 1
        while right < end and y[right] > half:
            right += 1
        width = (right - (on + left)) * ms
        if low <= width <= high:
            out.append((on + p, seg[p], rise, width))
            start = p
    return np.array(out).reshape(-1, 4)
E
cat > $TMPDIR/ex.py <<'E'
import sys,time,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
t=time.time(); S=M.load_fast(); print(len(S),time.time()-t); pickle.dump(S,open("fast.pkl","wb"))
from collections import Counter
print(Counter((s["ds"],s["mod"]) for s in S))
for d in M.SMALL:
    p=np.array([s["pixels"] for s in S if s["ds"]==d]); print(d,"mask px a",np.percentile(p[:,0],[0,25,50,75,100]),"b",np.percentile(p[:,1],[0,25,50,75,100]),"empty b",(p[:,1]==0).sum())
E
cd $TMPDIR; v/bin/python ex.py
```

```
1182 59.41365456581116
Counter({('001271', 0.0): 287, ('001035', 0.0): 254, ('001033', 0.0): 149, ('001032', 0.0): 138, ('001034', 0.0): 138, ('001272', 0.0): 65, ('001033', 20.0): 44, ('001032', 20.0): 40, ('001034', 20.0): 40, ('001030', 0.0): 17, ('001031', 0.0): 10})
001030 mask px a [ 2.  5. 15. 83. 93.] b [ 0.  0.  0.  1. 12.] empty b 12
001031 mask px a [  1.    58.25 110.   111.75 116.  ] b [ 0.    1.5   6.    6.75 10.  ] empty b 3
001032 mask px a [  1.    19.    39.    64.25 133.  ] b [ 0.  0.  0.  2. 51.] empty b 125
001033 mask px a [ 1. 26. 39. 66. 95.] b [ 0.  0.  1.  2. 16.] empty b 88
001034 mask px a [  1.    19.    39.    64.25 133.  ] b [ 0.  0.  0.  2. 51.] empty b 125
001035 mask px a [  1.   9.  35.  62. 147.] b [ 0.  0.  0.  2. 47.] empty b 165
001271 mask px a [  1.  24.  35.  55. 109.] b [ 0.  0.  0.  0. 10.] empty b 217
001272 mask px a [ 28.  31.  35.  46. 104.] b [0. 0. 0. 0. 5.] empty b 64
Shell cwd was reset to
```

**Agent**

Reading O1 leaves tiny or empty masks at 16 x 16 pixels, so I'll look at the images and traces.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > im.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=pickle.load(open("fast.pkl","rb")); 
N={}
for s in S:
    if s["ds"] not in("001034","001031"): N.setdefault((s["ds"],s["neuron"]),[]).append(s)
print(len(N))
fig,ax=plt.subplots(7,12,figsize=(15,9.5)); 
for x in ax.flat: x.axis("off")
for x,(k,v) in zip(ax.flat,N.items()):
    s=v[len(v)//2]; a,b=M.soma_masks(s["image"]); x.imshow(s["image"],cmap="gray"); x.contour(a,[.5],colors="r",linewidths=1); x.set_title(f"{k[0][-2:]} {k[1][:11]} {a.sum()}",fontsize=7)
plt.tight_layout(); plt.savefig("im.png",dpi=75)
# one neuron: masks through sessions
for k in [("001035","6_4"),("001033","3_2"),("001271","5_20240730")]:
    print(k,[s["pixels"][0] for s in N[k]])
E
v/bin/python im.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im.png"
}
```

```
66
('001035', '6_4') [27, 27, 24, 24, 30, 27, 26, 26, 28, 29, 27, 29, 29, 27, 26, 27, 26, 28, 25, 30, 27, 31, 24, 28, 27, 27, 28, 28, 28, 28]
('001033', '3_2') [86, 86, 91, 86, 86, 87, 88, 88, 91, 84, 90, 83, 85, 85, 90, 88, 94, 92, 91, 95, 95]
('001271', '5_20240730') [78, 78, 80, 79, 78, 82, 81, 79, 74, 73, 75, 77, 78]
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/semenov-2025 && python - <<'E'
p="membrane.py"; s=open(p).read()
s=s.replace('''"b": x[:, b].mean(1) if b.any() else None}''','''"b": x[:, b].mean(1) if b.any() else None,
                        "w": x.mean((1, 2))}''')
s=s.replace('''hash(x.tobytes()) if False else __import__("hashlib").md5(x.tobytes()).hexdigest()''','''hashlib.md5(x.tobytes()).hexdigest()''').replace("import datetime\nimport io","import datetime\nimport hashlib\nimport io")
open(p,"w").write(s)
E
cd $TMPDIR; cat > tr.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=pickle.load(open("fast.pkl","rb")); 
def show(ds,n,mask,ax,sel=lambda s:True):
    v=[s for s in S if s["ds"]==ds and s["neuron"]==n and sel(s)]; 
    for i,s in enumerate(v):
        y=M.dff(s,mask,sign=-1 if s["dye"][0]=="D" else 1); off=min(len(y),s["on"]+int(.25*s["rate"]))
        ax.plot(np.arange(len(y))/s["rate"]*1e3,y+14*i,lw=.4,color="k"); 
        for r,c in (("a","b"),("b","r")):
            A=M.find_aps(y,s["rate"],s["on"],off,r)
            ax.plot(A[:,0]/s["rate"]*1e3,A[:,1]+14*i+(1.5 if r=="a" else 0),".",color=c,ms=4)
        ax.text(-60,14*i,f"{s['carrier']/1000:g}k{'m' if s['mod'] else ''} {s['volts']:g}V{'T' if s['ttx'] else ''}",fontsize=6)
    ax.set_title(f"{ds} {n} {mask}",fontsize=8); ax.set_ylim(-10,14*len(v)+10)
if __name__=="__main__":
    fig,ax=plt.subplots(1,6,figsize=(20,13)); 
    k=sys.argv[2:]; 
    for i in range(0,len(k)): d,n,m=k[i].split("/"); show(d,n,m,ax[i])
    plt.tight_layout(); plt.savefig(sys.argv[1],dpi=70)
E
v/bin/python ex.py >/dev/null; v/bin/python tr.py a.png 001035/6_4/w 001035/6_4/a 001033/3_2/w 001033/3_2/a 001032/7_1/w 001032/7_1/a & 
cd $TMPDIR; wait; v/bin/python tr.py b.png 001033/10_2/w 001035/3_4/w 001271/18_20240801/w 001271/10_20240731/w 001272/3_20240806/w 001272/2_20240806/w
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > chk.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
S=pickle.load(open("fast.pkl","rb"))
from itertools import groupby
# first/last frame
for d in M.SMALL:
    Q=[s for s in S if s["ds"]==d]; r=[]
    for s in Q:
        y=M.dff(s,"w"); r.append([y[0],y[1],y[2],y[-3],y[-2],y[-1]])
    print(d,"dF of frames 0,1,2,-3,-2,-1 median",np.median(r,0).round(2),"min",np.min(r,0).round(1), "saturated",max(s["saturated"] for s in Q))
def cc(a,b): 
    a=a["image"];b=b["image"]; best=-1
    for dy in(-2,-1,0,1,2):
        for dx in(-2,-1,0,1,2):
            A=a[max(0,dy):16+min(0,dy),max(0,dx):16+min(0,dx)];B=b[max(0,-dy):16+min(0,-dy),max(0,-dx):16+min(0,-dx)]
            best=max(best,np.corrcoef(A.ravel(),B.ravel())[0,1])
    return best
# interleaving in time across neurons & identity
for d in("001032","001033","001035","001271","001272"):
    Q=sorted([s for s in S if s["ds"]==d],key=lambda s:s["when"]); runs=[(k,list(g)) for k,g in groupby(Q,key=lambda s:s["neuron"])]
    seen={}
    for k,g in runs: seen.setdefault(k,[]).append(g)
    print(d,"order runs:",[(k,len(g),g[0]["start"][11:19]) for k,g in runs if len(seen[k])>1])
    N={k:[s for s in Q if s["neuron"]==k] for k in seen}
    ks=list(N)
    print("  first-last corr low:",[(k,round(min(cc(N[k][0],x) for x in N[k]),2)) for k in ks if min(cc(N[k][0],x) for x in N[k])<.7])
    print("  between >0.85:",[(a,b,round(max(cc(N[a][-1],N[b][0]),cc(N[a][0],N[b][0])),2)) for i,a in enumerate(ks) for b in ks[i+1:] if max(cc(N[a][-1],N[b][0]),cc(N[a][0],N[b][0]))>.85])
E
v/bin/python chk.py
v/bin/python - <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M,numpy as np
S=pickle.load(open("/tmp/claude-1001/fast.pkl","rb"))
for n in ("13_1","14_1"):
    print(n,[(s["start"][11:19],s["session"]) for s in S if s["ds"]=="001032" and s["neuron"]==n])
# pre-stimulus false APs per mask
for m in "wab":
    k=n=0;sd=[]
    for s in S:
        if s["ds"] in("001032","001033","001035","001271"):
            y=M.dff(s,m)
            if y is None: continue
            n+=1;k+=len(M.find_aps(y,s["rate"],3,s["on"])); sd.append(y[3:s["on"]].std())
    print(m,"sessions",n,"APs found before stimulus",k,"median SD",np.median(sd))
E
```

```
001030 dF of frames 0,1,2,-3,-2,-1 median [301.74  -8.35  -6.8   -8.42  -9.8   -5.23] min [154.6 -12.9 -10.6 -12.5 -12.8  -9.5] saturated 0.0
001031 dF of frames 0,1,2,-3,-2,-1 median [295.24  -6.9   -6.25  -4.15  -4.36  -1.26] min [238.5 -11.3 -12.  -10.2  -8.1  -6. ] saturated 0.0
001032 dF of frames 0,1,2,-3,-2,-1 median [225.72  -5.9   -4.76  -2.73  -2.47   2.55] min [ 90.  -10.5  -8.7 -90.  -90.  -89.6] saturated 0.0
001033 dF of frames 0,1,2,-3,-2,-1 median [212.66  -4.04  -3.55  -2.62  -2.59   2.58] min [150.2 -10.   -6.5  -8.5  -7.   -2.2] saturated 0.0
001034 dF of frames 0,1,2,-3,-2,-1 median [225.72  -5.9   -4.76  -2.73  -2.47   2.55] min [ 90.  -10.5  -8.7 -90.  -90.  -89.6] saturated 0.0
001035 dF of frames 0,1,2,-3,-2,-1 median [209.98  -3.84  -3.44  -2.53  -2.49   2.5 ] min [ 49.2 -13.1 -12.3 -13.4 -13.4 -13.2] saturated 0.0
001271 dF of frames 0,1,2,-3,-2,-1 median [162.95  -4.83  -3.99  -2.27  -2.18   3.  ] min [77.6 -9.3 -8.3 -5.4 -5.9 -1.1] saturated 0.0
001272 dF of frames 0,1,2,-3,-2,-1 median [122.96   0.9    0.7   -2.69  -2.6    2.25] min [ 62.9  -7.9  -6.6 -10.8  -9.7  -6.4] saturated 0.0
001032 order runs: [('13_1', 4, '23:26:14'), ('14_1', 1, '23:33:43'), ('13_1', 9, '23:34:47'), ('14_1', 14, '23:41:09')]
  first-last corr low: [('5_1', np.float64(0.24)), ('13_1', np.float64(0.52)), ('14_1', np.float64(0.46))]
  between >0.85: [('13_1', '14_1', np.float64(1.0))]
001033 order runs: []
  first-last corr low: []
  between >0.85: []
001035 order runs: []
  first-last corr low: [('12_4', np.float64(0.65)), ('13_4', np.float64(0.64))]
  between >0.85: [('10_4', '13_4', np.float64(0.86))]
001271 order runs: [('14_20240731', 6, '21:12:48'), ('14_20240731', 19, '21:28:29'), ('16_20240801', 8, '22:11:25'), ('16_20240801', 7, '22:19:40')]
  first-last corr low: []
  between >0.85: []
[... 9 more lines not kept]
```

**Agent**

Frame 0 of every movie is a roughly +200% artefact, so it has to be left out of F0. Neurons 13_1 and 14_1 also look partly mislabelled. I'll check both.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > chk2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
from chk import cc
E
sed -i 's/^S=pickle/S=pickle/' chk.py
cat > chk2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=pickle.load(open("fast.pkl","rb"))
c=lambda a,b:np.corrcoef(a["image"].ravel(),b["image"].ravel())[0,1]
Q=sorted([s for s in S if s["ds"]=="001032" and s["neuron"] in("13_1","14_1","12_1")],key=lambda s:s["when"])
r=[Q[0]]
for p,s in zip([None]+Q,Q): print(s["neuron"],s["start"][11:19],s["session"][:26],"corr prev",None if p is None else round(c(p,s),2),"mean F",int(s["image"].mean()))
fig,ax=plt.subplots(6,16,figsize=(16,6.4)); 
for a in ax.flat:a.axis("off")
def row(i,Q):
    for a,s in zip(ax[i],Q): a.imshow(s["image"],cmap="gray"); a.set_title(f"{s['neuron'][:5]} {s['start'][11:19]}\n{s['volts']}V",fontsize=6)
row(0,Q[4:20]);row(1,Q[20:])
row(2,[s for s in S if s["ds"]=="001032" and s["neuron"]=="5_1"]); 
row(3,[s for s in S if s["ds"]=="001035" and s["neuron"]=="13_4"]);row(4,[s for s in S if s["ds"]=="001035" and s["neuron"]=="12_4"]);
row(5,[s for s in S if s["ds"]=="001035" and s["neuron"]=="10_4"])
plt.tight_layout();plt.savefig("c.png",dpi=70)
# within-neuron consecutive correlation drops
for d in("001032","001033","001035","001271","001272"):
    for n in sorted({s["neuron"] for s in S if s["ds"]==d}):
        v=[s for s in S if s["ds"]==d and s["neuron"]==n]; k=[round(c(a,b),2) for a,b in zip(v,v[1:])]
        if k and min(k)<.8: print(d,n,k)
# noisy pre-stim
bad={}
for s in S:
    if s["ds"] in("001032","001033","001035","001271"):
        f=s["emission"]["w"]; f0=f[1:s["on"]].mean(); y=100*(f-f0)/f0; k=len(M.find_aps(y,s["rate"],3,s["on"]))
        if k: bad.setdefault((s["ds"],s["neuron"]),[]).append((s["volts"],k,round(y[3:s["on"]].std(),1),int(f0)))
for k,v in bad.items(): print(k,v[:8])
E
v/bin/python chk2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

```
12_1 23:18:09 2kHz_sine_stimulation_15V corr prev None mean F 4278
12_1 23:19:03 2kHz_sine_stimulation_10V corr prev 0.99 mean F 4060
12_1 23:19:45 2kHz_sine_stimulation_8V corr prev 1.0 mean F 4301
12_1 23:20:21 2kHz_sine_stimulation_9V corr prev 1.0 mean F 4528
12_1 23:21:11 2kHz_sine_stimulation_10V corr prev 0.64 mean F 4732
12_1 23:23:01 2kHz_sine_stimulation_4V corr prev 0.81 mean F 4770
12_1 23:23:15 2kHz_sine_stimulation_4V corr prev 1.0 mean F 4602
13_1 23:26:14 2kHz_sine_stimulation_4V corr prev 0.04 mean F 3315
13_1 23:26:47 2kHz_sine_stimulation_5V corr prev 0.99 mean F 2984
13_1 23:27:05 2kHz_sine_stimulation_5V corr prev 0.99 mean F 2936
13_1 23:27:27 2kHz_sine_stimulation_6V corr prev 0.99 mean F 2799
14_1 23:33:43 2kHz_sine_stimulation_4V corr prev 0.14 mean F 3496
13_1 23:34:47 20kHz_sine_stimulation_14V corr prev 0.99 mean F 3108
13_1 23:35:23 20kHz_sine_stimulation_13V corr prev 0.99 mean F 2975
13_1 23:35:44 20kHz_sine_stimulation_12V corr prev 0.99 mean F 2818
13_1 23:36:06 20kHz_sine_stimulation_11V corr prev 1.0 mean F 2767
13_1 23:36:24 20kHz_sine_stimulation_10V corr prev 1.0 mean F 2736
13_1 23:36:39 20kHz_sine_stimulation_9V corr prev 1.0 mean F 2698
13_1 23:37:03 20kHz_sine_stimulation_8V corr prev 1.0 mean F 2698
13_1 23:37:20 20kHz_sine_stimulation_8.5 corr prev 1.0 mean F 2700
[... 68 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/semenov-2025 && python - <<'E'
p="membrane.py"; s=open(p).read()
old=s[s.index("def dff("):s.index("def find_aps(")]
new='''# Sessions whose image shows another cell than the rest of their subject (shown in the notebook, cell
# finding-neuron-labels): the later sessions of 13_1 and the first of 14_1 are one cell, and the
# first session of 5_1 is a cell of its own.
def true_cell(session):
    n, t = session["neuron"], session["start"][11:19]
    if session["ds"] in ("001032", "001034"):
        tail = n[-2:]
        if n[:-2] == "13" and t > "23:30" or n[:-2] == "14" and t < "23:40":
            return "13b" + tail
        if n[:-2] == "5" and t < "21:33":
            return "5b" + tail
    return n


def dff(session, mask="w", base="a", sign=None):
    """F1, O1, O2. dF in percent. Di-8-ANEPPS traces are inverted unless `sign` is given.

    `mask` "w" is the whole 16 x 16 frame: the movies are stored cropped to the soma, so the frame is
    the region over the "entire cell soma" that the dataset itself gives. "a" and "b" are O1.
    Frame 0 of every movie is an artefact (about three times the emission of the next) and is left out."""
    f = session["emission"][mask]
    if f is None:
        return None
    on = session["on"]
    first = 1 if base == "a" else on - int(round(0.020 * session["rate"]))
    f0 = f[first:on].mean()
    y = (sign or (-1 if session["dye"] == "Di-8-ANEPPS" else 1)) * 100 * (f - f0) / f0
    y[0] = y[1]
    return y


'''
s=s.replace(old,new)
s=s.replace('''    return sorted(out, key=lambda s: (s["ds"], s["neuron"], s["when"]))
''','''        s["cell"] = true_cell(s)
        # Light off: F0 near the camera's dark level, or emission lost (over 50% down) before the end.
        frame = s["emission"]["w"]
        s["f0"] = float(frame[1:s["on"]].mean())
        s["dark"] = s["f0"] < 1000
        lost = np.flatnonzero(frame[s["on"]:] < 0.5 * s["f0"])
        s["valid"] = len(frame) if s["dark"] or not len(lost) else int(s["on"] + lost[0])
    return sorted(out, key=lambda s: (s["ds"], s["neuron"], s["when"]))
''')
open(p,"w").write(s)
E
cd $TMPDIR; v/bin/python ex.py > /dev/null; cat > fp.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
S=pickle.load(open("fast.pkl","rb"))
print("F0 sorted",sorted(int(s["f0"]) for s in S)[:14]); print("truncated",[(s["ds"],s["cell"],s["session"],s["valid"],s["shape"][0]) for s in S if s["valid"]<s["shape"][0] and s["ds"]!="001034"], "dark",[(s["cell"],s["volts"]) for s in S if s["dark"]])
sm=lambda y:np.convolve(y,np.ones(3)/3,"same")
def cnt(Q,w,name):
    for m in "wa":
        o=[]
        for rule,f in(("a",0),("b",0),("b",1)):
            k=[]
            for s in Q:
                y=M.dff(s,m); y=sm(y) if f else y; a,b=w(s); k.append(len(M.find_aps(y,s["rate"],a,b,rule)))
            o.append(f"{rule}{'3' if f else ''}: {np.mean(np.array(k)>0):.3f} of sessions, {np.sum(k)} APs")
        print(name,m,len(Q),o)
q=int(.25*3086.4)
T=[s for s in S if s["ds"]=="001271" and (s["ttx"] and s["volts"]<=7 or s["sham"])]
cnt(T,lambda s:(s["on"],s["on"]+q),"TTX/sham stim window")
P=[s for s in S if s["ds"] in("001032","001033","001035","001271") and not s["dark"]]
cnt(P,lambda s:(2,s["on"]),"pre 50ms")
L=[s for s in P if not s["ttx"] and s["carrier"]>=1e4 and s["volts"]<=6]
cnt(L,lambda s:(s["on"],s["on"]+q),"20kHz <=6V")
E
v/bin/python fp.py
```

```
F0 sorted [241, 961, 1285, 1322, 1324, 1331, 1341, 1353, 1362, 1370, 1383, 1387, 1388, 1391]
truncated [('001032', '3_1', '2kHz_sine_stimulation_5.7V', 1700, 1800)] dark [('12_4', 10.0), ('2_20240806', 5.0)]
TTX/sham stim window w 71 ['a: 0.000 of sessions, 0 APs', 'b: 0.352 of sessions, 39 APs', 'b3: 0.000 of sessions, 0 APs']
TTX/sham stim window a 71 ['a: 0.028 of sessions, 4 APs', 'b: 0.915 of sessions, 668 APs', 'b3: 0.423 of sessions, 104 APs']
pre 50ms w 911 ['a: 0.000 of sessions, 0 APs', 'b: 0.305 of sessions, 280 APs', 'b3: 0.000 of sessions, 0 APs']
pre 50ms a 911 ['a: 0.067 of sessions, 72 APs', 'b: 0.960 of sessions, 2348 APs', 'b3: 0.581 of sessions, 1574 APs']
20kHz <=6V w 21 ['a: 0.190 of sessions, 6 APs', 'b: 0.190 of sessions, 6 APs', 'b3: 0.190 of sessions, 6 APs']
20kHz <=6V a 21 ['a: 0.286 of sessions, 10 APs', 'b: 1.000 of sessions, 276 APs', 'b3: 0.762 of sessions, 170 APs']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/semenov-2025 && python - <<'E'
p="membrane.py"; s=open(p).read()
i=s.index("def find_aps(")
s=s[:i]+'''def find_aps(y, rate, on, off, rule="b", level=5.0, literal=False, low=1.0, high=20.0, apart=5.0):
    """O3. Action potentials whose peak lies between frames `on` and `off`.

    A local maximum, at least 5 ms from a larger one, with a width at half height of 1 to 20 ms and
    (a) a peak above `level` over F0, the half height taken from F0, or (b) a rise of at least
    `level` above the lowest point since the previous AP (or onset), the half height taken from it.

    The criterion does not say how a peak and a lowest point are read from a noisy trace. Taken as
    single frames (`literal`), reading (b) finds "APs" in a third of the sessions with tetrodotoxin.
    Assumption: both are read on the 1-ms (3-frame) running mean, as the criterion ignores anything
    narrower than 1 ms. Heights are then taken from the unfiltered trace (F2).

    Returns rows of peak frame, height over F0 (unfiltered), rise, width at half height (ms) and
    duration (ms) from the last frame at or below F0 (or the trough, if later) before the peak to the
    first return to F0 (NaN when the trace does not return before the next AP or the end)."""
    ms = 1000 / rate
    z = y if literal else np.convolve(np.pad(y, 1, mode="edge"), np.ones(3) / 3, "valid")
    seg = z[on:off]
    if len(seg) < 3:
        return np.zeros((0, 5))
    peaks, _ = signal.find_peaks(seg, distance=max(1, int(np.ceil(apart / ms))))
    out, start = [], 0
    for p in peaks:
        trough = start + int(np.argmin(seg[start:p + 1]))
        base = seg[trough] if rule == "b" else 0.0
        rise = seg[p] - base
        if rise < level:
            continue
        half = base + rise / 2
        left = p
        while left > 0 and seg[left] > half:
            left -= 1
        right = on + p
        while right < len(z) - 1 and z[right] > half:
            right += 1
        width = (right - (on + left)) * ms
        if low <= width <= high:
            out.append([on + p, y[max(0, on + p - 1):on + p + 2].max(), rise, width, on + trough])
            start = p
    for k, ap in enumerate(out):
        p, stop = int(ap[0]), int(out[k + 1][0]) if k + 1 < len(out) else len(z)
        before = np.flatnonzero(z[int(ap[4]):p] <= 0)
        begin = int(ap[4]) + (before[-1] if len(before) else 0)
        after = np.flatnonzero(z[p:stop] <= 0)
        ap[4] = (p + after[0] - begin) * ms if len(after) else np.nan
    return np.array(out).reshape(-1, 5)


class Features:
    """What the claims on fast imaging use of a session, under one reading of O1 to O4.

    mask: "w", "a", "b" (see `dff`). base: "a", "b" (O2). rule: "a", "b", or "b0" for (b) taken
    literally (O3). plateau: "a", "b" (O4)."""

    def __init__(self, sessions, mask="w", base="a", rule="b", plateau="b", dye_level=None):
        self.key = (mask, base, rule, plateau)
        self.rows = []
        self.dye_level = {}
        for s in sessions:
            if s["dark"] or s["sham"]:
                continue
            y = dff(s, mask, base)
            if y is not None:
                self.rows.append(self.measure(s, y[:s["valid"]], rule, plateau, dye_level))
        if any(r["level"] is None for r in self.rows):
            self._second_pass(rule, plateau)

    def _aps(self, r, rule, level):
        return find_aps(r["y"], r["s"]["rate"], r["on"], r["off"], rule[0], level, literal=rule == "b0")

    def measure(self, s, y, rule, plateau, dye_level):
        on, rate = s["on"], s["rate"]
        off = min(len(y), on + int(round(STIM_MS / 1000 * rate)))
        r = dict(s=s, y=y, on=on, off=off, sd=float(y[1:on].std(ddof=1)), level=5.0)
        late = y[max(on, on + int(round(0.150 * rate))):off]
        r["late"] = float(late.mean())
        rest = y[off:]
        r["post"] = float(rest[-int(round(0.040 * rate)):].mean()) if len(rest) >= 0.040 * rate else None
        r["after"] = float(y[off + int(round(0.050 * rate)):].mean()) if len(rest) >= 0.060 * rate else None
        if s["dye"] == "Di-8-ANEPPS" and dye_level is None:
            if rule == "a":
                r["level"] = 5 * r["sd"]
            else:                      # O3 for this dye, reading (b): needs the first APs by (a)
                r["level"] = None
                first = find_aps(y, rate, on, off, "a", 5 * r["sd"])
                r["first"] = first[0, 1] if len(first) else None
        if r["level"] is not None:
            self.finish(r, rule, plateau)
        return r

    def _second_pass(self, rule, plateau):
        for cell in {r["s"]["cell"] for r in self.rows}:
            mine = [r for r in self.rows if r["s"]["cell"] == cell]
            heights = [r["first"] for r in mine if r["first"] is not None]
            self.dye_level[cell] = level = float(np.median(heights)) / 2 if heights else 5.0
            for r in mine:
                r["level"] = level
                self.finish(r, rule, plateau)

    def finish(self, r, rule, plateau):
        s, ms = r["s"], 1000 / r["s"]["rate"]
        aps = r["aps"] = self._aps(r, rule, r["level"])
        r["t"] = (aps[:, 0] - r["on"]) * ms
        r["n"] = len(aps)
        r["latency"] = r["t"][0] if len(aps) else np.nan
        r["rate2"] = 1000 / (r["t"][1] - r["t"][0]) if len(aps) > 1 else np.nan        # F5
        r["field"], r["carrier"], r["mod"] = s["field"], s["carrier"], s["mod"]
        r["cell"] = (s["ds"], s["cell"])
        end = (r["off"] - r["on"]) * ms
        r["sustained"] = len(aps) >= 3 and r["t"][-1] > end - 50                        # O5
        quiet = len(self._aps(r, "b0" if rule == "b0" else "b", r["level"])[
            lambda a: (a[:, 0] - r["on"]) * ms > 150 if False else slice(None)]) if False else None
        late_aps = self._aps(r, "b0" if rule == "b0" else "b", r["level"])
        quiet = not np.any((late_aps[:, 0] - r["on"]) * ms > end - 100)
        r["flat_a"] = bool(quiet and r["late"] > r["sd"])                               # O4 (a)
        r["flat_b"] = bool(quiet and r["late"] > r["sd"] + r["post"]) if r["post"] is not None else r["flat_a"]
        r["flat"] = r["flat_" + plateau]


def group(rows, key):
    out = {}
    for r in rows:
        out.setdefault(key(r), []).append(r)
    return out


def threshold(rows, count=1, bracketed=True):
    """F4, O7. Lowest field with at least `count` APs; with `bracketed`, only when a session at most
    10% lower has fewer."""
    hit = [r["field"] for r in rows if r["n"] >= count]
    if not hit:
        return None
    low = min(hit)
    if bracketed and not any(0.9 * low - 1e-6 <= r["field"] < low - 1e-6 for r in rows):
        return None
    return low


def spearman(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3 or len(set(x[ok])) < 3 or len(set(y[ok])) < 2:
        return np.nan
    return float(stats.spearmanr(x[ok], y[ok])[0])
'''
# tidy the stray draft lines
a=s.index('        quiet = len(self._aps('); b=s.index('        late_aps = self._aps(')
s=s[:a]+s[b:]
s=s.replace('late = y[max(on, on + int(round(0.150 * rate))):off]','late = y[max(on, off - int(round(0.100 * rate))):off]')
open(p,"w").write(s)
E
cat > $TMPDIR/f0.py <<'E'
import sys,pickle,time; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
S=pickle.load(open("/tmp/claude-1001/fast.pkl","rb"))
for n in("12_4","13_4","2_20240806"): print(n,[(s["volts"],int(s["f0"])) for s in S if s["cell"]==n])
t=time.time(); F=M.Features([s for s in S if s["ds"] in("001032","001033","001035")]); print(time.time()-t,len(F.rows))
G=M.group(F.rows,lambda r:(r["cell"],r["carrier"],r["mod"]))
for c,m in((2000,0),(2000,20),(20000,0),(20000,20)):
    for k in(1,5):
        for b in(True,False):
            v=[M.threshold(g,k,b) for q,g in G.items() if q[1:]==(c,m)]; w=[x for x in v if x]; print(c,m,k,"AP","brk" if b else "all",len(v),len(w),"mean %.1f sem %.1f"%(np.mean(w),np.std(w,ddof=1)/len(w)**.5),np.round(sorted(w)))
E
$TMPDIR/v/bin/python $TMPDIR/f0.py
```

```
/tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/_methods.py:219: RuntimeWarning: Degrees of freedom <= 0 for slice
  ret = _var(a, axis=axis, dtype=dtype, out=out, ddof=ddof,
/tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/_methods.py:211: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
12_4 [(4.0, 4170), (4.4, 3811), (4.8, 3623), (5.0, 3610), (5.2, 3540), (10.0, 241), (10.0, 11524), (9.0, 11475), (8.0, 11172), (7.4, 11203), (7.0, 11050), (6.8, 11045), (6.6, 10880), (6.4, 3295)]
13_4 [(4.0, 1974), (4.4, 1941), (4.6, 1914), (5.0, 1956), (5.2, 1929), (10.0, 1924), (9.0, 1864), (8.0, 1823), (7.8, 1780), (9.4, 1780), (3.0, 1642), (3.2, 1610), (3.4, 1609), (4.0, 1577)]
2_20240806 [(4.0, 5687), (4.0, 5381), (3.0, 5279), (3.5, 5317), (4.0, 5193), (4.5, 5229), (5.0, 5173), (5.0, 5539), (5.0, 5402), (5.0, 5259), (5.0, 961), (5.0, 5177), (5.5, 5225), (5.5, 5144), (5.5, 5097), (6.0, 5055), (6.0, 5003), (6.0, 4910), (6.5, 5020), (6.5, 4830)]
0.18627023696899414 623
2000 0 1 AP brk 29 10 mean 93.6 sem 13.7 [ 40.  43.  72.  76.  79.  83. 103. 126. 135. 180.]
2000 0 1 AP all 29 28 mean 75.5 sem 6.0 [ 40.  43.  43.  43.  47.  54.  54.  54.  54.  54.  61.  68.  72.  72.
  72.  72.  72.  72.  76.  79.  79.  83.  97. 103. 108. 126. 135. 180.]
2000 0 5 AP brk 29 15 mean 93.0 sem 7.6 [ 50.  65.  68.  76.  79.  79.  86.  86.  86.  90.  90. 115. 126. 135.
 162.]
2000 0 5 AP all 29 27 mean 88.9 sem 5.6 [ 50.  54.  54.  65.  68.  72.  72.  72.  72.  72.  76.  79.  79.  81.
  86.  86.  86.  90.  90.  90.  97. 108. 115. 126. 135. 162. 162.]
2000 20 1 AP brk 14 4 mean 73.3 sem 9.0 [47. 77. 83. 86.]
2000 20 1 AP all 14 13 mean 96.2 sem 8.2 [ 47.  76.  77.  81.  81.  83.  86.  90.  90. 126. 126. 144. 144.]
2000 20 5 AP brk 14 7 mean 104.4 sem 8.1 [ 86.  90.  90.  94. 101. 135. 135.]
2000 20 5 AP all 14 11 mean 109.6 sem 9.1 [ 61.  86.  90.  90.  94. 101. 108. 135. 135. 144. 162.]
20000 0 1 AP brk 17 7 mean 193.6 sem 14.9 [15
[... 8 more lines not kept]
```

**Agent**

Thresholds compute sensibly. Now the strobe data: I'll time one experiment and check the pulse timing, the frame order of "backward" files, and the ratio image.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; cat > st.py <<'E'
import pickle,time,h5py,remfile,numpy as np,resource,re
from scipy import ndimage
from concurrent.futures import ThreadPoolExecutor
R=pickle.load(open("big.pkl","rb"))
Q=sorted([r for r in R if r["subj"]=="1_20240119" and "above" in r["desc"]],key=lambda r:r["start"])
def rd(r):
    t=time.time(); x=h5py.File(remfile.File(r["url"]),"r")["acquisition/StrobeImaging/data"][:]; return x,time.time()-t
import requests,io
def rd2(r):
    t=time.time(); b=requests.get(r["url"]).content; t1=time.time()-t; x=h5py.File(io.BytesIO(b),"r")["acquisition/StrobeImaging/data"][:]; return x,(t1,time.time()-t)
x,t=rd(Q[0]); print("remfile",t); x,t=rd2(Q[0]); print("whole",t)
X=[x]+[rd2(r)[0] for r in Q[1:]]
print([("back" if "backward" in r["desc"] else "fwd") for r in Q], [x[0].mean() for x in X])
ctl=np.mean([ (x[:20].mean(0)+x[-20:].mean(0))/2 for x in X],0)
pol=np.mean([x[50:60].mean(0) for x in X],0)
f=lambda a:ndimage.uniform_filter(a.astype(float),12)
ratio=f(pol)/f(ctl)
np.savez("st.npz",ctl=ctl,ratio=ratio)
lev=np.percentile(ctl,[1,25,50,75,99]); print("ctl pct",lev)
g=f(ctl); m=g>np.percentile(g,90)
r=np.where(m,ratio,1); i=np.unravel_index(r.argmax(),r.shape); j=np.unravel_index(r.argmin(),r.shape); print(i,r.max(),j,r.min())
for k,x in enumerate(X):
    o=[]
    for (a,b) in(i,j):
        F=x[:,a-6:a+6,b-6:b+6].mean((1,2)); o.append(F/F[:20].mean()*100-100)
    d=o[0]-o[1]; tot=x.mean((1,2)); print(k,"diff by 0.5us bins",np.round(d.reshape(16,10).mean(1),1),"frame total cv %.3f"%(tot.std()/tot.mean()))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(11,5)); ax[0].imshow(ctl,cmap="gray"); ax[1].imshow(ratio,cmap="RdBu_r",vmin=.9,vmax=1.1); plt.savefig("st.png",dpi=60)
E
v/bin/python st.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/st.png"
}
```

```
remfile 3.1971805095672607
whole (1.345548391342163, 1.8112938404083252)
['fwd', 'back', 'back', 'fwd', 'fwd', 'back', 'back', 'fwd'] [np.float64(208.2660026550293), np.float64(210.2030906677246), np.float64(375.0113067626953), np.float64(204.87402725219727), np.float64(206.26960372924805), np.float64(207.7374382019043), np.float64(207.84387969970703), np.float64(207.49682235717773)]
ctl pct [ 250.225       286.215625    314.315625    375.265625   1388.55040625]
(np.int64(203), np.int64(252)) 1.1234164963848408 (np.int64(312), np.int64(283)) 0.9695530626866607
0 diff by 0.5us bins [ 0.1 -0.1  7.1 18.8 22.8 29.3 24.  15.3 11.3  7.8  7.2  5.5  5.3  4.1
  2.8  2.4] frame total cv 0.082
1 diff by 0.5us bins [ 0.2 -0.2 -0.2  1.2  2.1  2.9  4.8  7.7 12.9 19.6 22.  17.6 14.5  2.6
 -4.7 -3.3] frame total cv 0.091
2 diff by 0.5us bins [-0.5  0.5  0.6  0.7  3.5  3.5  5.3  8.  12.6 17.3 20.5 17.4 11.4  2.3
 -4.5 -4.5] frame total cv 0.063
3 diff by 0.5us bins [-0.4  0.4  7.5 17.7 25.5 27.6 23.6 15.2 10.4  9.1  7.3  5.9  5.3  6.3
  4.4  3.7] frame total cv 0.078
4 diff by 0.5us bins [ 0.1 -0.1  5.6 17.7 22.2 24.4 22.3 16.4 11.1  9.7 10.1  5.8  6.2  5.1
  4.5  4. ] frame total cv 0.076
5 diff by 0.5us bins [ 0.1 -0.1  1.2  1.3  3.2  3.8  5.8  8.7 10.9 19.  20.4 18.6 13.   2.9
 -2.3 -2.7] frame total cv 0.081
6 diff by 0.5us bins [-0.8  0.8  0.4  1.   1.4  3.8  3.5  6.7  9.7 18.6 22.1 15.1 12.1  1.6
 -5.  -3.6] frame total cv 0.081
7 diff by 0.5us bins [-0.3  0.3  6.1 17.9 20.5 23.2 20.  14.4 11.1  7.1  6.5  4.7  3.4  3.8
[... 4 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat >> entries/semenov-2025/membrane.py <<'E'


# ---------------------------------------------------------------- strobe imaging, 512 x 512 pixels

STEP_US = 0.05          # pulse recordings: 50-ns steps (Methods; descriptions)
ON, OFF = 20, 60        # the 2-us pulse starts 1 us (20 frames) into a recording (descriptions)
SINE_STEP_MS = 0.02     # sine recordings: 20-us steps (Methods)
CYCLE = 25              # frames per 2-kHz cycle
FILTER = 12             # low-pass filter of the RATIO image, 12 x 12 pixels (Methods)
SINE_DAYS = ("20240522", "20240523")


def strobe_items():
    """Descriptions of the strobe recordings of 001273 and 001274, without their images."""
    items = assets("001273") + assets("001274")
    with ProcessPoolExecutor(16) as pool:
        out = list(pool.map(_strobe_meta, items, chunksize=4))
    return sorted(out, key=lambda m: (m["ds"], m["cell"], m["start"]))


def _strobe_meta(item):
    def get():
        with h5py.File(remfile.File(item["url"]), "r") as f:
            return _meta(f, item)[1]
    m = _retry(get)
    d = m["desc"]
    m["cell"] = m["subject"]
    m["volts"] = float(re.search(r"at ([\d,.]+) ?V amplitude", d).group(1).replace(",", "."))
    m["backward"] = "backward manner" in d
    m["kind"] = "pulse" if "rectangular pulse" in d else "sine"
    mod = re.search(r"modulated at (\d+) ?Hz", d)
    m["mod"] = int(mod.group(1)) if mod else 0
    m["ttx"] = "in the presence of the sodium channel inhibitor" in d
    m["direction"] = ("vertical" if "above (Up)" in d else "horizontal" if "Right and Left" in d else "not given")
    return m


def _movie(m):
    def get():
        with h5py.File(io.BytesIO(requests.get(m["url"], timeout=300).content), "r") as f:
            return f["acquisition/StrobeImaging/data"][:]
    x = _retry(get)
    return x[::-1] if m["backward"] else x      # backward files hold their frames in reverse order


def make_rois(control, polarized):
    """F7 and O9. ROIs from the RATIO image; the dataset holds none.

    RATIO is POLARIZED over CONTROL, both low-pass filtered (Methods). It is divided by its median
    over the field, as the flash intensity differs between the two means. The cell is the component
    nearest the image centre of an Otsu threshold of the filtered CONTROL. (a) A 12 x 12 square on
    the extreme pixel of each sign in the cell, (b) the cell's pixels beyond half that extreme.

    The reference region stands for the paper's "debris ROI" ("away from the polarized cell
    (ideally, on cell debris stained with FluoVolt but not reacting to the electric field)", Methods).
    Assumption: of the 12 x 12 tiles over 24 pixels from the cell and among the brightest tenth of
    those, the ten whose RATIO is nearest the field's median."""
    low = lambda a: ndimage.uniform_filter(a, FILTER)
    c = low(control)
    ratio = low(polarized) / c
    ratio /= np.median(ratio)
    cell, _ = soma_masks(c)
    change = np.where(cell, ratio - 1, 0)
    rois = {}
    yy, xx = np.indices(cell.shape)
    for name, sign in (("dep", 1), ("hyp", -1)):
        z = sign * change
        p = np.unravel_index(z.argmax(), z.shape)
        rois[name, "a"] = (np.abs(yy - p[0] + 0.5) < FILTER / 2) & (np.abs(xx - p[1] + 0.5) < FILTER / 2)
        rois[name, "b"] = z > z.max() / 2
        rois[name, "peak"] = p
    far = ~ndimage.binary_dilation(cell, iterations=24)
    tiles = [(slice(i, i + FILTER), slice(j, j + FILTER)) for i in range(0, 504, FILTER) for j in range(0, 504, FILTER)]
    tiles = [t for t in tiles if far[t].all()]
    bright = np.array([control[t].mean() for t in tiles])
    reacts = np.array([abs(ratio[t].mean() - 1) for t in tiles])
    good = np.flatnonzero(bright >= np.quantile(bright, 0.9))
    reference = np.zeros(cell.shape, bool)
    for k in good[np.argsort(reacts[good])][:10]:
        reference[tiles[k]] = True
    return rois, cell, reference, ratio


def _experiment(task):
    """One experiment: ROIs from its pulse recordings, then the traces of all its recordings."""
    name, pulses, sines = task
    movies = [_movie(m) for m in pulses]
    control = np.mean([(x[:ON].mean(0) + x[-20:].mean(0)) / 2 for x in movies], 0)     # before and late after
    polarized = np.mean([x[OFF - 10:OFF].mean(0) for x in movies], 0)                 # last 0.5 us of the pulse
    rois, cell, reference, ratio = make_rois(control, polarized)
    masks = {f"{s} {r}": rois[s, r] for s in ("dep", "hyp") for r in "ab"} | {"cell": cell, "reference": reference}
    take = lambda x: {k: x[:, v].mean(1).astype(float) for k, v in masks.items()} | {"frame": x.mean((1, 2))}
    traces = [take(x) for x in movies]
    del movies
    waves = [take(_movie(m)) for m in sines]
    yy, xx = np.nonzero(cell)
    return dict(name=name, pulses=pulses, sines=sines, traces=traces, waves=waves,
                control=ndimage.zoom(control, 0.25, order=1), ratio=ratio[::4, ::4], cell=cell[::4, ::4],
                rois={k: v[::4, ::4] for k, v in masks.items()},
                centroid=(yy.mean(), xx.mean()), cell_pixels=int(cell.sum()),
                peaks={s: tuple(int(q) for q in rois[s, "peak"]) for s in ("dep", "hyp")},
                extremes={s: float(ratio[rois[s, "peak"]] - 1) for s in ("dep", "hyp")},
                sizes={k: int(v.sum()) for k, v in masks.items()})


def load_strobe(tasks, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(_experiment, tasks))
E
cd /tmp/claude-1001; cat > sb.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,"entries/semenov-2025")
import membrane as M
which=sys.argv[1]; t=time.time()
I=M.strobe_items(); print(len(I),time.time()-t)
if which=="p":
    g=M.group([m for m in I if m["ds"]=="001273"],lambda m:(m["cell"],m["direction"],m["volts"])); T=[(k,v,[]) for k,v in g.items() if len(v)>=7]
else:
    g=M.group([m for m in I if m["ds"]=="001274" and m["cell"].split("_")[1] in M.SINE_DAYS],lambda m:m["cell"])
    T=[(k,[m for m in v if m["kind"]=="pulse"],[m for m in v if m["mod"]]) for k,v in g.items()]; T=[t for t in T if t[1] and t[2]]
print(len(T),[t[0] for t in T]); E=M.load_strobe(T,2); print(time.time()-t); pickle.dump(E,open(f"strobe_{which}.pkl","wb"))
print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
v/bin/python sb.py p & v/bin/python sb.py s & wait; date -u
```

```
413 26.542069673538208
9 ['2_20240522', '2_20240523', '3_20240522', '3_20240523', '4_20240522', '4_20240523', '5_20240523', '6_20240523', '7_20240523']
413 26.492034912109375
22 [('1_20240117', 'not given', 40.0), ('1_20240117', 'not given', 80.0), ('1_20240119', 'vertical', 40.0), ('1_20240119', 'horizontal', 40.0), ('1_20240311', 'vertical', 40.0), ('2_20240117', 'not given', 40.0), ('2_20240117', 'not given', 80.0), ('2_20240119', 'horizontal', 40.0), ('2_20240119', 'vertical', 40.0), ('2_20240311', 'vertical', 40.0), ('3_20240117', 'not given', 40.0), ('3_20240117', 'not given', 80.0), ('3_20240119', 'vertical', 40.0), ('3_20240119', 'horizontal', 40.0), ('3_20240311', 'vertical', 40.0), ('4_20240117', 'not given', 40.0), ('4_20240117', 'not given', 80.0), ('4_20240119', 'horizontal', 40.0), ('4_20240119', 'vertical', 40.0), ('4_20240311', 'vertical', 60.0), ('6_20240119', 'vertical', 100.0), ('6_20240119', 'vertical', 130.0)]
183.91038942337036
0.586156
217.3437101840973
0.834576
Fri Dec 25 09:10:25 UTC 2026
Shell cwd was reset to
```

**Agent**

The whole strobe reduction takes about 4 minutes. Now the ratio images, timing, and flash noise.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; cat > sv.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
fig,ax=plt.subplots(4,8,figsize=(17,9))
for a in ax.flat:a.axis("off")
for a,e in zip(ax.flat,P+W):
    v=max(e["extremes"]["dep"],-e["extremes"]["hyp"]); a.imshow(np.where(e["cell"]|1,e["ratio"]-1,0),cmap="RdBu_r",vmin=-v,vmax=v); a.contour(e["cell"],[.5],colors="k",linewidths=.6); a.contour(e["rois"]["reference"],[.5],colors="g",linewidths=.6)
    for s,c in(("dep","r"),("hyp","b")): a.plot(e["peaks"][s][1]/4,e["peaks"][s][0]/4,"x",color="lime" if s=="dep" else "yellow")
    a.set_title(f"{e['name']}\n+{e['extremes']['dep']*100:.1f} {e['extremes']['hyp']*100:.1f} px{e['cell_pixels']}",fontsize=7)
plt.tight_layout(); plt.savefig("sv.png",dpi=70)
# timing: mean fwd & back difference trace
D={True:[],False:[]}
for e in P:
    for m,t in zip(e["pulses"],e["traces"]):
        d=t["dep b"]/t["dep b"][:20].mean()-t["hyp b"]/t["hyp b"][:20].mean(); D[m["backward"]].append(d/ d[45:60].mean())
for k in D: print("backward" if k else "forward",len(D[k]),np.round(np.median(D[k],0)[14:75:2],2))
print("flash cv: raw ref, dep raw, dep/ref (pre frames)")
for e in P+W:
    c=lambda x:x[:18].std()/x[:18].mean()*100
    print(e["name"],np.round(np.mean([[c(t["reference"]),c(t["frame"]),c(t["dep b"]),c(t["dep b"]/t["reference"]),c(t["dep b"]/t["frame"]),c(t["dep b"]/t["hyp b"])] for t in e["traces"]],0),1),"mean levels",[int(t["reference"].mean()) for t in e["traces"]][:3],int(e["traces"][0]["dep b"].mean()),e["sizes"]["dep b"],e["sizes"]["hyp b"])
E
v/bin/python sv.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sv.png"
}
```

```
backward 88 [ 0.01 -0.   -0.02  0.01  0.15  0.31  0.41  0.5   0.57  0.65  0.68  0.75
  0.8   0.83  0.86  0.9   0.95  0.92  0.95  1.    1.07  1.03  1.08  1.08
  0.99  0.84  0.72  0.65  0.6   0.55  0.5 ]
forward 87 [ 0.01 -0.02 -0.    0.01  0.13  0.32  0.44  0.51  0.62  0.66  0.75  0.78
  0.8   0.88  0.93  0.96  0.94  0.99  1.01  1.    1.03  1.    1.05  1.06
  1.01  0.84  0.74  0.71  0.63  0.56  0.51]
flash cv: raw ref, dep raw, dep/ref (pre frames)
('1_20240117', 'not given', 40.0) [ 9.   6.5 11.9  5.1  7.2  2.7] mean levels [545, 504, 500] 1484 1131 1933
('1_20240117', 'not given', 80.0) [ 8.3  6.7 12.   5.4  6.9  5.6] mean levels [380, 379, 361] 631 3452 944
('1_20240119', 'vertical', 40.0) [12.2 10.2 17.2  9.3 10.3  3.7] mean levels [490, 471, 472] 1144 2229 816
('1_20240119', 'horizontal', 40.0) [ 9.7  7.7 14.4  7.9  9.2  0.9] mean levels [486, 483, 463] 1131 4821 911
('1_20240311', 'vertical', 40.0) [ 9.1  8.5 15.9  9.5 10.   1.8] mean levels [399, 404, 411] 1173 1290 1476
('2_20240117', 'not given', 40.0) [12.8 11.1 16.8  7.1  8.9  3. ] mean levels [687, 663, 626] 1165 4238 1285
('2_20240117', 'not given', 80.0) [ 9.1  7.9 13.3  5.9  7.1  1.9] mean levels [497, 485, 468] 835 5145 2042
('2_20240119', 'horizontal', 40.0) [13.8 11.  17.7  8.7 11.2  3. ] mean levels [708, 681, 657] 1871 2535 1139
('2_20240119', 'vertical', 40.0) [11.2  8.2 14.5  9.   8.6  2.7] mean levels [553, 543, 534] 1013 5075 1003
('2_20240311', 'vertical', 40.0) [12.5  8.4 18.5 11.6 13.5  2.6] mean levels [511, 504, 485] 1648 1242 627
('3_20240117', 'not given', 40.0) [12.1 10.2 16.2  8.1  9.7  2. ] mean levels [650, 614, 577] 1388 2444 1202
('3_20240117', 'not given', 80.0) [10.1  8.3 14.1  6.7  8.4  1.4] mean levels [450, 452, 425] 856 2281 1568
('3_20240119', 'vertical', 40.0) [13.6  8.3 16.1  6.4 11.   3. ] mean levels [647, 655, 635] 1157 1704 2083
[... 19 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/semenov-2025; python - <<'E'
p="membrane.py"; s=open(p).read()
s=s.replace('''    cell, _ = soma_masks(c)
    change = np.where(cell, ratio - 1, 0)
''','''    cell, _ = soma_masks(c)
    centred = np.zeros(cell.shape, bool)
    centred[128:384, 128:384] = True
    change = np.where(cell & centred, ratio - 1, 0)
''')
s=s.replace('''    nearest the image centre of an Otsu threshold of the filtered CONTROL. (a)''','''    nearest the image centre of an Otsu threshold of the filtered CONTROL, within the central 256 x 256
    pixels: neurites join some cells to a second neuron, and the neuron studied was centred (Methods);
    256 pixels is the field of the fast imaging (64 x 64 after 4 x 4 binning, Methods). (a)''')
s=s.replace('''    Assumption: of the 12 x 12 tiles over 24 pixels from the cell and among the brightest tenth of
    those, the ten whose RATIO is nearest the field's median."""''','''    Assumption: of the 12 x 12 tiles over 24 pixels from the cell whose RATIO is within 1% of the
    field's median, the ten brightest."""''')
a=s.index("    good = np.flatnonzero(bright >="); b=s.index("        reference[tiles[k]] = True")
s=s[:a]+'''    order = np.argsort(np.where(reacts < 0.01, -bright, np.inf))
    reference = np.zeros(cell.shape, bool)
    for k in order[:10]:
'''+s[b:]
open(p,"w").write(s)
E
cd /tmp/claude-1001; (v/bin/python sb.py p > /dev/null & v/bin/python sb.py s >/dev/null & wait); v/bin/python sv.py | tail -32; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sv.png"
}
```

```
flash cv: raw ref, dep raw, dep/ref (pre frames)
('1_20240117', 'not given', 40.0) [10.3  6.5 11.9  3.9  7.2  2.7] mean levels [669, 600, 604] 1484 1131 1933
('1_20240117', 'not given', 80.0) [ 9.7  6.7 12.6  5.   7.8  3.3] mean levels [431, 435, 415] 759 1984 944
('1_20240119', 'vertical', 40.0) [14.3 10.2 17.2  6.4 10.3  3.7] mean levels [671, 633, 634] 1144 2229 816
('1_20240119', 'horizontal', 40.0) [10.9  7.7 14.3  7.4  9.3  1.4] mean levels [574, 571, 546] 1286 3321 911
('1_20240311', 'vertical', 40.0) [12.4  8.5 15.9  7.  10.   1.8] mean levels [558, 561, 573] 1173 1290 1476
('2_20240117', 'not given', 40.0) [14.5 11.1 17.   6.5  9.8  1.7] mean levels [921, 872, 819] 1502 1805 729
('2_20240117', 'not given', 80.0) [10.4  7.9 13.   4.7  7.2  1.5] mean levels [585, 573, 551] 1046 1579 845
('2_20240119', 'horizontal', 40.0) [15.4 11.  17.7  7.4 11.2  3. ] mean levels [899, 865, 835] 1871 2535 1129
('2_20240119', 'vertical', 40.0) [12.7  8.2 14.5  7.   8.6  2.3] mean levels [731, 718, 703] 1040 4510 1003
('2_20240311', 'vertical', 40.0) [16.2  8.4 18.5  8.6 13.5  2.6] mean levels [857, 836, 794] 1648 1242 627
('3_20240117', 'not given', 40.0) [12.8 10.2 16.2  7.3  9.8  1.9] mean levels [734, 689, 644] 1393 2415 1202
('3_20240117', 'not given', 80.0) [11.4  8.3 14.1  6.1  8.5  1.3] mean levels [506, 510, 478] 867 2195 1568
('3_20240119', 'vertical', 40.0) [15.6  8.3 16.1  4.  11.   3. ] mean levels [878, 893, 865] 1157 1704 2083
('3_20240119', 'horizontal', 40.0) [13.2  6.1 13.1  4.5  9.2  1.7] mean levels [819, 781, 768] 1227 1015 947
('3_20240311', 'vertical', 40.0) [16.5  8.8 17.6  8.9 12.   1. ] mean levels [856, 784, 765] 1384 2339 1689
('4_20240117', 'not given', 40.0) [12.4 10.2 15.8  6.7  8.6  0.9] mean levels [616, 596, 576] 1150 2250 1391
('4_20240117', 'not given', 80.0) [ 9.2  7.7 11.8  4.5  6.   1. ] mean levels [448, 432, 415] 707 1540 2036
('4_20240119', 'horizontal', 40.0) [13.9  8.8 16.   6.8 10.4  3.1] mean levels [751, 731, 691] 1212 1143 630
('
[... 14 more lines not kept]
```

Result: no output.

**Agent**

I'll narrow the ROI search to the inscribed circle. While that re-runs, I'll read the drawn stimulus envelope from Figure S3's vector paths, because it decides the field's time course.

**Agent calls Bash**

```bash
cd entries/semenov-2025; python - <<'E'
p="membrane.py"; s=open(p).read()
s=s.replace('''    centred = np.zeros(cell.shape, bool)
    centred[128:384, 128:384] = True
    change = np.where(cell & centred, ratio - 1, 0)
''','''    yy, xx = np.indices(cell.shape)
    centred = np.hypot(yy - 255.5, xx - 255.5) < 128
    change = np.where(cell & centred, ratio - 1, 0)
''').replace('''    rois = {}
    yy, xx = np.indices(cell.shape)
''','''    rois = {}
''').replace('''within the central 256 x 256
    pixels: neurites''','''within 128 pixels
    of the centre: neurites''').replace("256 pixels is the field","256 pixels across is the field")
open(p,"w").write(s)
E
cd /tmp/claude-1001; cat > pdfp.py <<'E'
import pymupdf,numpy as np
d=pymupdf.open("paper/10.1016-j.xcrp.2025.102660.supp.pdf")
pg=d[3]; D=pg.get_drawings(); print(len(D)); L=[]
for x in D:
    pts=[]
    for it in x["items"]:
        if it[0]=="l": pts+= [(it[1].x,it[1].y),(it[2].x,it[2].y)]
        elif it[0]=="c": pts+=[(it[1].x,it[1].y),(it[4].x,it[4].y)]
    if len(pts)>150: L.append((x.get("color"),np.array(pts)))
for c,p in L: print(np.round(c,2) if c else c,len(p),p.min(0).round(1),p.max(0).round(1))
print(len(pg.get_images()))
E
v/bin/python pdfp.py & (v/bin/python sb.py p > /dev/null & v/bin/python sb.py s >/dev/null & wait); date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; cat > pdfe.py <<'E'
import pymupdf,numpy as np
d=pymupdf.open("paper/10.1016-j.xcrp.2025.102660.supp.pdf")
for name,(x0,x1,y0,y1) in {"C":(309,415,141,160),"D":(444.5,515,141,160)}.items():
    P=[]
    for x in d[3].get_drawings():
        r=x["rect"]
        if r.x0>=x0 and r.x1<=x1 and r.y0>=y0 and r.y1<=y1 and x.get("color")==(0,0,0):
            for it in x["items"]:
                if it[0]=="l": P+=[(it[1].x,it[1].y),(it[2].x,it[2].y)]
    p=np.array(P); p=p[np.argsort(p[:,0],kind="stable")]; y=-(p[:,1]-(p[:,1].min()+p[:,1].max())/2); y/=abs(y).max(); t=(p[:,0]-p[0,0])/(p[-1,0]-p[0,0]); 
    T=10 if name=="C" else 6.5
    tt=np.linspace(0,1,2000); yy=np.interp(tt,t,y); n=int(T*2)
    pk=[abs(yy[(tt>=k/n)&(tt<(k+1)/n)]).max() for k in range(n)]
    c=(np.arange(n)+.5)/n
    print(name,len(p),n,"cycles; peak per cycle",np.round(pk,2)); print("  |sin|",np.round(np.sin(np.pi*c),2)); print("  raised cos",np.round(np.sin(np.pi*c)**2,2))
    print("  first cycles y at quarter cycles",np.round([yy[int((k*.25)/n*2000)] for k in range(0,16)],2), "zero start",yy[:3])
E
v/bin/python pdfe.py
```

Result: not kept, because it reads the paper's text.

**Agent**

Figure S3 settles the waveform. The envelope is |sin(pi f t)|, starting at zero, and the carrier starts at zero phase. Now the strobe fits and sensitivities.

**Agent calls Bash**

```bash
cat >> entries/semenov-2025/membrane.py <<'E'


def optical(traces, region, scaled=True, sine=False):
    """F7 and O8. dF (percent) per recording, one row each. `scaled` divides by the reference region.
    F0 is the mean before the pulse or, for sine waves, over the first and the last carrier cycle."""
    out = []
    for t in traces:
        f = t[region] / t["reference"] if scaled else t[region]
        f0 = np.r_[f[:CYCLE], f[-CYCLE:]].mean() if sine else f[:ON].mean()
        out.append(100 * (f - f0) / f0)
    return np.array(out)


def fit_kinetics(df, weighted=False, free=True):
    """F8 and O10. Charging and discharging fits on the mean of the replicates.
    Returns dFmax, tau of charging, amplitude and tau of discharging (us)."""
    y = df.mean(0)
    sem = df.std(0, ddof=1) / np.sqrt(len(df)) if weighted else np.ones(len(y))
    up, down = slice(ON, OFF + 1), slice(OFF, len(y))
    t1 = (np.arange(len(y))[up] - ON) * STEP_US
    t2 = (np.arange(len(y))[down] - OFF) * STEP_US
    limits = ([-np.inf, 0.01], [np.inf, 20])
    top = y[OFF - 10:OFF].mean()
    try:
        (peak, tc), _ = optimize.curve_fit(lambda t, a, tau: a * (1 - np.exp(-t / tau)), t1, y[up], (top, 0.7),
                                           sigma=sem[up], bounds=limits)
        if free:
            (amp, td), _ = optimize.curve_fit(lambda t, a, tau: a * np.exp(-t / tau), t2, y[down], (top, 0.9),
                                              sigma=sem[down], bounds=limits)
        else:
            amp = peak
            (td,), _ = optimize.curve_fit(lambda t, tau: peak * np.exp(-t / tau), t2, y[down], (0.9,),
                                          sigma=sem[down], bounds=(0.01, 20))
    except RuntimeError:
        return np.full(4, np.nan)
    return np.array([peak, tc, amp, td])


def loess(y, span=0.75):
    """O11. Local quadratic fit with tricube weights over the nearest `span` of the points, without
    robustness iterations (the default of R's loess)."""
    n = len(y)
    q = int(np.floor(n * span + 1e-9))
    x = np.arange(n, dtype=float)
    out = np.empty(n)
    for i in range(n):
        d = np.abs(x - i)
        h = np.partition(d, q - 1)[q - 1]
        w = np.sqrt(np.clip(1 - (d / h) ** 3, 0, None) ** 3)
        k = w > 0
        u = (x[k] - i) / h
        a = np.stack([np.ones(k.sum()), u, u * u], 1) * w[k, None]
        out[i] = np.linalg.lstsq(a, y[k] * w[k], rcond=None)[0][0]
    return out


def sine_field(n, mod, peak):
    """Field of a single beat, V/cm. The beat is the sum of two sine waves (Results), so the envelope
    is |sin(pi f t)|, and the wave starts at zero amplitude and zero phase; both are as drawn above the
    traces of Figures S3C and S3D."""
    t = np.arange(n) * SINE_STEP_MS / 1000
    return peak * np.abs(np.sin(np.pi * mod * t)) * np.sin(2 * np.pi * 2000 * t)


def per_cycle(y):
    """Half the peak-to-peak of each carrier cycle."""
    c = y[:len(y) // CYCLE * CYCLE].reshape(-1, CYCLE)
    return np.ptp(c, axis=1) / 2
E
cd /tmp/claude-1001; cat > k.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
from scipy import stats
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
for sc in(True,False):
  for r in "ba":
    K=np.array([[M.fit_kinetics(M.optical(e["traces"],f"{s} {r}",sc)) for s in("dep","hyp")] for e in P])
    if sc and r=="b":
        for e,k in zip(P,K): print(e["name"],np.round(k,2).tolist())
    use=[i for i,e in enumerate(P) if not(e["name"][1]=="not given" and e["name"][2]==80 or e["name"][2]==130)]
    k=K[use]; print(sc,r,len(use),"cath c,d; an c,d",np.round([k[:,0,1].mean(),k[:,0,3].mean(),k[:,1,1].mean(),k[:,1,3].mean()],2),"median",np.round([np.median(k[:,0,1]),np.median(k[:,0,3]),np.median(k[:,1,1]),np.median(k[:,1,3])],2))
for e in W:
    o=[]
    for s in("hyp","dep"):
        y=M.optical(e["traces"],s+" b"); o.append(y.mean(0)[40:61].mean())
    print(e["name"],[ (m["volts"]) for m in e["pulses"]],"pulse dF",np.round(o,2),"per kV/cm at 257:",np.round(np.array(o)/.257,1))
    for mod in(100,154):
        T=[t for t,m in zip(e["waves"],e["sines"]) if m["mod"]==mod]; 
        if not T: continue
        v=[m["volts"] for m in e["sines"] if m["mod"]==mod][0]
        for sc in(True,False):
            q=[]
            for s in("hyp","dep"):
                y=M.optical(T,s+" b",sc,True).mean(0); z=y-M.loess(y); E=M.sine_field(len(y),mod,v/2*36)/1000
                t=np.arange(len(y))*2e-5; env=abs(np.sin(np.pi*mod*t))*v/2*36/1000
                A=np.stack([env*np.sin(4e3*np.pi*t),env*np.cos(4e3*np.pi*t)],1); b=np.linalg.lstsq(A,z,rcond=None)[0]
                l=stats.linregress(E,z); q.append((round(l.slope,1),f"{l.pvalue:.0e}",round(np.hypot(*b),1),int(np.degrees(np.arctan2(b[1],b[0])))))
            print("   ",mod,"scaled" if sc else "unscaled",len(T),v,"slope,p,amp,phase hyp/dep",q)
E
v/bin/python k.py
```

```
('1_20240117', 'not given', 40.0) [[5.25, 0.36, 4.7, 1.92], [-32.03, 9.46, -6.79, 0.43]]
('1_20240117', 'not given', 80.0) [[6.95, 0.73, 6.09, 1.89], [-7.15, 0.73, -6.82, 0.7]]
('1_20240119', 'vertical', 40.0) [[15.16, 0.96, 12.55, 2.61], [-7.0, 0.81, -6.45, 0.72]]
('1_20240119', 'horizontal', 40.0) [[4.06, 0.03, 3.44, 1.94], [-1.94, 0.64, -4.52, 0.17]]
('1_20240311', 'vertical', 40.0) [[8.41, 0.33, 6.39, 1.96], [-9.52, 0.66, -9.63, 0.5]]
('2_20240117', 'not given', 40.0) [[7.62, 0.47, 6.53, 1.58], [-4.75, 0.65, -3.39, 0.24]]
('2_20240117', 'not given', 80.0) [[6.57, 0.36, 5.56, 2.26], [-8.88, 0.48, -9.88, 0.32]]
('2_20240119', 'horizontal', 40.0) [[6.17, 0.43, 6.56, 3.15], [-37.67, 20.0, -4.57, 0.37]]
('2_20240119', 'vertical', 40.0) [[4.39, 0.21, 5.49, 2.91], [-32.35, 20.0, -2.59, 0.28]]
('2_20240311', 'vertical', 40.0) [[5.63, 0.41, 7.06, 2.35], [-4.94, 0.83, -4.26, 0.15]]
('3_20240117', 'not given', 40.0) [[7.68, 0.55, 5.96, 3.82], [-6.68, 1.23, -7.21, 0.35]]
('3_20240117', 'not given', 80.0) [[7.5, 0.35, 6.96, 2.43], [-15.85, 1.62, -10.8, 0.81]]
('3_20240119', 'vertical', 40.0) [[7.65, 0.46, 7.36, 2.1], [-34.67, 20.0, -2.95, 0.68]]
('3_20240119', 'horizontal', 40.0) [[5.69, 0.4, 4.5, 2.32], [-20.65, 8.48, -5.07, 0.36]]
('3_20240311', 'vertical', 40.0) [[6.79, 0.35, 8.47, 3.67], [-57.59, 20.0, -4.56, 0.72]]
('4_20240117', 'not given', 40.0) [[7.75, 0.29, 7.76, 3.16], [-8.31, 2.02, -5.51, 0.23]]
('4_20240117', 'not given', 80.0) [[6.13, 0.36, 6.32, 1.48], [-9.14, 0.92, -6.64, 1.46]]
('4_20240119', 'horizontal', 40.0) [[8.2, 0.39, 7.55, 2.41], [-3.48, 0.75, 2.8, 19.15]]
('4_20240119', 'vertical', 40.0) [[4.82, 0.19, 5.17, 2.29], [-6.46, 1.1, -5.71, 0.37]]
('4_20240311', 'vertical', 60.0) [[10.63, 0.7, 9.65, 1.37], [-9.89, 0.61, -9.04, 0.89]]
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001; cat > k2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
from scipy import stats
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
use=[e for e in P if not(e["name"][1]=="not given" and e["name"][2]==80 or e["name"][2]==130)]
def dark(ts,reg):
    # F=a+b*ref over prepulse (centred per recording is noisy) pooled
    o=[]
    for t in ts:
        r=t["reference"][:18]; f=t[reg][:18]; l=stats.linregress(r,f); o.append(l.intercept/(1-l.slope))
    return np.median(o)
print("dark est 1273",[int(dark(e["traces"],"dep b")) for e in P],[int(dark(e["traces"],"hyp b")) for e in P])
print("dark est 1274 (sine)",[ [int(np.median([ (lambda l:l.intercept/(1-l.slope))(stats.linregress(t["reference"],t[k])) for t in e["waves"]])) for k in("dep b","hyp b","cell")] for e in W])
print("frame mean, ref levels sine",[ (int(e["waves"][0]["frame"].mean()),int(e["waves"][0]["reference"].mean()),int(e["waves"][0]["dep b"].mean())) for e in W], "ctl min",[int(e["control"].min()) for e in P+W])
def tr(name,f):
    y=np.mean([f(e) for e in use],0); print(name,np.round(y.reshape(16,10).mean(1),2))
for reg in("dep b","hyp b","cell","frame","reference"):
    tr(reg+" raw",lambda e:M.optical(e["traces"],reg,False).mean(0)); 
    if reg!="reference": tr(reg+" scaled",lambda e:M.optical(e["traces"],reg,True).mean(0))
def opt(e,reg,c):
    o=[]
    for t in e["traces"]:
        f=(t[reg]-c)/(t["reference"]-c); o.append(100*(f/f[:20].mean()-1))
    return np.array(o)
for c in(150,200,220): 
    tr(f"dep dark{c}",lambda e:opt(e,"dep b",c).mean(0)); tr(f"hyp dark{c}",lambda e:opt(e,"hyp b",c).mean(0))
    K=np.array([[M.fit_kinetics(opt(e,f"{s} b",c)) for s in("dep","hyp")] for e in use]); print(c,"cath c,d;an c,d mean",np.round([K[:,0,1].mean(),K[:,0,3].mean(),K[:,1,1].mean(),K[:,1,3].mean()],2),"median",np.round([np.median(K[:,0,1]),np.median(K[:,0,3]),np.median(K[:,1,1]),np.median(K[:,1,3])],2))
E
v/bin/python k2.py
```

```
dark est 1273 [110, 196, 204, 196, 184, 190, 183, 180, 28, 179, 215, 175, 99, 142, -168, 202, 189, 157, 166, 175, 166, 101] [122, 196, 212, 195, 170, 188, 163, 215, 30, 166, 207, 172, 126, 123, 93, 195, 182, 170, 140, 193, 122, 47]
dark est 1274 (sine) [[178, 187, 174], [197, 197, 183], [262, 235, 322], [180, 166, 167], [194, 213, 12], [160, 184, 180], [189, 187, 177], [508, 63, 377], [63, 165, 85]]
frame mean, ref levels sine [(274, 313, 390), (283, 408, 541), (254, 356, 365), (338, 421, 565), (333, 539, 659), (308, 400, 466), (301, 337, 420), (284, 368, 379), (312, 371, 450)] ctl min [222, 221, 237, 237, 221, 223, 223, 234, 230, 227, 230, 228, 220, 219, 226, 233, 243, 219, 218, 232, 182, 179, 209, 203, 206, 209, 211, 217, 213, 213, 211]
dep b raw [-1.77  1.77  3.91  6.9   7.79  7.27  6.96  5.83  3.87  3.63  2.79  2.55
  3.33  2.98  1.94 -2.42]
dep b scaled [-0.88  0.88  3.19  5.79  6.87  7.4   6.65  4.89  3.85  3.38  3.01  2.61
  2.42  2.22  1.41 -0.81]
hyp b raw [-1.76  1.76  0.01 -2.34 -3.88 -5.67 -3.65 -0.48 -0.43  0.49  0.4   0.68
  1.85  1.68  0.98 -3.25]
hyp b scaled [-0.88  0.88 -0.66 -3.33 -4.66 -5.51 -3.89 -1.34 -0.43  0.27  0.65  0.77
  0.98  0.94  0.48 -1.65]
cell raw [-1.6   1.6   1.79  2.34  2.05  1.07  1.69  2.47  1.42  1.69  1.21  1.3
  2.2   2.03  1.32 -2.55]
cell scaled [-0.45  0.45  0.84  1.03  0.93  0.95  1.16  1.31  1.16  1.22  1.19  1.13
  1.08  1.05  0.59 -0.66]
frame raw [-0.96  0.96  1.06  1.41  1.32  0.72  1.08  1.48  0.89  1.    0.75  0.76
  1.29  1.15  0.78 -1.54]
frame scaled [ 1.74 -1.74 -1.28 -1.45 -1.27 -0.78 -0.91 -1.16 -0.74 -0.84 -0.68 -0.79
 -1.15 -1.12 -1.19  1.95]
reference raw [-1.46  1.46  1.2   1.62  1.41  0.39  0.84  1.48  0.58  0.78  0.35  0.53
[... 17 more lines not kept]
```

**Agent**

Flash intensity is systematically low at the start of each acquisition, which skews F0. I'll look at it in acquisition order.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; cat > k3.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
A=[];
for e in P:
    for m,t in zip(e["pulses"],e["traces"]):
        x=t["reference"]; x=x[::-1] if m["backward"] else x; A.append(x/np.median(x))
A=np.array(A); print("acq order ref/median mean",np.round(A.mean(0)[:30],3)); print("median",np.round(np.median(A,0)[:12],3)); print("later",np.round(A.mean(0)[30:160].reshape(13,10).mean(1),3))
print("individual first frames",np.round(A[::12,:5],2))
B=[t["reference"]/np.median(t["reference"]) for e in W for t in e["waves"]]
print("sine first",np.round(np.mean([b[:30] for b in B],0),3),"last",np.round(np.mean([b[-6:] for b in B],0),3))
for e in W: 
    t=e["traces"][0]; print(e["name"],"pulse first",np.round(t["dep b"][:6]/np.median(t["dep b"][:20]),2), len(t["dep b"]))
E
v/bin/python k3.py
```

```
acq order ref/median mean [0.409 1.059 1.046 1.042 1.037 1.06  1.044 1.057 1.058 1.045 1.042 1.047
 1.042 1.045 1.036 1.038 1.042 1.035 1.035 1.03  1.044 1.039 1.035 1.033
 1.044 1.035 1.036 1.04  1.04  1.033]
median [0.35  1.057 1.042 1.041 1.038 1.058 1.047 1.064 1.058 1.042 1.033 1.051]
later [1.037 1.02  1.005 1.004 1.004 0.994 0.986 0.981 0.978 0.968 0.965 0.966
 0.961]
individual first frames [[1.06 1.15 1.02 1.08 1.  ]
 [0.51 0.97 0.96 1.03 1.02]
 [0.36 1.07 1.1  0.97 1.1 ]
 [0.38 1.18 1.11 1.13 1.11]
 [0.36 1.03 1.04 1.15 1.07]
 [0.26 1.09 0.94 1.05 0.92]
 [0.24 1.06 1.07 1.08 1.14]
 [0.36 1.05 1.1  1.14 1.03]
 [1.08 0.88 1.02 0.92 1.03]
 [0.27 1.3  1.03 1.1  1.24]
 [0.34 1.09 1.07 1.1  1.2 ]
 [0.52 1.01 1.   1.03 0.99]
 [0.36 1.   0.94 1.02 0.99]
 [0.4  1.05 0.95 1.   1.15]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/semenov-2025; python - <<'E'
p="membrane.py"; s=open(p).read()
s=s.replace('''    control = np.mean([(x[:ON].mean(0) + x[-20:].mean(0)) / 2 for x in movies], 0)     # before and late after
''','''    # The first image acquired has no laser flash in most recordings, so it is never used. It is the
    # first frame of a forward and, in time order, the last of a backward recording.
    first = [len(x) - 1 if m["backward"] else 0 for x, m in zip(movies, pulses)]
    lit = lambda x, k: x[1:] if k == 0 else x[:-1]
    control = np.mean([(lit(x, k)[:ON - 1].mean(0) + lit(x, k)[-19:].mean(0)) / 2 for x, k in zip(movies, first)], 0)
''')
s=s.replace('''    take = lambda x: {k: x[:, v].mean(1).astype(float) for k, v in masks.items()} | {"frame": x.mean((1, 2))}
    traces = [take(x) for x in movies]
    del movies
    waves = [take(_movie(m)) for m in sines]
''','''    take = lambda x, k: {n: x[:, v].mean(1).astype(float) for n, v in masks.items()} | {"frame": x.mean((1, 2)), "first": k}
    traces = [take(x, k) for x, k in zip(movies, first)]
    del movies
    waves = [take(_movie(m), 0) for m in sines]
''')
a=s.index("def optical("); b=s.index("def fit_kinetics(")
s=s[:a]+'''def no_flash(trace):
    """Whether the first image acquired was taken without a laser flash."""
    f = trace["reference"]
    return f[trace["first"]] < 0.7 * np.median(f)


def dark_level(traces, region):
    """Mean of `region` in the images taken without a flash: the emission recorded with no light."""
    return np.mean([t[region][t["first"]] for t in traces if no_flash(t)])


def optical(traces, region, scaled=True, sine=False, dark=None):
    """F7 and O8. dF (percent) per recording, one row each. `scaled` divides by the reference region.
    F0 is the mean before the pulse or, for sine waves, over the first and the last carrier cycle.
    The first image acquired is left out (NaN). `dark`, a list of traces, subtracts from every region
    its level without a flash in those recordings; the paper does not mention this, so it is a variant."""
    out = []
    zero = {r: dark_level(dark, r) if dark else 0.0 for r in (region, "reference")}
    for t in traces:
        f = t[region] - zero[region]
        if scaled:
            f = f / (t["reference"] - zero["reference"])
        f[t["first"]] = np.nan
        f0 = np.nanmean(np.r_[f[:CYCLE], f[-CYCLE:]]) if sine else np.nanmean(f[:ON])
        out.append(100 * (f - f0) / f0)
    return np.array(out)


'''+s[b:]
s=s.replace('''    y = df.mean(0)
    sem = df.std(0, ddof=1) / np.sqrt(len(df)) if weighted else np.ones(len(y))
''','''    y = np.nanmean(df, 0)
    sem = np.nanstd(df, 0, ddof=1) / np.sqrt(np.isfinite(df).sum(0)) if weighted else np.ones(len(y))
''')
open(p,"w").write(s)
E
cd /tmp/claude-1001; (v/bin/python sb.py p > /dev/null & v/bin/python sb.py s >/dev/null & wait)
cat > k4.py <<'E'
import sys,pickle,warnings; sys.path.insert(0,"entries/semenov-2025")
warnings.simplefilter("ignore")
import membrane as M, numpy as np
from scipy import stats
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
use=[e for e in P if not(e["name"][1]=="not given" and e["name"][2]==80 or e["name"][2]==130)]
print("no flash",sum(M.no_flash(t) for e in P for t in e["traces"]),sum(len(e["traces"]) for e in P),"sine",sum(M.no_flash(t) for e in W for t in e["waves"]),sum(len(e["waves"]) for e in W))
for reg in("dep b","hyp b","cell"):
    for d in(0,1): y=np.nanmean([np.nanmean(M.optical(e["traces"],reg,dark=e["traces"] if d else None),0) for e in use],0); print(reg,d,np.round(np.nanmean(y.reshape(16,10),1),2))
for d in(0,1):
  for sc in(True,False):
    for r in "ba":
      for free in(True,False):
        K=np.array([[M.fit_kinetics(M.optical(e["traces"],f"{s} {r}",sc,dark=e["traces"] if d else None),free=free) for s in("dep","hyp")] for e in use])
        f=lambda g:np.round([g(K[:,0,1]),g(K[:,0,3]),g(K[:,1,1]),g(K[:,1,3])],2)
        print("dark" if d else "raw ",sc,r,free,"mean",f(np.nanmean),"median",f(np.nanmedian),"peak",np.round(np.nanmedian(abs(K[:,:,0]),0),1))
for d in(0,1):
  A=[];B=[]
  for e in W:
    pu=[np.nanmean(np.nanmean(M.optical(e["traces"],s+" b",dark=e["traces"] if d else None),0)[40:61])/.257 for s in("hyp","dep")]
    q=[]
    for mod in(100,154):
        T=[t for t,m in zip(e["waves"],e["sines"]) if m["mod"]==mod]; 
        if not T: continue
        v=[m["volts"] for m in e["sines"] if m["mod"]==mod][0]
        dk=(T if any(M.no_flash(t) for t in T) else e["waves"]) if d else None
        r=[]
        for s in("hyp","dep"):
            y=np.nanmean(M.optical(T,s+" b",True,True,dark=dk),0); y[0]=y[1]; z=y-M.loess(y); E=M.sine_field(len(y),mod,v/2*36)/1000
            l=stats.linregress(E[1:],z[1:]); r.append(round(float(l.slope),1)); 
        if mod==100: B.append(r)
        q.append((mod,r))
    A.append(pu); print(d,e["name"],"pulse",np.round(pu,1),q)
  print("means pulse",np.abs(A).mean(),"range",np.abs(A).min(),np.abs(A).max(),"sine",np.mean([-b[0] for b in B]+[b[1] for b in B]),"ratio",np.mean([-b[0] for b in B]+[b[1] for b in B])/np.abs(A).mean())
E
v/bin/python k4.py; date -u
```

```
no flash 156 175 sine 29 60
dep b 0 [ 0.01 -0.02  1.97  4.48  5.58  5.95  5.15  3.38  2.15  1.69  1.22  1.05
  0.94  0.78  0.37  0.06]
dep b 1 [ 0.03 -0.04  6.37  5.3   6.63  8.32  6.16  3.89  2.69  1.97  1.91  1.35
  1.06  0.73  0.47  0.55]
hyp b 0 [ 0.04 -0.04 -1.87 -4.5  -5.75 -6.68 -5.22 -2.8  -2.09 -1.43 -1.18 -0.85
 -0.54 -0.55 -0.57 -0.82]
hyp b 1 [ 0.05 -0.06 -1.53 -5.72 -7.16 -7.3  -6.58 -3.66 -2.61 -1.93 -1.09 -1.09
 -0.79 -0.84 -0.7  -0.91]
cell 0 [ 0.07 -0.08 -0.08 -0.08 -0.2  -0.33 -0.14  0.09 -0.2  -0.11 -0.25 -0.08
 -0.04 -0.03 -0.07 -0.14]
cell 1 [ 0.12 -0.12  1.28 -0.23 -0.34  0.4  -0.36 -0.04 -0.25 -0.22  0.14 -0.09
 -0.11 -0.18 -0.09  0.22]
raw  True b True mean [0.56 1.41 1.03 1.34] median [0.54 1.44 0.7  1.34] peak [5.7 6.5]
raw  True b False mean [0.56 1.36 1.03 0.86] median [0.54 1.28 0.7  0.81] peak [5.7 6.5]
raw  True a True mean [0.63 1.35 1.   1.  ] median [0.56 1.34 0.65 0.83] peak [7.6 9.8]
raw  True a False mean [0.63 1.23 1.   0.71] median [0.56 1.18 0.65 0.71] peak [7.6 9.8]
raw  False b True mean [0.97 3.86 5.71 4.38] median [0.44 1.74 1.75 2.73] peak [6.5 9.2]
raw  False b False mean [0.97 1.5  5.71 1.08] median [0.44 0.89 1.75 0.19] peak [6.5 9.2]
raw  False a True mean [0.75 3.82 5.49 2.23] median [0.39 1.73 0.99 1.15] peak [ 8.  11.6]
[... 31 more lines not kept]
```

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/d9dfe0bdf6d19df0048d91ac4fde02db/dataviz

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
cd  sed -n 175,535p tools/entry.py; sed -n 690,735p tools/entry.py; ls schemas; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")) if __import__("os").path.exists("schemas/attempt.schema.json") else None
print(json.dumps(s)[:9000] if s else "")
E
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/b96g4mnwy.txt

Preview (first 2KB):
def code_of(notebook_path: Path) -> str:
    nb = nbformat.read(notebook_path, as_version=4)
    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")


# --- check --------------------------------------------------------------------

def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz; grep -n -i "slot\|#[0-9a-f]\{6\}" references/palette.md | head -40; cd  sed -n 215,330p tools/entry.py
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,506p tools/entry.py; sed -n 690,732p tools/entry.py; ls schemas; ls questions | head -3; cat schemas/attempt*.json | head -c 14000
```

```
# names the datasets it is about (docs/protocol.md, the attempt record).
        import datasets as archive_datasets
        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
        version = re.fullmatch(r"pilot-(\d+)", str(((attempt.get("provenance") or {}).get("agent") or {}).get("protocol") or ""))
        told = not version or int(version[1]) >= 15
        # From pilot-17, an attempt on a paper whose authors had sent notes says which it used, or that it used none
        # by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
        # "Notes from the paper's authors"), so that the authors' input is never used unseen.
        if path == mine[-1] and version and int(version[1]) >= 17:
            import author_notes
            import paper_records
            key = paper_records.key_of_doi(attempt["paper"])
            there = [n["issue"] for n in (author_notes.load(key) if key else []) if str(n["date"]) <= str(attempt.get("date"))]
            named = (attempt.get("provenance") or {}).get("author_notes") or []
            for issue in named:
                if issue not in there:
[... 671 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "finding\|severity\|output" attempts/bouabid-2026-01.yaml | head -30; ls -t attempts | head -3; python - <<'E'
import nbformat
nb=nbformat.read("entries/fouke-2025/reproduce_fouke_2025.ipynb",4)
for c in nb.cells[:6]: print(c.cell_type,c.metadata,c.source[:1500],"\n-----")
E
```

```
37:  output: claim:fig1e-dominant-polarity
53:  output: claim:fig1f-adls-hotspot
72:  output: claim:fig1h-in-vs-out
80:  output: claim:fig1f-positive-posterior
89:  output: claim:ed2-hotspot-per-mouse
97:  output: claim:ed1-controls-no-organization
118:  output: claim:fig2a-directionality
130:  output: claim:fig2-magnitude-correlations
146:  output: claim:fig2d-magnitude-in-out
153:  output: claim:fig2b-pairing-overlaps-hotspot
167:  output: claim:ed3e-transient-rates-in-hotspot
175:  output: claim:fig3b-reward-correlation
191:  output: claim:fig3d-reward-in-out
197:  output: claim:fig3e-reward-hotspot-overlap
206:  output: claim:fig4-cue-sequence
216:    mouse are used, following the code's intent (see findings on the code).
221:  output: claim:fig4c-cue-correlation
238:  output: claim:fig4h-extinction-correlation
254:  output: claim:fig4d-cue-in-out
264:  output: claim:fig4j-extinction-in-out
[... 114 more lines not kept]
```

**Agent**

Now I'll write the notebook: a builder script with the claim cells, tested against the cached reductions. A few feature extensions come first.

**Agent calls Bash**

```bash
cd entries/semenov-2025; python - <<'E'
p="membrane.py"; s=open(p).read()
s=s.replace('''    meta["on"] = int(''','''    meta["stim_ms"] = 2000.0 if meta["ds"] in ("001030", "001031") else STIM_MS
    meta["on"] = int(''')
s=s.replace('plateau="b", dye_level=None):\n','plateau="b", sign=None, dye_level=None, correct=None):\n',1)
s=s.replace('''literally (O3). plateau: "a", "b" (O4)."""
''','''literally (O3). plateau: "a", "b" (O4). `sign` and `dye_level` serve the test of the sign of the
    Di-8-ANEPPS response. `correct` is a function of (session, dF) that returns a corrected dF."""
''')
s=s.replace('''        self.dye_level = {}
        for s in''','''        self.dye_level = {}
        self.given = dye_level or {}
        for s in''')
s=s.replace('''            y = dff(s, mask, base)
            if y is not None:
                self.rows.append(self.measure(s, y[:s["valid"]], rule, plateau, dye_level))''','''            y = dff(s, mask, base, sign)
            if y is not None:
                y = y[:s["valid"]]
                y = correct(s, y) if correct else y
                self.rows.append(self.measure(s, y, rule, plateau, self.given.get(s["cell"])))''')
s=s.replace("round(STIM_MS / 1000 * rate)))\n        r = dict","round(s[\"stim_ms\"] / 1000 * rate)))\n        r = dict")
s=s.replace('''            if rule == "a":
                r["level"] = 5 * r["sd"]
            else: ''','''            if rule == "a" or rule == "5sd":
                r["level"] = 5 * r["sd"]
            else: ''')
s=s.replace('''        if r["level"] is not None:
            self.finish(r, rule, plateau)
        return r
''','''        elif dye_level is not None:
            r["level"] = dye_level
        elif rule == "5sd":
            r["level"] = 5 * r["sd"]
        if r["level"] is not None:
            self.finish(r, rule, plateau)
        return r
''')
s=s.replace('rule[0], level, literal=rule == "b0")','"a" if rule == "5sd" else rule[0], level, literal=rule == "b0")')
s=s.replace('rule: "a", "b", or "b0" for (b) taken\n    literally (O3).','rule: "a", "b", "b0" for (b) taken literally, or\n    "5sd" for a peak above 5 SD of the pre-stimulus trace (O3).')
s=s.replace('''        r["cell"] = (s["ds"], s["cell"])
''','''        r["cell"] = (s["ds"], s["cell"])
        r["when"] = s["when"]
''')
# strobe no-flash rule and pooled dark level
s=s.replace('''    f = trace["reference"]
    return f[trace["first"]] < 0.7 * np.median(f)
''','''    f = trace["dep b"] + trace["hyp b"]
    others = np.delete(f, trace["first"])
    return f[trace["first"]] < others.min() - (np.median(others) - others.min())
''')
open(p,"w").write(s)
E
sed -n '/^class Features/,/^def group/p' membrane.py
cd /tmp/claude-1001; v/bin/python ex.py | tail -1
cat > k5.py <<'E'
import sys,pickle,warnings; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
for e in P[:3]+W:
    a=e["traces"]+e["waves"]; print(e["name"],sum(map(M.no_flash,a)),len(a),{r:[int(t[r][t["first"]]) for t in a if M.no_flash(t)][:9] for r in("dep b","reference")}, "first/median of rest",[round(float(t["dep b"][t["first"]]/np.median(t["dep b"])),2) for t in a if not M.no_flash(t)])
E
v/bin/python k5.py
```

```
class Features:
    """What the claims on fast imaging use of a session, under one reading of O1 to O4.

    mask: "w", "a", "b" (see `dff`). base: "a", "b" (O2). rule: "a", "b", "b0" for (b) taken literally, or
    "5sd" for a peak above 5 SD of the pre-stimulus trace (O3). plateau: "a", "b" (O4). `sign` and `dye_level` serve the test of the sign of the
    Di-8-ANEPPS response. `correct` is a function of (session, dF) that returns a corrected dF."""

    def __init__(self, sessions, mask="w", base="a", rule="b", plateau="b", sign=None, dye_level=None, correct=None):
        self.key = (mask, base, rule, plateau)
        self.rows = []
        self.dye_level = {}
        self.given = dye_level or {}
        for s in sessions:
            if s["dark"] or s["sham"]:
                continue
            y = dff(s, mask, base, sign)
            if y is not None:
                y = y[:s["valid"]]
                y = correct(s, y) if correct else y
                self.rows.append(self.measure(s, y, rule, plateau, self.given.get(s["cell"])))
[... 73 more lines not kept]
```

**Agent**

The dark level is a very stable 203 to 213 counts. I'll relax the no-flash rule to 0.7 of the median, then write the fast-imaging half of the notebook.

**Agent calls Bash**

```bash
cd entries/semenov-2025; python - <<'E'
p="membrane.py"; s=open(p).read()
a=s.index('    others = np.delete(f, trace["first"])'); b=s.index("def dark_level(")
s=s[:a]+'''    return f[trace["first"]] < 0.7 * np.median(f)


'''+s[b:]
open(p,"w").write(s)
E
mkdir -p /tmp/claude-1001/nb; cat > /tmp/claude-1001/nb/fast.py <<'E'
#%% setup
import time
import warnings
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import membrane as M

warnings.filterwarnings("ignore", category=RuntimeWarning)
warnings.filterwarnings("ignore", category=stats.ConstantInputWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 300, "display.max_colwidth", 90)
BLUE, ORANGE, AQUA, INK, MUTED = "#257de0", "#f47230", "#00b894", "#191919", "#8a8a8a"
plt.rcParams.update({"figure.dpi": 80, "axes.spines.top": False, "axes.spines.right": False, "font.size": 9,
                     "axes.edgecolor": MUTED, "legend.frameon": False})
started = time.time()
sessions = M.load_fast()
print(f"{len(sessions)} fast-imaging sessions read in {time.time() - started:.0f} s")
#%% sanity
table = pd.DataFrame([{**{k: s[k] for k in ("ds", "neuron", "cell", "carrier", "mod", "volts", "field", "solution", "dye",
                                            "ttx", "sham", "rate", "species", "strain", "f0", "dark", "checksum", "start")},
                       "frames": s["shape"][0], "image": str(s["shape"][1:]), "start": s["start"][:19]} for s in sessions])
print(table.groupby("ds").agg(sessions=("neuron", "size"), subjects=("neuron", "nunique"), first=("start", "min"), last=("start", "max"),
      frames=("frames", lambda x: sorted(set(x))), hz=("rate", "first"), volts_min=("volts", "min"), volts_max=("volts", "max"),
      species=("species", "first"), dye=("dye", "first")).to_string())
print("\nImage size, all sessions:", table.image.unique(), "(the paper: 64 x 64 pixels after 4 x 4 binning)")
print("\nSessions by solution:\n", pd.crosstab(table.ds, table.solution).to_string())
print("\nSessions by stimulus (Hz, modulation Hz):\n", pd.crosstab([table.carrier, table["mod"]], table.ds).to_string())
print("\nF0 of the whole frame, counts: median %.0f, range %.0f to %.0f" % (table.f0.median(), table.f0.min(), table.f0.max()))
#%% sanity
# Timing of the stimulus. Strong unmodulated waves must act soon after the stated onset, and the
# depolarization must end 250 ms after it.
use = [s for s in sessions if s["ds"] in ("001032", "001033", "001035", "001271") and not s["ttx"] and not s["dark"]
       and s["carrier"] == 2000 and s["mod"] == 0 and s["volts"] >= 7]
F0 = M.Features(use)
lat = np.array([r["latency"] for r in F0.rows if r["n"]])
print(f"{len(lat)} sessions of 2 kHz at 7 Vpp or more: first AP 0 to {np.percentile(lat, 90):.1f} ms after the stated onset in 90%, "
      f"earliest {lat.min():.1f} ms, median {np.median(lat):.1f} ms")
full = [r["y"] for r in F0.rows if len(r["y"]) == 1200]
mean = np.mean(full, 0)
ms = (np.arange(1200) - F0.rows[0]["on"]) / 3.0864
print("mean dF of the", len(full), "of them with 1,200 frames, by 25-ms bin from the stated onset:")
print({int(a): round(float(mean[(ms >= a) & (ms < a + 25)].mean()), 1) for a in range(-50, 325, 25)})
#%% sanity
# How often the AP rule fires where no AP can be: with tetrodotoxin or no stimulus, and before the stimulus.
quiet = [s for s in sessions if s["ds"] == "001271" and not s["dark"] and (s["sham"] or s["ttx"] and s["volts"] <= 7)]
before = [s for s in sessions if s["ds"] in ("001032", "001033", "001035", "001271") and not s["dark"]]
rows = []
for mask, (rule, literal) in product("wab", [("a", False), ("b", False), ("b", True)]):
    row = dict(mask=mask, rule=rule, minima="single frames" if literal else "1-ms mean")
    for name, group, window in (("TTX or sham, 250 ms", quiet, lambda s: (s["on"], s["on"] + 772)), ("before stimulus, 50 ms", before, lambda s: (2, s["on"]))):
        n = [len(M.find_aps(M.dff(s, mask), s["rate"], *window(s), rule, literal=literal)) for s in group if M.dff(s, mask) is not None]
        row[name + ": sessions"], row[name + ": % with an AP"] = len(n), round(100 * float(np.mean(np.array(n) > 0)), 1)
    rows.append(row)
print(pd.DataFrame(rows).to_string(index=False))
size = np.array([s["pixels"] for s in before])
print("\nPixels in mask (a): median %d, range %d to %d of 256. Mask (b) is empty in %d of %d sessions." % (
    np.median(size[:, 0]), size[:, 0].min(), size[:, 0].max(), (size[:, 1] == 0).sum(), len(size)))
fig, axes = plt.subplots(2, 8, figsize=(12, 3.4))
cells = list(M.group(before, lambda s: (s["ds"], s["cell"])).items())[::3][:16]
for ax, (key, group) in zip(axes.flat, cells):
    ax.imshow(group[0]["image"], cmap="gray")
    ax.contour(M.soma_masks(group[0]["image"])[0], [0.5], colors=ORANGE, linewidths=1)
    ax.set_title(f"{key[0][3:]} {key[1]}", fontsize=7)
    ax.axis("off")
fig.suptitle("Mean image before the stimulus of 16 neurons; orange: mask (a)", fontsize=9)
plt.tight_layout()
plt.show()
#%% finding-duplicate-dataset
import membrane as M
a, b = ([s for s in sessions if s["ds"] == d] for d in ("001032", "001034"))
same = {s["checksum"]: s for s in a}
pairs = [(same[s["checksum"]], s) for s in b if s["checksum"] in same]
print(f"001032 has {len(a)} recordings, 001034 has {len(b)}; {len(pairs)} of 001034 hold exactly the pixel values of one of 001032.")
print("Same start time in", sum(x["start"] == y["start"] for x, y in pairs), "pairs, same stimulus in", sum(x["session"] == y["session"] for x, y in pairs))
print("Subject names, 001032 -> 001034:", sorted({(x["subject"], y["subject"]) for x, y in pairs}, key=lambda t: int(t[0].split("_")[0])))
others = pd.Series([s["checksum"] for s in sessions if s["ds"] != "001034"])
print("Duplicates among all other fast-imaging datasets:", int(others.duplicated().sum()))
#%% finding-neuron-labels
import numpy as np
def alike(p, q, shift=2):
    """Highest correlation of two mean images over shifts of up to 2 pixels."""
    best = -1
    for dy, dx in product(range(-shift, shift + 1), repeat=2):
        x = p[max(0, dy):16 + min(0, dy), max(0, dx):16 + min(0, dx)]
        y = q[max(0, -dy):16 + min(0, -dy), max(0, -dx):16 + min(0, -dx)]
        best = max(best, np.corrcoef(x.ravel(), y.ravel())[0, 1])
    return best
for d in ("001032", "001033", "001035", "001271", "001272"):
    for name, group in M.group([s for s in sessions if s["ds"] == d], lambda s: s["subject"]).items():
        r = [alike(p["image"], q["image"]) for p, q in zip(group, group[1:])]
        if r and min(r) < 0.6:
            k = int(np.argmin(r))
            print(d, name, f"image correlation {min(r):.2f} between its sessions at {group[k]['start'][11:19]} and {group[k + 1]['start'][11:19]}",
                  "(others at least %.2f)" % np.delete(r, k).min())
part = [s for s in sessions if s["ds"] == "001032" and s["subject"] in ("13_1", "14_1")]
part.sort(key=lambda s: s["when"])
print("\nSubjects 13_1 and 14_1 in time order, with the correlation of each image with the one before:")
for p, q in zip([None] + part, part):
    print(" ", q["start"][11:19], q["subject"], q["session"], "" if p is None else round(alike(p["image"], q["image"]), 2))
#%% finding-unlit-and-first-frames
fast = [s for s in sessions if s["ds"] != "001034"]
rise = {d: np.median([s["emission"]["w"][0] / s["emission"]["w"][1:s["on"]].mean() for s in fast if s["ds"] == d]) for d in M.SMALL if d != "001034"}
print("Emission of frame 0 over the mean of the other frames before the stimulus, median per dataset:", {k: round(float(v), 2) for k, v in rise.items()})
print("Sessions recorded with (almost) no light, F0 below 1,000 counts:", [(s["ds"], s["subject"], s["session"] if s["ds"] != "001272" else s["volts"], round(s["f0"])) for s in fast if s["dark"]])
print("Sessions whose light goes off before the end:", [(s["ds"], s["subject"], s["session"], s["valid"], s["shape"][0]) for s in fast if s["valid"] < s["shape"][0]])
#%% finding-voltage-scale
for d in ("001030", "001032", "001271", "001272"):
    text = next(s["desc"] for s in sessions if s["ds"] == d)
    print(d, "|", " ... ".join(p.strip() for p in text.split(". ") if "amplitude" in p or "V/cm" in p)[:420], "\n")
v = {d: sorted({s["volts"] for s in sessions if s["ds"] == d and s["volts"]}) for d in ("001271", "001272")}
printed = {"001271": (45, 63, 72, 90, 108, 117, 54, 81), "001272": (36, 45, 54, 63, 72)}
for d, fields in printed.items():
    for scale, name in ((18, "peak-to-peak volts (18 V/cm per V)"), (36, "volts of one polarity (36 V/cm per V)")):
        hit = [f for f in fields if any(abs(f / scale - x) < 0.01 for x in v[d])]
        print(d, name, ": fields printed in the paper's Figure", "S2" if d == "001271" else "S1", "that are in the files:", len(hit), "of", len(fields))
#%% setup2
sine = [s for s in sessions if s["ds"] in ("001032", "001033", "001035")]       # 001034 is a copy of 001032
control = [s for s in sessions if s["ds"] == "001271"]
di8 = [s for s in sessions if s["ds"] == "001272"]
RESULTS = {}
READINGS = [dict(mask="w", base=b, rule=r) for r, b in product("ba", "ab")]
VARIANTS = [dict(mask="a", base="a", rule="b"), dict(mask="a", base="a", rule="a"), dict(mask="b", base="a", rule="a"), dict(mask="w", base="a", rule="b0")]
_cache = {}


def features(which, **reading):
    """Features of a set of sessions under one reading, kept for reuse."""
    key = (which, tuple(sorted(reading.items())))
    if key not in _cache:
        _cache[key] = M.Features({"sine": sine, "control": control, "di8": di8}[which], **reading)
    return _cache[key]


def judge(claim, test, plateau=False, variants=VARIANTS, extra=()):
    """Run `test(reading)` -> (outcome, numbers) under every reading and print a table. The first row is
    the adopted reading. The readings are O2 and O3 (and O4) on the stored soma frame; the variants are
    the masks of O1 and reading (b) of O3 taken literally."""
    readings = [dict(r, plateau=p) for p in "ba" for r in READINGS] if plateau else READINGS
    rows = []
    for kind, group in (("reading", readings), ("variant", variants), ("reading", extra)):
        for r in group:
            outcome, numbers = test(**r)
            rows.append({"": kind, **{"O1": r["mask"], "O2": r["base"], "O3": r["rule"]}, **({"O4": r["plateau"]} if "plateau" in r else {}),
                         "outcome": outcome, **numbers})
    t = pd.DataFrame(rows)
    print(t.to_string(index=False))
    main, readings_agree = t.outcome[0], t[t[""] == "reading"].outcome.nunique() == 1
    agree = t.outcome.nunique() == 1
    RESULTS[claim] = dict(outcome=main, all_readings_agree=readings_agree, variants_agree=agree)
    print(f"\n{claim}: {main} under the adopted reading; the {len(readings)} readings {'agree' if readings_agree else 'do NOT agree'}; "
          f"{'the variants agree too' if agree else 'not every variant agrees' if readings_agree else 'see the table'}.")


def pm(x):
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)], float)
    return f"{x.mean():.1f} ± {x.std(ddof=1) / np.sqrt(len(x)):.1f} (n={len(x)})" if len(x) > 1 else f"{x} (n={len(x)})"


def by(rows, *keys):
    return M.group(rows, lambda r: tuple(r[k] for k in keys))


def frac(flags):
    return f"{sum(flags)}/{len(flags)}"


def most(flags):
    return len(flags) > 0 and np.mean(flags) > 0.5


KHZ = (2000.0, 20000.0)
#%% figexample
fig, axes = plt.subplots(1, 4, figsize=(13, 6.5))
picks = [("001035", "6_4", 2000, 0, "sine"), ("001035", "3_4", 20000, 0, "sine"), ("001033", "3_2", 2000, 20, "sine"), ("001272", "3_20240806", 2000, 0, "di8")]
for ax, (d, c, f, m, which) in zip(axes, picks):
    rows = sorted([r for r in features(which, mask="w", base="a", rule="b").rows if r["cell"] == (d, c) and r["carrier"] == f and r["mod"] == m], key=lambda r: r["field"])
    rows = [g[0] for g in M.group(rows, lambda r: r["field"]).values()][-12:]
    step = 14 if which == "sine" else 7
    for k, r in enumerate(rows):
        t = (np.arange(len(r["y"])) - r["on"]) * 1000 / r["s"]["rate"]
        ax.plot(t, r["y"] + step * k, color=BLUE, lw=0.5)
        ax.plot(r["t"], r["aps"][:, 1] + step * k + step * 0.08, "v", color=ORANGE, ms=4)
        ax.text(-58, step * k, f"{r['field']:.0f}", ha="right", va="center", fontsize=8, color=INK)
    ax.axvspan(0, 250, color="#efefef", zorder=0)
    ax.set(title=f"{d} {c}\n{f / 1000:g} kHz{', 20-Hz beats' if m else ''}{', Di-8-ANEPPS' if which == 'di8' else ''}", xlabel="ms from onset", yticks=[])
    ax.spines["left"].set_visible(False)
axes[0].set_ylabel("field, V/cm (peak)", labelpad=28)
plt.tight_layout()
plt.show()
print("Traces of dF, offset by field; triangles: detected APs; grey: stimulus. No point lies outside the axes.")
#%% claim:ap-amplitude-duration
def change_time(rows):
    """001271: when the solution was changed. First TTX session or, for vehicle neurons (not marked in the
    files), the session after the last pause of more than 150 s. None when there is neither."""
    rows = sorted(rows, key=lambda r: r["when"])
    ttx = [r["when"] for r in rows if r["s"]["ttx"]]
    if ttx:
        return ttx[0]
    pauses = [b["when"] for a, b in zip(rows, rows[1:]) if (b["when"] - a["when"]).total_seconds() > 150]
    return pauses[-1] if pauses else None


def undrugged(rows):
    out = []
    for g in M.group(rows, lambda r: r["cell"]).values():
        t = change_time(g)
        out += [r for r in g if t is None or r["when"] < t]
    return out


def test(**reading):
    rows = features("sine", **reading).rows + undrugged(features("control", **reading).rows)
    neurons = by([r for r in rows if r["n"]], "cell")
    out, hits = {}, []
    for which in ("every", "first"):
        aps = {c: np.concatenate([r["aps"] if which == "every" else r["aps"][:1] for r in g]) for c, g in neurons.items()}
        aps = {c: a for c, a in aps.items() if a[:, 1].mean() > 5}
        peak = [a[:, 1].mean() for a in aps.values()]
        whole, half = [np.nanmean(a[:, 4]) for a in aps.values()], [a[:, 3].mean() for a in aps.values()]
        out[f"peak %, {which} AP"], out[f"to F0 ms, {which}"], out[f"half ms, {which}"] = pm(peak), pm(whole), pm(half)
        for d in (whole, half):
            hits.append((abs(np.mean(peak) - 11.3) <= 0.9) + (abs(np.nanmean(d) - 8) <= 0.7))
    return ["not_reproduced", "partially_reproduced", "reproduced"][max(hits)], out


judge("ap-amplitude-duration", test)
rows = features("sine", **READINGS[0]).rows + undrugged(features("control", **READINGS[0]).rows)
all_aps = np.concatenate([r["aps"] for r in rows])
print("\nAPs that return to F0 before the next AP or the end of the recording:", int(np.isfinite(all_aps[:, 4]).sum()), "of", len(all_aps))
isolated = [r for r in rows if r["n"] and r["n"] <= 3]
iso = {c: np.concatenate([r["aps"] for r in g]) for c, g in by(isolated, "cell").items()}
print("Sessions with one to three APs only: peak", pm([a[:, 1].mean() for a in iso.values()]), "%, to F0", pm([np.nanmean(a[:, 4]) for a in iso.values()]), "ms, half height", pm([a[:, 3].mean() for a in iso.values()]), "ms")
for d in ("001032", "001033", "001035", "001271"):
    print("  ", d, "peak of every AP", pm([np.concatenate([r["aps"] for r in g])[:, 1].mean() for c, g in by([r for r in rows if r["n"]], "cell").items() if c[0] == d]))
#%% claim:fig1-pure-sine-excites-all
def test(**reading):
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 0 and r["carrier"] in KHZ]
    out, ok = {}, []
    for f in KHZ:
        g = by([r for r in rows if r["carrier"] == f], "cell")
        hit = [any(r["n"] for r in v) for v in g.values()]
        ok.append(np.mean(hit) >= 0.9)
        out[f"{f / 1000:g} kHz excited"] = f"{frac(hit)} ({100 * np.mean(hit):.0f}%)"
        out[f"{f / 1000:g} kHz silent (highest V/cm)"] = {c[1]: max(r["field"] for r in v) for (c,), v in g.items() if not any(r["n"] for r in v)}
    return ("reproduced" if all(ok) else "not_reproduced"), out


judge("fig1-pure-sine-excites-all", test)
#%% claim:fig1-onset-delay
def test(**reading):
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 0 and r["carrier"] in KHZ]
    near, fall, firing = [], [], []
    for g in by(rows, "cell", "carrier").values():
        low = M.threshold(g, 1, bracketed=False)
        if low is None:
            continue
        near.append(np.median([r["latency"] for r in g if r["field"] == low and r["n"]]))
        fired = [r for r in g if r["n"]]
        if len({r["field"] for r in fired}) >= 3:
            fall.append(M.spearman([r["field"] for r in fired], [r["latency"] for r in fired]) < 0)
        if any(r["field"] > low for r in g):
            firing.append(any(r["sustained"] for r in g if r["field"] > low))
    m = np.median(near)
    ok = 90 <= m <= 220 and most(fall) and most(firing)
    return ("reproduced" if ok else "not_reproduced"), {"median latency at threshold, ms": round(float(m), 1), "IQR": np.percentile(near, [25, 75]).round(0).tolist(),
            "n": len(near), "in 100 to 200 ms": frac([100 <= x <= 200 for x in near]), "latency falls": frac(fall), "sustained firing": frac(firing)}


judge("fig1-onset-delay", test)
rows = [r for r in features("sine", **READINGS[0]).rows if r["mod"] == 0 and r["carrier"] in KHZ]
for f in KHZ:
    for need in (False, True):
        lats = []
        for g in by([r for r in rows if r["carrier"] == f], "cell").values():
            low = M.threshold(g, 1, bracketed=need)
            if low is not None:
                lats.append(np.median([r["latency"] for r in g if r["field"] == low and r["n"]]))
        print(f"{f / 1000:g} kHz, {'bracketed thresholds' if need else 'all neurons'}: median {np.median(lats):.0f} ms (n={len(lats)})")
#%% claim:fig1-max-rate-ceiling
def ceilings(rows):
    """Per neuron and carrier: field and value of the highest maximum firing rate (F5)."""
    out = {}
    for k, g in by(rows, "cell", "carrier").items():
        g = [r for r in g if np.isfinite(r["rate2"])]
        if g:
            out[k] = max(g, key=lambda r: r["rate2"])
    return out


def test(**reading):
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 0 and r["carrier"] in KHZ]
    top = ceilings(rows)
    neuron = {c: max(r["rate2"] for (cc, f), r in top.items() if cc == c) for c, f in top}
    slopes, r2 = [], []
    for k, g in by(rows, "cell", "carrier").items():
        if k in top:
            g = [r for r in g if np.isfinite(r["rate2"]) and r["field"] <= top[k]["field"]]
            if len({r["field"] for r in g}) >= 3:
                fit = stats.linregress([r["field"] for r in g], [r["rate2"] for r in g])
                slopes.append(fit.slope > 0)
                r2.append(fit.rvalue ** 2)
    v = np.array(list(neuron.values()))
    inside = (v >= 54) & (v <= 99)
    ok = (54 <= np.median(v) <= 99 or inside.mean() >= 0.75) and most(slopes)
    return ("reproduced" if ok else "not_reproduced"), {"median ceiling, Hz": round(float(np.median(v)), 1), "IQR": np.percentile(v, [25, 75]).round(0).tolist(),
            "neurons in 54 to 99 Hz": frac(inside.tolist()), "positive slope": frac(slopes), "median r2": round(float(np.median(r2)), 2)}


judge("fig1-max-rate-ceiling", test)
fig, ax = plt.subplots(figsize=(6.5, 3.4))
rows = [r for r in features("sine", **READINGS[0]).rows if r["mod"] == 0 and r["carrier"] in KHZ and np.isfinite(r["rate2"])]
for f, colour in zip(KHZ, (BLUE, ORANGE)):
    for k, g in enumerate(by([r for r in rows if r["carrier"] == f], "cell").values()):
        g = sorted(g, key=lambda r: r["field"])
        ax.plot([r["field"] for r in g], [r["rate2"] for r in g], "-o", color=colour, ms=3, lw=1, alpha=0.6, label=f"{f / 1000:g} kHz" if k == 0 else None)
ax.axhspan(60, 90, color="#efefef", zorder=0)
ax.set(xlabel="field, V/cm (peak)", ylabel="maximum firing rate, Hz", title="Rate from the first two APs, one line per neuron; grey: 60 to 90 Hz")
ax.legend()
plt.tight_layout()
plt.show()
print("Plotted range: %.0f to %.0f Hz, %.0f to %.0f V/cm; no point outside the axes." % (min(r["rate2"] for r in rows), max(r["rate2"] for r in rows), min(r["field"] for r in rows), max(r["field"] for r in rows)))
#%% claim:fig1-more-and-longer-aps
def test(**reading):
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 0 and r["carrier"] in KHZ]
    top, more, whole, half = ceilings(rows), [], [], []
    for k, g in by(rows, "cell", "carrier").items():
        if k not in top:
            continue
        g = [r for r in g if r["n"] and r["field"] <= top[k]["field"]]
        if len({r["field"] for r in g}) < 3:
            continue
        x = [r["field"] for r in g]
        more.append(M.spearman(x, [r["n"] for r in g]) > 0)
        d = M.spearman(x, [np.nanmean(r["aps"][:, 4]) for r in g])
        if np.isfinite(d):
            whole.append(d > 0)
        half.append(M.spearman(x, [r["aps"][:, 3].mean() for r in g]) > 0)
    score = most(more) + most(whole)
    return ["not_reproduced", "partially_reproduced", "reproduced"][score], {"count rises": frac(more), "duration to F0 rises (a)": frac(whole), "half-height width rises (b)": frac(half),
            "outcome with (b)": ["not", "partially", "reproduced"][most(more) + most(half)]}


judge("fig1-more-and-longer-aps", test)
#%% claim:fig1-excitation-block
def test(**reading):
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 0 and r["carrier"] in KHZ]
    top, flat, detail = ceilings(rows), [], {f: [] for f in KHZ}
    for k, g in by(rows, "cell", "carrier").items():
        if k in top and max(r["field"] for r in g) > top[k]["field"]:
            high = max(r["field"] for r in g)
            hit = np.mean([r["flat"] for r in g if r["field"] == high]) >= 0.5
            flat.append(hit)
            detail[k[1]].append(hit)
    return ("reproduced" if most(flat) else "partially_reproduced" if any(flat) else "not_reproduced"), {
        "sustained depolarization at the highest field": frac(flat), "2 kHz": frac(detail[2000.0]), "20 kHz": frac(detail[20000.0])}


judge("fig1-excitation-block", test, plateau=True)
rows = [r for r in features("sine", **READINGS[0]).rows if r["mod"] == 0 and r["carrier"] in KHZ]
top = ceilings(rows)
print("\nThe neurons tested above the field of their highest rate: field of that rate, highest field, APs there, APs in the last 100 ms, mean dF of the last 100 ms, SD before the stimulus")
for k, g in by(rows, "cell", "carrier").items():
    if k in top and max(r["field"] for r in g) > top[k]["field"]:
        r = max(g, key=lambda r: r["field"])
        print(f"  {k[0][0]} {k[0][1]:6s} {k[1] / 1000:4g} kHz {top[k]['field']:5.0f} {r['field']:5.0f} {r['n']:3d} {int((r['t'] > 150).sum()):3d} {r['late']:6.1f} {r['sd']:5.1f} {'sustained' if r['flat'] else ''}")
#%% thresholds
def thresholds(rows, bracketed):
    """{(carrier, mod, count): {neuron: threshold}} for the four stimuli of Figure 2D."""
    out = {}
    for (c, f, m), g in by([r for r in rows if r["carrier"] in KHZ and r["mod"] in (0, 20)], "cell", "carrier", "mod").items():
        for n in (1, 5):
            t = M.threshold(g, n, bracketed)
            if t is not None:
                out.setdefault((f, m, n), {})[c] = t
    return out


def judge_thresholds(claim, test):
    """As `judge`, over O2, O3 and O7: the first row has bracketed thresholds, (b), as best supported."""
    rows = []
    for kind, group in (("reading", READINGS), ("variant", VARIANTS)):
        for bracketed in (True, False):
            for r in group:
                outcome, numbers = test(thresholds(features("sine", **r).rows, bracketed))
                rows.append({"": kind, "O1": r["mask"], "O2": r["base"], "O3": r["rule"], "O7": "b" if bracketed else "a", "outcome": outcome, **numbers})
    t = pd.DataFrame(rows)
    print(t.to_string(index=False))
    main = t.outcome[0]
    RESULTS[claim] = dict(outcome=main, all_readings_agree=t[t[""] == "reading"].outcome.nunique() == 1, variants_agree=t.outcome.nunique() == 1)
    print(f"\n{claim}: {main} under the adopted reading; outcomes over the readings:", t[t[""] == "reading"].outcome.value_counts().to_dict(),
          "; over the variants:", t[t[""] == "variant"].outcome.value_counts().to_dict())


vals = lambda t, *k: np.array(list(t.get(k, {}).values()), float)


def p_unpaired(x, y):
    return float(stats.ttest_ind(x, y).pvalue) if len(x) > 1 and len(y) > 1 else np.nan


main = thresholds(features("sine", **READINGS[0]).rows, True)
loose = thresholds(features("sine", **READINGS[0]).rows, False)
print("Thresholds, V/cm (peak), mean ± SEM. (b) bracketed neurons; (a) every neuron that reaches the AP count")
for f, m, n in product(KHZ, (0, 20), (1, 5)):
    print(f"  {f / 1000:3g} kHz {'20-Hz beats' if m else 'unmodulated':12s} {n} AP: (b) {pm(vals(main, f, m, n)):24s} (a) {pm(vals(loose, f, m, n))}")
fig, ax = plt.subplots(figsize=(7.5, 3.4))
for i, (f, m, n) in enumerate(product(KHZ, (0, 20), (1, 5))):
    x = vals(loose, f, m, n)
    b = vals(main, f, m, n)
    ax.plot(i + np.linspace(-0.2, 0.2, len(x)), np.sort(x), "o", ms=4, mfc="white", mec=ORANGE if m else BLUE)
    if len(b):
        ax.plot([i - 0.28, i + 0.28], [b.mean()] * 2, color=ORANGE if m else BLUE, lw=2)
ax.set(xticks=range(8), ylabel="threshold, V/cm (peak)", title="Circles: every neuron; bars: mean of the bracketed ones (blue unmodulated, orange 20-Hz beats)")
ax.set_xticklabels([f"{f / 1000:g} kHz\n{'mod.' if m else 'pure'}\n{n} AP" for f, m, n in product(KHZ, (0, 20), (1, 5))])
plt.tight_layout()
plt.show()
#%% claim:fig1-20khz-needs-twice-the-field
def test(t):
    ratios, ps, out = [], [], {}
    for m, n in product((0, 20), (1, 5)):
        x, y = vals(t, 2000.0, m, n), vals(t, 20000.0, m, n)
        ratios.append(y.mean() / x.mean() if len(x) and len(y) else np.nan)
        ps.append(p_unpaired(x, y))
        out[f"{'mod' if m else 'pure'} {n} AP"] = f"{ratios[-1]:.2f} (n={len(x)},{len(y)}; p={ps[-1]:.1g})"
    pool = [np.concatenate([vals(t, f, m, n) for m, n in product((0, 20), (1, 5))]) for f in KHZ]
    out["pooled p"] = f"{p_unpaired(*pool):.1g}"
    close = all(1.8 <= r <= 2.2 for r in ratios)
    if close and (all(p < 1e-4 for p in ps) or p_unpaired(*pool) < 1e-4):
        return "reproduced", out
    return ("partially_reproduced" if all(r > 1 for r in ratios) and all(p < 0.05 for p in ps) else "not_reproduced"), out


judge_thresholds("fig1-20khz-needs-twice-the-field", test)
#%% claim:fig2d-5ap-above-1ap
def test(t):
    out, ok = {}, []
    for f, m in product(KHZ, (0, 20)):
        a, b = vals(t, f, m, 1), vals(t, f, m, 5)
        ok.append(len(a) > 0 and len(b) > 0 and b.mean() > a.mean())
        out[f"{f / 1000:g} kHz {'mod' if m else 'pure'}"] = f"{a.mean():.0f} / {b.mean():.0f} (n={len(a)},{len(b)})"
    return ("reproduced" if all(ok) else "not_reproduced"), out


judge_thresholds("fig2d-5ap-above-1ap", test)
for f, m in product(KHZ, (0, 20)):
    a, b = loose.get((f, m, 1), {}), loose.get((f, m, 5), {})
    print(f"{f / 1000:g} kHz {'modulated' if m else 'pure'}: 5-AP threshold strictly higher in {sum(b[c] > a[c] for c in b)} of {len(b)} neurons that reach 5 APs, equal in the rest")
#%% claim:fig2d-modulated-thresholds-higher
def test(t):
    out, sig, wrong = {}, [], []
    for f, n in ((2000.0, 1), (2000.0, 5), (20000.0, 1), (20000.0, 5)):
        x, y = vals(t, f, 0, n), vals(t, f, 20, n)
        p, d = p_unpaired(x, y), (y.mean() if len(y) else np.nan) - x.mean()
        out[f"{f / 1000:g} kHz {n} AP mod - pure"] = f"{d:+.0f} (n={len(x)},{len(y)}; p={p:.2g})"
        if (f, n) != (2000.0, 1):
            sig.append(d > 0 and p < 0.05)
        wrong.append(d < 0 and p < 0.05)
    if all(sig) and not any(wrong):
        return "reproduced", out
    return ("partially_reproduced" if any(sig) and not any(wrong) else "not_reproduced"), out


judge_thresholds("fig2d-modulated-thresholds-higher", test)
print("\nVariant, paired over neurons tested with both stimuli (every neuron that reaches the count):")
for f, n in product(KHZ, (1, 5)):
    a, b = loose.get((f, 0, n), {}), loose.get((f, 20, n), {})
    both = sorted(set(a) & set(b))
    d = np.array([b[c] - a[c] for c in both])
    print(f"  {f / 1000:g} kHz {n} AP: mean difference {d.mean() if len(d) else np.nan:+.1f} V/cm, modulated higher in {(d > 0).sum()}, lower in {(d < 0).sum()} of {len(d)}; p = {stats.ttest_1samp(d, 0).pvalue if len(d) > 1 else np.nan:.3g}")
#%% claim:threshold-2khz-unmodulated
def test(t):
    one, five = vals(t, 2000.0, 0, 1), vals(t, 2000.0, 0, 5)
    ok = any(abs(x.mean() - 57.7) <= 3.6 for x in (one, five))
    return ("reproduced" if ok else "not_reproduced"), {"1 AP": pm(one), "5 AP": pm(five), "1 AP at 42 V/cm per V": round(one.mean() * 42 / 36, 1), "median 1 AP": round(float(np.median(one)), 1)}


judge_thresholds("threshold-2khz-unmodulated", test)
print("\nBy dataset (recording day), every neuron:")
for d in ("001032", "001033", "001035"):
    print("  ", d, "1 AP", pm([v for c, v in loose[2000.0, 0, 1].items() if c[0] == d]), "5 AP", pm([v for c, v in loose[2000.0, 0, 5].items() if c[0] == d]))
last_two = [v for c, v in loose[2000.0, 0, 1].items() if c[0] != "001032"]
print("   001033 and 001035 together: 1 AP", pm(last_two))
first = by([r for r in features("sine", **READINGS[0]).rows if r["carrier"] == 2000 and r["mod"] == 0], "cell")
print("Neurons whose lowest 2-kHz field tested already gave an AP (threshold only bounded from above):", sum(min(g, key=lambda r: r["field"])["n"] > 0 for g in first.values()), "of", len(first))
#%% claim:fig2-modulated-locks-to-beats
def test(**reading):
    peaks = reading.pop("peaks", "min")
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 20]
    at = np.array([25, 75, 125, 175, 225]) if peaks == "min" else np.arange(0, 251, 50)
    many = [r["n"] > 10 for r in rows]
    share = {}
    for r in rows:
        if r["n"] >= 5:
            share.setdefault(r["cell"], []).append(np.abs(r["t"][:, None] - at).min(1) <= 12.5)
    s = np.array([np.concatenate(v).mean() for v in share.values()])
    p = stats.ttest_1samp(s, 0.5).pvalue
    total = np.concatenate([x for v in share.values() for x in v])
    locked = s.mean() > 0.5 and p < 0.05 and total.mean() > 0.5
    flat = [r["flat"] for r in rows]
    ok = locked and not any(many) and not any(flat)
    part = locked and np.mean(many) <= 0.1 and np.mean(flat) <= 0.1
    return ("reproduced" if ok else "partially_reproduced" if part else "not_reproduced"), {"beats peak at": "25, 75 ..." if peaks == "min" else "0, 50 ...",
            "sessions": len(rows), "over 10 APs": sum(many), "most APs": max(r["n"] for r in rows), "near a peak": f"{100 * total.mean():.0f}% of {len(total)}",
            "per neuron": f"{100 * s.mean():.0f}% (n={len(s)}, p={p:.1g})", "sustained depol.": sum(flat)}


judge("fig2-modulated-locks-to-beats", test, plateau=True, extra=[dict(READINGS[0], plateau="b", peaks="max")])
rows = [r for r in features("sine", **READINGS[0]).rows if r["mod"] == 20]
fig, axes = plt.subplots(1, 2, figsize=(9, 2.8), sharey=False)
for ax, (name, keep) in zip(axes, (("1 to 4 APs in the session", lambda n: 1 <= n <= 4), ("5 or more APs", lambda n: n >= 5))):
    phase = np.concatenate([r["t"] for r in rows if keep(r["n"])]) % 50
    ax.hist(phase, np.arange(0, 51, 5), color=BLUE, edgecolor="white", linewidth=2)
    ax.axvline(25, color=MUTED, lw=1)
    ax.set(xlabel="ms in the 50-ms beat (peak at 25)", ylabel="APs", title=f"{name} (n={len(phase)})")
    print(name, "- APs per 5 ms of the beat:", np.histogram(phase, np.arange(0, 51, 5))[0].tolist(), "; within 12.5 ms of the peak: %.0f%%" % (100 * np.mean(np.abs(phase - 25) <= 12.5)))
plt.tight_layout()
plt.show()
print("Sessions with sustained depolarization or over ten APs:", [(r["cell"][1], r["carrier"], r["field"], r["n"], round(r["late"], 1), round(r["sd"], 1), r["post"] if r["post"] is None else round(r["post"], 1)) for r in rows if r["flat"] or r["n"] > 10])
#%% claim:fig2c-pure-more-aps
def test(drop_flat=False, **reading):
    rows = [r for r in features("sine", **reading).rows if r["carrier"] in KHZ]
    more, less, diffs, lower, higher = 0, 0, [], 0, 0
    for g in by(rows, "cell", "carrier").values():
        pure, mod = [r for r in g if r["mod"] == 0], [r for r in g if r["mod"] == 20]
        for field in {r["field"] for r in pure} & {r["field"] for r in mod}:
            p = [r for r in pure if r["field"] == field and not (drop_flat and r["flat"])]
            q = [r["n"] for r in mod if r["field"] == field]
            if p and (np.mean([r["n"] for r in p]) or np.mean(q)):
                diffs.append(np.mean([r["n"] for r in p]) - np.mean(q))
        a, b = M.threshold(pure, 1, False), M.threshold(mod, 1, False)
        if a and b:
            lower += a < b
            higher += a > b
    diffs = np.array(diffs)
    first, second = (diffs > 0).sum() > (diffs < 0).sum(), lower > higher
    return ["not_reproduced", "partially_reproduced", "reproduced"][int(first) + int(second)], {"pairs": len(diffs), "pure more": int((diffs > 0).sum()), "fewer": int((diffs < 0).sum()),
            "mean difference": round(float(diffs.mean()), 1), "paired p": f"{stats.ttest_1samp(diffs, 0).pvalue:.1g}", "pure threshold lower": int(lower), "higher": int(higher)}


judge("fig2c-pure-more-aps", test)
outcome, numbers = test(drop_flat=True, **READINGS[0])
print("\nVariant without sessions showing sustained depolarization:", outcome, numbers)
#%% claim:fig3c-sustained-firing-2s
long = [s for s in sessions if s["ds"] == "001030"]
print("Solution in the files:", {s["solution"] for s in long}, "; species:", {s["species"] for s in long}, "; frames:", sorted({s["shape"][0] for s in long}), f"= up to {7000 / 3134.8 * 1000:.0f} ms")


def bleaching(reading):
    """F2. Each trace minus the neuron's own session at the highest field without APs, or, without one,
    minus a line through the frames before and after the stimulus (a deviation of the criterion)."""
    raw = M.Features(long, **{k: v for k, v in reading.items() if k in ("mask", "base", "rule")}).rows
    silent = {}
    for r in raw:
        if r["n"] == 0 and (r["cell"][1] not in silent or r["field"] > silent[r["cell"][1]]["field"]):
            silent[r["cell"][1]] = r

    def correct(s, y):
        on, off = s["on"], s["on"] + int(2 * s["rate"])
        if s["cell"] in silent:
            z = silent[s["cell"]]["y"]
            n = min(len(y), len(z))
            return y[:n] - z[:n]
        rest = np.r_[1:on, min(len(y), off + int(0.05 * s["rate"])):len(y)]
        return y - np.polyval(np.polyfit(rest, y[rest], 1 if rest[-1] > on else 0), np.arange(len(y)))
    return correct, silent


def test(detail=False, **reading):
    correct, silent = bleaching(reading)
    f = M.Features(long, correct=correct, **reading)
    passed, partial, lines = [], [], []
    for (c,), g in by(f.rows, "cell").items():
        g = sorted(g, key=lambda r: r["field"])
        whole = []
        for r in g:
            bins = [(a, a + 250) for a in range(250, 2000, 250) if a + 250 <= (r["off"] - r["on"]) * 1000 / r["s"]["rate"] + 1]
            whole.append(all(((r["t"] >= a) & (r["t"] < b)).any() for a, b in bins))
        n = [r["n"] for r in g]
        rises = int(np.argmax(n)) > 0
        last = g[-1]
        after = last["y"][last["on"] + int(0.25 * last["s"]["rate"]):last["off"]].mean()
        base = 0 if reading.get("plateau") == "a" or last["post"] is None else last["post"]
        block = not (last["t"] >= 250).any() and after > last["sd"] + base
        passed.append(any(whole) and rises and block)
        partial.append(any(whole) and rises)
        lines.append(f"  {c[1]}: fields {[r['field'] for r in g]}, APs {n}, fires in every bin {whole}, highest field: {int((last['t'] >= 250).sum())} APs after the ramp, mean dF {after:.1f} (SD {last['sd']:.1f}, after the stimulus {base:.1f}); bleaching from {'its session at %.0f V/cm' % silent[c[1]]['field'] if c[1] in silent else 'a line'}")
    if detail:
        print("\n".join(lines))
    return ("reproduced" if most(passed) else "partially_reproduced" if most(partial) else "not_reproduced"), {"neurons": len(passed), "all three parts": sum(passed), "parts (i) and (ii)": sum(partial)}


judge("fig3c-sustained-firing-2s", test, plateau=True)
test(detail=True, plateau="b", **READINGS[0])
correct, _ = bleaching(READINGS[0])
rows = [r for r in M.Features(long, correct=correct, **READINGS[0]).rows]
fig, axes = plt.subplots(1, 4, figsize=(13, 4))
for ax, (c, g) in zip(axes, by(rows, "cell").items()):
    for k, r in enumerate(sorted(g, key=lambda r: r["field"])):
        t = (np.arange(len(r["y"])) - r["on"]) * 1000 / r["s"]["rate"]
        ax.plot(t, r["y"] + 25 * k, color=BLUE, lw=0.4)
        ax.text(-60, 25 * k, f"{r['field']:.0f}", ha="right", va="center", fontsize=8)
    ax.axvspan(0, 2000, color="#efefef", zorder=0)
    ax.set(title=f"neuron {c[0][1]}", xlabel="ms from onset", yticks=[])
    ax.spines["left"].set_visible(False)
axes[0].set_ylabel("field, V/cm (peak)", labelpad=25)
plt.tight_layout()
plt.show()
#%% claim:figs1-eight-neurons
names = M.group(di8, lambda s: s["subject"])
for n, g in names.items():
    v = [s["volts"] for s in g]
    print(f"{n}: {len(g)} sessions, {g[0]['start'][:19]} to {g[-1]['start'][11:19]}, volts in order {v}; fields only rise: {all(b >= a for a, b in zip(v, v[1:]))}")
print("Neurons recorded with Di-8-ANEPPS:", len(names), "(expected 8)")
RESULTS["figs1-eight-neurons"] = dict(outcome="reproduced" if len(names) == 8 else "not_reproduced")
#%% claim:figs1-aps-as-emission-decrease
def test(**reading):
    up = features("di8", **reading)
    raw = M.Features(di8, sign=1, dye_level={c: up.dye_level.get(c) for c in up.dye_level} or None, **reading)
    a, b = ({c[0][1]: sum(r["n"] for r in g) for c, g in by(f.rows, "cell").items()} for f in (up, raw))
    ok = [a[c] > b.get(c, 0) for c in a if a[c] or b.get(c, 0)]
    return ("reproduced" if ok and all(ok) else "not_reproduced"), {"APs as decreases": a, "APs as increases": b}


DI8 = VARIANTS[:2] + [VARIANTS[3]]            # mask (b) of O1 is empty in all but one Di-8-ANEPPS session
judge("figs1-aps-as-emission-decrease", test, variants=DI8)
fixed = {c: 5.0 for c in {s["cell"] for s in di8}}
print("\nVariant, a rise of 5% dF: decreases", {c[0][1]: sum(r["n"] for r in g) for c, g in by(M.Features(di8, dye_level=fixed).rows, "cell").items()},
      "increases", {c[0][1]: sum(r["n"] for r in g) for c, g in by(M.Features(di8, sign=1, dye_level=fixed).rows, "cell").items()})
print("AP level by reading (b), half the median height of first APs, % dF:", {c: round(v, 2) for c, v in features("di8", **READINGS[0]).dye_level.items()})
#%% claim:figs1-near-threshold-delayed-aps
def near(rows):
    out = {}
    for (c,), g in by(rows, "cell").items():
        low = M.threshold(g, 1, False)
        if low is None:
            continue
        at = [r for r in g if r["field"] == low]
        above = [r["latency"] for r in g if r["field"] > low and r["n"]]
        out[c[1]] = dict(field=low, n=float(np.median([r["n"] for r in at])), latency=float(np.nanmedian([r["latency"] for r in at])), above=float(np.median(above)) if above else np.nan)
    return out


def test(**reading):
    t = near(features("di8", **reading).rows)
    ok = [1 <= v["n"] <= 3 and v["latency"] > v["above"] for v in t.values()]
    return ("reproduced" if most(ok) else "not_reproduced"), {"neurons": frac(ok), **{c: f"{v['field']:.0f} V/cm, {v['n']:g} AP at {v['latency']:.0f} ms (above: {v['above']:.0f})" for c, v in t.items()}}


judge("figs1-near-threshold-delayed-aps", test, variants=DI8)
#%% claim:figs1-stronger-field-shorter-delay-sustained-firing
def test(**reading):
    g = by(features("di8", **reading).rows, "cell")
    rho = {c[0][1]: M.spearman([r["field"] for r in v if r["n"]], [r["latency"] for r in v if r["n"]]) for c, v in g.items() if len({r["field"] for r in v if r["n"]}) >= 3}
    firing = {c[0][1]: any(r["sustained"] for r in v) for c, v in g.items()}
    ok = most([x < 0 for x in rho.values()]) and most(list(firing.values()))
    return ("reproduced" if ok else "not_reproduced"), {"latency-field Spearman": {c: round(x, 2) for c, x in rho.items()}, "sustained firing": firing}


judge("figs1-stronger-field-shorter-delay-sustained-firing", test, variants=DI8)
#%% claim:figs1-culminates-in-sustained-depolarization
def culminates(g):
    high = max(r["field"] for r in g)
    at = [r for r in g if r["field"] == high]
    lower = max([r["n"] for r in g if r["field"] < high], default=0)
    return bool(np.mean([r["flat"] for r in at]) >= 0.5 and lower > np.median([r["n"] for r in at]))


def test(**reading):
    g = {c[0][1]: v for c, v in by(features("di8", **reading).rows, "cell").items()}
    hit = {c: culminates(v) for c, v in g.items()}
    return ("reproduced" if most(list(hit.values())) else "partially_reproduced" if any(hit.values()) else "not_reproduced"), {"at the highest field": hit}


judge("figs1-culminates-in-sustained-depolarization", test, plateau=True, variants=[dict(r, plateau="b") for r in DI8])
print("\nPer session: field V/cm, APs, mean dF of the last 100 ms, of the last 40 ms after the stimulus, SD before it, sustained depolarization")
for c, g in by(features("di8", plateau="b", **READINGS[0]).rows, "cell").items():
    print(" ", c[0][1], [(r["field"], r["n"], round(r["late"], 1), round(r["post"], 1), round(r["sd"], 1), "S" if r["flat"] else "") for r in sorted(g, key=lambda r: r["field"])])
#%% claim:figs1-noisier-than-fluovolt
def quality(rows):
    snr, sd = [], []
    for g in by(rows, "cell").values():
        sd.append(np.median([r["sd"] for r in g]))
        aps = [r["aps"][:, 1] for r in g if r["n"]]
        if aps:
            snr.append(np.median(np.concatenate(aps)) / sd[-1])
    return np.array(snr), np.array(sd)


def test(**reading):
    a, sa = quality(features("di8", **reading).rows)
    b, sb = quality([r for r in features("sine", **reading).rows if r["carrier"] == 2000 and r["mod"] == 0])
    one, two = np.median(a) < np.median(b), np.median(sa) > np.median(sb)
    return ("reproduced" if one else "not_reproduced"), {"height/SD Di-8": round(float(np.median(a)), 1), "FluoVolt": round(float(np.median(b)), 1), "p": f"{p_unpaired(a, b):.2g}",
            "SD % Di-8": round(float(np.median(sa)), 2), "FluoVolt ": round(float(np.median(sb)), 2), "p ": f"{p_unpaired(sa, sb):.2g}", "n": f"{len(a)}, {len(b)}", "outcome by the SD (b)": "reproduced" if two else "not_reproduced"}


judge("figs1-noisier-than-fluovolt", test, variants=DI8)
#%% claim:figs1-effects-same-as-fluovolt
three = ["figs1-near-threshold-delayed-aps", "figs1-stronger-field-shorter-delay-sustained-firing", "figs1-culminates-in-sustained-depolarization"]
done = [RESULTS[c]["outcome"] == "reproduced" for c in three]
print({c: RESULTS[c]["outcome"] for c in three})
outcome = "reproduced" if all(done) else "partially_reproduced" if any(done) else "not_reproduced"
RESULTS["figs1-effects-same-as-fluovolt"] = dict(outcome=outcome, all_readings_agree=all(RESULTS[c]["all_readings_agree"] for c in three), variants_agree=all(RESULTS[c]["variants_agree"] for c in three))
print("figs1-effects-same-as-fluovolt:", outcome)
a = np.array([v["field"] for v in near(features("di8", **READINGS[0]).rows).values()])
b = vals(loose, 2000.0, 0, 1)
fit = stats.ttest_ind(a, b)
ci = fit.confidence_interval()
print(f"Reported, not judged. 1-AP threshold: Di-8-ANEPPS {pm(a)}, FluoVolt {pm(b)} V/cm; difference {a.mean() - b.mean():+.1f}, 95% interval {ci.low:.1f} to {ci.high:.1f}, p = {fit.pvalue:.2g}")
#%% finding-vehicle-not-marked
import collections
names = M.group(control, lambda s: s["subject"])
kind = {n: "TTX" if any(s["ttx"] for s in g) else "vehicle" if change_time([dict(when=s["when"], s=s) for s in g]) else "no change of solution seen" for n, g in names.items()}
print("What the files say about the solution:", collections.Counter("with tetrodotoxin" if s["ttx"] else "without tetrodotoxin (vehicle control)" for s in control))
print("Text of a TTX session:", next(s["desc"] for s in control if s["ttx"]).split(". ")[2])
print("\nPauses between sessions (s) of the neurons without TTX; the change to vehicle is not marked and is read as the last pause over 150 s")
for n, g in names.items():
    if kind[n] != "TTX":
        print(f"  {n}: {kind[n]}, pauses {[int((b['when'] - a['when']).total_seconds()) for a, b in zip(g, g[1:])]}")
#%% claim:figs2-neurons-tested
count = collections.Counter(kind.values())
print("Neurons in 001271:", len(kind), dict(count))
print("Reading (a), TTX neurons:", count["TTX"], "; reading (b), TTX and vehicle:", count["TTX"] + count["vehicle"], "; vehicle neurons:", count["vehicle"])
RESULTS["figs2-neurons-tested"] = dict(outcome="reproduced" if count["TTX"] + count["vehicle"] >= 4 and count["vehicle"] >= 1 else "not_reproduced")
print(RESULTS["figs2-neurons-tested"]["outcome"])
#%% claim:figs2-before-firing-then-depolarization
def before_after(rows):
    out = {}
    for (c,), g in by(rows, "cell").items():
        t = change_time(g)
        out[c[1]] = [r for r in g if t is None or r["when"] < t], [r for r in g if t is not None and r["when"] >= t]
    return out


def test(**reading):
    g = before_after(features("control", **reading).rows)
    fires = [any(r["n"] for r in a) for a, _ in g.values()]
    ends = [culminates(a) for a, _ in g.values()]
    return ("reproduced" if all(fires) and most(ends) else "not_reproduced"), {"neurons with APs": frac(fires), "sustained depolarization at the highest field": frac(ends)}


judge("figs2-before-firing-then-depolarization", test, plateau=True)
print("\nPer neuron before the change, by field: (V/cm, APs, mean dF of the last 100 ms; S sustained depolarization)")
for n, (a, _) in before_after(features("control", **READINGS[0]).rows).items():
    print(f"  {n} ({kind[n]}):", [(r["field"], r["n"], round(r["late"], 1), "S" if r["flat"] else "") for r in sorted(a, key=lambda r: r["field"])])
#%% claim:figs2-depolarization-reversible
def reversal(rows):
    rows = [r for r in rows if r["flat_a"] and r["after"] is not None and r["mod"] == 0 and r["carrier"] >= 2000]
    return [r["after"] < r["late"] / 2 for r in rows], rows


def test(**reading):
    fig13 = features("sine", **reading).rows + M.Features(long, **reading).rows
    a, _ = reversal(fig13)
    b, _ = reversal([r for r in features("control", **reading).rows if not r["s"]["ttx"]])
    parts = {d: frac(reversal([r for r in fig13 if r["cell"][0] == d])[0]) for d in ("001030", "001032", "001033", "001035")}
    return ("reproduced" if a and np.mean(a) >= 0.9 else "not_reproduced"), {"Figures 1 and 3": f"{frac(a)} ({100 * np.mean(a):.0f}%)", **parts, "001271": f"{frac(b)} ({100 * np.mean(b):.0f}%)", "all": f"{100 * np.mean(a + b):.0f}%"}


judge("figs2-depolarization-reversible", test)
_, rows = reversal(features("sine", **READINGS[0]).rows + [r for r in features("control", **READINGS[0]).rows if not r["s"]["ttx"]])
half = []
for r in rows:
    z = np.convolve(r["y"][r["off"]:], np.ones(3) / 3, "valid")
    k = np.flatnonzero(z < r["late"] / 2)
    half.append((k[0] if len(k) else np.nan) * 1000 / r["s"]["rate"])
print("\nTime to half of the depolarization after the stimulus, ms: median %.1f, 90th percentile %.1f, never within the recording %d of %d" % (np.nanmedian(half), np.nanpercentile(half, 90), np.isnan(half).sum(), len(half)))
bad = [r for r in rows if r["after"] >= r["late"] / 2]
print("Sessions that fail: mean dF of the last 100 ms (%), median %.1f, against %.1f in those that pass" % (np.median([r["late"] for r in bad]) if bad else np.nan, np.median([r["late"] for r in rows if r not in bad])))
for low in (1, 2, 3):
    x = [r["after"] < r["late"] / 2 for r in rows if r["late"] > low]
    print(f"  Variant, only depolarizations over {low}%: {frac(x)} reverse")
#%% claim:figs2-ttx-abolishes-aps
def pairs(rows, which):
    """Per neuron and field tested before and after the change: the sessions on each side."""
    out = {}
    for n, (a, b) in before_after(rows).items():
        if kind[n] == which:
            for f in sorted({r["field"] for r in a} & {r["field"] for r in b}):
                out[n, f] = [r for r in a if r["field"] == f], [r for r in b if r["field"] == f]
    return out


def test(**reading):
    p = pairs(features("control", **reading).rows, "TTX")
    ok = {}
    for (n, f), (a, b) in p.items():
        if any(r["n"] for r in a):
            ok.setdefault(n, []).append(not any(r["n"] for r in b))
    good = [all(v) for v in ok.values()]
    return ("reproduced" if good and all(good) else "partially_reproduced" if most(good) else "not_reproduced"), {
        "TTX neurons without APs after": frac(good), "fields": frac([x for v in ok.values() for x in v]),
        "APs before": int(sum(r["n"] for a, _ in p.values() for r in a)), "APs after": int(sum(r["n"] for _, b in p.values() for r in b))}


judge("figs2-ttx-abolishes-aps", test, extra=[dict(mask="w", base="a", rule="5sd")])
print("\nAPs per pair (median of the sessions at that field), before -> after TTX:")
for n, g in M.group(pairs(features("control", **READINGS[0]).rows, "TTX").items(), lambda kv: kv[0][0]).items():
    print(" ", n, [f"{f:.0f} V/cm: {np.median([r['n'] for r in a]):g} -> {np.median([r['n'] for r in b]):g}" for (_, f), (a, b) in g])
#%% claim:figs2-ttx-blocks-sustained-depolarization
def test(**reading):
    p = pairs(features("control", **reading).rows, "TTX")
    ok = {}
    for (n, f), (a, b) in p.items():
        if any(r["flat"] for r in a):
            ok.setdefault(n, []).append(not any(r["flat"] for r in b))
    good = [all(v) for v in ok.values()]
    outcome = "blocked" if not good else "reproduced" if all(good) else "partially_reproduced" if most(good) else "not_reproduced"
    return outcome, {"TTX neurons with it before": len(good), "none after": sum(good), "fields": frac([x for v in ok.values() for x in v])}


judge("figs2-ttx-blocks-sustained-depolarization", test, plateau=True)
p = pairs(features("control", **READINGS[0]).rows, "TTX")
x, y = [], []
print("\nPairs with sustained depolarization before TTX: mean dF of the last 100 ms of the stimulus, before -> after")
for (n, f), (a, b) in p.items():
    if any(r["flat"] for r in a):
        x.append(np.mean([r["late"] for r in a]))
        y.append(np.mean([r["late"] for r in b]))
        print(f"  {n} {f:.0f} V/cm: {x[-1]:.2f} -> {y[-1]:.2f}; against the end of the recording {np.mean([r['late'] - r['post'] for r in a]):.2f} -> {np.mean([r['late'] - r['post'] for r in b]):.2f}; SD before the stimulus, after TTX {np.mean([r['sd'] for r in b]):.2f}")
print("Paired t test over the pairs: p = %.2g (n=%d)" % (stats.ttest_rel(x, y).pvalue, len(x)) if len(x) > 1 else "one pair")
#%% claim:figs2-vehicle-keeps-response
def test(detail=False, **reading):
    p = pairs(features("control", **reading).rows, "vehicle")
    fires, keeps, lines = [], [], []
    for n, g in M.group(p.items(), lambda kv: kv[0][0]).items():
        evoked = [(a, b) for _, (a, b) in g if any(r["n"] for r in a)]
        fires.append(any(any(r["n"] for r in b) for _, b in evoked))
        a, b = g[-1][1]
        if any(r["flat"] for r in a):
            keeps.append(any(r["flat"] for r in b))
        lines.append(f"  {n}: " + ", ".join(f"{f:.0f} V/cm {np.median([r['n'] for r in a]):g} -> {np.median([r['n'] for r in b]):g} APs, {np.nanmedian([r['rate2'] for r in a]):.0f} -> {np.nanmedian([r['rate2'] for r in b]):.0f} Hz" for (_, f), (a, b) in g)
                     + ("; sustained depolarization at the highest shared field " + ("kept" if keeps and any(r["flat"] for r in b) else "lost") if any(r["flat"] for r in a) else ""))
    if detail:
        print("\n".join(lines))
    ok = fires and all(fires) and all(keeps)
    return ("reproduced" if ok else "not_reproduced"), {"vehicle neurons": len(fires), "still fire": frac(fires), "sustained depolarization kept": frac(keeps)}


judge("figs2-vehicle-keeps-response", test, plateau=True)
print("\nPer pair, before -> after the change, adopted reading:")
test(detail=True, **READINGS[0]);
#%% blocked-solution
nacl = {s["ds"]: collections.Counter(q["solution"] for q in sessions if q["ds"] == s["ds"]) for s in sessions}
print("Solution named in the files, by dataset:", {k: dict(v) for k, v in nacl.items()})
print("Sessions of 250 ms in NaGlu:", sum(s["solution"] == "NaGlu" and s["stim_ms"] == 250 for s in sessions))
print("Pure carriers of 2 to 20 kHz in the 250-ms sessions, with neurons:", {f / 1000: len({s["cell"] for s in sine if s["carrier"] == f and s["mod"] == 0}) for f in sorted({s["carrier"] for s in sine if 2000 <= s["carrier"] <= 20000})})
for name, f in (("63 V/cm", 63), ("81 V/cm", 81)):
    print(f"Neurons with a pure 2-kHz, 250-ms session at {name} in NaCl:", len({s["cell"] for s in sine + control if s["carrier"] == 2000 and s["mod"] == 0 and abs(s["field"] - f) < 0.5}), "; in NaGlu: 0")
c = 4.18
print("\nAdiabatic rise (C) for (63 V/cm, 16.4 mS/cm), (63, 8.4), (81, 16.4), paper 2.5, 1.24, 4.1:")
for name, k in (("peak", 1), ("RMS", 0.5), ("mean rectified, 2/pi", 2 / np.pi)):
    print(f"  E^2 from the {name}:", [round(g / 1000 * e * e * k * 0.25 / c, 2) for e, g in ((63, 16.4), (63, 8.4), (81, 16.4))])
one = vals(loose, 2000.0, 0, 1).mean()
print(f"\nNaCl mean 1-AP threshold at 2 kHz x 2/16.4: {one * 2 / 16.4:.1f} V/cm (every neuron), {vals(main, 2000.0, 0, 1).mean() * 2 / 16.4:.1f} (bracketed); the paper gives about 7")
E
cat > /tmp/claude-1001/nb/dev.py <<'E'
import sys,re,pickle,time,traceback; sys.path.insert(0,"entries/semenov-2025")
import matplotlib; matplotlib.use("Agg")
import membrane as M, matplotlib.pyplot as plt
M.load_fast=lambda *a,**k: pickle.load(open("/tmp/claude-1001/fast.pkl","rb"))
def cells(p): 
    t=open(p).read(); x=re.split(r"^#%% (.*)\n",t,flags=re.M)[1:]; return list(zip(x[::2],x[1::2]))
only=sys.argv[2:]; g={"__name__":"nb"}; k=[0]
def show(): k[0]+=1; plt.savefig(f"/tmp/claude-1001/nb/f{k[0]}.png"); plt.close("all")
plt.show=show
if __name__=="__main__":
    for name,src in cells(sys.argv[1]):
        t=time.time(); print("\n########",name)
        try: exec(compile(src,name,"exec"),g)
        except Exception: traceback.print_exc()
        if time.time()-t>5: print("   [%.0f s]"%(time.time()-t))
E
cd /tmp/claude-1001/nb; time ../v/bin/python dev.py fast.py > out.txt 2>&1; wc out.txt; grep -n "Traceback\|Error" out.txt; head -c 24000 out.txt
```

```
real	0m12.575s
user	0m12.992s
sys	0m0.174s
  666  9021 63854 out.txt
116:  23:45:50 14_1 20kHz_sine_stimulation_9V 0.99Traceback (most recent call last):
123:TypeError: list indices must be integers or slices, not numpy.bool
124:Traceback (most recent call last):
131:TypeError: list indices must be integers or slices, not numpy.bool
540:  17_20240801 (no change of solution seen): [(72.0, 4, -0.1, ''), (81.0, 6, -0.0, ''), (90.0, 8, 0.6, ''), (99.0, 11, 1.3, ''), (108.0, 12, 2.0, ''), (117.0, 9, 2.4, ''), (126.0, 4, 2.6, '')]Traceback (most recent call last):
545:ValueError: unsupported format character ')' (0x29) at index 49

######## setup
1182 fast-imaging sessions read in 0 s

######## sanity
        sessions  subjects                first                 last                   frames      hz  volts_min  volts_max            species          dye
ds                                                                                                                                                         
001030        17         4  2024-03-21T22:09:19  2024-03-21T22:44:02             [6000, 7000]  3134.8        1.0       2.30       Mus musculus     FluoVolt
001031        10         2  2024-02-22T18:18:47  2024-02-22T18:27:01                    [600]  3134.8        4.0       6.05       Mus musculus     FluoVolt
001032       178        14  2024-05-09T20:30:59  2024-05-09T23:46:28  [900, 1200, 1400, 1800]  3086.4        2.5      18.00  Rattus norvegicus     FluoVolt
[... 284 more lines not kept]
```

**Agent**

Nearly all cells run in 12 s. I'll fix the small bugs and read the rest.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python - <<'E'
s=open("fast.py").read()
s=s.replace("return len(flags) > 0 and np.mean(flags) > 0.5","return bool(len(flags) > 0 and np.mean(flags) > 0.5)")
s=s.replace('"reproduced"][max(hits)], out','"reproduced"][int(max(hits))], out')
s=s.replace('print("Paired t test over the pairs: p = %.2g (n=%d)" % (stats.ttest_rel(x, y).pvalue, len(x)) if len(x) > 1 else "one pair")','print(f"Paired t test over the pairs: p = {stats.ttest_rel(x, y).pvalue:.2g} (n={len(x)})" if len(x) > 1 else "one pair")')
s=s.replace('''print("Sessions that fail: mean dF of the last 100 ms (%), median %.1f, against %.1f in those that pass" % (np.median([r["late"] for r in bad]) if bad else np.nan, np.median([r["late"] for r in rows if r not in bad])))''','''print(f"Sessions that fail: median depolarization {np.median([r['late'] for r in bad]) if bad else np.nan:.1f}%, against {np.median([r['late'] for r in rows if not any(r is q for q in bad)]):.1f}% in those that pass")''')
s=s.replace('table.image.unique()','table.image.unique().tolist()')
s=s.replace('''    readings = [dict(r, plateau=p) for p in "ba" for r in READINGS] if plateau else READINGS
''','''    readings = [dict(r, plateau=p) for p in "ba" for r in READINGS] if plateau else READINGS
    variants = [dict(r, plateau="b") for r in variants] if plateau else variants
''')
s=s.replace(', variants=[dict(r, plateau="b") for r in DI8])',', variants=DI8)')
open("fast.py","w").write(s)
E
../v/bin/python dev.py fast.py > out.txt 2>&1; grep -n "Traceback\|Error" out.txt; sed -n '/claim:ap-amplitude/,/claim:fig1-pure/p;/claim:fig1-more/,/claim:fig1-exc/p' out.txt; sed -n '/claim:fig2d-modulated/,$p' out.txt | cut -c1-900
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/b9ngowcbw.txt

Preview (first 2KB):
######## claim:ap-amplitude-duration
        O1 O2 O3              outcome  peak %, every AP   to F0 ms, every   half ms, every  peak %, first AP   to F0 ms, first   half ms, first
reading  w  a  b partially_reproduced 10.0 ± 0.3 (n=60) 24.2 ± 2.0 (n=59) 5.2 ± 0.2 (n=60) 11.0 ± 0.4 (n=60) 28.0 ± 3.6 (n=59) 4.1 ± 0.2 (n=60)
reading  w  b  b partially_reproduced  9.9 ± 0.3 (n=59) 23.0 ± 2.3 (n=58) 5.2 ± 0.2 (n=59) 10.9 ± 0.4 (n=60) 25.4 ± 3.3 (n=59) 4.1 ± 0.2 (n=60)
reading  w  a  a partially_reproduced  9.6 ± 0.3 (n=60) 22.4 ± 1.9 (n=59) 5.4 ± 0.2 (n=60) 11.1 ± 0.4 (n=60) 24.8 ± 2.8 (n=59) 3.8 ± 0.1 (n=60)
reading  w  b  a partially_reproduced  9.5 ± 0.3 (n=60) 20.6 ± 1.8 (n=59) 5.2 ± 0.2 (n=60) 10.9 ± 0.4 (n=60) 22.8 ± 2.6 (n=59) 3.8 ± 0.1 (n=60)
variant  a  a  b partially_reproduced  9.7 ± 0.4 (n=59) 11.3 ± 0.9 (n=58) 4.4 ± 0.2 (n=59) 10.6 ± 0.4 (n=60) 10.3 ± 0.7 (n=59) 3.7 ± 0.1 (n=60)
variant  a  a  a partially_reproduced 10.7 ± 0.4 (n=60) 11.5 ± 0.7 (n=59) 4.1 ± 0.2 (n=60) 11.8 ± 0.5 (n=60) 11.2 ± 0.8 (n=59) 3.2 ± 0.1 (n=60)
variant  b  a  a       not_reproduced 15.0 ± 0.8 (n=30)  5.2 ± 0.6 (n=30) 2.0 ± 0.1 (n=30) 16.2 ± 1.0 (n=30)  5.1 ± 0.6 (n=30) 2.0 ± 0.1 (n=30)
variant  w  a b0 partially_reproduced  9.6 ± 0.3 (n=58) 15.6 ± 1.1 (n=58) 4.7 ± 0.2 (n=58) 10.8 ± 0.4 (n=60) 13.7 ± 1.5 (n=60) 3.7 ± 0.1 (n=60)

ap-amplitude-duration: partially_reproduced under the adopted reading; the 4 readings agree; not every variant agrees.

APs that return to F0 before the next AP or the end of the recording: 2373 of 3178
Sessions with one to three APs only: peak 10.5 ± 0.4 (n=56) %, to F0 44.6 ± 7.1 (n=55) ms, half height 4.9 ± 0.3 (n=56) ms
   001032 peak of every AP [] (n=0)
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python - <<'E'
s=open("fast.py").read()
s=s.replace('by([r for r in rows if r["n"]], "cell").items() if c[0] == d]))','by([r for r in rows if r["n"]], "cell").items() if c[0][0] == d]))')
open("fast.py","w").write(s)
p="entries/semenov-2025/membrane.py"; s=open(p).read()
s=s.replace('''        before = np.flatnonzero(z[int(ap[4]):p] <= 0)
''','''        foot = max(0.0, z[int(ap[4])]) + 0.1 * ap[2]
        before = np.flatnonzero(z[int(ap[4]):p] <= foot)
''')
s=s.replace('''    duration (ms) from the last frame at or below F0 (or the trough, if later) before the peak to the
    first return to F0 (NaN when the trace does not return before the next AP or the end)."""''','''    duration (ms) from the start of the rise to the first return to F0 (NaN when the trace does not
    return before the next AP or the end). The start of the rise is the last frame before the peak
    within a tenth of the rise of its foot, F0 or the trough if that is higher (standard choice)."""''')
open(p,"w").write(s)
E
../v/bin/python dev.py fast.py > out.txt 2>&1; grep -n "Traceback\|Error" out.txt; sed -n '/claim:ap-amplitude/,/claim:fig1-pure/p;/claim:fig1-more/,/claim:fig1-exc/p' out.txt; sed -n '/claim:fig2d-modulated/,/claim:figs1-eight/p' out.txt | cut -c1-700
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sleep 1; sed -n '/claim:figs1-eight/,/claim:figs2-before/p' out.txt | cut -c1-900
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sed -n '/claim:figs2-before/,$p' out.txt | cut -c1-700
```

```
######## claim:ap-amplitude-duration
        O1 O2 O3              outcome  peak %, every AP   to F0 ms, every   half ms, every  peak %, first AP   to F0 ms, first   half ms, first
reading  w  a  b partially_reproduced 10.0 ± 0.3 (n=60) 20.3 ± 1.9 (n=59) 5.2 ± 0.2 (n=60) 11.0 ± 0.4 (n=60) 23.1 ± 3.6 (n=59) 4.1 ± 0.2 (n=60)
reading  w  b  b partially_reproduced  9.9 ± 0.3 (n=59) 19.6 ± 2.3 (n=58) 5.2 ± 0.2 (n=59) 10.9 ± 0.4 (n=60) 21.2 ± 3.4 (n=59) 4.1 ± 0.2 (n=60)
reading  w  a  a partially_reproduced  9.6 ± 0.3 (n=60) 18.8 ± 1.8 (n=59) 5.4 ± 0.2 (n=60) 11.1 ± 0.4 (n=60) 20.0 ± 2.8 (n=59) 3.8 ± 0.1 (n=60)
reading  w  b  a partially_reproduced  9.5 ± 0.3 (n=60) 17.6 ± 1.7 (n=59) 5.2 ± 0.2 (n=60) 10.9 ± 0.4 (n=60) 18.8 ± 2.6 (n=59) 3.8 ± 0.1 (n=60)
variant  a  a  b partially_reproduced  9.7 ± 0.4 (n=59)  9.7 ± 0.8 (n=58) 4.4 ± 0.2 (n=59) 10.6 ± 0.4 (n=60)  8.9 ± 0.6 (n=59) 3.7 ± 0.1 (n=60)
variant  a  a  a partially_reproduced 10.7 ± 0.4 (n=60) 10.0 ± 0.6 (n=59) 4.1 ± 0.2 (n=60) 11.8 ± 0.5 (n=60)  9.6 ± 0.8 (n=59) 3.2 ± 0.1 (n=60)
variant  b  a  a       not_reproduced 15.0 ± 0.8 (n=30)  4.6 ± 0.4 (n=30) 2.0 ± 0.1 (n=30) 16.2 ± 1.0 (n=30)  4.6 ± 0.4 (n=30) 2.0 ± 0.1 (n=30)
variant  w  a b0 partially_reproduced  9.6 ± 0.3 (n=58) 13.4 ± 0.9 (n=58) 4.7 ± 0.2 (n=58) 10.8 ± 0.4 (n=60) 11.6 ± 1.4 (n=60) 3.7 ± 0.1 (n=60)

ap-amplitude-duration: partially_reproduced under the adopted reading; the 4 readings agree; not every variant agrees.

APs that return to F0 before the next AP or the end of the recording: 2373 of 3178
Sessions with one to three APs only: peak 10.5 ± 0.4 (n=56) %, to F0 38.8 ± 7.2 (n=55) ms, half height 4.9 ± 0.3 (n=56) ms
   001032 peak of every AP 12.5 ± 0.6 (n=15)
   001033 peak of every AP 9.4 ± 0.7 (n=10)
   001035 peak of every AP 10.1 ± 0.4 (n=15)
   001271 peak of every AP 8.2 ± 0.5 (n=20)

[... 131 more lines not kept]
```

```
######## claim:figs1-eight-neurons
2_20240806: 20 sessions, 2024-08-06T20:13:30 to 20:23:28, volts in order [4.0, 4.0, 3.0, 3.5, 4.0, 4.5, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.5, 5.5, 5.5, 6.0, 6.0, 6.0, 6.5, 6.5]; fields only rise: False
3_20240806: 29 sessions, 2024-08-06T20:28:12 to 20:38:37, volts in order [5.0, 3.0, 2.0, 2.5, 2.5, 2.5, 2.0, 2.0, 2.0, 3.0, 3.0, 3.0, 3.5, 3.5, 3.5, 4.0, 6.0, 8.0, 7.0, 7.5, 8.0, 9.0, 11.0, 12.0, 14.0, 3.0, 4.0, 4.0, 4.0]; fields only rise: False
4_20240806: 16 sessions, 2024-08-06T20:44:51 to 20:49:11, volts in order [3.0, 4.0, 5.0, 6.0, 5.5, 5.7, 5.7, 6.0, 6.0, 6.0, 6.5, 6.5, 6.5, 6.5, 6.5, 6.5]; fields only rise: False
Neurons recorded with Di-8-ANEPPS: 3 (expected 8)

######## claim:figs1-aps-as-emission-decrease
        O1 O2 O3    outcome                                          APs as decreases                                        APs as increases
reading  w  a  b reproduced   {'2_20240806': 116, '3_20240806': 86, '4_20240806': 63}   {'2_20240806': 61, '3_20240806': 14, '4_20240806': 3}
reading  w  b  b reproduced   {'2_20240806': 112, '3_20240806': 88, '4_20240806': 64}   {'2_20240806': 61, '3_20240806': 15, '4_20240806': 3}
reading  w  a  a reproduced    {'2_20240806': 42, '3_20240806': 96, '4_20240806': 56}     {'2_20240806': 0, '3_20240806': 0, '4_20240806': 0}
reading  w  b  a reproduced    {'2_20240806': 26, '3_20240806': 96, '4_20240806': 54}     {'2_20240806': 0, '3_20240806': 0, '4_20240806': 0}
variant  a  a  b reproduced  {'2_20240806': 42, '3_20240806': 125, '4_20240806': 104}  {'2_20240806': 25, '3_20240806': 45, '4_20240806': 58}
variant  a  a  a reproduced      {'2_20240806': 0, '3_20240806': 71, '4_20240806': 8}     {'2_20240806': 0, '3_20240806': 0, '4_20240806': 0}
variant  w  a b0 reproduced {'2_20240806': 290, '3_20240806': 140, '4_20240806': 163} {'2_20240806': 222, '3_20240806': 35, '4_20240806': 95}

figs1-aps-as-emission-decrease: reproduced under the adopted reading; the 4 readings agree; the variants a
[... 93 more lines not kept]
```

```
######## claim:figs2-before-firing-then-depolarization
        O1 O2 O3 O4        outcome neurons with APs sustained depolarization at the highest field
reading  w  a  b  b     reproduced            20/20                                         14/20
reading  w  b  b  b     reproduced            20/20                                         13/20
reading  w  a  a  b     reproduced            20/20                                         13/20
reading  w  b  a  b     reproduced            20/20                                         13/20
reading  w  a  b  a     reproduced            20/20                                         14/20
reading  w  b  b  a     reproduced            20/20                                         12/20
reading  w  a  a  a     reproduced            20/20                                         13/20
reading  w  b  a  a     reproduced            20/20                                         12/20
variant  a  a  b  b not_reproduced            20/20                                          7/20
variant  a  a  a  b not_reproduced            20/20                                          5/20
variant  b  a  a  b not_reproduced              8/8                                           0/8
variant  w  a b0  b     reproduced            20/20                                         11/20

figs2-before-firing-then-depolarization: reproduced under the adopted reading; the 8 readings agree; not every variant agrees.

Per neuron before the change, by field: (V/cm, APs, mean dF of the last 100 ms; S sustained depolarization)
  10_20240731 (TTX): [(54.0, 4, 0.5, ''), (54.0, 3, 0.0, ''), (63.0, 8, 1.4, ''), (63.0, 7, 1.1, ''), (72.0, 1, 1.6, 'S'), (72.0, 1, 2.1, 'S'), (72.0, 8, 2.2, ''), (81.0, 1, 2.3, 'S'), (81.0, 2, 2.7, 'S')]
  10_20240801 (TTX): [(36.0, 1, -0.6, ''), (45.0, 6, 0.1, ''), (54.0, 13, 1.1, ''), (63.0, 20, 2.5, ''), (72.0, 23, 2.9, ''), (72.0, 22, 3.1, ''), (81.0, 3, 2.7, 'S')]
[... 134 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author of a blind repeat reproduction attempt** in the reproduction registry (repo checked out at ` not a git repo for me; history removed). Follow `docs/protocol.md` (version **pilot-20**) exactly, Author steps 1 to 5, then run `python tools/entry.py handover entries/semenov-2025` (step 6). Paper key `semenov-2025`, doi:10.1016/j.xcrp.2025.102660, datasets DANDI 001048, 001271, 001272, 001273, 001274, 001030, 001031, 001032, 001033, 001034, 001035. Deliverables:
- new entry `entries/semenov-2025/` (entry.yaml, requirements.in, lock, notebook(s) without outputs, helper module, README.md)
- record `attempts/semenov-2025-06.yaml`
- lock/check/run with `python tools/entry.py lock|all entries/semenov-2025`, then handover
- final message = concise report: (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for paper's authors, questions asked of a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51756464139". Date 2026-12-25.

**Time:** started 08:38 UTC, hard stop 13:38 UTC; at **12:53 UTC stop analysing and finish** (record untested claims blocked, `too_large` where computation stopped them; write the record; run checks). Check `date -u` between steps (last seen 09:25ish UTC, now maybe ~09:45).

## 2. Constraints (verbatim where from the user) and conventions
- "Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone, as a first attempt does." "If you come across an earlier attempt's results by accident, say so in your report." (None seen so far. The claims file header mentions that earlier per-dataset files existed, nothing about results.)
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Use the DANDI API (docs/archives/dandi.md) and stream the NWB files; do not download them to disk. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do not verify your own work." "Do not commit or push: the workflow commits your changes."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Record ambiguities; never choose a claim's method silently; "Ask a reader only when you believe the claims file misreads the paper."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole".
- System/environment: run in the bash sandbox, never use `dangerouslyDisableSandbox` unless sandbox-caused failure; temp files in `$TMPDIR` (=/tmp/claude-1001); private user info must not go to outside services; use they/them for people; do not commit placeholders.
- Repeated system instruction in tool results: "make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands... run them at the same time in one tool call... make it finish in about a minute, unless you need a longer run"; don't overload the machine (4 CPUs, 16 GB), don't make results less reliable; before deleting things I didn't create, look and ask.
- Protocol points to respect: notebook order (Header; Data check cell(s) tagged `sanity`; one section per tested claim, quoting the claim, code cell tagged `claim:<id>`, ending with a markdown cell beginning `**Result: ...**`; then `## Summary` with table of all claims/outcomes, how analysis differs, what was found). Finding cells tagged `finding-<short-name>`, few lines, copy-runnable. If any outcome is not/partially reproduced, README and the notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Checker: no local paths, no literals with very many numbers, no embedded images, no unseeded RNG; every dataset in entry.yaml `related` must be named with its version in notebook or helper (helper `VERSIONS` does); notebooks committed without outputs; notebook under 60 min (ideally <10). Record schema: schema_version 3; per outcome claim/outcome/blocked_by/notes/notebook/output/measured/deviations/assumed (assumed requires deviations, and not with blocked)/seed_sensitive; findings with kind, about (needed for `other`, `selection_undocumented`), `datasets` (needed for data findings), `severity` (critical/major/minor), `notebook`+`output` (required for critical/major), `versions`/`fixed_in` only with one dataset. Every claim in the claims file needs one outcome. entry.yaml format as in entries/fouke-2025 (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers, related: `dandi:<id>/<version>` uses_data for each dataset, `doi:...` reproduces). See `attempts/fouke-2025-01.yaml` (or a recent one such as attempts/bouabid-2026-01.yaml with severity) for record format; `questions/<paper>.yaml` only if a reader is asked. `docs/protocol.md` says a figure needs ranges of plotted quantities stated.
- Chart palette (dataviz skill loaded): blue #257de0, orange #f47230, aqua #00b894, ink #191919, muted #8a8a8a, light surface; one axis only, legend for ≥2 series.

## 3. Pinned versions (latest published; paper cites none)
001030 0.240520.1924; 001031 0.240520.1924; 001032 0.240527.1432; 001033 0.240527.1432; 001034 0.240527.1431; 001035 0.240527.1432; 001048 0.250701.1624; 001271 0.250805.1352; 001272 0.250805.1358; 001273 0.250805.1356; 001274 0.250805.1401. (001030 to 001035 have one published version; 001271 to 001274 also have 0.250701.*.) DOI form `10.48324/dandi.<id>/<version>`. All `relation: primary`.

## 4. Files
- `entries/semenov-2025/membrane.py` (created by me; helper, essentially complete): `VERSIONS`, `assets`, `parse`, `soma_masks` (O1 a/b), `_small`, `load_fast(dandisets=SMALL, workers=12)` (~60 s for 1182 files), `true_cell` (relabels: later 13_1 sessions + first 14_1 = "13b_1"; first 5_1 session = "5b_1"), `dff(session, mask, base, sign)` (frame 0 left out), `find_aps` (rows: frame, height, rise, half width ms, duration-to-F0 ms; 1-ms mean detection, `literal` option), `Features` class, `group`, `threshold(rows,count,bracketed)`, `spearman`; strobe: `strobe_items`, `_movie` (flips backward files), `make_rois` (ROIs in circle radius 128 px of centre; reference region = ten brightest 12x12 tiles >24 px from cell with |RATIO-1|<1%), `_experiment`, `load_strobe(tasks, workers=4)`, `no_flash` (first acquired frame of dep b+hyp b < 0.7 median), `dark_level`, `optical(traces, region, scaled, sine, dark)`, `fit_kinetics(df, weighted, free)` → [dFmax, tau_c, amp, tau_d], `loess(y, span)`, `sine_field(n, mod, peak)`, `per_cycle`; constants STEP_US .05, ON 20, OFF 60, CYCLE 25, SINE_DAYS. Minor tidy possible: long docstring line in Features.
- `/tmp/claude-1001/nb/fast.py`: notebook source for the fast-imaging half, cells separated by `#%% name` (setup, sanity x3, finding-duplicate-dataset, finding-neuron-labels, finding-unlit-and-first-frames, finding-voltage-scale, setup2, figexample, claim:... cells, thresholds, finding-vehicle-not-marked, blocked-solution). Has `judge()`, `judge_thresholds()`, RESULTS dict.
- `/tmp/claude-1001/nb/dev.py`: dev runner (`cd /tmp/claude-1001/nb; ../v/bin/python dev.py fast.py > out.txt`, 12 s) that execs the cells with cached `/tmp/claude-1001/fast.pkl`; figures saved as nb/f*.png. `out.txt` holds the latest output.
- Caches for dev: `/tmp/claude-1001/fast.pkl`, `strobe_p.pkl` (22 pulse experiments of 001273), `strobe_s.pkl` (nine cells of 001274), `big.pkl`; regenerate with `ex.py`, `sb.py p|s` (~4 min both in parallel). Dev venv `/tmp/claude-1001/v` (python 3.12). Prototype strobe scripts: k.py, k4.py, sv.py (ratio image figure).
- Nothing not created by me has been changed.
- Not yet written: strobe claim cells, markdown text, notebook .ipynb builder, entry.yaml, requirements.in (h5py, matplotlib, numpy, pandas, remfile, requests, scipy, + whatever), README.md, attempts record, questions file (only if needed; none so far).

## 5. Data facts and checks run (all shown by outputs)
- 001034 is an exact copy (178/178 recordings, same pixels, start times, stimuli; subjects renamed _1→_3) of 001032: finding critical (one recording deposited as two; part 3's content missing). 001034 is skipped in analysis. No other duplicates among the fast sets.
- Images are 16x16 (paper 64x64), cropped so the soma fills the frame. O1 Otsu mask picks membrane strips/specks (median 36 px, min 1), eroded mask (b) empty in 594/911 sessions. Adopted ROI: whole stored frame "w" (the dataset's own soma ROI, "ROIs... stored in the dataset come before any reading"; paper "entire cell soma"); O1 a/b shown as variants.
- AP rule control: with frame "w", rules a and b on 1-ms mean give 0% false APs in 71 TTX/sham sessions and 0% pre-stimulus; literal single-frame (b) gives 35.2% and 30.5%; mask a gives 42%/58% with b. Adopted: O3(b) read on 1-ms (3-frame) running mean (assumption), literal "b0" as variant.
- Frame 0 of every fast movie is about 2.3 to 4.2x the emission (artefact), excluded from F0 (deviation). Dark sessions: 001035 12_4 20 kHz 10 V (F0 242), 001272 2_20240806 5 V (F0 962). Light off early: 001032 3_1 (1700 of 1800 frames).
- Neuron label errors in 001032: 13_1 (corr 0.50 between 23:27 and 23:34), 14_1 (0.47), 5_1 (0.42); 001035 12_4 corr 0.49 (gain/ROI change, F0 ~11,000).
- Timing check passed: strong 2 kHz first AP median 4.2 ms after stated onset (earliest 1.0), depolarization ends at 250 ms.
- Voltages: 001032 to 001035 say peak-to-peak; 001030 one polarity; 001271/001272 do not say. Printed fields of Figs S1/S2 match only peak-to-peak (18 V/cm per Vpp: 8/8 and 5/5; as one polarity 3/8 and 1/5). Field = Vpp/2 x 36. The files say real oscilloscope amplitude is smaller, with frequency-dependent calibration "reported separately" that is never given (finding, major, affects 20 vs 2 kHz ratio). Same "1V = 36 V/cm" text used with different volt definitions.
- 001030/001031: mouse C57BL/6 in files (paper: Sprague-Dawley rat), "subject" id per neuron+voltage (17 subjects = 4 neurons), electrode gap 140 um in files vs 120 paper, some 001030 recordings (6000 frames) end before the stimulus; 001031 600 frames (191 ms) of a 2-s stimulus; 001035 descriptions "C57BL/6 rat"; starting_time given as Unix epoch seconds.
- No 250-ms NaGlu sessions anywhere (NaGlu only in 001030, 001031). Only 3 of 8 Di-8-ANEPPS neurons (001272). 001048 HEK cells TIRF (Cal-520), not of this paper though related-resource names it. 001031 100-kHz pulses unused.
- 001271: 20 neurons, 6 TTX, about 12 to 13 vehicle, 1 to 2 with no change; vehicle before/after sessions carry the same text "without tetrodotoxin (vehicle control)" so the change is not marked (read as last pause >150 s); TTX session text says TTX "caused sustained depolarization", contradicting the dataset description and the paper (finding).
- Strobe 001273: 181 recordings, 160 frames, 512x512; 22 cell/direction/voltage sets, 17 cell x direction experiments (main; lowest voltage, drop 80 V of 0117 cells and 130 V of 6_20240119), 15 at 40 V nominal (=140 V/cm); paper 19. 0117 cells have no electrode position; no shape/orientation labels, no polarity, no ROIs. Backward files hold frames in reverse order (must be flipped). First acquired image has no laser flash in most recordings (dark level a stable 203 to 213 counts), always excluded; flash CV ~10 to 17%, scaled to reference. Pulse onset frame ~20, end ~60 verified on data. In 1273 measured amplitudes: 40 V nominal = 25 V.
- 001274: nine cells with both pulse and 100-Hz wave (2,3,4_20240522; 2 to 7_20240523) = C1 to C9; six of them (2 to 7_20240523) also have 154 Hz. 8,9_20240523 have no pulse; 1_20240522 no modulated; 20240824 cells (154 Hz only, mostly TTX, paper does not describe them) not loaded. Pulse volts 10 V (4_20240522 15 V), sine 7 Vpp (2_20240522 5 Vpp). Only one pulse recording per cell (two for 2_20240522), 3 to 5 sine repeats (Fig 5 says 12). TTX text again. C7/C8 not labelled; by behaviour 7_20240523 resembles C7 (ROI 2 sine about 90% smaller; pulse ROI2 vs ROI1 about 46% smaller), 6_20240523 resembles C8 (shape of Fig S3A).
- Envelope and phase: from the vector drawing in Fig S3C/D of the supplement PDF, peak per cycle fits |sin(pi f t)| not raised cosine, carrier starts at zero.
- Camera dark level is about half of 001274's emission: literal dF gives pulse mean ~14.5%/kV/cm (range 7.9 to 21.8), sine ~5.2, ratio 0.36; subtracting dark level gives pulse ~26 (15 to 40), sine ~9.7, close to paper's 28 and 11.8. Paper mentions no background subtraction, so main = literal, dark-subtracted = variant, question to paper's authors (`methods_unavailable`).
- Kinetics (17 experiments, scaled, ROI b, free amplitude): mean cathode charge/discharge 0.56/1.41, anode 1.03/1.34; medians 0.54/1.44, 0.70/1.34; fixed amplitude discharge 1.36/0.86; ROI a 0.63/1.35, 1.00/1.00; unscaled is unstable (means up to 5.7 from bound hits). Paper 0.70/0.91/0.65/0.80.

## 6. Fast-imaging claim outcomes so far (adopted reading; from out.txt)
- ap-amplitude-duration: partially_reproduced (peak every AP 10.0±0.3, first AP 11.0±0.4, n=60; to-F0 duration 24.2/28.0 ms; half-height 5.2/4.1 ms), readings agree
- fig1-pure-sine-excites-all: not_reproduced (2 kHz 28/29 = 97%; 20 kHz 15/17 = 88%; silent 7_2 to 288 and 10_4 to 324 V/cm); variants b mask and b0 reproduced
- fig1-onset-delay: not_reproduced (median 61.6 ms, IQR 36 to 126, n=43; 2 kHz 47 ms, 20 kHz 123 ms; latency falls 38/38; sustained firing 40/42)
- fig1-max-rate-ceiling: not_reproduced under b (median 39.1 Hz, 9/29 in range, slope 32/32, r2 0.97), O3(a) readings give reproduced (61.7) → assumed
- fig1-more-and-longer-aps: see out.txt
- fig1-excitation-block: partially_reproduced (3/7; O4(a) gives 4/7 reproduced) → assumed
- fig1-20khz-needs-twice-the-field: not_reproduced with O7(b) (2.07, 2.40, 3.19 (n=4,1), 2.97), O7(a) partially (2.27, 2.44, 2.62, 2.82) → assumed
- fig2d-5ap-above-1ap: not_reproduced with O7(b) (2 kHz pure 94 vs 93), O7(a) reproduced; strictly higher in 26/27, 10/11, 12/12, 2/2 neurons → assumed
- fig2d-modulated-thresholds-higher: partially_reproduced under the first reading; rest see out.txt
- threshold-2khz-unmodulated: means 93.6±13.7 (b, n=10), 75.5±6.0 (a, n=28); 5 AP 93.0/88.9 → expected not_reproduced; confirm in out.txt
- Remaining (fig2-modulated-locks-to-beats, fig2c, fig3c, figs1-*, figs2-*): computed, output in `/tmp/claude-1001/nb/out.txt`, not yet read.
- Planned blocks: fig3b-low-conductivity-halves-threshold and fig3-extrapolated-threshold `data_missing`; fig3-not-heating `other` (criterion's wording; no neuron at 63 V/cm in both solutions); fig4-orientation-time-constants, fig5-carrier-antiphasic, fig5-whole-cell-depolarization, fig5-sine-asymmetry-c7, figs3-sine-asymmetry-c8, fig5fg-no-migration `metadata_insufficient` (no labels for shape, C7/C8, 16 ROIs), with all-cell results shown; exception considered: if every possible candidate cell (the six with both rates) gives the same outcome for the two fig5 claims, the outcome could stand regardless of identity.

## 7. Errors and fixes
- Literal O3(b) fired on noise → 1-ms mean. Frame 0 artefact biased F0 → excluded. Unlit first strobe frame biased F0 by ~3% → excluded (kinetics then behaved). ROI in second neuron → circle of 128 px. Dim reference → brightest non-reacting tiles. no_flash rule too strict → <0.7 median. Notebook bugs fixed: np.bool index in ap-amplitude and `most()`, `%` formatting in figs2 cell, StringArray print, plateau for variants.
- Known remaining bug in fast.py claim:ap-amplitude-duration: the last loop prints "[] (n=0)" per dataset because `by(..., "cell")` keys are tuples `(cell,)`, so `c[0] == d` must be `c[0][0] == d`; check other loops for the same (e.g. iso is fine).
- The grid labels `[x:.1f]` for n=1 print as "[234.] (n=1)" (cosmetic).

## 8. All user messages
1. The task prompt (section 1 and 2 above contain its full requirements).
2. (System-role/tool-result reminders only otherwise; the last user-role message is this summary request.)

## 9. Pending Tasks / Next Steps
1. Read the rest of `out.txt` (from claim:fig1-more-and-longer-aps and claim:fig2d-modulated... onward); fix the per-dataset print bug; look at figures.
2. Write strobe cells (`strobe.py` in nb/): load (tasks as in sb.py: 001273 groups by cell, direction, volts with ≥7 recordings; 001274 nine cells), sanity (frame order, flash, dark level, timing), findings (backward order/unlit frames, missing labels, field/amplitude), claims fig4-polarized-poles-face-electrodes (field direction known only for those with electrode position; extremes on opposite sides of centroid along axis, >half), fig4-no-pole-difference, fig4-discharging-slower (at most partial, since parallel group can't be told apart), fig4-pooled-time-constants, fig4-full-charge-within-3us, fig4-orientation (blocked), fig5*, figs3 (blocked or as reasoned), fig6b (257 V/cm; reproduced if mean 25.5 to 30.5 and all ROIs 13.5 to 51.7), fig6c (p<0.0001 both ROIs in ≥8 of 9, all 1.35 to 31.2), fig6d (sine<pulse in 18 ROIs, 11.8±1.7, 42±4.2), threshold-depolarization-estimate (threshold x sine sensitivity/1000; 0.68±0.11, 6.8±1.1), over readings O8 (scaled/unscaled), O9 (a/b), O10, O11 (0.75/0.5/0.25), O12 (a/b), field variants (136/3.5 per V), dark-subtracted variant.
3. Build one notebook (e.g. `reproduce_semenov_2025.ipynb`) with header, claims table, markdown quoting claims, **Result:** cells backed by printed numbers, Summary; write entry.yaml, requirements.in, README.md.
4. `python tools/entry.py lock entries/semenov-2025`, then `all`; read executed copy in `executed/semenov-2025/`, confirm conclusions; write `attempts/semenov-2025-06.yaml` with all claims' outcomes, deviations, assumed flags, findings (duplicate dataset critical; neuron labels critical; uncalibrated amplitude major; volt definition; missing NaGlu sessions; 5 missing Di-8 neurons; vehicle not marked and TTX text contradiction; missing Fig 4/5/6 labels and ROIs; unlit/artefact frames; reversed backward frames; 001030 species and per-voltage subjects; truncated recordings; 001048 unrelated to the paper; paper-side `methods_unavailable` questions: AP detection, which threshold is 57.7, field/calibration, background subtraction, ROI size, and `paper_inconsistency` items listed in the claims header); rerun checks; `python tools/entry.py handover entries/semenov-2025`.
5. Final concise report.

## 10. Current Work
I had just rerun `dev.py fast.py` after bug fixes (no Tracebacks reported in the visible part) and was about to read the remaining outputs, then write the strobe half. This follows directly from the user's instruction to "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/semenov-2025` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd  wc claims/semenov-2025.yaml; sed -n 1,260p claims/semenov-2025.yaml
```

```
Fri Dec 25 09:31:50 UTC 2026
 1025 11804 72860 claims/semenov-2025.yaml
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
# 001271 to 001274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
# files used several ids for one finding, one of them was kept. The attempts, questions and
# transcripts made on those files were not read.
#
# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
#
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/semenov-2025/membrane.py; ls -la /tmp/claude-1001/nb /tmp/claude-1001/*.pkl /tmp/claude-1001/*.py
```

```
"""Loading and measures for Semenov et al. (2025), DANDI:001030 to 001035, 001048 and 001271 to 001274.

Where each parameter comes from. "F1 to F9" and "O1 to O12" are the items of the header of
claims/semenov-2025.yaml, which cite the paper. Anything else is marked in the docstrings as taken
from a passage of the paper, as an assumption, or as a standard choice.

Files are streamed: the small ones (under 4 MB) are fetched whole into memory, the strobe movies
(about 50 to 180 MB) are read by remfile and h5py, one per process, and reduced to a small image
and a few traces before the next is read. Nothing is written to disk.
"""
import datetime
import hashlib
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 260,620p claims/semenov-2025.yaml
```

```
depolarization, which could flatten and leave the membrane depolarized for the rest of the sine
    wave (an excitation block).
  source: Results, Stimulation by 2- and 20-kHz unmodulated sine waves; Figure 1
  quote: At the highest field strengths, multiple APs coalesced into low-amplitude oscillations on top
    of a continuous depolarization. These oscillations could flatten after several cycles, leaving
    the membrane depolarized for the rest of the sine wave
  datasets: ['001032', '001033', '001034', '001035']
  depends_on:
  - fig1-max-rate-ceiling
  criterion: F1 to F3, under the readings O1 to O4, unmodulated waves. The paper gives no fraction of
    neurons. Reproduced when more than half (a standard choice) of the neurons tested at a field above
    the one that gave their highest maximum firing rate show sustained depolarization (O4) at their
    highest field. Partially reproduced when some but not more than half do. The numbers are given per
    carrier.
- id: fig1-20khz-needs-twice-the-field
  statement: Responses to 20 kHz needed about 2-fold stronger fields than at 2 kHz; all excitation
    thresholds (1 and 5 APs, modulated and unmodulated) were about 2-fold higher.
  source: Results, Excitation thresholds are similar or lower for pure 2- and 20-kHz sine waves than
    those for modulated sine waves; Figure 2D
  quote: All thresholds at 20 kHz were about 2-fold higher than at 2 kHz ( p < 0.0001, two-tailed
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 620,1025p claims/semenov-2025.yaml
```

```
which would take seconds or longer to repair
  datasets: ['001030', '001032', '001033', '001034', '001035', '001271']
  depends_on:
  - fig1-excitation-block
  criterion: F1 to F3, under the readings O1 to O3, all FluoVolt sessions with sustained depolarization by
    O4 (a), as O4 (b) already assumes the reversal. "Immediately" has no number; the contrast is with
    seconds, and about 90 ms are recorded after the stimulus. Reproduced when, in at least 90% of these
    sessions, the mean dF from 50 ms after the end of the stimulus to the end of the recording is
    below half the mean dF of the last 100 ms of the stimulus. The window, the half and the 90% are
    standard choices. The decay time to half is given. The result per dataset is given, and the
    sessions of 001032 to 001035 and 001030 (Figures 1 and 3, which the sentence cites) decide if they
    differ from 001271.
- id: figs2-ttx-abolishes-aps
  statement: Tetrodotoxin (1 uM) abolished the APs evoked by unmodulated 250-ms, 2-kHz sine waves.
  source: Results, Tetrodotoxin blocks sustained depolarization; Figure S2 and legend
  quote: the inhibition of sodium channels with 1 μM tetrodotoxin not only abolished the APs
  datasets: ['001271']
  depends_on:
  - figs2-before-firing-then-depolarization
  criterion: F1 to F3, under the readings O1 to O3. Per TTX neuron, sessions at the same field before and
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cat /tmp/claude-1001/nb/fast.py
```

```
<persisted-output>
Output too large (52.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/bg4rfbivu.txt

Preview (first 2KB):
#%% setup
import time
import warnings
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import membrane as M

warnings.filterwarnings("ignore", category=RuntimeWarning)
warnings.filterwarnings("ignore", category=stats.ConstantInputWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 300, "display.max_colwidth", 90)
BLUE, ORANGE, AQUA, INK, MUTED = "#257de0", "#f47230", "#00b894", "#191919", "#8a8a8a"
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001; cat sb.py k4.py k5.py nb/dev.py
```

```
import sys,time,pickle,resource; sys.path.insert(0,"entries/semenov-2025")
import membrane as M
which=sys.argv[1]; t=time.time()
I=M.strobe_items(); print(len(I),time.time()-t)
if which=="p":
    g=M.group([m for m in I if m["ds"]=="001273"],lambda m:(m["cell"],m["direction"],m["volts"])); T=[(k,v,[]) for k,v in g.items() if len(v)>=7]
else:
    g=M.group([m for m in I if m["ds"]=="001274" and m["cell"].split("_")[1] in M.SINE_DAYS],lambda m:m["cell"])
    T=[(k,[m for m in v if m["kind"]=="pulse"],[m for m in v if m["mod"]]) for k,v in g.items()]; T=[t for t in T if t[1] and t[2]]
print(len(T),[t[0] for t in T]); E=M.load_strobe(T,2); print(time.time()-t); pickle.dump(E,open(f"strobe_{which}.pkl","wb"))
print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
import sys,pickle,warnings; sys.path.insert(0,"entries/semenov-2025")
warnings.simplefilter("ignore")
import membrane as M, numpy as np
from scipy import stats
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
use=[e for e in P if not(e["name"][1]=="not given" and e["name"][2]==80 or e["name"][2]==130)]
print("no flash",sum(M.no_flash(t) for e in P for t in e["traces"]),sum(len(e["traces"]) for e in P),"sine",sum(M.no_flash(t) for e in W for t in e["waves"]),sum(len(e["waves"]) for e in W))
for reg in("dep b","hyp b","cell"):
    for d in(0,1): y=np.nanmean([np.nanmean(M.optical(e["traces"],reg,dark=e["traces"] if d else None),0) for e in use],0); print(reg,d,np.round(np.nanmean(y.reshape(16,10),1),2))
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; grep -n "^#%%" fast.py; awk '/^#%% setup2/{p=1} /^#%% claim:fig1-onset/{p=0} p' fast.py
```

```
1:#%% setup
22:#%% sanity
33:#%% sanity
47:#%% sanity
72:#%% finding-duplicate-dataset
82:#%% finding-neuron-labels
104:#%% finding-unlit-and-first-frames
110:#%% finding-voltage-scale
120:#%% setup2
177:#%% figexample
196:#%% claim:ap-amplitude-duration
240:#%% claim:fig1-pure-sine-excites-all
254:#%% claim:fig1-onset-delay
284:#%% claim:fig1-max-rate-ceiling
327:#%% claim:fig1-more-and-longer-aps
349:#%% claim:fig1-excitation-block
371:#%% thresholds
422:#%% claim:fig1-20khz-needs-twice-the-field
439:#%% claim:fig2d-5ap-above-1ap
453:#%% claim:fig2d-modulated-thresholds-higher
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; awk '/^#%% sanity/{p=1} /^#%% setup2/{p=0} p' fast.py | cut -c1-260; sed -n '1,/claim:ap-amp/p' out.txt | cut -c1-400
```

```
#%% sanity
table = pd.DataFrame([{**{k: s[k] for k in ("ds", "neuron", "cell", "carrier", "mod", "volts", "field", "solution", "dye",
                                            "ttx", "sham", "rate", "species", "strain", "f0", "dark", "checksum", "start")},
                       "frames": s["shape"][0], "image": str(s["shape"][1:]), "start": s["start"][:19]} for s in sessions])
print(table.groupby("ds").agg(sessions=("neuron", "size"), subjects=("neuron", "nunique"), first=("start", "min"), last=("start", "max"),
      frames=("frames", lambda x: sorted(set(x))), hz=("rate", "first"), volts_min=("volts", "min"), volts_max=("volts", "max"),
      species=("species", "first"), dye=("dye", "first")).to_string())
print("\nImage size, all sessions:", table.image.unique().tolist(), "(the paper: 64 x 64 pixels after 4 x 4 binning)")
print("\nSessions by solution:\n", pd.crosstab(table.ds, table.solution).to_string())
print("\nSessions by stimulus (Hz, modulation Hz):\n", pd.crosstab([table.carrier, table["mod"]], table.ds).to_string())
print("\nF0 of the whole frame, counts: median %.0f, range %.0f to %.0f" % (table.f0.median(), table.f0.min(), table.f0.max()))
#%% sanity
# Timing of the stimulus. Strong unmodulated waves must act soon after the stated onset, and the
# depolarization must end 250 ms after it.
use = [s for s in sessions if s["ds"] in ("001032", "001033", "001035", "001271") and not s["ttx"] and not s["dark"]
       and s["carrier"] == 2000 and s["mod"] == 0 and s["volts"] >= 7]
F0 = M.Features(use)
lat = np.array([r["latency"] for r in F0.rows if r["n"]])
print(f"{len(lat)} sessions of 2 kHz at 7 Vpp or more: first AP 0 to {np.percentile(lat, 90):.1f} ms after the stated onset in 90%, "
      f"earliest {lat.min():.1f} ms, median {np.median(lat):.1f} ms")
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; awk '/^#%% thresholds/{p=1} /^#%% claim:fig2-mod/{p=0} p' fast.py | cut -c1-330;  sed -n '/claim:fig1-pure-sine/,/claim:fig1-more/p;/claim:fig1-exc/,/claim:fig2d-mod/p' out.txt | cut -c1-500
```

```
#%% thresholds
def thresholds(rows, bracketed):
    """{(carrier, mod, count): {neuron: threshold}} for the four stimuli of Figure 2D."""
    out = {}
    for (c, f, m), g in by([r for r in rows if r["carrier"] in KHZ and r["mod"] in (0, 20)], "cell", "carrier", "mod").items():
        for n in (1, 5):
            t = M.threshold(g, n, bracketed)
            if t is not None:
                out.setdefault((f, m, n), {})[c] = t
    return out


def judge_thresholds(claim, test):
    """As `judge`, over O2, O3 and O7: the first row has bracketed thresholds, (b), as best supported."""
    rows = []
    for kind, group in (("reading", READINGS), ("variant", VARIANTS)):
        for bracketed in (True, False):
            for r in group:
                outcome, numbers = test(thresholds(features("sine", **r).rows, bracketed))
                rows.append({"": kind, "O1": r["mask"], "O2": r["base"], "O3": r["rule"], "O7": "b" if bracketed else "a", "outcome": outcome, **numbers})
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; awk '/^#%% claim:figs2-depol/{p=1} /^#%% claim:figs2-ttx-ab/{p=0} p' fast.py; cat > /tmp/claude-1001/rev.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=pickle.load(open("/tmp/claude-1001/fast.pkl","rb"))
F=M.Features([s for s in S if s["ds"] in("001032","001033","001035")],"w","a","b","a")
R=[r for r in F.rows if r["flat_a"] and r["mod"]==0]
fig,ax=plt.subplots(4,4,figsize=(16,10)); ax=ax.ravel()
for a,r in zip(ax,R):
    late=r["late"]; print(r["cell"],r["s"]["session"],len(r["y"]),round(late,1),r["after"] and round(r["after"],1),r["n"],r["s"]["start"][11:19])
    a.plot((np.arange(len(r["y"]))-r["on"])/3.0864,r["y"],lw=.5); a.set_title(f"{r['cell']} {r['s']['session'][:28]} {late:.1f} {r['after']:.1f}",fontsize=7)
plt.savefig("/tmp/claude-1001/rev.png",dpi=60)
E
../v/bin/python /tmp/claude-1001/rev.py
```

```
#%% claim:figs2-depolarization-reversible
def reversal(rows):
    rows = [r for r in rows if r["flat_a"] and r["after"] is not None and r["mod"] == 0 and r["carrier"] >= 2000]
    return [r["after"] < r["late"] / 2 for r in rows], rows


def test(**reading):
    fig13 = features("sine", **reading).rows + M.Features(long, **reading).rows
    a, _ = reversal(fig13)
    b, _ = reversal([r for r in features("control", **reading).rows if not r["s"]["ttx"]])
    parts = {d: frac(reversal([r for r in fig13 if r["cell"][0] == d])[0]) for d in ("001030", "001032", "001033", "001035")}
    return ("reproduced" if a and np.mean(a) >= 0.9 else "not_reproduced"), {"Figures 1 and 3": f"{frac(a)} ({100 * np.mean(a):.0f}%)", **parts, "001271": f"{frac(b)} ({100 * np.mean(b):.0f}%)", "all": f"{100 * np.mean(a + b):.0f}%"}


judge("figs2-depolarization-reversible", test)
_, rows = reversal(features("sine", **READINGS[0]).rows + [r for r in features("control", **READINGS[0]).rows if not r["s"]["ttx"]])
half = []
for r in rows:
    z = np.convolve(r["y"][r["off"]:], np.ones(3) / 3, "valid")
    k = np.flatnonzero(z < r["late"] / 2)
[... 20 more lines not kept]
```

**Agent**

The fast-imaging half now runs without errors and its outcomes are settled. I'll check its figures next, then write the strobe-imaging half (Figures 4 to 6).

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/rev.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; ../v/bin/python -c "
from PIL import Image
ims=[Image.open(f'f{i}.png').convert('RGB') for i in range(1,7)]
print([i.size for i in ims])
W=1100; ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
for n,g in enumerate((ims[:3],ims[3:])):
    o=Image.new('RGB',(W,sum(i.height for i in g)),'white'); y=0
    for i in g: o.paste(i,(0,y)); y+=i.height
    o.save(f'c{n}.png')
"
```

```
[(960, 272), (1040, 520), (520, 272), (600, 272), (720, 224), (1040, 320)]
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/c0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/c1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; sed -i 's/title="Circles: every neuron; bars: mean of the bracketed ones (blue unmodulated, orange 20-Hz beats)"/title="Circles: every neuron; bars: mean of the bracketed ones"/' nb/fast.py
v/bin/python - <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
for e in P: print(e["name"],len(e["pulses"]),sum(m["backward"] for m in e["pulses"]),e["peaks"],np.round(e["centroid"]),{k:round(v,3) for k,v in e["extremes"].items()},e["cell_pixels"],{k:v for k,v in e["sizes"].items() if " b" in k}, e["pulses"][0]["start"][:10],e["pulses"][0]["shape"])
print(P[0]["pulses"][0]["desc"],"\n",P[0]["pulses"][0]["method"],"\n",P[0]["pulses"][0]["about"])
for e in P:
    if e["name"][1]=="not given": print(e["name"],e["pulses"][0]["desc"])
for e in W: print(e["name"],[m["volts"] for m in e["pulses"]],sorted({(m["mod"],m["volts"]) for m in e["sines"]}),[ (m["mod"],m["shape"][0]) for m in e["sines"]],e["pulses"][0]["direction"],{k:v for k,v in e["sizes"].items() if " b" in k})
print(W[0]["pulses"][0]["desc"],"\n\n",W[0]["sines"][0]["desc"],"\n\n",W[2]["pulses"][0]["desc"],"\n",W[0]["sines"][0]["method"])
E
```

```
('1_20240117', 'not given', 40.0) 7 4 {'dep': (208, 248), 'hyp': (274, 227)} [239. 217.] {'dep': 0.055, 'hyp': -0.088} 16794 {'dep b': 1012, 'hyp b': 2245} 2024-01-17 (160, 512, 512)
('1_20240117', 'not given', 80.0) 8 4 {'dep': (214, 248), 'hyp': (275, 236)} [244. 257.] {'dep': 0.073, 'hyp': -0.096} 32628 {'dep b': 1707, 'hyp b': 1157} 2024-01-17 (160, 512, 512)
('1_20240119', 'vertical', 40.0) 8 4 {'dep': (203, 252), 'hyp': (306, 280)} [250. 258.] {'dep': 0.15, 'hyp': -0.091} 17178 {'dep b': 1982, 'hyp b': 1260} 2024-01-19 (160, 512, 512)
('1_20240119', 'horizontal', 40.0) 8 4 {'dep': (227, 215), 'hyp': (237, 264)} [258. 260.] {'dep': 0.045, 'hyp': -0.036} 16473 {'dep b': 2312, 'hyp b': 1289} 2024-01-19 (160, 512, 512)
('1_20240311', 'vertical', 40.0) 8 4 {'dep': (272, 245), 'hyp': (228, 252)} [224. 218.] {'dep': 0.096, 'hyp': -0.14} 30589 {'dep b': 1133, 'hyp b': 1625} 2024-03-11 (160, 512, 512)
('2_20240117', 'not given', 40.0) 8 4 {'dep': (237, 238), 'hyp': (278, 243)} [344. 281.] {'dep': 0.079, 'hyp': -0.086} 39186 {'dep b': 1286, 'hyp b': 1002} 2024-01-17 (160, 512, 512)
('2_20240117', 'not given', 80.0) 8 4 {'dep': (239, 236), 'hyp': (279, 243)} [364. 308.] {'dep': 0.086, 'hyp': -0.134} 40117 {'dep b': 1267, 'hyp b': 951} 2024-01-17 (160, 512, 512)
('2_20240119', 'horizontal', 40.0) 8 4 {'dep': (263, 204), 'hyp': (245, 299)} [303. 198.] {'dep': 0.062, 'hyp': -0.058} 27152 {'dep b': 1869, 'hyp b': 1593} 2024-01-19 (160, 512, 512)
('2_20240119', 'vertical', 40.0) 8 4 {'dep': (231, 251), 'hyp': (289, 223)} [298. 222.] {'dep': 0.065, 'hyp': -0.041} 26462 {'dep b': 3346, 'hyp b': 1429} 2024-01-19 (160, 512, 512)
('2_20240311', 'vertical', 40.0) 8 4 {'dep': (292, 262), 'hyp': (252, 265)} [216. 281.] {'dep': 0.054, 'hyp': -0.07} 9733 {'dep b': 1009, 'hyp b': 827} 2024-03-11 (160, 512, 512)
('3_20240117', 'not given', 40.0) 8 4 {'dep': (228, 247), 'hyp': (282, 251)} [228. 199.] {'dep': 0.07, 'hyp': -0.097} 40764 {'dep b': 1945, 'hyp b': 1524} 2024-01-17 (160, 512, 5
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/nb/strobe.py <<'E'
#%% setup3
started = time.time()
items = M.strobe_items()
pulse_items = M.group([m for m in items if m["ds"] == "001273"], lambda m: (m["cell"], m["direction"], m["volts"]))
sine_items = M.group([m for m in items if m["ds"] == "001274" and m["cell"].split("_")[1] in M.SINE_DAYS], lambda m: m["cell"])
tasks = [(k, v, []) for k, v in pulse_items.items()]
tasks += [(k, [m for m in v if m["kind"] == "pulse"], [m for m in v if m["mod"]]) for k, v in sine_items.items()
          if any(m["kind"] == "pulse" for m in v) and any(m["mod"] for m in v)]
loaded = M.load_strobe(tasks)
every_set = [e for e in loaded if not e["sines"]]                    # 001273: cell, field direction, voltage
cells = [e for e in loaded if e["sines"]]                             # 001274: the cells with a pulse and a modulated wave
lowest = {}
for e in every_set:
    c, d, v = e["name"]
    lowest[c, d] = min(v, lowest.get((c, d), np.inf))
experiments = [e for e in every_set if lowest[e["name"][:2]] == e["name"][2]]      # one per cell and field direction
print(f"{sum(len(e['traces']) + len(e['waves']) for e in loaded)} strobe recordings read in {time.time() - started:.0f} s")
#%% sanity
t = pd.DataFrame([dict(ds=m["ds"], cell=m["cell"], day=m["start"][:10], kind=m["kind"] + (f" {m['mod']} Hz" if m["mod"] else ""), volts=m["volts"],
                       direction=m["direction"], backward=m["backward"], ttx=m["ttx"], frames=m["shape"][0], size=str(m["shape"][1:])) for m in items])
print(t.groupby(["ds", "day", "kind", "volts", "ttx"]).agg(cells=("cell", "nunique"), recordings=("cell", "size"), backward=("backward", "sum"), frames=("frames", "first"), size=("size", "first")).to_string())
print("\n001273: sets of cell, direction and voltage:", len(every_set), "; cells:", len({e["name"][0] for e in every_set}), "; cell and direction:", len(experiments), "(the paper: 19 experiments)")
print("Field direction in these:", pd.Series([e["name"][1] for e in experiments]).value_counts().to_dict(), "; volts:", pd.Series([e["name"][2] for e in experiments]).value_counts().to_dict(),
      "; recordings each:", sorted({len(e["traces"]) for e in experiments}))
print("001274: cells with a pulse and a modulated wave:", [e["name"] for e in cells])
print("  of these with waves at both 100 and 154 Hz:", [e["name"] for e in cells if len({m["mod"] for m in e["sines"]}) == 2])
#%% sanity
# Onset and end of the pulse, and the laser flash.
fig, axes = plt.subplots(1, 3, figsize=(13, 3.2))
ticks = np.arange(160) * M.STEP_US - 1
for ax, (name, group) in zip(axes, (("001273, 17 experiments", experiments), ("001274, nine cells", cells))):
    for side, color in (("dep", ORANGE), ("hyp", BLUE)):
        y = np.nanmean([np.nanmean(M.optical(e["traces"], side + " b"), 0) for e in group], 0)
        ax.plot(ticks, y, ".-", ms=3, lw=0.8, color=color, label="cathode side" if side == "dep" else "anode side")
        half = np.interp(0.5, (y[15:41] / y[50:60].mean()), ticks[15:41]) if side == "dep" else None
        last = y[50:60].mean()
        print(f"{name}, {side}: mean dF before {np.nanmean(y[:20]):+.2f}, last 0.5 us of the pulse {last:+.2f}, last 1 us of the recording {np.nanmean(y[140:]):+.2f} %")
    ax.axvspan(0, 2, color="#efefef", zorder=0)
    ax.set(title=name, xlabel="us from pulse onset", ylabel="dF, %")
    ax.legend(fontsize=8)
e = next(x for x in experiments if x["name"][0] == "1_20240119")
f = [t["frame"] for t in e["traces"]]
for x in f:
    axes[2].plot(ticks, x, lw=0.6, color=MUTED)
axes[2].set(title="Mean of the whole image, 8 recordings of 1_20240119", xlabel="us from pulse onset", ylabel="counts")
plt.tight_layout()
plt.show()
cv = [np.nanstd(np.delete(t["reference"], t["first"])) / np.mean(np.delete(t["reference"], t["first"])) for e in loaded for t in e["traces"]]
print(f"SD of the reference region between images, over its mean: median {100 * np.median(cv):.0f}% (laser flash and noise)")
gap = [np.nanmean(M.optical([t for t, m in zip(e["traces"], e["pulses"]) if m["backward"] == b], "dep b"), axis=(0,)) for e in experiments for b in (False, True)]
print("Forward and backward recordings, mean dF on the cathode side in the last 0.5 us of the pulse: %.1f and %.1f %%; if the backward files were not reversed the response would fall at frames 100 to 140" % (
    np.mean([g[50:60].mean() for g in gap[::2]]), np.mean([g[50:60].mean() for g in gap[1::2]])))
#%% finding-first-image-without-flash
traces = [(e["name"], m["ds"], t) for e in loaded for m, t in zip(e["pulses"] + e["sines"], e["traces"] + e["waves"])]
for d in ("001273", "001274"):
    mine = [t for _, ds, t in traces if ds == d]
    dark = [t["dep b"][t["first"]] for t in mine if M.no_flash(t)]
    lit = [np.median(t["dep b"]) for t in mine]
    print(f"{d}: the first image acquired has no laser flash in {len(dark)} of {len(mine)} recordings; its level is {min(dark):.0f} to {max(dark):.0f} counts, "
          f"{100 * np.median(dark) / np.median(lit):.0f}% of the median emission of the same region ({np.median(lit):.0f})")
#%% figroi
fig, axes = plt.subplots(3, 9, figsize=(13, 4.9))
for ax, e in zip(axes.flat, experiments + cells):
    ax.imshow(np.clip(e["ratio"], 0.9, 1.1), cmap="RdBu_r", vmin=0.9, vmax=1.1)
    ax.contour(e["cell"], [0.5], colors=INK, linewidths=0.5)
    for s, c in (("dep b", ORANGE), ("hyp b", BLUE)):
        ax.contour(e["rois"][s], [0.5], colors=c, linewidths=1.2)
    ax.contour(e["rois"]["reference"], [0.5], colors=AQUA, linewidths=0.8)
    ax.set_title(" ".join(str(x) for x in e["name"][:2]).replace("not given", "?") if e["pulses"][0]["ds"] == "001273" else e["name"], fontsize=7)
    ax.axis("off")
axes.flat[-1].axis("off")
fig.suptitle("RATIO (0.9 blue to 1.1 red, clipped), cell outline (black), ROI (b) on each pole (orange, blue), reference region (green)", fontsize=9)
plt.tight_layout()
plt.show()
clip = [float(np.mean(np.abs(e["ratio"][e["cell"]] - 1) > 0.1)) for e in experiments + cells]
print(f"Cell pixels beyond the colour range: median {100 * np.median(clip):.1f}%, at most {100 * max(clip):.0f}% per image")
#%% claim:fig4-polarized-poles-face-electrodes
def poles(e, near=True):
    yy, xx = np.nonzero(e["cell"])
    keep = np.hypot(yy * 4 + 1.5 - 255.5, xx * 4 + 1.5 - 255.5) < 128 if near else np.ones(len(yy), bool)
    centre = np.array([yy[keep].mean(), xx[keep].mean()]) * 4 + 1.5
    return np.array(e["peaks"]["dep"]) - centre, np.array(e["peaks"]["hyp"]) - centre


rows = []
for e in experiments:
    axis = {"vertical": 0, "horizontal": 1}.get(e["name"][1])
    (d, h), (d2, h2) = poles(e), poles(e, near=False)
    line = np.degrees(np.arctan2(*np.abs(d - h)))                    # 90 = along the image's vertical
    far = ~np.isin(np.arange(1), 0)
    yy, xx = np.indices(e["ratio"].shape)
    away = e["cell"] & (np.hypot(yy * 4 - 255.5, xx * 4 - 255.5) > 110)
    rows.append(dict(cell=e["name"][0], field=e["name"][1], angle=round(float(line)), depolarized=np.round(d).tolist(), hyperpolarized=np.round(h).tolist(),
                     opposite=None if axis is None else bool(d[axis] * h[axis] < 0), whole_cell=None if axis is None else bool(d2[axis] * h2[axis] < 0),
                     dep_percent=round(100 * e["extremes"]["dep"], 1), hyp_percent=round(100 * e["extremes"]["hyp"], 1),
                     far_percent=round(100 * float(np.median(np.abs(e["ratio"][away] - 1))), 1) if away.sum() > 50 else None))
t = pd.DataFrame(rows)
print(t.to_string(index=False))
known = t[t.field != "not given"]
ok, ok2 = known.opposite.astype(bool), known.whole_cell.astype(bool)
print(f"\nExtremes on opposite sides of the centroid along the field: {ok.sum()} of {len(ok)} experiments whose direction is given; "
      f"of all {len(t)}, at least {ok.sum()} ({100 * ok.sum() / len(t):.0f}%)")
print(f"Variant, centroid over the whole outline, second neurons included: {ok2.sum()} of {len(ok2)}")
print("The four without a stated direction: angle of the line between the extremes", t[t.field == "not given"].angle.tolist(), "degrees (90 = vertical)")
print("Median change over the parts of the cell more than 110 pixels from the centre (neurites):", t.far_percent.median(), "%, at the extremes:", np.round(np.median(np.r_[t.dep_percent, -t.hyp_percent]), 1), "%")
RESULTS["fig4-polarized-poles-face-electrodes"] = dict(outcome="reproduced" if ok.sum() > len(t) / 2 else "not_reproduced")
print(RESULTS["fig4-polarized-poles-face-electrodes"])
#%% kinetics
FITS = [dict(scaled=s, roi=r, weighted=w, free=f) for s, r, w, f in product((True, False), "ba", (False, True), (True, False))]
TAUS = {}


def kinetics(scaled=True, roi="b", weighted=False, free=True, dark=False, group=None):
    """Fits per experiment and pole: array (experiment, pole [cathode, anode], [dFmax, tau charging, amplitude, tau discharging])."""
    key = (scaled, roi, weighted, free, dark, id(group))
    if key not in TAUS:
        TAUS[key] = np.array([[M.fit_kinetics(M.optical(e["traces"], f"{s} {roi}", scaled, dark=e["traces"] if dark and any(M.no_flash(t) for t in e["traces"]) else None), weighted, free)
                               for s in ("dep", "hyp")] for e in (group or experiments)])
    return TAUS[key]


def judge_fits(claim, test):
    rows = []
    for kind, group in (("reading", FITS), ("variant", [dict(dark=True)])):
        for r in group:
            outcome, numbers = test(kinetics(**r))
            rows.append({"": kind, "O8": "scaled" if r.get("scaled", True) else "unscaled", "O9": r.get("roi", "b"), "weights": "1/SEM2" if r.get("weighted") else "none",
                         "amplitude": "free" if r.get("free", True) else "fixed", "dark level": "subtracted" if r.get("dark") else "", "outcome": outcome, **numbers})
    t = pd.DataFrame(rows)
    print(t.to_string(index=False))
    x = t[t[""] == "reading"].outcome
    RESULTS[claim] = dict(outcome=x.iloc[0], all_readings_agree=x.nunique() == 1)
    print(f"\n{claim}: {x.iloc[0]} under the adopted reading; outcomes over the 16 readings: {x.value_counts().to_dict()}")


def ms(x, digits=2):
    x = x[np.isfinite(x)]
    return f"{x.mean():.{digits}f} ± {x.std(ddof=1) / np.sqrt(len(x)):.{digits}f}"


K = kinetics()
t = pd.DataFrame([dict(cell=e["name"][0], field=e["name"][1], volts=e["name"][2], **{f"{p} {n}": round(float(K[i, j, k]), 2) for j, p in enumerate(("cathode", "anode")) for k, n in enumerate(("dFmax", "tau up", "amp", "tau down"))})
                  for i, e in enumerate(experiments)])
print(t.to_string(index=False))
fig, axes = plt.subplots(1, 4, figsize=(13, 3))
for ax, i in zip(axes, (1, 2, 4, 9)):
    for j, (s, c) in enumerate((("dep", ORANGE), ("hyp", BLUE))):
        y = np.nanmean(M.optical(experiments[i]["traces"], s + " b"), 0)
        a, up, b, down = K[i, j]
        ax.plot(ticks, y, ".", ms=3, color=c)
        u, v = np.linspace(0, 2, 50), np.linspace(2, 7, 100)
        ax.plot(u, a * (1 - np.exp(-u / up)), color=INK, lw=1)
        ax.plot(v, b * np.exp(-(v - 2) / down), color=INK, lw=1)
    ax.set(title=" ".join(map(str, experiments[i]["name"][:2])), xlabel="us from pulse onset")
axes[0].set_ylabel("dF, %")
plt.tight_layout()
plt.show()
#%% claim:fig4-pooled-time-constants
PAPER = np.array([[0.70, 0.91], [0.65, 0.80]])
SEMS = np.array([[0.08, 0.08], [0.05, 0.07]])


def test(k):
    taus = k[:, :, [1, 3]]
    hit = (np.abs(np.nanmean(taus, 0) - PAPER) <= SEMS).sum()
    names = [f"{p} {n}" for p in ("cathode", "anode") for n in ("up", "down")]
    return ("reproduced" if hit == 4 else "partially_reproduced" if hit >= 2 else "not_reproduced"), {
        **dict(zip(names, [ms(taus[:, i, j]) for i, j in product(range(2), range(2))])), "within": f"{hit}/4",
        "medians": np.round(np.nanmedian(taus, 0).ravel(), 2).tolist(), "fits at 20 us": int((k[:, :, [1, 3]] > 19.9).sum())}


judge_fits("fig4-pooled-time-constants", test)
low = [i for i, e in enumerate(experiments) if e["name"][2] == 40]
print("Variant, only the experiments at 40 V (n=%d):" % len(low), test(K[low]))
#%% claim:fig4-no-pole-difference
def test(k):
    out, differs = {}, []
    for name, x in (("dFmax", np.abs(k[:, :, 0])), ("tau up", k[:, :, 1]), ("tau down", k[:, :, 3])):
        d = x[:, 0] - x[:, 1]
        d = d[np.isfinite(d)]
        p, q = stats.ttest_1samp(d, 0).pvalue, stats.ttest_ind(x[:, 0], x[:, 1], nan_policy="omit").pvalue
        half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
        differs.append(p < 0.05)
        out[name] = f"{d.mean():+.2f} [{d.mean() - half:+.2f}, {d.mean() + half:+.2f}] p={p:.2g} (unp. {q:.2g})"
    return ("not_reproduced" if any(differs) else "reproduced"), out


print("Cathode minus anode pole: mean difference, 95% interval, paired p, unpaired p")
judge_fits("fig4-no-pole-difference", test)
#%% claim:fig4-discharging-slower
def test(k):
    up, down = k[:, :, 1], k[:, :, 3]
    ok = np.isfinite(up + down)
    out, best = {}, []
    for name, u, d in (("both poles", up[ok], down[ok]), ("poles averaged", up.mean(1), down.mean(1)), ("cathode", up[:, 0], down[:, 0]), ("anode", up[:, 1], down[:, 1])):
        q = np.isfinite(u + d)
        p = stats.ttest_rel(d[q], u[q]).pvalue
        out[name] = f"{np.mean(d[q] - u[q]):+.2f} us, p={p:.2g}"
        if name != "poles averaged" and np.mean(d[q] - u[q]) > 0:
            best.append(p)
    out["larger in"] = f"{(down > up)[ok].sum()}/{ok.sum()}"
    # The elongated parallel group cannot be told apart, so "reproduced" is out of reach (criterion).
    return ("partially_reproduced" if best and min(best) < 0.05 else "not_reproduced"), out


judge_fits("fig4-discharging-slower", test)
#%% claim:fig4-full-charge-within-3us
def test(k):
    t95 = np.log(20) * k[:, :, 1]
    return ("reproduced" if np.nanmax(t95) < 3 else "not_reproduced"), {"longest, us": round(float(np.nanmax(t95)), 1), "below 3 us": f"{(t95 < 3).sum()}/{np.isfinite(t95).sum()}",
                                                                       "median, us": round(float(np.nanmedian(t95)), 1), "mean cathode": ms(t95[:, 0], 1), "mean anode": ms(t95[:, 1], 1)}


judge_fits("fig4-full-charge-within-3us", test)
print("Reading (b), the mean of the elongated parallel group, needs the labels and cannot be tested.")
#%% blocked-orientation
# What the labels would have to split: experiments in both directions on the same cell.
both = [c for c in {e["name"][0] for e in experiments} if sum(e["name"][0] == c for e in experiments) == 2]
rows = []
for c in sorted(both):
    i, j = [next(n for n, e in enumerate(experiments) if e["name"][:2] == (c, d)) for d in ("vertical", "horizontal")]
    rows.append(dict(cell=c, up_vertical=K[i, :, 1].mean(), up_horizontal=K[j, :, 1].mean(), down_vertical=K[i, :, 3].mean(), down_horizontal=K[j, :, 3].mean()))
print("Time constants (us, mean of the two poles) of the cells imaged in both field directions:")
print(pd.DataFrame(rows).round(2).to_string(index=False))
words = ("elongated", "parallel", "perpendicular", "random", "shape", "orientation", "C7", "C8", "ROI")
text = {d: " ".join(m["desc"] + m["method"] + m["about"] for m in items if m["ds"] == d) for d in ("001273", "001274")}
print("Words in the text of the files:", {d: {w: len(re.findall(rf"\b{w}\b", x)) for w in words} for d, x in text.items()})
#%% setup4
SIDES = (("ROI 1", "hyp"), ("ROI 2", "dep"))          # ROI 1 is the hyperpolarized one in Figure 5
_waves = {}


def dark_of(e, waves):
    have = lambda ts: any(M.no_flash(t) for t in ts)
    return waves if have(waves) else e["waves"] if have(e["waves"]) else e["traces"]


def wave(e, side, mod, scaled=True, roi="b", span=0.75, dark=False):
    """Mean dF over the repeats of one wave: (LOESS fit, dF minus the fit). The first image is left out."""
    key = (e["name"], side, mod, scaled, roi, span, dark)
    if key not in _waves:
        w = [t for t, m in zip(e["waves"], e["sines"]) if m["mod"] == mod]
        y = np.nanmean(M.optical(w, f"{side} {roi}", scaled, sine=True, dark=dark_of(e, w) if dark else None), 0)
        y[0] = y[1]
        fit = M.loess(y, span)
        _waves[key] = (fit, y - fit)
    return _waves[key]


def peak_field(e, mod, per_volt=M.V_PER_CM):
    return next(m["volts"] for m in e["sines"] if m["mod"] == mod) / 2 * per_volt


def sine_sensitivity(e, side, mod=100, form="a", per_volt=M.V_PER_CM, **reading):
    """F9 and O12: slope (percent per kV/cm) and p of the emission change on the field."""
    y = wave(e, side, mod, **reading)[1]
    field = M.sine_field(len(y), mod, peak_field(e, mod, per_volt)) / 1000
    if form == "b":
        y, field = M.per_cycle(y), M.per_cycle(field)
        line = stats.linregress(field, y)
    else:
        line = stats.linregress(field[1:], y[1:])
    return line.slope, line.pvalue


def pulse_sensitivity(e, side, scaled=True, roi="b", dark=False, same_field=False):
    """F9: mean dF from 1 to 2 us into the pulse, per kV/cm. 10 V is read as the paper's 257 V/cm."""
    y = np.nanmean(M.optical(e["traces"], f"{side} {roi}", scaled, dark=dark_of(e, e["traces"]) if dark else None), 0)
    volts = 10 if same_field else e["pulses"][0]["volts"]
    return np.nanmean(y[40:61]) / (0.257 * volts / 10)


print(pd.DataFrame([dict(cell=e["name"], pulse_volts=e["pulses"][0]["volts"], pulse_recordings=len(e["pulses"]), wave_volts_pp=e["sines"][0]["volts"],
                         repeats_100=sum(m["mod"] == 100 for m in e["sines"]), repeats_154=sum(m["mod"] == 154 for m in e["sines"]),
                         peak_field=peak_field(e, 100), roi1_pixels=e["sizes"]["hyp b"], roi2_pixels=e["sizes"]["dep b"]) for e in cells]).to_string(index=False))
#%% claim:fig6b-pulse-sensitivity
def judge_sens(claim, test, wave_too):
    rows = []
    base = [dict(scaled=s, roi=r) for s, r in product((True, False), "ba")]
    if wave_too:
        base = [dict(b, span=q, form=f) for f, q, b in product("ab", (0.75, 0.5, 0.25), base)]
    for kind, group in (("reading", base), ("variant", [dict(base[0], dark=True), dict(base[0], paper_field=True)])):
        for r in group:
            outcome, numbers = test(**r)
            rows.append({"": kind, "O8": "scaled" if r["scaled"] else "unscaled", "O9": r["roi"], **({"O11": r["span"], "O12": r["form"]} if wave_too else {}),
                         "variant": "dark level subtracted" if r.get("dark") else "paper's field" if r.get("paper_field") else "", "outcome": outcome, **numbers})
    t = pd.DataFrame(rows)
    print(t.to_string(index=False))
    x = t[t[""] == "reading"].outcome
    RESULTS[claim] = dict(outcome=x.iloc[0], all_readings_agree=x.nunique() == 1)
    print(f"\n{claim}: {x.iloc[0]} under the adopted reading; outcomes over the {len(x)} readings: {x.value_counts().to_dict()}")


def pulses(scaled=True, roi="b", dark=False, paper_field=False, **_):
    return np.array([[abs(pulse_sensitivity(e, s, scaled, roi, dark, paper_field)) for _, s in SIDES] for e in cells])


def sines(scaled=True, roi="b", span=0.75, form="a", dark=False, paper_field=False):
    """Slopes and p; a slope is positive when the two poles move as in the pulse or, if the wave starts with
    the other polarity in a cell, both the opposite way."""
    z = np.array([[sine_sensitivity(e, s, form=form, scaled=scaled, roi=roi, span=span, dark=dark, per_volt=136 / 3.5 if paper_field else M.V_PER_CM) for _, s in SIDES] for e in cells])
    return z[:, :, 0], z[:, :, 1]


def test(**r):
    x = pulses(**r)
    mean, inside = abs(x.mean() - 28) <= 2.5, (x >= 13.5).all() and (x <= 51.7).all()
    return ("reproduced" if mean and inside else "partially_reproduced" if mean else "not_reproduced"), {
        "mean": ms(x.ravel(), 1), "range": f"{x.min():.1f} to {x.max():.1f}", "ROIs in 13.5 to 51.7": f"{((x >= 13.5) & (x <= 51.7)).sum()}/18"}


judge_sens("fig6b-pulse-sensitivity", test, False)
#%% claim:fig6c-sine-sensitivity
def test(**r):
    b, p = sines(**r)
    good = (p < 1e-4).all(1).sum()
    size = np.abs(b)
    inside = (size >= 1.35).all() and (size <= 31.2).all()
    return ("reproduced" if good >= 8 and inside else "partially_reproduced" if good >= 8 else "not_reproduced"), {
        "cells, both p<0.0001": f"{good}/9", "range": f"{size.min():.1f} to {size.max():.1f}", "ROIs inside": f"{((size >= 1.35) & (size <= 31.2)).sum()}/18", "poles antiphasic": f"{(b[:, 0] * b[:, 1] < 0).sum()}/9"}


judge_sens("fig6c-sine-sensitivity", test, True)
b, p = sines()
x = pulses()
print(pd.DataFrame([dict(cell=e["name"], pulse_1=x[i, 0], pulse_2=x[i, 1], sine_1=b[i, 0], sine_2=b[i, 1], p_1=f"{p[i, 0]:.1g}", p_2=f"{p[i, 1]:.1g}") for i, e in enumerate(cells)]).round(1).to_string(index=False))
#%% claim:fig6d-sine-less-than-pulse
def test(**r):
    x, b = pulses(**r), np.abs(sines(**r)[0])
    smaller, ratio = (b < x).sum(), 100 * b.mean() / x.mean()
    a, c = abs(b.mean() - 11.8) <= 1.7, abs(ratio - 42) <= 4.2
    return ("reproduced" if smaller == 18 and a and c else "partially_reproduced" if smaller > 9 and b.mean() < x.mean() else "not_reproduced"), {
        "sine mean": ms(b.ravel(), 1), "pulse mean": round(x.mean(), 1), "sine/pulse %": round(ratio), "sine smaller in": f"{smaller}/18"}


judge_sens("fig6d-sine-less-than-pulse", test, True)
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
for ax, r, title in ((axes[0], {}, "as described in the paper"), (axes[1], dict(dark=True), "camera's dark level subtracted")):
    x, b = pulses(**r), np.abs(sines(**r)[0])
    for k, (name, c) in enumerate((("ROI 1 (anode side)", BLUE), ("ROI 2 (cathode side)", ORANGE))):
        ax.plot(x[:, k], b[:, k], "o", color=c, ms=6, label=name)
    ax.plot([0, 45], [0, 45], color=MUTED, lw=1)
    ax.plot([28], [11.8], "+", color=INK, ms=12, mew=2, label="mean in the paper")
    ax.set(title=title, xlabel="pulse, % per kV/cm", xlim=(0, 45), ylim=(0, 45))
    print(f"{title}: plotted pulse {x.min():.1f} to {x.max():.1f}, sine {b.min():.1f} to {b.max():.1f}; no point outside the axes")
axes[0].set_ylabel("sine wave, % per kV/cm")
axes[0].legend(fontsize=8)
plt.tight_layout()
plt.show()
#%% claim:threshold-depolarization-estimate
rows = []
for bracketed, (n, name), r in product((True, False), ((1, "1 AP"), (5, "5 AP")), (dict(), dict(form="b"), dict(roi="a"), dict(scaled=False), dict(dark=True))):
    v = vals(main if bracketed else loose, 2000.0, 0, n).mean()
    s = np.abs(sines(**r)[0]).mean()
    rows.append(dict(O7="b" if bracketed else "a", threshold=name, sine=str(r or "adopted"), V_per_cm=round(v, 1), percent_per_kV_cm=round(s, 1), percent=round(v * s / 1000, 2), mV=round(v * s / 100, 1), within=bool(abs(v * s / 1000 - 0.68) <= 0.11)))
t = pd.DataFrame(rows)
print(t.to_string(index=False))
RESULTS["threshold-depolarization-estimate"] = dict(outcome="reproduced" if t.within[(t.O7 == "b") & (t.sine == "adopted")].any() else "not_reproduced")
grid = np.array([v * np.abs(sines(scaled=s, roi=q, span=w, form=f)[0]).mean() / 1000 for s, q, w, f in product((True, False), "ba", (0.75, 0.5, 0.25), "ab") for v in (vals(main, 2000.0, 0, 1).mean(), vals(main, 2000.0, 0, 5).mean())])
print(f"Over all 24 readings of the sine sensitivity and both AP counts, bracketed thresholds: {grid.min():.2f} to {grid.max():.2f}%; within 0.57 to 0.79% in {((grid >= 0.57) & (grid <= 0.79)).sum()} of {len(grid)}")
print(RESULTS["threshold-depolarization-estimate"])
#%% blocked-c7-c8
# Cells C7 and C8 are not named in the files. The same measures for every cell with both waves.
rows = []
for e in [e for e in cells if len({m["mod"] for m in e["sines"]}) == 2]:
    row = dict(cell=e["name"])
    trace = {s: np.nanmean(M.optical(e["traces"], f"{s} b"), 0) for _, s in SIDES}
    size = {s: np.nanmean(np.abs(trace[s][40:61])) for _, s in SIDES}
    row["pulse 2 vs 1 %"] = round(100 * (size["dep"] / size["hyp"] - 1))
    for mod in (100, 154):
        one, two = wave(e, "hyp", mod), wave(e, "dep", mod)
        power = np.abs(np.fft.rfft(one[1]))
        f = np.fft.rfftfreq(len(one[1]), M.SINE_STEP_MS / 1000)
        top = f[np.argmax(np.where(f > 500, power, 0))]
        r, pr = stats.pearsonr(one[1], two[1])
        field = M.per_cycle(M.sine_field(len(one[1]), mod, peak_field(e, mod)))
        line = stats.linregress(field, M.per_cycle(one[1]))
        ok = abs(top - 2000) <= f[1] and r < 0 and pr < 0.05 and line.slope > 0 and line.pvalue < 0.05
        a, b2 = [abs(sine_sensitivity(e, s, mod)[0]) for s in ("hyp", "dep")]
        mid = len(one[0]) // 2
        repeats = [t for t, m in zip(e["waves"], e["sines"]) if m["mod"] == mod]
        rise = {}
        for s, name in (("hyp", "1"), ("dep", "2")):
            fits = [M.loess(np.r_[y[1], y[1:]])[mid] for y in M.optical(repeats, f"{s} b", sine=True)]
            rise[name] = f"{np.mean(fits):+.1f} (p={stats.ttest_1samp(fits, 0).pvalue:.2g})"
        row |= {f"{mod}: r": round(float(r), 2), f"{mod}: antiphasic at 2 kHz": bool(ok), f"{mod}: sine 2 vs 1 %": round(100 * (b2 / a - 1)), f"{mod}: LOESS ROI 1": rise["1"], f"{mod}: LOESS ROI 2": rise["2"]}
    rows.append(row)
print(pd.DataFrame(rows).T.to_string(header=False))
print("\nThe paper: C7, ROI 2 about 30% smaller than ROI 1 with the pulse and up to 90% smaller with sine waves; C8, ROI 1 smaller than ROI 2 by 20% and 40%")
fig, axes = plt.subplots(2, 6, figsize=(13, 4), sharex=True)
for col, e in enumerate([e for e in cells if len({m["mod"] for m in e["sines"]}) == 2]):
    for ax, (name, s) in zip(axes[:, col], SIDES):
        fit, rest = wave(e, s, 100)
        t = np.arange(len(fit)) * M.SINE_STEP_MS
        ax.plot(t, fit + rest, lw=0.6, color=BLUE if s == "hyp" else ORANGE)
        ax.plot(t, fit, lw=1.5, color=INK)
        ax.set(ylim=(-9, 9))
        ax.set_title(f"{e['name']}, {name}", fontsize=8)
        axes[1, col].set_xlabel("ms")
axes[0, 0].set_ylabel("dF, %")
axes[1, 0].set_ylabel("dF, %")
plt.tight_layout()
plt.show()
out = [float(np.mean(np.abs(sum(wave(e, s, 100))) > 9)) for e in cells for _, s in SIDES if len({m["mod"] for m in e["sines"]}) == 2]
print(f"Waves modulated at 100 Hz, coloured: dF, black: LOESS fit. Points beyond the axes: at most {100 * max(out):.1f}% of a trace")
E
cd /tmp/claude-1001/nb; cat > devs.py <<'E'
import pickle,sys
import dev
from dev import *
P=pickle.load(open("/tmp/claude-1001/strobe_p.pkl","rb")); W=pickle.load(open("/tmp/claude-1001/strobe_s.pkl","rb"))
import os
f="/tmp/claude-1001/items.pkl"
if not os.path.exists(f): pickle.dump(M.strobe_items(),open(f,"wb"))
I=pickle.load(open(f,"rb")); M.strobe_items=lambda: I
def ls(tasks,*a):
    print("tasks",len(tasks),"cached",len(P)+len(W)); return P+W
M.load_strobe=ls
k[0]=100; g["re"]=re
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    for name,src in cells("fast.py"):
        if name in("setup","setup2","thresholds","claim:threshold-2khz-unmodulated"): exec(compile(src,name,"exec"),g)
for name,src in cells("strobe.py"):
    print("\n########",name); t=time.time()
    try: exec(compile(src,name,"exec"),g)
    except Exception: traceback.print_exc()
    if time.time()-t>5: print("   [%.0f s]"%(time.time()-t))
E
time ../v/bin/python devs.py > outs.txt 2>&1; grep -n "Traceback" outs.txt; sed -n 1,140p outs.txt | cut -c1-330
```

```
real	0m41.166s
user	0m20.878s
sys	0m0.936s
1:Traceback (most recent call last):
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/devs.py", line 19, in <module>
    try: exec(compile(src,name,"exec"),g)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "sanity", line 7, in <module>
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/matplotlib/axes/_axes.py", line 1792, in plot
    lines = [*self._get_lines(self, *args, data=data, **kwargs)]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/matplotlib/axes/_base.py", line 331, in __call__
    yield from self._plot_args(
               ^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/matplotlib/axes/_base.py", line 509, in _plot_args
    raise ValueError(f"x and y must have same first dimension, but "
ValueError: x and y must have same first dimension, but have shapes (160,) and (140,)

######## setup3
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sed -n '140,$p' outs.txt | cut -c1-420
```

```
reading   scaled  a  1/SEM2     fixed            not_reproduced     -1.17 [-3.64, +1.30] p=0.33 (unp. 0.46)    -0.17 [-0.63, +0.28] p=0.43 (unp. 0.38) +0.40 [+0.17, +0.63] p=0.0019 (unp. 0.0062)
reading unscaled  b    none      free            not_reproduced -14.79 [-30.15, +0.58] p=0.058 (unp. 0.035)  -4.74 [-9.35, -0.13] p=0.044 (unp. 0.027)     -0.52 [-5.06, +4.02] p=0.81 (unp. 0.81)
reading unscaled  b    none     fixed            not_reproduced -14.79 [-30.15, +0.58] p=0.058 (unp. 0.035)  -4.74 [-9.35, -0.13] p=0.044 (unp. 0.027)     +0.42 [-0.98, +1.81] p=0.54 (unp. 0.45)
reading unscaled  b  1/SEM2      free            not_reproduced -14.95 [-29.80, -0.09] p=0.049 (unp. 0.027) -4.80 [-10.55, +0.96] p=0.096 (unp. 0.061)     -1.36 [-5.36, +2.63] p=0.48 (unp. 0.48)
reading unscaled  b  1/SEM2     fixed            not_reproduced -14.95 [-29.80, -0.09] p=0.049 (unp. 0.027) -4.80 [-10.55, +0.96] p=0.096 (unp. 0.061)     +0.40 [-0.89, +1.68] p=0.52 (unp. 0.42)
reading unscaled  a    none      free            not_reproduced  -20.33 [-39.58, -1.08] p=0.04 (unp. 0.025)   -4.74 [-9.25, -0.23] p=0.04 (unp. 0.026)     +1.59 [-1.93, +5.10] p=0.35 (unp. 0.35)
reading unscaled  a    none     fixed            not_reproduced  -20.33 [-39.58, -1.08] p=0.04 (unp. 0.025)   -4.74 [-9.25, -0.23] p=0.04 (unp. 0.026)     +0.62 [-0.41, +1.65] p=0.22 (unp. 0.13)
reading unscaled  a  1/SEM2      free                reproduced -19.97 [-41.67, +1.73] p=0.069 (unp. 0.041)   -4.70 [-10.45, +1.05] p=0.1 (unp. 0.067)     -0.66 [-2.16, +0.84] p=0.37 (unp. 0.28)
reading unscaled  a  1/SEM2     fixed                reproduced -19.97 [-41.67, +1.73] p=0.069 (unp. 0.041)   -4.70 [-10.45, +1.05] p=0.1 (unp. 0.067)      +0.51 [-0.51, +1.52] p=0.31 (unp. 0.2)
variant   scaled  b    none      free subtracted     reproduced   -3.31 [-31.45, +24.83] p=0.81 (unp. 0.81)    -2.33 [-5.73, +1.07] p=0.17 (unp. 0.29)     +0.35 [-0.23, +0.92] p=0.22 (unp. 0.18)

fig4-no-pole-difference: not_reproduced under the
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; wc docs/protocol.md; grep -n "^#" docs/protocol.md; ls attempts | head -50; ls entries questions docs tools
```

```
Fri Dec 25 09:35:46 UTC 2026
  819  8295 50016 docs/protocol.md
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
[... 960 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^## Author/,/^## [B-Z]/p' docs/protocol.md | head -420
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
import re
s=open("strobe.py").read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r('tasks = [(k, v, []) for k, v in pulse_items.items()]\n','tasks = [(k, v, []) for k, v in pulse_items.items() if len(v) >= 7]        # the paper: eight replicates\n')
r('''print(f"{sum(len(e['traces'])''','''print("Sets of 001273 left out, with fewer than 7 recordings:", {k: len(v) for k, v in pulse_items.items() if len(v) < 7})
print(f"{sum(len(e['traces'])''')
r("ticks = np.arange(160) * M.STEP_US - 1","ticks = np.arange(160) * M.STEP_US - 1               # 001274 has 140 images, 1 us less at the end")
r("ax.plot(ticks, y, \".-\", ms=3, lw=0.8","ax.plot(ticks[:len(y)], y, \".-\", ms=3, lw=0.8")
r('''        half = np.interp(0.5, (y[15:41] / y[50:60].mean()), ticks[15:41]) if side == "dep" else None
''','')
r("last 1 us of the recording {np.nanmean(y[140:]):+.2f} %","last 1 us of the recording {np.nanmean(y[-20:]):+.2f} %")
i=s.index("gap = ["); j=s.index("#%% finding-first-image")
s=s[:i]+'''#%% finding-backward-files
# Half of the recordings of 001273 were made "in a backward manner". As stored, without the reversal that
# membrane.py applies, their response to the pulse lies where the time after the pulse should be.
print(next(re.search(r"The recording was performed in a backward[^.]*\\.", m["desc"]).group(0) for m in items if m["backward"]))
for name, backward in (("forward", False), ("backward", True)):
    y = [t["dep b"] / t["reference"] for e in experiments for t, m in zip(e["traces"], e["pulses"]) if m["backward"] == backward]
    y = np.mean([(v[::-1] if backward else v)[1:-1] / np.median(v) for v in y], 0)
    print(f"{name} files (n={sum(m['backward'] == backward for e in experiments for m in e['pulses'])}), cathode side, mean of stored images 40 to 60: {100 * (y[39:59].mean() - 1):+.1f}%, 100 to 120: {100 * (y[99:119].mean() - 1):+.1f}% against the median")
'''+s[j:]
r('''    far = ~np.isin(np.arange(1), 0)
''','')
r("def ms(x, digits=2)","def mse(x, digits=2)")
s=re.sub(r"(?<![\w.])ms\((?=taus|t95|x\.ravel|b\.ravel)","mse(",s)
r("#%% blocked-orientation","#%% finding-no-shape-cell-or-roi-labels")
r('fig, axes = plt.subplots(1, 3, figsize=(13, 3.2))\nticks','fig, axes = plt.subplots(1, 3, figsize=(13, 3.2))\nticks')
r('"001273, 17 experiments"','f"001273, {len(experiments)} experiments"')
open("strobe.py","w").write(s)
f=open("fast.py").read()
f=f.replace("#%% blocked-solution","#%% finding-no-250-ms-sessions-in-gluconate")
f=f.rstrip("\n")+'''
hits = {}
for r in M.Features(long, **READINGS[0]).rows:
    if r["n"]:
        hits[r["cell"][1]] = min(r["field"], hits.get(r["cell"][1], np.inf))
print("Not judged: lowest field with an AP in the 2-s, ramped waves of 001030 (NaGlu), V/cm:", {k: round(v) for k, v in hits.items()}, "mean", pm(hits.values()))
'''
if "import re\n" not in f: f=f.replace("#%% setup\nimport time\n","#%% setup\nimport re\nimport time\n")
open("fast.py","w").write(f)
E
grep -n "long =" fast.py | head; awk '/^#%% claim:fig3c/{p=1} /^#%% claim:figs1-eight/{p=0} p' fast.py; awk '/finding-no-250/{p=1} p' fast.py
sed -i 's/,"claim:threshold-2khz-unmodulated"/,"claim:threshold-2khz-unmodulated"/' devs.py
(../v/bin/python dev.py fast.py > out.txt 2>&1 &  ../v/bin/python devs.py > outs.txt 2>&1 & wait); grep -n Traceback -A12 out.txt outs.txt; tail -12 out.txt | cut -c1-300; sed -n 1,75p outs.txt | cut -c1-260
```

```
550:long = [s for s in sessions if s["ds"] == "001030"]
#%% claim:fig3c-sustained-firing-2s
long = [s for s in sessions if s["ds"] == "001030"]
print("Solution in the files:", {s["solution"] for s in long}, "; species:", {s["species"] for s in long}, "; frames:", sorted({s["shape"][0] for s in long}), f"= up to {7000 / 3134.8 * 1000:.0f} ms")


def bleaching(reading):
    """F2. Each trace minus the neuron's own session at the highest field without APs, or, without one,
    minus a line through the frames before and after the stimulus (a deviation of the criterion)."""
    raw = M.Features(long, **{k: v for k, v in reading.items() if k in ("mask", "base", "rule")}).rows
    silent = {}
    for r in raw:
        if r["n"] == 0 and (r["cell"][1] not in silent or r["field"] > silent[r["cell"][1]]["field"]):
            silent[r["cell"][1]] = r

    def correct(s, y):
        on, off = s["on"], s["on"] + int(2 * s["rate"])
        if s["cell"] in silent:
            z = silent[s["cell"]]["y"]
            n = min(len(y), len(z))
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/semenov-2025; python3 - <<'E'
s=open("membrane.py").read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    traces = [take(x, k) for x, k in zip(movies, first)]
    del movies
    waves = [take(_movie(m), 0) for m in sines]
''','''    traces = [take(x, k) for x, k in zip(movies, first)]
    # Every recording of an experiment should show the same cell: correlation of its mean image with the control.
    small = lambda a: ndimage.zoom(ndimage.uniform_filter(a.astype(float), 4), 0.25, order=1)
    view = small(control)
    match = lambda x: float(np.corrcoef(small(x.mean(0)).ravel(), view.ravel())[0, 1])
    same = [(match(x), hashlib.md5(x.tobytes()).hexdigest()) for x in movies]
    del movies
    waves = []
    for m in sines:
        x = _movie(m)
        waves.append(take(x, 0))
        same.append((match(x), hashlib.md5(x.tobytes()).hexdigest()))
''')
r('''name=name, pulses=pulses, sines=sines, traces=traces, waves=waves,
''','''name=name, pulses=pulses, sines=sines, traces=traces, waves=waves, same=same,
''')
r('''"5sd" for a peak above 5 SD of the pre-stimulus trace (O3). plateau: "a", "b" (O4). `sign` and `dye_level` serve the test of the sign of the
    Di-8-ANEPPS response. `correct` is a function of (session, dF) that returns a corrected dF."""''','''"5sd" for a peak above 5 SD of the pre-stimulus trace (O3). plateau: "a", "b" (O4). `sign` and
    `dye_level` serve the test of the sign of the Di-8-ANEPPS response. `correct` is a function of
    (session, dF) that returns a corrected dF."""''')
open("membrane.py","w").write(s)
E
cd /tmp/claude-1001; time (v/bin/python sb.py p > sbp.txt 2>&1 & v/bin/python sb.py s > sbs.txt 2>&1 & v/bin/python - <<'E'
import pickle,collections
I=pickle.load(open("/tmp/claude-1001/items.pkl","rb"))
c=collections.Counter((m["ds"],m["cell"].split("_")[1],m["start"][:10],m["session"][:30]) for m in I if m["ds"]=="001274")
print({k:v for k,v in c.items()})
print(collections.Counter((m["cell"].split("_")[1],m["start"][:10]) for m in I))
print([ (m["path"],m["start"]) for m in I if m["start"][:10]=="2024-08-02"][:3])
E
wait); tail -2 sbp.txt sbs.txt
```

```
Exit code 1
{('001274', '20240522', '2024-05-22', 'PM polarization with sinewaves'): 26, ('001274', '20240523', '2024-05-23', 'PM polarization with sinewaves'): 70, ('001274', '20240824', '2024-08-02', 'PM polarization with sinewaves'): 136}
Counter({('20240824', '2024-08-02'): 136, ('20240119', '2024-01-19'): 86, ('20240523', '2024-05-23'): 70, ('20240117', '2024-01-17'): 63, ('20240311', '2024-03-11'): 32, ('20240522', '2024-05-22'): 26})
[('sub-1-20240824/sub-1-20240824_obj-1389kp5_image.nwb', '2024-08-02T18:10:37-04:00'), ('sub-1-20240824/sub-1-20240824_obj-1nzhhch_image.nwb', '2024-08-02T18:12:19-04:00'), ('sub-1-20240824/sub-1-20240824_obj-1gn4p7p_image.nwb', '2024-08-02T18:13:43-04:00')]

real	3m55.039s
user	4m42.339s
sys	0m43.467s
error: unexpected argument '-2' found

  tip: to pass '-2' as a value, use '-- -2'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("strobe.py").read()
a='#%% sanity\n# Onset and end'
assert a in s
s=s.replace(a,'''#%% sanity
# Each experiment averages several recordings of one cell: do they show the same image, and is any deposited twice?
low = [min(r for r, _ in e["same"]) for e in loaded]
print(f"Correlation of each recording's mean image with that of its experiment: lowest {min(low):.3f}, median over experiments of the lowest {np.median(low):.3f}")
print("Lowest per experiment, where under 0.95:", {str(e["name"]): round(v, 2) for e, v in zip(loaded, low) if v < 0.95})
sums = [m for e in loaded for _, m in e["same"]]
print(f"Strobe recordings read: {len(sums)}, with different contents: {len(set(sums))}")
'''+a+'''''')
b="#%% finding-backward-files"
s=s.replace(b,'''#%% finding-subject-dates
named = [(s["ds"], s["subject"], s["start"][:10]) for s in sessions if re.search(r"_\\d{8}$", s["subject"])] + [(m["ds"], m["subject"], m["start"][:10]) for m in items]
odd = [x for x in named if x[1].split("_")[1] != x[2].replace("-", "")]
print(f"Recordings whose subject name holds a date: {len(named)}; the date is not that of the session start in {len(odd)}:")
print(pd.Series([(d, n.split("_")[1], t) for d, n, t in odd]).value_counts().to_string())
'''+b)
open("strobe.py","w").write(s)
E
tail -n 2 ../sbp.txt; tail -n 2 ../sbs.txt; rm -f outs2; ../v/bin/python devs.py > outs.txt 2>&1; grep -n Traceback -A9 outs.txt; sed -n '/do they/,$p;/Correlation of/,/contents/p;/subject-dates/,/backward-files/p' outs.txt | head -30 | cut -c1-600; ls f10*.png
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; ../v/bin/python -c "
from PIL import Image
import glob
fs=sorted(glob.glob('f10*.png')+glob.glob('f11*.png')); print(fs)
W=1200; ims=[Image.open(f).convert('RGB') for f in fs]; ims=[i.resize((W,int(i.height*W/i.width))) if i.width>700 else i for i in ims]
o=Image.new('RGB',(W,sum(i.height for i in ims)),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save('c2.png'); print(o.size)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/c2.png"
}
```

```
234.23916697502136
0.8896
200.40514945983887
0.842136
Correlation of each recording's mean image with that of its experiment: lowest 0.687, median over experiments of the lowest 0.994
Lowest per experiment, where under 0.95: {'5_20240523': 0.69}
Strobe recordings read: 245, with different contents: 245
######## finding-subject-dates
Recordings whose subject name holds a date: 765; the date is not that of the session start in 136:
(001274, 20240824, 2024-08-02)    136

######## finding-backward-files
f101.png
f102.png
f103.png
f104.png
f105.png
f106.png
Shell cwd was reset to
```

```
['f101.png', 'f102.png', 'f103.png', 'f104.png', 'f105.png', 'f106.png']
(1200, 1936)
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude-1001; v/bin/python - <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
for n,E in(("1273",P),("1274",W)):
  for key in("frame","dep b","both"):
    r=[]
    for e in E:
        for t in e["traces"]+e["waves"]:
            f=t["frame"] if key=="frame" else t["dep b"] if key=="dep b" else t["dep b"]+t["hyp b"]
            q=f/np.median(f); q=np.delete(q,t["first"]); r.append(q)
    r=np.concatenate(r); h,b=np.histogram(r,np.arange(0,1.8,.05)); print(n,key,dict(zip(np.round(b[:-1],2).tolist(),h.tolist())))
e=[e for e in W if e["name"]=="5_20240523"][0]
print([(round(a[0],3),m["kind"],m["mod"],m["start"][11:19]) for a,m in zip(e["same"],e["pulses"]+e["sines"])], [round(np.median(t["dep b"])) for t in e["traces"]+e["waves"]],[round(np.median(t["reference"])) for t in e["traces"]+e["waves"]])
for e in W: print(e["name"],[round(a[0],3) for a in e["same"]])
E
```

```
1273 frame {0.0: 0, 0.05: 0, 0.1: 0, 0.15: 0, 0.2: 0, 0.25: 0, 0.3: 0, 0.35: 0, 0.4: 2, 0.45: 3, 0.5: 11, 0.55: 20, 0.6: 7, 0.65: 5, 0.7: 5, 0.75: 48, 0.8: 256, 0.85: 1107, 0.9: 3953, 0.95: 8416, 1.0: 8414, 1.05: 4097, 1.1: 1201, 1.15: 231, 1.2: 45, 1.25: 1, 1.3: 3, 1.35: 0, 1.4: 0, 1.45: 0, 1.5: 0, 1.55: 0, 1.6: 0, 1.65: 0, 1.7: 0}
1273 dep b {0.0: 0, 0.05: 0, 0.1: 5, 0.15: 14, 0.2: 17, 0.25: 4, 0.3: 2, 0.35: 1, 0.4: 0, 0.45: 1, 0.5: 5, 0.55: 15, 0.6: 46, 0.65: 103, 0.7: 255, 0.75: 574, 0.8: 1262, 0.85: 2471, 0.9: 3885, 0.95: 5171, 1.0: 5149, 1.05: 3993, 1.1: 2516, 1.15: 1336, 1.2: 608, 1.25: 268, 1.3: 83, 1.35: 33, 1.4: 6, 1.45: 1, 1.5: 1, 1.55: 0, 1.6: 0, 1.65: 0, 1.7: 0}
1273 both {0.0: 0, 0.05: 0, 0.1: 4, 0.15: 16, 0.2: 15, 0.25: 5, 0.3: 2, 0.35: 0, 0.4: 1, 0.45: 1, 0.5: 5, 0.55: 11, 0.6: 35, 0.65: 97, 0.7: 241, 0.75: 537, 0.8: 1199, 0.85: 2425, 0.9: 3978, 0.95: 5262, 1.0: 5325, 1.05: 3971, 1.1: 2546, 1.15: 1269, 1.2: 572, 1.25: 202, 1.3: 82, 1.35: 15, 1.4: 7, 1.45: 2, 1.5: 0, 1.55: 0, 1.6: 0, 1.65: 0, 1.7: 0}
1274 frame {0.0: 0, 0.05: 0, 0.1: 0, 0.15: 0, 0.2: 0, 0.25: 0, 0.3: 0, 0.35: 0, 0.4: 0, 0.45: 0, 0.5: 0, 0.55: 0, 0.6: 17, 0.65: 14, 0.7: 10, 0.75: 9, 0.8: 4, 0.85: 0, 0.9: 0, 0.95: 13566, 1.0: 13685, 1.05: 0, 1.1: 0, 1.15: 0, 1.2: 0, 1.25: 0, 1.3: 0, 1.35: 0, 1.4: 0, 1.45: 0, 1.5: 0, 1.55: 0, 1.6: 0, 1.65: 0, 1.7: 0}
1274 dep b {0.0: 0, 0.05: 0, 0.1: 0, 0.15: 0, 0.2: 0, 0.25: 0, 0.3: 6, 0.35: 9, 0.4: 5, 0.45: 13, 0.5: 13, 0.55: 8, 0.6: 0, 0.65: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 128, 0.95: 13447, 1.0: 13272, 1.05: 403, 1.1: 1, 1.15: 0, 1.2: 0, 1.25: 0, 1.3: 0, 1.35: 0, 1.4: 0, 1.45: 0, 1.5: 0, 1.55: 0, 1.6: 0, 1.65: 0, 1.7: 0}
1274 both {0.0: 0, 0.05: 0, 0.1: 0, 0.15: 0, 0.2: 0, 0.25: 1, 0.3: 5, 0.35: 1, 0.4: 15, 0.45: 10, 0.5: 18, 0.55: 4, 0.6: 0, 0.65: 0, 0.7: 0, 0.75: 0, 0.8: 0, 0.85: 0, 0.9: 37, 0.95: 13538, 1.0: 13504, 1.05: 172, 1.1: 0, 1.15: 0, 1.2: 0, 1.25: 0, 1.3: 0, 1.35: 0, 1.4: 0, 1.45: 0, 1.5: 0, 1.55: 0, 1.6: 0, 1.65: 0, 1.7: 0}
[(0.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/semenov-2025; python3 - <<'E'
s=open("membrane.py").read()
i=s.index("def _experiment(task):"); j=s.index("def load_strobe(")
new='''DARK = 210              # counts of an image without a laser flash (shown in the notebook, cell finding-images-without-flash)


def unlit(bright):
    """Images taken without a laser flash, from the mean of a recording's brightest pixels: those that
    keep less than 30% of the median light over the camera's level. They form a group of their own."""
    return bright - DARK < 0.3 * (np.median(bright) - DARK)


def _shift(image, reference):
    """Displacement (rows, columns) of an image against a reference, by cross-correlation."""
    a, b = (np.fft.rfft2(z - z.mean()) for z in (image, reference))
    c = np.fft.irfft2(a * b.conj(), image.shape)
    p = np.unravel_index(c.argmax(), c.shape)
    return tuple(int(q - n if q > n // 2 else q) for q, n in zip(p, c.shape))


def _experiment(task):
    """One experiment: ROIs from its pulse recordings, then the traces of all its recordings."""
    name, pulses, sines = task
    smooth = lambda a: ndimage.uniform_filter(a.astype(float), 4)

    def read(m):
        x = _movie(m)
        mean = x.mean(0)
        bright = x[:, mean > np.percentile(mean, 95)].mean(1).astype(float)
        return x, bright, ~unlit(bright), smooth(mean), hashlib.md5(x.tobytes()).hexdigest()

    movies = [read(m) for m in pulses]
    # Images without a flash hold no emission and are left out. The first image acquired mostly is one; it is
    # the first frame of a forward and, in time order, the last of a backward recording, and is never used.
    first = [len(m[0]) - 1 if p["backward"] else 0 for m, p in zip(movies, pulses)]
    for m, k in zip(movies, first):
        m[2][k] = False
    part = lambda m, a, b: m[0][a:b][m[2][a:b]].mean(0)
    control = np.mean([(part(m, 0, ON) + part(m, -20, None)) / 2 for m in movies], 0)
    polarized = np.mean([part(m, OFF - 10, OFF) for m in movies], 0)                  # last 0.5 us of the pulse
    rois, cell, reference, ratio = make_rois(control, polarized)
    masks = {f"{s} {r}": rois[s, r] for s in ("dep", "hyp") for r in "ab"} | {"cell": cell, "reference": reference}
    view = smooth(control)

    def take(m, k, move=(0, 0)):
        x, bright, lit, mean, _ = m
        out = {n: x[:, np.roll(v, move, (0, 1))].mean(1).astype(float) for n, v in masks.items()}
        out |= {"frame": x.mean((1, 2)), "first": k, "unlit": unlit(bright)}
        return out | {"use": ~out["unlit"] & (np.arange(len(x)) != k)}

    look = lambda m: dict(same=float(np.corrcoef(m[3][::4, ::4].ravel(), view[::4, ::4].ravel())[0, 1]), shift=_shift(m[3], view), md5=m[4])
    traces, seen = [take(m, k) for m, k in zip(movies, first)], [look(m) for m in movies]
    del movies
    waves, moved = [], []
    for p in sines:
        m = read(p)
        seen.append(look(m))
        waves.append(take(m, 0))
        moved.append(take(m, 0, seen[-1]["shift"]))          # ROIs that follow the cell, for a variant
    yy, xx = np.nonzero(cell)
    return dict(name=name, pulses=pulses, sines=sines, traces=traces, waves=waves, moved=moved, seen=seen,
                control=ndimage.zoom(control, 0.25, order=1), ratio=ratio[::4, ::4], cell=cell[::4, ::4],
                rois={k: v[::4, ::4] for k, v in masks.items()},
                centroid=(yy.mean(), xx.mean()), cell_pixels=int(cell.sum()),
                peaks={s: tuple(int(q) for q in rois[s, "peak"]) for s in ("dep", "hyp")},
                extremes={s: float(ratio[rois[s, "peak"]] - 1) for s in ("dep", "hyp")},
                sizes={k: int(v.sum()) for k, v in masks.items()})


'''
s=s[:i]+new+s[j:]
i=s.index("def no_flash(trace)"); j=s.index("def fit_kinetics(")
s=s[:i]+'''def optical(traces, region, scaled=True, sine=False, dark=False):
    """F7 and O8. dF (percent) per recording, one row each. `scaled` divides by the reference region.
    F0 is the mean before the pulse or, for sine waves, over the first and the last carrier cycle.
    Images without a flash and the first image acquired are left out (NaN). `dark` subtracts the
    camera's level first; the paper does not mention this, so it is a variant."""
    out = []
    for t in traces:
        f = t[region] - DARK * dark
        if scaled:
            f = f / (t["reference"] - DARK * dark)
        f[~t["use"]] = np.nan
        f0 = np.nanmean(np.r_[f[:CYCLE], f[-CYCLE:]]) if sine else np.nanmean(f[:ON])
        out.append(100 * (f - f0) / f0)
    return np.array(out)


'''+s[j:]
s=s.replace('''    y = np.nanmean(df, 0)
    sem =''','''    y = filled(np.nanmean(df, 0))
    sem =''')
s=s.replace('''def fit_kinetics(''','''def filled(y):
    """Missing points (no lit image in any repeat) by linear interpolation."""
    k = np.isfinite(y)
    return np.interp(np.arange(len(y)), np.flatnonzero(k), y[k])


def fit_kinetics(''')
open("membrane.py","w").write(s)
E
grep -n "no_flash\|dark_level\|uniform_filter" membrane.py
cd /tmp/claude-1001; (v/bin/python sb.py p > sbp.txt 2>&1 & v/bin/python sb.py s > sbs.txt 2>&1 & wait); tail -n 3 sbp.txt; tail -n 3 sbs.txt
v/bin/python - <<'E'
import sys,pickle; sys.path.insert(0,"entries/semenov-2025")
import membrane as M, numpy as np
P=pickle.load(open("strobe_p.pkl","rb")); W=pickle.load(open("strobe_s.pkl","rb"))
for n,E in(("1273",P),("1274",W)):
    T=[t for e in E for t in e["traces"]+e["waves"]]
    print(n,len(T),"first unlit",sum(t["unlit"][t["first"]] for t in T),"others unlit",sum(t["unlit"].sum()-t["unlit"][t["first"]] for t in T),"of",sum(len(t["unlit"])-1 for t in T), "recs with",sum(t["unlit"].sum()>t["unlit"][t["first"]] for t in T),
      "level cell",np.percentile(np.concatenate([t["cell"][t["unlit"]] for t in T]),[0,50,100]),"ref",np.percentile(np.concatenate([t["reference"][t["unlit"]] for t in T]),[0,50,100]))
for e in W: print(e["name"],[s["shift"] for s in e["seen"]])
print([ (e["name"],[s["shift"] for s in e["seen"]]) for e in P if max(abs(np.array([s["shift"] for s in e["seen"]])).ravel())>2])
E
```

```
400:    low = lambda a: ndimage.uniform_filter(a, FILTER)
447:    smooth = lambda a: ndimage.uniform_filter(a.astype(float), 4)
22 [('1_20240117', 'not given', 40.0), ('1_20240117', 'not given', 80.0), ('1_20240119', 'vertical', 40.0), ('1_20240119', 'horizontal', 40.0), ('1_20240311', 'vertical', 40.0), ('2_20240117', 'not given', 40.0), ('2_20240117', 'not given', 80.0), ('2_20240119', 'horizontal', 40.0), ('2_20240119', 'vertical', 40.0), ('2_20240311', 'vertical', 40.0), ('3_20240117', 'not given', 40.0), ('3_20240117', 'not given', 80.0), ('3_20240119', 'vertical', 40.0), ('3_20240119', 'horizontal', 40.0), ('3_20240311', 'vertical', 40.0), ('4_20240117', 'not given', 40.0), ('4_20240117', 'not given', 80.0), ('4_20240119', 'horizontal', 40.0), ('4_20240119', 'vertical', 40.0), ('4_20240311', 'vertical', 60.0), ('6_20240119', 'vertical', 100.0), ('6_20240119', 'vertical', 130.0)]
238.85701322555542
0.930616
9 ['2_20240522', '2_20240523', '3_20240522', '3_20240523', '4_20240522', '4_20240523', '5_20240523', '6_20240523', '7_20240523']
205.12101650238037
0.94324
1273 175 first unlit 156 others unlit 43 of 27825 recs with 39 level cell [166.24976224 207.4781296  211.46745592] ref [157.20555556 207.58541667 212.44375   ]
1274 70 first unlit 38 others unlit 54 of 27305 recs with 36 level cell [203.67092208 208.18568685 212.6722795 ] ref [200.22152778 207.47986111 214.51805556]
2_20240522 [(0, 0), (0, 0), (1, -2), (1, -2), (1, -2), (2, -3), (2, -3)]
2_20240523 [(0, 0), (0, 0), (2, 1), (2, 0), (2, 0), (2, 0), (2, 0), (2, -1), (2, -1)]
3_20240522 [(0, 0), (0, 0), (0, -1), (0, -1), (1, -1)]
3_20240523 [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, -1), (1, -1), (1, -1)]
4_20240522 [(0, 0), (0, -1), (0, -1), (0, -1), (0, -1)]
4_20240523 [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (1, -1), (1, -1), (1, -2)]
5_20240523 [(0, 0), (0, 0), (0, 0), (0, -1), (0, -1), (8, -7), (8, -7), (8, -7), (8, -7)]
6_20240523 [(0, 0), (0, 0), (0, -1), (0, -1), (0, -1), (0, -2), (0, -2), (
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
import re
s=open("strobe.py").read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('low = [min(r for r, _ in e["same"]) for e in loaded]','low = [min(q["same"] for q in e["seen"]) for e in loaded]')
r('sums = [m for e in loaded for _, m in e["same"]]','''print("Displacement of the mean image, over 3 pixels, by experiment:", {str(e["name"]): [q["shift"] for q in e["seen"]] for e in loaded if np.abs([q["shift"] for q in e["seen"]]).max() > 3})
sums = [q["md5"] for e in loaded for q in e["seen"]]''')
i=s.index("cv = [np.nanstd("); j=s.index("#%% finding-subject-dates")
s=s[:i]+'''cv = [np.std(t["cell"][t["use"]] - M.DARK) / np.mean(t["cell"][t["use"]] - M.DARK) for e in loaded for t in e["traces"]]
print(f"SD of the emission of the cell between lit images, over its mean, camera level taken off: median {100 * np.median(cv):.0f}% (flash energy and noise)")
'''+s[j:]
i=s.index("#%% finding-first-image-without-flash"); j=s.index("#%% figroi")
s=s[:i]+'''#%% finding-images-without-flash
traces = {d: [t for e in loaded for m, t in zip(e["pulses"] + e["sines"], e["traces"] + e["waves"]) if m["ds"] == d] for d in ("001273", "001274")}
fig, axes = plt.subplots(1, 2, figsize=(9, 2.6))
for ax, (d, mine) in zip(axes, traces.items()):
    first = np.array([t["unlit"][t["first"]] for t in mine])
    later = np.array([t["unlit"].sum() for t in mine]) - first
    level = np.concatenate([t["cell"][t["unlit"]] for t in mine])
    print(f"{d}: images without a flash: the first one acquired in {first.sum()} of {len(mine)} recordings, and {later.sum()} others, in {(later > 0).sum()} recordings. "
          f"Emission of the cell in them {np.median(level):.0f} counts (range {level.min():.0f} to {level.max():.0f}), in lit images {np.median([np.median(t['cell'][t['use']]) for t in mine]):.0f}")
    x = np.concatenate([(t["cell"] - M.DARK) / (np.median(t["cell"]) - M.DARK) for t in mine])
    ax.hist(x, np.arange(-0.4, 2.0, 0.05), color=BLUE, rwidth=0.9)
    ax.set(yscale="log", title=d, xlabel="light of an image / median of its recording", ylabel="images")
    print(f"   plotted range {x.min():.2f} to {x.max():.2f}, {((x < -0.4) | (x > 1.95)).sum()} images outside the axes; images between 0.1 and 0.3: {((x > 0.1) & (x < 0.3)).sum()}")
plt.tight_layout()
plt.show()
'''+s[j:]
r('dark=e["traces"] if dark and any(M.no_flash(t) for t in e["traces"]) else None','dark=dark')
i=s.index("def dark_of("); j=s.index("def wave(")
s=s[:i]+s[j:]
r('span=0.75, dark=False):\n    """Mean dF over the repeats of one wave: (LOESS fit, dF minus the fit). The first image is left out."""','span=0.75, dark=False, follow=False):\n    """Mean dF over the repeats of one wave: (LOESS fit, dF minus the fit). `follow`: ROIs moved with the cell."""')
r('roi, span, dark)\n    if key not in _waves','roi, span, dark, follow)\n    if key not in _waves')
r('''w = [t for t, m in zip(e["waves"], e["sines"])''','''w = [t for t, m in zip(e["moved" if follow else "waves"], e["sines"])''')
r('''        y = np.nanmean(M.optical(w, f"{side} {roi}", scaled, sine=True, dark=dark_of(e, w) if dark else None), 0)
        y[0] = y[1]
''','''        y = M.filled(np.nanmean(M.optical(w, f"{side} {roi}", scaled, sine=True, dark=dark), 0))
''')
r('dark=dark_of(e, e["traces"]) if dark else None','dark=dark')
r('def pulses(scaled=True, roi="b", dark=False, paper_field=False, **_):','def pulses(scaled=True, roi="b", dark=False, paper_field=False, **_):')
r('form="a", dark=False, paper_field=False):','form="a", dark=False, paper_field=False, follow=False):')
r('roi=roi, span=span, dark=dark, per_volt','roi=roi, span=span, dark=dark, follow=follow, per_volt')
r('dict(base[0], paper_field=True)])','dict(base[0], paper_field=True)] + ([dict(base[0], follow=True)] if wave_too else []))')
r('''"paper's field" if r.get("paper_field") else ""''','''"paper's field" if r.get("paper_field") else "ROIs follow the cell" if r.get("follow") else ""''')
r('fits = [M.loess(np.r_[y[1], y[1:]])[mid] for y in','fits = [M.loess(M.filled(y))[mid] for y in')
open("strobe.py","w").write(s)
E
grep -n "no_flash\|dark_level\|\"same\"" strobe.py; ../v/bin/python devs.py > outs.txt 2>&1; grep -n Traceback -A9 outs.txt; sed -n '/^Correlation of/,/figroi/p;/## kinetics/,$p' outs.txt | cut -c1-330
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7bb2d0-75c0-44e3-8361-450fb346a904/tool-results/btg3xo6ty.txt

Preview (first 2KB):
30:low = [min(q["same"] for q in e["seen"]) for e in loaded]
Correlation of each recording's mean image with that of its experiment: lowest 0.686, median over experiments of the lowest 0.994
Lowest per experiment, where under 0.95: {'5_20240523': 0.69}
Displacement of the mean image, over 3 pixels, by experiment: {'5_20240523': [(0, 0), (0, 0), (0, 0), (0, -1), (0, -1), (8, -7), (8, -7), (8, -7), (8, -7)], '7_20240523': [(0, 0), (0, 0), (0, -1), (0, -1), (0, -2), (0, -3), (0, -3), (0, -3), (0, -4)]}
Strobe recordings read: 245, with different contents: 245

######## sanity
001273, 17 experiments, dep: mean dF before -0.01, last 0.5 us of the pulse +6.12, last 1 us of the recording +0.29 %
001273, 17 experiments, hyp: mean dF before -0.01, last 0.5 us of the pulse -6.56, last 1 us of the recording -0.60 %
001274, nine cells, dep: mean dF before +0.00, last 0.5 us of the pulse +3.51, last 1 us of the recording -1.04 %
001274, nine cells, hyp: mean dF before -0.00, last 0.5 us of the pulse -4.41, last 1 us of the recording -0.29 %
SD of the emission of the cell between lit images, over its mean, camera level taken off: median 13% (flash energy and noise)

######## finding-subject-dates
Recordings whose subject name holds a date: 765; the date is not that of the session start in 136:
(001274, 20240824, 2024-08-02)    136
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sed -n '/claim:fig4-pooled/,/setup4/p' outs.txt | cut -c1-290
```

```
######## claim:fig4-pooled-time-constants
              O8 O9 weights amplitude dark level        outcome  cathode up cathode down    anode up  anode down within                  medians  fits at 20 us
reading   scaled  b    none      free            not_reproduced 0.57 ± 0.04  1.50 ± 0.16 0.96 ± 0.15 1.20 ± 0.15    0/4  [0.57, 1.45, 0.7, 1.15]              0
reading   scaled  b    none     fixed            not_reproduced 0.57 ± 0.04  1.38 ± 0.18 0.96 ± 0.15 0.84 ± 0.09    1/4   [0.57, 1.23, 0.7, 0.9]              0
reading   scaled  b  1/SEM2      free            not_reproduced 0.62 ± 0.04  1.42 ± 0.14 0.98 ± 0.17 1.17 ± 0.18    0/4 [0.62, 1.29, 0.67, 1.06]              0
reading   scaled  b  1/SEM2     fixed            not_reproduced 0.62 ± 0.04  1.26 ± 0.13 0.98 ± 0.17 0.79 ± 0.08    1/4 [0.62, 1.16, 0.67, 0.86]              0
reading   scaled  a    none      free            not_reproduced 0.65 ± 0.08  1.44 ± 0.16 0.96 ± 0.15 0.96 ± 0.12    1/4 [0.56, 1.31, 0.65, 0.81]              0
reading   scaled  a    none     fixed            not_reproduced 0.65 ± 0.08  1.26 ± 0.16 0.96 ± 0.15 0.71 ± 0.07    1/4 [0.56, 1.13, 0.65, 0.69]              0
reading   scaled  a  1/SEM2      free            not_reproduced 0.73 ± 0.12  1.29 ± 0.15 1.01 ± 0.23 2.05 ± 1.13    1/4   [0.58, 1.3, 0.66, 0.9]              1
reading   scaled  a  1/SEM2     fixed            not_reproduced 0.73 ± 0.12  1.11 ± 0.13 1.01 ± 0.23 1.42 ± 0.75    1/4 [0.58, 1.05, 0.66, 0.63]              0
reading unscaled  b    none      free            not_reproduced 1.76 ± 1.15  3.97 ± 1.49 5.42 ± 2.03 4.27 ± 1.50    0/4 [0.45, 1.77, 1.27, 2.57]              9
reading unscaled  b    none     fixed            not_reproduced 1.76 ± 1.15  1.59 ± 0.38 5.42 ± 2.03 1.08 ± 0.35    0/4 [0.45, 0.98, 1.27, 0.29]              5
reading unscaled  b  1/SEM2      free            not_reproduced 1.73 ± 1.15  3.33 ± 1.20 6.49 ± 2.19 4.43 ± 1.47    0/4 [0.51, 1.56, 1.06, 2.43]              8
reading unscaled  b  1/SEM2     fixed 
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sed -n '/^######## claim:fig6b/,$p' outs.txt | cut -c1-240; grep -A8 "finding-images" outs.txt | cut -c1-400
```

```
######## claim:fig6b-pulse-sensitivity
              O8 O9               variant        outcome       mean        range ROIs in 13.5 to 51.7
reading   scaled  b                       not_reproduced 13.7 ± 1.0  7.7 to 21.5                 8/18
reading   scaled  a                       not_reproduced 17.5 ± 1.6  2.0 to 28.1                12/18
reading unscaled  b                       not_reproduced 13.7 ± 1.1  3.3 to 21.4                10/18
reading unscaled  a                       not_reproduced 17.5 ± 1.8  4.7 to 28.1                13/18
variant   scaled  b dark level subtracted     reproduced 25.8 ± 2.1 13.8 to 40.3                18/18
variant   scaled  b         paper's field not_reproduced 14.5 ± 1.1  7.7 to 21.8                 9/18

fig6b-pulse-sensitivity: not_reproduced under the adopted reading; outcomes over the 4 readings: {'not_reproduced': 4}

######## claim:fig6c-sine-sensitivity
              O8 O9  O11 O12               variant              outcome cells, both p<0.0001       range ROIs inside poles antiphasic
reading   scaled  b 0.75   a                       partially_reproduced                  8/9 0.9 to 13.1       17/18              9/9
reading   scaled  a 0.75   a                             not_reproduced                  5/9 1.8 to 12.9       18/18              8/9
reading unscaled  b 0.75   a                             not_reproduced                  7/9 0.7 to 14.7       17/18              8/9
reading unscaled  a 0.75   a                             not_reproduced                  4/9 0.6 to 14.5       15/18              8/9
reading   scaled  b 0.50   a                       partially_reproduced                  8/9 0.9 to 13.1       17/18              9/9
reading   scaled  a 0.50   a                             not_reproduced                  6/9 1.8 to 12.9       18/18              8/9
reading unscaled  b 0.50   a                             not_reproduced                  7/9 0.7 to 14.7       17/18              8/9
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> /tmp/claude-1001/nb/strobe.py <<'E'
#%% finding-low-conductivity-metadata
for d in ("001030", "001031"):
    mine = [s for s in sessions if s["ds"] == d]
    print(d, "| species:", {s["species"] for s in mine}, {s["strain"] for s in mine}, "| subject text:", {s["about"] for s in mine})
    print("   ", len({s["subject"] for s in mine}), "subjects for", len({s["neuron"] for s in mine}), "neurons, one per neuron and voltage:", sorted({s["subject"] for s in mine})[:6])
    print("   ", [p.strip() for p in mine[0]["desc"].split(". ") if "istance" in p][:2])
    print("    frames and duration, s:", {s["shape"][0]: round(s["shape"][0] / s["rate"], 2) for s in mine}, "; the stimulus runs from 0.025 to 2.025 s")
print("001035 | species:", {s["species"] for s in sessions if s["ds"] == "001035"}, "| subject text:", {s["about"] for s in sessions if s["ds"] == "001035"})
#%% finding-tetrodotoxin-text
said = "caused sustained depolarization"
for d in ("001271", "001274"):
    texts = [s["desc"] for s in sessions if s["ds"] == d] if d == "001271" else [m["desc"] for m in items if m["ds"] == d]
    ttx = [t for t in texts if "in the presence of the sodium channel inhibitor" in t]
    print(f"{d}: {len(ttx)} recordings with tetrodotoxin; their text says it '{said}' in {sum(said in t for t in ttx)}")
rows = [r for r in features("control", **READINGS[0]).rows if r["s"]["ttx"]]
print(f"001271, sessions with tetrodotoxin: mean dF of the last 100 ms of the stimulus {np.mean([r['late'] for r in rows]):+.2f}% (against the end of the recording {np.mean([r['late'] - r['post'] for r in rows]):+.2f}%), sustained depolarization in {sum(r['flat_b'] for r in rows)} of {len(rows)}")
#%% finding-unrelated-dataset
other = M.assets("001048")
with M.h5py.File(M.remfile.File(other[0]["url"]), "r") as f:
    print(f"001048: {len(other)} files; the first:", f["session_description"][()].decode()[:400])
    print("Publications named in it:", f["general/related_publications"][()] if "general/related_publications" in f else "none")
E
cd /tmp/claude-1001/nb; ../v/bin/python devs.py > outs.txt 2>&1; sed -n '/finding-low-cond/,$p' outs.txt | cut -c1-900
cat > /tmp/claude-1001/meta48.py <<'E'
import requests
j=requests.get("https://api.dandiarchive.org/api/dandisets/001048/versions/0.250701.1624/").json()
print(j["name"]); print(j["description"][:500]); print([(r.get("name"),r.get("url"),r.get("identifier"),r.get("relation")) for r in j.get("relatedResource",[])])
for d,v in (("001273","0.250805.1356"),("001271","0.250805.1352")):
    j=requests.get(f"https://api.dandiarchive.org/api/dandisets/{d}/versions/{v}/").json(); print(d,j["description"][:900]); print()
E
../v/bin/python /tmp/claude-1001/meta48.py
```

```
######## finding-low-conductivity-metadata
001030 | species: {'Mus musculus'} {'C57BL/6'} | subject text: {'Dissociated primary neurons from E18 C57BL/6 mouse hippocampal cells'}
    17 subjects for 4 neurons, one per neuron and voltage: ['c5_1,0V', 'c5_1,5V', 'c5_2,0V', 'c6_1,0V', 'c6_1,25V', 'c6_1,45V']
    []
    frames and duration, s: {6000: 1.91, 7000: 2.23} ; the stimulus runs from 0.025 to 2.025 s
001031 | species: {'Mus musculus'} {'C57BL/6'} | subject text: {'Dissociated primary neurons from E18 C57BL/6 mouse hippocampal cells'}
    10 subjects for 2 neurons, one per neuron and voltage: ['c3_4,0V', 'c3_4,5V', 'c3_4,8V', 'c3_5,0V', 'c3_5,35V', 'c3_6,05V']
    []
    frames and duration, s: {600: 0.19} ; the stimulus runs from 0.025 to 2.025 s
001035 | species: {'Rattus norvegicus'} | subject text: {'Dissociated primary neurons from E18 C57BL/6 rat hippocampal cells'}

######## finding-tetrodotoxin-text
001271: 71 recordings with tetrodotoxin; their text says it 'caused sustained depolarization' in 71
001274: 112 recordings with tetrodotoxin; their text says it 'caused sustained depolarization' in 112
001271, sessions with tetrodotoxin: mean dF of the last 100 ms of the stimulus -0.57% (against the end of the recording +0.29%), sustained depolarization in 0 of 71

######## finding-unrelated-dataset
001048: 7 files; the first: Subject ID: Cell11. General description of the experimental setup and conditions. Bath solution was composed of (in mM): 136 tetraethylammonium chloride (TEACl), 2 MgCl2, 10 CaCl2, 10 HEPES, and 10 glucose (pH 7.3, 300-310 mOsm/kg). Pipette solution contained (in mM): 20 TEACl, 130 CsCl, 10 HEPES, 4 Mg-ATP, 10 Cs-EGTA, and 0.12 of a fluorescent Ca2+ indicator Cal-520 (pH 7.3, 310 mOsm/kg). Pulse a
Publications named in it: none
Plasma membrane conductance changes in response to supraphysiological hyperpolarization
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,75p attempts/bouabid-2026-01.yaml; grep -n "measured" -A3 attempts/bouabid-2026-01.yaml | head -30; grep -n "^findings" -A30 attempts/bouabid-2026-01.yaml; cat entries/fouke-2025/entry.yaml; head -40 entries/bouabid-2026/README.md; date -u
```

```
schema_version: 3
id: bouabid-2026-01
datasets:
- archive: dandi
  id: "001692"
  version: 0.260303.1724
  doi: 10.48324/dandi.001692/0.260303.1724
  relation: primary
paper: doi:10.64898/2026.01.20.700614
date: 2026-10-19
entry: bouabid-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-7
  runner:
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^  Attempts made before `pilot-20`/,/^## Verifier/p' docs/protocol.md; ls schema* */schema* 2>/dev/null; cat papers/datasets/semenov-2025.yaml; python3 - <<'E'
import json
n=json.load(open("entries/bouabid-2026/"+__import__("os").listdir("entries/bouabid-2026")[0])) if 0 else None
E
ls entries/bouabid-2026; which python; python --version
```

```
Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
  shown with the problems.

  Attempts made before `pilot-19` were not asked for a finding's code or
  versions, and a finding without `versions` is about the version its attempt
  read.

  Attempts made before `pilot-18` did not rate their findings. A later review
  rated them from their statements, and its ratings are in each record under
  `findings_review`, apart from the attempt's own fields. A critical rating
  there counts as checked only when the review also checked it against the
  executed notebook's outputs (`confirmed`, with a `note` naming the cell).
- **`provenance`**: who is accountable, and for an agent the harness, model
  and this protocol's version.

If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
`README.md` and the notebook's summary carry this sentence: "A failure to
reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method."
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
f=open("fast.py").read()
a='''for low in (1, 2, 3):
    x = [r["after"]'''
assert a in f
f=f.replace(a,'''print("  they are (dataset and neuron, V/cm, mean dF of the last 100 ms, mean dF after the stimulus):", [(r["cell"], round(r["field"]), round(r["late"], 1), round(r["after"], 1)) for r in bad])
'''+a)
open("fast.py","w").write(f)
s=open("strobe.py").read()
a='''    print("   ", [p.strip() for p in mine[0]["desc"].split(". ") if "istance" in p][:2])
'''
assert a in s
s=s.replace(a,'''    print("   ", re.findall(r"[^.]*(?:gap|istance)[^.]*(?:\\.\\d[^.]*)*", mine[0]["desc"] + mine[0]["method"])[:2])
''')
s+='''#%% summary
expected = RESULTS
print(pd.DataFrame([dict(claim=k, outcome=v["outcome"], every_reading_agrees=v.get("all_readings_agree"), variants_agree_too=v.get("variants_agree")) for k, v in RESULTS.items()]).fillna("").to_string(index=False))
print(f"Run time so far: {(time.time() - began) / 60:.1f} minutes")
'''
s=s.replace("expected = RESULTS\n","")
open("strobe.py","w").write(s)
f=open("fast.py").read().replace("started = time.time()\nsessions","started = began = time.time()\nsessions"); open("fast.py","w").write(f)
E
grep -n "RESULTS\[" fast.py strobe.py | cut -c1-150
python3 - <<'E'
import pickle,re
S=pickle.load(open("/tmp/claude-1001/fast.pkl","rb")) if 0 else None
E
cat > /tmp/claude-1001/nb/chk.py <<'E'
from dev import *
S=M.load_fast()
for d in("001030","001031","001032"):
    s=next(x for x in S if x["ds"]==d); print(d,s["desc"],"\n",s["method"],"\n",s["shape"],s["rate"],"\n")
E
../v/bin/python chk.py x | cut -c1-2500
(../v/bin/python dev.py fast.py > out.txt 2>&1 & ../v/bin/python devs.py > outs.txt 2>&1 & wait); grep -n Traceback -A8 out.txt outs.txt; grep -n "they are (dataset" out.txt; sed -n '/finding-low-c/,/finding-tet/p;/## summary/,$p' outs.txt | cut -c1-300
```

```
fast.py:155:    RESULTS[claim] = dict(outcome=main, all_readings_agree=readings_agree, variants_agree=agree)
fast.py:395:    RESULTS[claim] = dict(outcome=main, all_readings_agree=t[t[""] == "reading"].outcome.nunique() == 1, variants_agree=t.outcome.nunique(
fast.py:620:RESULTS["figs1-eight-neurons"] = dict(outcome="reproduced" if len(names) == 8 else "not_reproduced")
fast.py:706:done = [RESULTS[c]["outcome"] == "reproduced" for c in three]
fast.py:707:print({c: RESULTS[c]["outcome"] for c in three})
fast.py:709:RESULTS["figs1-effects-same-as-fluovolt"] = dict(outcome=outcome, all_readings_agree=all(RESULTS[c]["all_readings_agree"] for c in three),
fast.py:730:RESULTS["figs2-neurons-tested"] = dict(outcome="reproduced" if count["TTX"] + count["vehicle"] >= 4 and count["vehicle"] >= 1 else "not_re
fast.py:731:print(RESULTS["figs2-neurons-tested"]["outcome"])
strobe.py:130:RESULTS["fig4-polarized-poles-face-electrodes"] = dict(outcome="reproduced" if ok.sum() > len(t) / 2 else "not_reproduced")
strobe.py:131:print(RESULTS["fig4-polarized-poles-face-electrodes"])
strobe.py:156:    RESULTS[claim] = dict(outcome=x.iloc[0], all_readings_agree=x.nunique() == 1)
strobe.py:308:    RESULTS[claim] = dict(outcome=x.iloc[0], all_readings_agree=x.nunique() == 1)
strobe.py:376:RESULTS["threshold-depolarization-estimate"] = dict(outcome="reproduced" if t.within[(t.O7 == "b") & (t.sine == "adopted")].any() else "
strobe.py:379:print(RESULTS["threshold-depolarization-estimate"])
001030 2 kHz stimulation of hippocampal neurons under 2.0V amplitude (measured as one polarity, V; peak-to-peak would be two-fold larger). Sine wave amplitude is gradually increased during the initial 0.25 s, then stays constant at the indicated voltage. Sine wave stimulation begins at 25 ms and lasts 2 s. For the employed electrode configuration, 1V translates into 36 V/cm. All experiments were performed in a low-conductance physiological solution containing (in mM): 140 NaGluconate, 5.4 KCl, 2 CaCl2, 1.5 
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("strobe.py").read()
import re
i=s.index('    print("   ", re.findall(r"[^.]*(?:gap'); j=s.index("\n",i)
s=s[:i]+'pass'+s[j:]
s=s.replace("    pass\n","").replace("pass\n    print(\"    frames","    print(\"    frames")
s=s.replace('''#%% finding-tetrodotoxin-text''','''gap = lambda text: re.findall(r"[\\d.]+ ?.?m inter-electrode gap|Distance between electrodes [\\d.]+ mm", text)
print("Electrode gap in the files (the paper: 120 um):", {d: gap(next(s["desc"] for s in sessions if s["ds"] == d)) for d in M.SMALL}, {d: gap(next(m["desc"] for m in items if m["ds"] == d)) for d in ("001273", "001274")})
#%% finding-tetrodotoxin-text''')
open("strobe.py","w").write(s)
E
sed -n '/finding-low-cond/,/finding-tetro/p' strobe.py; ../v/bin/python devs.py > outs.txt 2>&1; grep -n Traceback -A8 outs.txt; grep "Electrode gap" outs.txt
sed -n '/^#%% claim:fig3b/,$p' /dev/null; cd  grep -n "claim_sections\|tags\|Result:" tools/entry.py | head -30; grep -n "properties" -A3 schemas/attempt.schema.json | head -5; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s["properties"]["findings"],indent=0)[:3500]); print(json.dumps(s["properties"]["outcomes"])[:3500])
E
```

```
#%% finding-low-conductivity-metadata
for d in ("001030", "001031"):
    mine = [s for s in sessions if s["ds"] == d]
    print(d, "| species:", {s["species"] for s in mine}, {s["strain"] for s in mine}, "| subject text:", {s["about"] for s in mine})
    print("   ", len({s["subject"] for s in mine}), "subjects for", len({s["neuron"] for s in mine}), "neurons, one per neuron and voltage:", sorted({s["subject"] for s in mine})[:6])
    print("    frames and duration, s:", {s["shape"][0]: round(s["shape"][0] / s["rate"], 2) for s in mine}, "; the stimulus runs from 0.025 to 2.025 s")
print("001035 | species:", {s["species"] for s in sessions if s["ds"] == "001035"}, "| subject text:", {s["about"] for s in sessions if s["ds"] == "001035"})
gap = lambda text: re.findall(r"[\d.]+ ?.?m inter-electrode gap|Distance between electrodes [\d.]+ mm", text)
print("Electrode gap in the files (the paper: 120 um):", {d: gap(next(s["desc"] for s in sessions if s["ds"] == d)) for d in M.SMALL}, {d: gap(next(m["desc"] for m in items if m["ds"] == d)) for d in ("001273", "001274")})
#%% finding-tetrodotoxin-text
Electrode gap in the files (the paper: 120 um): {'001030': [], '001031': [], '001032': ['140 μm inter-electrode gap'], '001033': ['140 μm inter-electrode gap'], '001034': ['140 μm inter-electrode gap'], '001035': [], '001271': [], '001272': []} {'001273': ['Distance between electrodes 1.4 mm'], '001274': ['Distance between electrodes 0.12 mm']}
37:markdown cell that begins "**Result:" and everything from the "## Summary"
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
403:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
470:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
552:        for tag in cell.get("metadata", {}).get("tags", []):
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
16:  "properties": {
17-    "schema_version"
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/nb/content.py <<'E'
FRAME = ("The soma emission F is the mean of the whole stored 16 x 16 frame, not of an Otsu outline (O1). The files hold the movies "
         "cropped to the soma, and ROIs stored in the dataset come before any reading (claims file). In these frames the outlines of O1 "
         "pick strips or specks of membrane (median 36 of 256 pixels) and fire the AP rule in 42% of sessions with tetrodotoxin; both are shown as variants.")
APS = ("Assumption: the peaks and lowest points of O3 are read on a 1-ms (3-frame) running mean, as the criterion ignores anything narrower than 1 ms. "
       "Read on single frames, reading (b) finds an AP in 35% of the sessions with tetrodotoxin or no stimulus, against 0% on the running mean. The literal rule is shown as a variant (b0).")
F0 = "The first frame of every movie, 2 to 4 times brighter than the rest, is left out of F0, which the paper does not mention."
FIELD = ("The field is half the peak-to-peak volts of the files times 36 V/cm (O6). The files say that the amplitude delivered was somewhat smaller, by a "
         "frequency-dependent factor that they do not give, so the fields are upper bounds.")
CELLS = ("001034 repeats 001032 recording by recording and is counted once, so part 3 of the series is missing. Sessions filed under the wrong "
         "neuron in 001032 (part of 13_1, one of 14_1, one of 5_1) are assigned by their image.")
FAST = [FRAME, APS, F0, CELLS]
ROI = ("The files hold no ROIs, so they were rebuilt from the RATIO image (O9), and a reference region of the brightest non-reacting background tiles stands for the paper's debris ROI (assumption).")
FLASH = "Images taken without a laser flash, which the paper does not mention, are left out: most first images, and 97 others in 245 recordings."
N17 = "The dataset holds 17 combinations of cell and field direction, not 19. Two of them were recorded at 60 and 100 V, not at 40 V."
FIT = "The readings of O8 to O10 disagree. Assumption: the best supported ones are adopted (scaled by the reference region, pixels beyond half the extreme, unweighted fits, free discharge amplitude)."
CSENS = ("The waves are read as 36 V/cm per V of one polarity (126 V/cm at 7 V peak-to-peak), the pulse as 257 V/cm per 10 V. One cell had a 15 V pulse and one a 5 V wave. The paper's 136 V/cm is shown as a variant.")
REPS = "One pulse recording per cell (two in one cell) and three to five of each wave, where the paper gives 4 to 12 repeats."
O7 = "The readings of O7 disagree. Assumption: only neurons whose threshold is bracketed by a session at most 10% lower enter the mean (O7 b, best supported)."
PAUSE = "The files do not mark when the vehicle was applied. Assumption: it is the last pause of more than 150 s between sessions (the paper gives about 5 min)."

P, N, R, B = "partially_reproduced", "not_reproduced", "reproduced", "blocked"
C = {}


def claim(id, outcome, text, dev=(), assumed=False, measured=None, blocked=None, cell=None):
    C[id] = dict(outcome=outcome, text=text, dev=list(dev), assumed=assumed, measured=measured, blocked=blocked, cell=cell or f"claim:{id}")


claim("ap-amplitude-duration", P, "The mean peak over the 60 neurons with APs above 5% is 11.0 ± 0.4% for the first AP of each session, within 11.3 ± 0.9%; over every AP it is 10.0 ± 0.3%. The duration "
      "is not 8 ± 0.7 ms under either measure. From the start of the rise to the first return to F0 it is 23.1 ms (first AP) or 20.3 ms (every AP), and at half height 4.1 or 5.2 ms. The two "
      "measures lie on either side of the paper's value. The four readings agree on this; the small eroded outline does not.",
      FAST + ["All 60 neurons are used, as the paper does not identify its 22.", "The start of the rise is the last frame within a tenth of the rise from the foot (standard choice)."], True, [10.0, 20.3])
claim("fig1-pure-sine-excites-all", N, "At 2 kHz 28 of 29 neurons fired (97%), but at 20 kHz 15 of 17 did (88%), below the 90% the criterion asks for. The two silent neurons were tested up to 288 and 324 V/cm. "
      "One more neuron would have met the bound. Two variants do: the literal single-frame rule, which also fires without a stimulus, and the eroded outline, which exists in only 10 of the 17 neurons.",
      FAST + [FIELD], True, 88)
claim("fig1-onset-delay", N, "The median latency at threshold is 61.6 ms over 43 neurons and carriers, below the range of 90 to 220 ms; 15 of the 43 lie between 100 and 200 ms. The delay is 47 ms at 2 kHz and 123 ms at 20 kHz, so "
      "the paper's range holds for 20 kHz only. The other two parts hold: the latency falls with field in 38 of 38 cases, and 40 of 42 show sustained firing at some field. Every reading and variant agrees.",
      FAST + [FIELD], False, 61.6)
claim("fig1-max-rate-ceiling", N, "Under the adopted AP rule the median ceiling is 39.1 Hz and 9 of 29 neurons lie within 54 to 99 Hz, so neither reading of the range holds. The rate rises with field in all 32 cases, close to a "
      "line (median r2 0.97). With APs detected as peaks above 5% dF (O3 a) the median is 59 to 62 Hz, which would reproduce the claim, but only 5 of 29 neurons are then in the range, as "
      "small oscillations are counted as APs in others.",
      FAST + [FIELD, "The two readings of O3 disagree. Assumption: reading (b), a rise of 5% dF, is adopted as best supported."], True, 39.1)
claim("fig1-more-and-longer-aps", R, "Between the lowest field with APs and the field of the highest rate, the number of APs rises with field in 36 of 36 cases and their duration in 24 of 36 (to the return to F0) or 27 of 36 (at half height). "
      "Every reading and variant agrees.", FAST + [FIELD])
claim("fig1-excitation-block", P, "Seven neurons were tested above the field of their highest rate, all at 2 kHz, and 3 show sustained depolarization at their highest field. With the baseline before the stimulus (O4 a) it is 4 of 7, which would "
      "count as reproduced. The number of neurons tested high enough is small, and none was at 20 kHz.",
      FAST + [FIELD, "The two readings of O4 disagree. Assumption: reading (b), the baseline after the stimulus, is adopted as best supported."], True)
claim("fig1-20khz-needs-twice-the-field", N, "All 20-kHz thresholds are higher, by factors of 2.07 (1 AP) and 2.40 (5 APs) for unmodulated and 3.19 and 2.97 for modulated waves. Only the first is within 1.8 to 2.2. A test is not possible for modulated 1-AP "
      "thresholds, with one bracketed neuron at 20 kHz. With every neuron that reaches the count (O7 a) the ratios are 2.27, 2.44, 2.62 and 2.82, each with p < 0.0001, which is a partial reproduction. "
      "The files say that the delivered amplitude was smaller than stated, by a factor that depends on frequency; a larger loss at 20 kHz would bring the ratios down.",
      FAST + [FIELD, O7], True, 2.07)
claim("fig2d-5ap-above-1ap", N, "With bracketed thresholds the mean for 5 APs is above that for 1 AP in three of the four stimuli, but not for unmodulated 2 kHz (93 against 94 V/cm), as different neurons enter the two means (15 and 10). "
      "With every neuron (O7 a) all four hold. Within neurons the 5-AP threshold is strictly higher in 26 of 27, 10 of 11, 12 of 12 and 2 of 2, so the failure comes from the selection of neurons.",
      FAST + [FIELD, O7], True)
claim("fig2d-modulated-thresholds-higher", P, "Modulated thresholds are significantly higher for 20 kHz and 5 APs (+86 V/cm, p = 0.031, 11 and 2 neurons). For 2 kHz and 5 APs the difference is +11 V/cm (p = 0.37), and for 20 kHz and 1 AP only one modulated neuron is bracketed. "
      "No difference goes the other way significantly. Six of eight readings agree. In neurons tested with both waves, the modulated 2-kHz 1-AP threshold was higher in 11 of 12 and lower in none.",
      FAST + [FIELD, O7], True)
claim("threshold-2khz-unmodulated", N, "The mean threshold is 93.6 ± 13.7 V/cm for 1 AP (10 bracketed neurons) and 93.0 ± 7.6 V/cm for 5 APs; with every neuron it is 75.5 ± 6.0 and 88.9 ± 5.6. None is within 57.7 ± 3.6, and no reading or variant is. "
      "The recordings of one day come close: 58.3 ± 5.7 V/cm for 1 AP in the ten neurons of 001035. The delivered amplitude was lower than the files state, which would lower these values by an unknown factor. "
      "Twelve of 29 neurons fired at the lowest field tested, so their thresholds are upper bounds.",
      FAST + [FIELD], False, 93.6)
claim("fig2-modulated-locks-to-beats", P, "No session of 84 has more than ten APs, and in the 7 sessions with five or more, 97% of 112 APs fall within 12.5 ms of a beat's peak (per neuron 99%, p = 3e-12, chance 50%). Five sessions (6%) meet the rule for sustained depolarization, "
      "all by a rise under 1% dF, or because the trace falls after the stimulus; with the baseline before the stimulus it is one. The single APs just above threshold were not at random times either: 99% of them fall within the same window.",
      FAST + ["The files do not give the phase of the beats, and its two readings disagree (3% of APs near a peak if the wave starts at its maximum). Assumption: it starts at its minimum (best supported)."], True)
claim("fig2c-pure-more-aps", R, "At the same field, unmodulated waves gave more APs in 47 of 49 pairs and fewer in none (mean difference 3.9 APs, paired p = 4e-10), and their threshold was lower in 14 neurons and higher in none. Every reading and variant agrees.", FAST + [FIELD])
claim("fig3b-low-conductivity-halves-threshold", B, "No session of the dataset has a 250-ms sine wave in sodium gluconate. That solution appears only in 001030 (2-s ramped waves of 2 kHz) and 001031 (100-kHz pulses). "
      "In the NaCl sessions only 2 and 20 kHz were tested in more than one neuron. Not judged: the lowest field with an AP in the four neurons of 001030 averages 42.8 V/cm, against 75.5 V/cm for 250-ms waves in NaCl.", blocked="data_missing", cell="finding-no-250-ms-sessions-in-gluconate")
claim("fig3-extrapolated-threshold", B, "It depends on fig3b-low-conductivity-halves-threshold, whose sodium gluconate sessions are not in the dataset. Not judged: the NaCl mean times 2/16.4 is 11.4 V/cm for bracketed neurons and 9.2 for every neuron, "
      "against about 7 in the paper.", blocked="data_missing", cell="finding-no-250-ms-sessions-in-gluconate")
claim("fig3-not-heating", B, "No neuron was tested at 63 V/cm in both solutions, as the 250-ms sessions in sodium gluconate are not in the dataset; the criterion names this case. The paper's three temperature rises follow from its own values only if E squared is scaled by 2/pi "
      "(2.48, 1.27 and 4.10 C), as the claims file says.", blocked="other", cell="finding-no-250-ms-sessions-in-gluconate")
claim("fig3c-sustained-firing-2s", P, "In all four neurons some field gave APs in every 250-ms bin after the ramp or a count that rose with field, and parts (i) and (ii) hold in 4 of 4 by the criterion's test. The block at the highest field, "
      "with no AP after the ramp and a raised dF, is seen in 2 of 4 (c7 and c8), which is not more than half. The other two neurons still fired at their highest fields (72 and 52 V/cm), so they may not have been driven to a block.",
      [FRAME, APS, F0, "Two neurons (c6, c8) have no session without APs, so a line through the frames outside the stimulus was subtracted, as the criterion allows.",
       "The recordings of neuron c5 and some others end 0.1 s before the stimulus does; the bins end with them."])
claim("figs1-eight-neurons", N, "The dataset holds three neurons recorded with Di-8-ANEPPS, not eight. In all three the fields do not simply rise with session order.", [], False, 3)
claim("figs1-aps-as-emission-decrease", R, "In each of the three neurons the inverted traces give more APs than the traces as recorded (116 against 61, 86 against 14 and 63 against 3). Every reading and variant agrees; with peaks above 5 SD the traces as recorded give none.",
      [FRAME, APS, F0, "Three neurons, not eight."])
claim("figs1-near-threshold-delayed-aps", R, "At threshold the three neurons fired a median of 2, 1 and 1 APs, at 112, 63 and 169 ms, later than at higher fields (medians 2, 4 and 22 ms). The four readings agree, two variants do not.",
      [FRAME, APS, F0, FIELD, "Three neurons, not eight."], True)
claim("figs1-stronger-field-shorter-delay-sustained-firing", R, "The latency falls with field in all three neurons (Spearman -0.95, -0.24 and -0.86), and all three show sustained firing at some field. Every reading and variant agrees.",
      [FRAME, APS, F0, FIELD, "Three neurons, not eight."])
claim("figs1-culminates-in-sustained-depolarization", P, "One of three neurons (3_20240806) shows sustained depolarization at its highest field after more APs at a lower one. With the baseline before the stimulus (O4 a) a second does, which would count as reproduced; "
      "that baseline does not remove a slow drift of these traces.",
      [FRAME, APS, F0, FIELD, "Three neurons, not eight.", "The two readings of O4 disagree. Assumption: reading (b), the baseline after the stimulus, is adopted as best supported."], True)
claim("figs1-noisier-than-fluovolt", R, "The median AP height over the noise is 7.8 for Di-8-ANEPPS (3 neurons) and 12.8 for FluoVolt (28 neurons, p = 0.003). The noise alone is smaller for Di-8-ANEPPS (SD 0.55 against 0.89% dF), so the claim holds for the noise relative to the signal only, "
      "which is the reading the text supports.",
      [FRAME, APS, F0, "Three neurons with Di-8-ANEPPS, not eight.", "The two readings of the noise disagree. Assumption: AP height over the SD is adopted as best supported."], True)
claim("figs1-effects-same-as-fluovolt", P, "Two of the three claims this one rests on are reproduced and the third partially. The 1-AP threshold was 48.0 ± 6.0 V/cm with Di-8-ANEPPS and 75.5 ± 6.0 with FluoVolt; the difference of -27.5 V/cm has a 95% interval of -65.7 to 10.8. "
      "It gives no sign that FluoVolt lowers thresholds.",
      [FRAME, APS, F0, FIELD, "Three neurons with Di-8-ANEPPS, not eight.", "It rests on the assumption of figs1-culminates-in-sustained-depolarization (O4 b)."], True)
claim("figs2-neurons-tested", R, "The dataset holds 20 neurons, 6 with tetrodotoxin, 12 with vehicle and 2 in which no change of solution can be seen. Both readings hold.",
      [PAUSE], False, 6)
claim("figs2-before-firing-then-depolarization", R, "All 20 neurons fired, and 14 of 20 show sustained depolarization at the highest field before the change, with more APs at a lower field. The readings give 12 to 14 of 20; the small outlines of O1 give fewer.",
      [FRAME, APS, F0, PAUSE], True)
claim("figs2-depolarization-reversible", N, "In the experiments of Figures 1 and 3, which decide the claim, 9 of 12 sessions with sustained depolarization return below half of it (75%, 90% needed). The three that do not come from two neurons, 12_1 (180 and 270 V/cm) and 9_1 (135 V/cm). "
      "In 001271 all 38 do, and over both sets the depolarization halves within a median of 1.9 ms. So it usually reverses at once, with exceptions in two neurons.",
      FAST + [PAUSE], True)
claim("figs2-ttx-abolishes-aps", R, "In all six neurons, none of the 31 pairs of sessions at fields that evoked APs before has an AP after tetrodotoxin (278 APs before, 0 after). The variants that fire on noise find a few.", [FRAME, APS, F0], True)
claim("figs2-ttx-blocks-sustained-depolarization", R, "Sustained depolarization was present before tetrodotoxin in all six neurons and absent after it at all 9 fields. The mean dF of the last 100 ms fell from between 0.5 and 5.3% to below zero in every pair (paired p = 0.0006).", [FRAME, APS, F0])
claim("figs2-vehicle-keeps-response", N, "All 12 vehicle neurons still fired after the change. Of the 7 with sustained depolarization at their highest shared field, 5 kept it. The two that lost it (5_20240801 and 8_20240801) fired more APs at that field "
      "instead (8 and 9, 5 each before), at lower rates, which fits a loss of sensitivity with time and not an effect of the vehicle.",
      [FRAME, APS, F0, PAUSE], True)
claim("fig4-polarized-poles-face-electrodes", R, "The most depolarized and most hyperpolarized pixels lie on opposite sides of the cell's centroid along the field in all 13 experiments whose direction is given, 76% of all 17. The image changes by a median of 7.5% at the extremes and 1.0% "
      "in the parts of the cell more than 110 pixels from the centre. With a centroid that includes second neurons joined by neurites, 7 of 13 pass.",
      [N17, ROI, FLASH, "The direction is not given for four experiments and the polarity for none, so the polarity is not checked. Without shape labels all experiments are taken together, as the criterion says.",
       "Assumption: the centroid is that of the outline within 128 pixels of the image centre, where the neuron was placed, as neurites join some outlines to a second neuron."], True)
claim("fig4-orientation-time-constants", B, "The files do not say which cells are elongated or how they lie to the field, and the direction is missing for four experiments. The labels were made by eye, and the claims file asks that they come from the dataset. "
      "Not judged: of the four cells imaged in both directions, the charging time constants differ by at most 1.4-fold.", blocked="metadata_insufficient", cell="finding-no-shape-cell-or-roi-labels")
claim("fig4-no-pole-difference", N, "The maximum change (p = 0.18) and the discharging time constant (p = 0.19) do not differ between the poles, but charging is slower at the anode pole by 0.39 us (95% interval 0.05 to 0.73, p = 0.029), and one difference is enough to fail. "
      "The readings split: 5 of 16 find a difference and 11 none. The unscaled ones among these have intervals of several us, so their lack of a difference says little.",
      [N17, ROI, FLASH, FIT], True)
claim("fig4-discharging-slower", P, "Discharging is slower than charging by 0.58 us over both poles (p = 9e-5), in 29 of 34 cases, as the paper says. The exception for elongated cells aligned with the field cannot be tested without the labels, so partial is the most the "
      "criterion allows. The difference is clear at the cathode pole (0.92 us, p = 3e-5) and not at the anode pole (0.23 us, p = 0.2). Unscaled data do not show it.",
      [N17, ROI, FLASH, FIT], True)
claim("fig4-pooled-time-constants", N, "The means are 0.57 and 1.50 us (charging and discharging) at the cathode pole and 0.96 and 1.20 us at the anode pole. None of the four is within the paper's error, and no reading has more than one. The median charging constants, 0.57 and 0.70 us, "
      "are near the paper's 0.70 and 0.65 us. The single experiments are noisy, which shows in standard errors two to three times the paper's.",
      [N17, ROI, FLASH], False, [0.57, 1.50, 0.96, 1.20])
claim("fig4-full-charge-within-3us", N, "By the fits, 95% of full charge takes a median of 1.8 us, and 29 of 34 poles reach it within 3 us, but the longest takes 7.4 us. The criterion's adopted reading asks for every cell. No reading meets it. The group that reading (b) needs cannot be identified. "
      "The long values come from single noisy fits of a 2-us pulse, so they do not show that such cells charge slowly.",
      [N17, ROI, FLASH])
claim("fig5-carrier-antiphasic", B, "The files do not say which recording is cell C7. Six cells have waves at both rates. The regressions of fig6c-sine-sensitivity show the two poles moving in opposite phase in all nine cells, but the test of this claim is met by one of the six at 100 Hz and by none at 154 Hz: the "
      "correlation between the poles is dominated by noise that both share.", blocked="metadata_insufficient", cell="blocked-c7-c8")
claim("fig5-whole-cell-depolarization", B, "The files do not say which recording is cell C7. Of the six candidates only 7_20240523 depolarizes at both poles and both rates (+1.4 and +1.0% at 100 Hz, +1.0 and +0.7% at 154 Hz, p < 0.02). In the other five no pole does so significantly.",
      blocked="metadata_insufficient", cell="blocked-c7-c8")
claim("fig5-sine-asymmetry-c7", B, "The files do not say which recording is cell C7. One of the six candidates, 7_20240523, has the asymmetry described: ROI 2 responds 47% less than ROI 1 to the pulse and 93 to 94% less to the waves (the paper 30% and up to 90%). Naming it C7 for that reason would make the test circular.",
      blocked="metadata_insufficient", cell="blocked-c7-c8")
claim("figs3-sine-asymmetry-c8", B, "The files do not say which recording is cell C8. None of the six candidates has the described values for both stimuli: ROI 1 is never the smaller one with the pulse.",
      blocked="metadata_insufficient", cell="blocked-c7-c8")
claim("fig5fg-no-migration", B, "The 16 ROIs of Figure 5E and the identity of cell C7 are not in the files.", blocked="metadata_insufficient", cell="blocked-c7-c8")
claim("fig6b-pulse-sensitivity", N, "Computed as the paper describes, the pulse sensitivity averages 13.7 ± 1.0% per kV/cm over the 18 ROIs (range 7.7 to 21.5), half of the paper's 28 ± 2.5. No reading comes near. Subtracting the level that the camera gives without light, which the paper does not mention, "
      "gives 25.8 ± 2.1% (13.8 to 40.3), within the paper's error and range. That level is almost half of the recorded emission here, so the paper's values probably include such a subtraction.",
      [ROI, FLASH, CSENS, REPS], False, 13.7)
claim("fig6c-sine-sensitivity", P, "The emission follows the field with p < 0.0001 at both poles in 8 of 9 cells, as in the paper. The sensitivities run from 0.9 to 13.1% per kV/cm, and one falls below the range of 1.35 to 31.2. With the camera's level subtracted they run from 2.2 to 24.3 and the claim is reproduced. "
      "The regression on one value per carrier cycle (O12 b) reaches the bound in no cell.",
      [ROI, FLASH, CSENS, REPS, "The readings of O8, O9 and O12 disagree. Assumption: the best supported ones are adopted (scaled, pixels beyond half the extreme, dF on the instantaneous field).",
       "The files do not give the wave's phase. As drawn in Figures S3C and S3D, the beat is |sin(pi f t)| and the carrier starts at zero."], True)
claim("fig6d-sine-less-than-pulse", P, "The sine sensitivity is smaller than the pulse sensitivity in all 18 ROIs, and it is 38% of it on average, within the tolerance of the paper's 42%. The mean itself, 5.2 ± 0.7% per kV/cm, is less than half of 11.8 ± 1.7. With the camera's level subtracted it is 9.9 ± 1.4%, still just outside. "
      "All 24 readings give this outcome.",
      [ROI, FLASH, CSENS, REPS], False, [5.2, 38])
claim("threshold-depolarization-estimate", N, "The threshold of 93.6 V/cm times 5.2% per kV/cm gives 0.49%, or 4.9 mV, below 0.68 ± 0.11%. The two factors differ from the paper's in opposite directions. No reading is within the tolerance (0.30 to 0.52% with bracketed thresholds). "
      "The variant with the camera's level subtracted and every neuron's threshold gives 0.75%.",
      [FRAME, APS, FIELD, CELLS, ROI, FLASH, CSENS], False, [0.49, 4.9])
E
cd /tmp/claude-1001/nb; ../v/bin/python - <<'E'
import yaml,sys; sys.path.insert(0,".")
import content as c
cl=[x["id"] for x in yaml.safe_load(open("claims/semenov-2025.yaml"))["claims"]]
print(len(cl),set(cl)-set(c.C),set(c.C)-set(cl))
from collections import Counter; print(Counter(v["outcome"] for v in c.C.values()))
E
../v/bin/pip list 2>/dev/null | grep -i "yaml\|nbformat"
```

```
Exit code 1
44 set() set()
Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("content.py").read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('''Five sessions (6%) meet the rule for sustained depolarization, "
      "all by a rise under 1% dF, or because the trace falls after the stimulus; with the baseline before the stimulus it is one.''','''Five sessions (6%) meet the rule for sustained depolarization: "
      "one with a plateau of 5.9% dF, and four at the level before the stimulus whose trace falls after it; with the baseline before the stimulus (O4 a) only the first is left.''')
r('''In all four neurons some field gave APs in every 250-ms bin after the ramp or a count that rose with field, and parts (i) and (ii) hold in 4 of 4 by the criterion's test.''','''All four neurons fired in every 250-ms bin after the ramp at some field, with a number of APs that first rose with field (parts i and ii).''')
open("content.py","w").write(s)
E
cat > build.py <<'E'
import json,re,sys,yaml,textwrap
sys.path.insert(0,"/tmp/claude-1001/nb"); import content as K
ROOT=""; EN=ROOT+"entries/semenov-2025/"
claims=yaml.safe_load(open(ROOT+"claims/semenov-2025.yaml"))["claims"]; Q={c["id"]:c for c in claims}
sys.path.insert(0,EN)
V=dict(re.findall(r'"(\d{6})": "([\d.]+)"',open(EN+"membrane.py").read()))
label={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked"}
def parse(p):
    x=re.split(r"^#%% (.*)\n",open("/tmp/claude-1001/nb/"+p).read(),flags=re.M)[1:]; return list(zip(x[::2],x[1::2]))
F,S=parse("fast.py"),parse("strobe.py")
low=[c for c in S if c[0]=="finding-low-conductivity-metadata"]
S=[c for c in S if c[0]!="finding-low-conductivity-metadata"]
tail=[c for c in S if c[0] in("finding-tetrodotoxin-text","finding-unrelated-dataset")]; summ=[c for c in S if c[0]=="summary"]
S=[c for c in S if c not in tail+summ]
cells=[]
md=lambda t: cells.append(dict(cell_type="markdown",metadata={},source=t.strip()))
def code(src,*tags): cells.append(dict(cell_type="code",metadata={"tags":list(tags)} if tags else {},execution_count=None,outputs=[],source=src.strip()))
def res(i):
    c=K.C[i]; md(f"**Result: {label[c['outcome']].lower()}{' by ' + c['blocked'] if c['blocked'] else ''}.** " + c["text"] + (" The outcome rests on an assumption (see the differences in the Summary)." if c["assumed"] else ""))
def quote(i): return f"> {Q[i]['statement'].strip()}"
def short(i): return Q[i]["statement"].split(". ")[0]
doi=lambda d: f"[{d}](https://doi.org/10.48324/dandi.{d}/{V[d]})"
md(f"""# Semenov et al. (2025): excitation of neurons by high-frequency sine waves

Reproduces findings of Semenov, Kim, Silkuniene and Pakhomov (2025), "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical Science 6, 102660, [doi:10.1016/j.xcrp.2025.102660](https://doi.org/10.1016/j.xcrp.2025.102660).

**Text.** The claims file was written from the NIH author manuscript (PMC12320893) with its supplement. The paper links no code.

**Data.** The eleven dandisets listed for the paper, streamed from the DANDI archive:

| Dandiset | Version | Holds | Used for |
|---|---|---|---|
| 001032 | {V['001032']} | APs during 250-ms sine waves, part 1 | Figures 1 and 2 |
| 001033 | {V['001033']} | part 2 | Figures 1 and 2 |
| 001034 | {V['001034']} | part 3, a copy of part 1 | the check for copies only |
| 001035 | {V['001035']} | part 4 | Figures 1 and 2 |
| 001030 | {V['001030']} | 2-s sine waves, sodium gluconate | Figure 3C |
| 001031 | {V['001031']} | 100-kHz pulses, sodium gluconate | data check only |
| 001271 | {V['001271']} | tetrodotoxin and vehicle | Figure S2 |
| 001272 | {V['001272']} | Di-8-ANEPPS | Figure S1 |
| 001273 | {V['001273']} | strobe imaging, 2-us pulses | Figure 4 |
| 001274 | {V['001274']} | strobe imaging, pulses and sine waves | Figures 5, 6 and S3 |
| 001048 | {V['001048']} | HEK cells | none, not data of this paper |

**Why these versions.** The paper cites none, so the most recent published version of each is pinned.

`membrane.py` holds the loading and the measures and says where each parameter comes from. F1 to F9 are the method details the paper fixes and O1 to O12 those it leaves open, as numbered in the header of the claims file. "Reading" means a reading the criterion names, "variant" anything else. The adopted reading comes first in every table.
""")
rows="\n".join(f"| {i+1} | `{c['id']}` | {'blocked, '+K.C[c['id']]['blocked'] if K.C[c['id']]['outcome']=='blocked' else 'tested'} |" for i,c in enumerate(claims))
md("## Claims\n\n| | Claim | |\n|---|---|---|\n"+rows)
md("## Data check: fast imaging\n\nEvery session of the eight datasets of fast imaging is read. A session is one movie of one neuron around one stimulus.")
INTRO={
"finding-duplicate-dataset":"### 001034 is a copy of 001032\n\nEach recording is compared by a checksum of its pixels. 001034 is titled part 3 of the series, but every one of its recordings is in 001032, under a subject name that ends in _3 and not in _1. It is left out below.",
"finding-neuron-labels":"### Sessions filed under the wrong neuron\n\nThe analysis treats a subject as one neuron. The image before the stimulus shows whether it is. In 001032 the image of 13_1 changes after 23:27, and the first session of 14_1 shows the cell that 13_1 shows from 23:34 on. The first session of 5_1 shows another cell than the rest. These are assigned by image (`true_cell` in `membrane.py`). Neuron 12_4 of 001035 also changes once, by its brightness and framing; its label is kept.",
"finding-unlit-and-first-frames":"### First frames, and sessions without light\n\nThe first frame of every movie is 2 to 4 times brighter than the next ones. It is left out of F0. Two sessions were recorded nearly without light and are left out; one loses its light before the end and is cut there.",
"finding-voltage-scale":"### What the stated volts mean\n\nThe files of 001030 give volts of one polarity, those of 001032 to 001035 peak-to-peak volts, both with 1 V = 36 V/cm. Those of 001271 and 001272 do not say which. The fields printed in the paper's Figures S1 and S2 can only be reached if they are peak-to-peak. All also say that the amplitude delivered was smaller, by a factor that depends on frequency and is not given.",
"setup2":"## Figures 1 and 2: action potentials during sine waves\n\n**Measures.** dF is taken over the whole stored frame, with F0 the mean before the stimulus (F1, O2 a). An AP is a rise of 5% dF over the lowest point since the last AP, 1 to 20 ms wide at half height (O3 b), read on a 1-ms running mean. Every test is run under the readings of O2 and O3 (and O4 where it applies), and under four variants: the two outlines of O1, and O3 (b) read on single frames (b0).",
"thresholds":"### Thresholds\n\nThe lowest field with at least one, or five, APs (F4). O7: (b) only neurons with a session at most 10% lower that has fewer APs, best supported; (a) every neuron.",
"finding-vehicle-not-marked":"## Figure S2: tetrodotoxin\n\nThe change to tetrodotoxin is told by the text of the sessions. The change to vehicle is not: the sessions before and after it have the same text. It is read as the last pause of more than 150 s between sessions (the paper gives about 5 min).",
"finding-no-250-ms-sessions-in-gluconate":"## Figures 3A and 3B: blocked\n\n"+"\n\n".join(quote(i) for i in("fig3b-low-conductivity-halves-threshold","fig3-extrapolated-threshold","fig3-not-heating"))+"\n\nThese need 250-ms sessions in the low-conductivity solution.",
"setup3":"## Figures 4 to 6: strobe imaging\n\nEach image of a strobe recording is one laser flash at a set delay from the stimulus. A 001273 experiment is one cell in one field direction with eight recordings, half of them taken in reverse order. Where a cell was recorded at two voltages the lower one is used. For 001274 the nine cells that have both a pulse and a modulated wave are C1 to C9, in an unknown order. The 2024-08 recordings of 001274, mostly with tetrodotoxin, are not described in the paper and not used.",
"finding-subject-dates":"### Dates in the subject names",
"finding-backward-files":"### Recordings stored in reverse order",
"finding-images-without-flash":"### Images without a laser flash\n\nIn these images the camera records its own level only, about 208 counts. They are left out everywhere, as they would enter F0 and the fits as drops of the emission.",
"figroi":"### ROIs\n\nThe datasets hold no ROIs. They are rebuilt from the RATIO image (F7, O9).",
"kinetics":"### Fits of charging and discharging (F8)",
"finding-no-shape-cell-or-roi-labels":"### Orientation: blocked\n\n"+quote("fig4-orientation-time-constants"),
"setup4":"## Figures 5, 6 and S3\n\nSensitivities (F9). Pulse: mean dF from 1 to 2 us, per kV/cm. Sine wave: slope of dF, less its LOESS fit, on the instantaneous field.",
"blocked-c7-c8":"### Cells C7 and C8: blocked\n\n"+"\n\n".join(quote(i) for i in("fig5-carrier-antiphasic","fig5-whole-cell-depolarization","fig5-sine-asymmetry-c7","figs3-sine-asymmetry-c8","fig5fg-no-migration"))+"\n\nThe files do not say which recordings these two cells are, and hold no ROIs. The measures are shown for the six cells with waves at both rates.",
"finding-low-conductivity-metadata":"## Figure 3C: two-second waves\n\nThe metadata of 001030 and 001031 differ from the paper (rat neurons) and from the data.",
"finding-tetrodotoxin-text":"## Further findings about the datasets\n\n### What the files say tetrodotoxin did",
"finding-unrelated-dataset":"### 001048 is not data of this paper\n\nIts archive record names the paper, but it holds calcium imaging of HEK cells. The paper has no such experiment and does not list it.",
}
AFTER={"finding-no-250-ms-sessions-in-gluconate":["fig3b-low-conductivity-halves-threshold","fig3-extrapolated-threshold","fig3-not-heating"],"finding-no-shape-cell-or-roi-labels":["fig4-orientation-time-constants"],
"blocked-c7-c8":["fig5-carrier-antiphasic","fig5-whole-cell-depolarization","fig5-sine-asymmetry-c7","figs3-sine-asymmetry-c8","fig5fg-no-migration"]}
SANE=iter(["The timing of the stimulus is not in the files as a signal. Strong waves show it: APs start within milliseconds of the stated onset, and the depolarization ends 250 ms after it.",
"The AP rule is checked where no AP can be. The frames are cropped to the soma, so the outlines of O1 have little to work on: Otsu's threshold picks strips of bright membrane."," ".join(["A movie is one stimulus series of one cell, and several are averaged."]),"The pulse must start 1 us into a recording and last 2 us."])
first=True; seen_strobe=False; done=set()
def emit(lst):
    global first
    for name,src in lst:
        if name in INTRO: md(INTRO[name])
        if name=="sanity":
            if first: first=False
            else: md(next(SANE)) 
            code(src,"sanity"); continue
        if name.startswith("claim:"):
            i=name[6:]; md(f"### {i}\n\n{quote(i)}\n\nQuote: \"{Q[i].get('quote','').strip()}\"" if Q[i].get("quote") else f"### {i}\n\n{quote(i)}")
            code(src,name); res(i); done.add(i); continue
        if name.startswith("finding-") or name.startswith("blocked-"): code(src,name)
        else: code(src)
        for i in AFTER.get(name,[]): 
            res_i=K.C[i]; md(f"**Result: blocked, `{res_i['blocked']}` ({i}).** "+res_i["text"]); done.add(i)
fi=[n for n,_ in F].index("claim:fig3c-sustained-firing-2s"); si=[n for n,_ in F].index("claim:figs1-eight-neurons"); la=[n for n,_ in F].index("finding-no-250-ms-sessions-in-gluconate")
emit(F[:fi]); emit(low); emit(F[fi:si]); emit(F[la:la+1]); md("## Figure S1: Di-8-ANEPPS"); emit(F[si:la])
emit(S); emit(tail)
assert done==set(K.C),set(K.C)^done
WARN="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
from collections import Counter
n=Counter(c["outcome"] for c in K.C.values())
table="| Claim | Outcome | Rests on an assumption |\n|---|---|---|\n"+"\n".join(f"| `{c['id']}` | {label[K.C[c['id']]['outcome']]}{' ('+K.C[c['id']]['blocked']+')' if K.C[c['id']]['blocked'] else ''} | {'yes' if K.C[c['id']]['assumed'] else ''} |" for c in claims)
code(summ[0][1])
md(f"""## Summary

Of {len(claims)} claims, {n['reproduced']} are reproduced, {n['partially_reproduced']} partially reproduced, {n['not_reproduced']} not reproduced and {n['blocked']} blocked.

{table}

{WARN}

### What holds and what does not

- **The main finding holds.** Unmodulated 2- and 20-kHz waves excite these neurons, stronger waves do so sooner and with more APs, modulated waves at the same field give fewer APs, and tetrodotoxin abolishes both the APs and the sustained depolarization.
- **Absolute values differ.** The 2-kHz threshold, the ceiling of the firing rate, the ratio of the 20-kHz to the 2-kHz thresholds, the time constants and the sensitivities of the dye do not match the paper's numbers.
- **Two unknown calibrations could explain part of this.** The files say the delivered amplitude was smaller than stated, by an amount that depends on frequency. And the dye's sensitivities agree with the paper's once the camera's level without light is subtracted, which the paper does not mention.

### How the analysis differs from the paper's

- {K.FRAME}
- {K.APS}
- {K.F0}
- {K.CELLS}
- {K.FIELD}
- {K.O7}
- {K.PAUSE}
- {K.N17}
- {K.ROI}
- {K.FLASH}
- {K.FIT}
- {K.CSENS}
- {K.REPS}

### What was found about the datasets

- 001034 is a copy of 001032, so part 3 of the series is not in the archive.
- In 001032 some sessions are filed under the wrong neuron.
- The delivered amplitudes are not given (001032 to 001035, 001271, 001272), and 001271 and 001272 do not say whether their volts are peak-to-peak.
- The 250-ms sessions in sodium gluconate (Figures 3A and 3B) and five of the eight Di-8-ANEPPS neurons (Figure S1) are missing.
- 001271 does not mark when the vehicle was applied. The text of the tetrodotoxin sessions of 001271 and 001274 says that the toxin caused sustained depolarization, which the data and the paper contradict.
- 001273 and 001274 hold no labels for cell shape, orientation, the cells of the figures or ROIs. Images without a laser flash are not marked.
- 001030 and 001031 name mouse neurons where the paper has rat neurons, and use one subject for each neuron and voltage.
- 001048 is linked to this paper but does not belong to it.
""")
nb=dict(nbformat=4,nbformat_minor=5,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),language_info=dict(name="python")),cells=[dict(c,id=f"cell-{i:03d}",source=c["source"].splitlines(True)) for i,c in enumerate(cells)])
json.dump(nb,open(EN+"reproduce_semenov_2025.ipynb","w"),indent=1,ensure_ascii=False); open(EN+"reproduce_semenov_2025.ipynb","a").write("\n")
open(EN+"requirements.in","w").write("h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\n")
rel="".join(f"- id: dandi:{d}/{V[d]}\n  relation: uses_data\n" for d in sorted(V))
open(EN+"entry.yaml","w").write(f"""schema_version: 1
name: semenov-2025
type: reproduction
title: Excitation of hippocampal neurons by high-frequency sine waves (Semenov et al. 2025)
description: Tests the findings of Semenov, Kim, Silkuniene and Pakhomov (2025) on their eleven dandisets.
  Fast voltage imaging of cultured neurons gives action potentials, firing rates and thresholds for
  sine waves of 2 and 20 kHz, unmodulated or modulated at 20 Hz, and the effect of tetrodotoxin.
  Strobe imaging gives the charging of the membrane by 2-us pulses and by single beats of a sine wave.
license: Apache-2.0
notebooks:
- path: reproduce_semenov_2025.ipynb
  title: Reproducing Semenov et al. (2025) from eleven dandisets
  runtime_minutes: 7
helpers:
- membrane.py
related:
{rel}- id: doi:10.1016/j.xcrp.2025.102660
  relation: reproduces
""")
open(EN+"README.md","w").write(f"""# Semenov et al. (2025) from eleven dandisets

Tests the findings of [Semenov, Kim, Silkuniene and Pakhomov (2025)](https://doi.org/10.1016/j.xcrp.2025.102660) on the
dandisets listed for the paper: fast voltage imaging of cultured hippocampal neurons during sine waves of 2 and 20 kHz
({', '.join(doi(d) for d in ('001030','001031','001032','001033','001034','001035','001271','001272'))}) and pulsed laser
strobe imaging of membrane charging ({doi('001273')}, {doi('001274')}). {doi('001048')} is linked to the paper but does not
hold its data. Of {len(claims)} claims, {n['reproduced']} are reproduced, {n['partially_reproduced']} partially reproduced, {n['not_reproduced']} not reproduced and {n['blocked']} blocked.

{table}

{WARN}

**Checks that passed.** The stated onset and length of the 250-ms stimulus and of the 2-us pulse match the responses. The rule
for action potentials finds none in recordings with tetrodotoxin or before the stimulus. Apart from 001034, no recording read
is deposited twice.

**Checks that failed.** 001034 is a copy of 001032, and some sessions of 001032 are filed under the wrong neuron. The files
give no delivered amplitudes, no shape or cell labels for the strobe recordings, and do not mark images without a laser flash.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/semenov-2025-06.yaml`](../../attempts/semenov-2025-06.yaml).

- `reproduce_semenov_2025.ipynb`: the analysis. About seven minutes, five of them streaming.
- `membrane.py`: loading from DANDI, detection of action potentials, ROIs, fits and sensitivities, with the source of each parameter.
""")
print(len(cells),"cells",n)
E
python3 build.py && cd  && python tools/entry.py lock entries/semenov-2025 2>&1 | tail -5; ls entries/semenov-2025; python tools/entry.py check entries/semenov-2025 2>&1 | tail -30
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/build.py", line 96, in <module>
    emit(S); emit(tail)
    ~~~~^^^
  File "/tmp/claude-1001/nb/build.py", line 85, in emit
    else: md(next(SANE))
             ~~~~^^^^^^
StopIteration
ls: cannot access 'entries/semenov-2025': No such file or directory
python: can't open file '/tmp/claude-1001/nb/tools/entry.py': [Errno 2] No such file or directory
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
import re
s=open("build.py").read()
i=s.index("SANE=iter("); j=s.index("first=True; seen")
s=s[:i]+'''SANE=iter(["The timing of the stimulus is not in the files as a signal. Strong waves show it: APs start within milliseconds of the stated onset, and the depolarization ends 250 ms after it.",
"The AP rule is checked where no AP can be. The frames are cropped to the soma, so the outlines of O1 have little to work on: Otsu's threshold picks strips of bright membrane.",
"### Data check: strobe imaging","The recordings of an experiment are averaged, so they must show the same cell in the same place. They do, except that cell 5_20240523 moved by 8 and 7 pixels before its 100-Hz waves. ROIs that follow the cell are shown as a variant.",
"The pulse must start 1 us into a recording and last 2 us, in both datasets and in files of both orders."])
'''+s[j:]
body=s[s.index("md(f\"\"\"# Semenov"):]
new=re.sub(r"\*\*(?!Result)([^*\n{]+?)\*\*(?=[ \n])",r"\1",body)
s=s.replace(body,new)
s=s.replace('Figures 1 and 2: action potentials during sine waves\\n\\n**Measures.** ','Figures 1 and 2: action potentials during sine waves\\n\\n')
open("build.py","w").write(s)
E
grep -n '\*\*' build.py | cut -c1-120
python3 build.py && cd  && python tools/entry.py lock entries/semenov-2025 2>&1 | tail -5; ls entries/semenov-2025; python tools/entry.py check entries/semenov-2025 2>&1 | tail -30
```

```
19:    c=K.C[i]; md(f"**Result: {label[c['outcome']].lower()}{' by ' + c['blocked'] if c['blocked'] else ''}.** " + c["t
95:            res_i=K.C[i]; md(f"**Result: blocked, `{res_i['blocked']}` ({i}).** "+res_i["text"]); done.add(i)
173 cells Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})
wrote semenov-2025/requirements.lock.txt (Python 3.13, with hashes)
README.md
__pycache__
entry.yaml
membrane.py
reproduce_semenov_2025.ipynb
requirements.in
requirements.lock.txt
0 error(s)
```

**Agent**

The entry locks and passes the static check. Now the full run from a clean environment, which takes about 6 to 8 minutes because it streams all eleven datasets.

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/semenov-2025 > $TMPDIR/all.txt 2>&1; tail -15 $TMPDIR/all.txt; ls -la executed/semenov-2025; date -u
```

```
real	1m21.852s
user	0m43.629s
sys	0m3.989s

[31m---------------------------------------------------------------------------[39m
[31mNameError[39m                                 Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[24][39m[32m, line 8[39m
[32m      4[39m     print([33m"   "[39m, len({s[[33m"subject"[39m] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m mine}), [33m"subjects for"[39m, len({s[[33m"neuron"[39m] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m mine}), [33m"neurons, one per neuron and voltage:"[39m, sorted({s[[33m"subject"[39m] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m mine})[:[32m6[39m])
[32m      5[39m     print([33m"    frames and duration, s:"[39m, {s[[33m"shape"[39m][[32m0[39m]: round(s[[33m"shape"[39m][[32m0[39m] / s[[33m"rate"[39m], [32m2[39m) [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m mine}, [33m"; the stimulus runs from 0.025 to 2.025 s"[39m)
[32m      6[39m print([33m"001035 | species:"[39m, {s[[33m"species"[39m] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m sessions [38;5;28;01mif[39;00m s[[33m"ds"[39m] == [33m"001035"[39m}, [33m"| subject text:"[39m, {s[[33m"about"[39m] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m sessions [38;5;28;01mif[39;00m s[[33m"ds"[39m] == [33m"001035"[39m})
[32m      7[39m gap = [38;5;28;01mlambda[39;00m text: re.findall([33mr"[\d.]+ ?.?m inter-electrode gap|Distance between electrodes [\d.]+ mm"[39m, text)
[32m----> [39m[32m8[39m print([33m"Electrode gap in the files (the paper: 120 um):"[39m, {d: gap(next(s[[33m"desc"[39m] [38;5;28;01mfor[39;00m s [38;5;28;01min[39;00m sessions [38;5;28;01mif[39;00m s[[33m"ds"[39m] == d)) [38;5;28;01mfor[39;00m d [38;5;28;01min[39;00m M.SMALL}, {d: gap(next(m[[33m"desc"[39m] [38;5;28;01mfor[39;00m m [38;5;28;01min[39;00m items [38;5;28;01mif[39;00m m[[33m"ds"[39m] == d)) [38;5;28;01mfor[39;00m d [38;5;28;01min[39;00m ([
[... 12 more lines not kept]
```

**Agent**

The low-conductivity cell now runs before the strobe files are loaded, so one name wasn't defined yet. I'll test the notebook in its real cell order on cached data first, then repeat the full run.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("strobe.py").read()
a=', {d: gap(next(m["desc"] for m in items if m["ds"] == d)) for d in ("001273", "001274")})'
assert a in s
s=s.replace(a,')'); s=s.replace('for s in sessions if s["ds"] == d)) for d in M.SMALL}','for s in sessions if s["ds"] == d)) for d in M.SMALL if d != "001034"}')
open("strobe.py","w").write(s)
E
python3 build.py; cat > nbdev.py <<'E'
import json,pickle,sys,traceback
sys.argv=["x","x"]
from dev import *
import devs_c
nb=json.load(open("entries/semenov-2025/reproduce_semenov_2025.ipynb"))
g={"__name__":"nb"}; k[0]=200
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    print("\n########",i,c["metadata"].get("tags"))
    try: exec(compile("".join(c["source"]),str(i),"exec"),g)
    except Exception: traceback.print_exc()
E
cat > devs_c.py <<'E'
import pickle
import membrane as M
P=pickle.load(open("/tmp/claude-1001/strobe_p.pkl","rb")); W=pickle.load(open("/tmp/claude-1001/strobe_s.pkl","rb"))
I=pickle.load(open("/tmp/claude-1001/items.pkl","rb")); M.strobe_items=lambda: I
M.load_strobe=lambda t,*a: P+W
E
time ../v/bin/python nbdev.py > nbout.txt 2>&1; grep -n "Traceback" -A12 nbout.txt | head -40; tail -40 nbout.txt | cut -c1-200
```

```
173 cells Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})

real	0m25.597s
user	0m24.784s
sys	0m0.226s
373:fig2-modulated-locks-to-beats: partially_reproduced under the adopted reading; the 8 readings do NOT agree; see the table.Traceback (most recent call last):
374-  File "/tmp/claude-1001/nb/nbdev.py", line 10, in <module>
375-    try: exec(compile("".join(c["source"]),str(i),"exec"),g)
376-         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
377-  File "64", line 1, in <module>
378-NameError: name 'collections' is not defined. Did you forget to import 'collections'
379-
380-1 to 4 APs in the session - APs per 5 ms of the beat: [0, 0, 0, 3, 14, 42, 43, 9, 0, 0] ; within 12.5 ms of the peak: 99%
381-5 or more APs - APs per 5 ms of the beat: [0, 0, 2, 19, 30, 31, 26, 2, 2, 0] ; within 12.5 ms of the peak: 97%
382-Sessions with sustained depolarization or over ten APs: [('2_1', 2000.0, 198.0, 3, 5.9, 0.9, None), ('10_2', 2000.0, 72.0, 0, -0.7, 0.8, -1.5), ('10_2', 2000.0, 79.2, 0, -0.1, 0.7, -0.9), ('3_2', 2000.0, 75.60000000000001, 0, -0.7, 0.7, -1.5), ('3_2', 2000.0, 86.39999999999999, 1, -0.1, 0.8, -0.9)]
383-
384-######## 56 ['claim:fig2c-pure-more-aps']
385-        O1 O2 O3    outcome  pairs  pure more  fewer  mean difference paired p  pure threshold lower  higher
Publications named in it: none

[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sed -i 's/^import re$/import collections\nimport re/' fast.py; sed -n 1,8p fast.py; python3 build.py; ../v/bin/python nbdev.py > nbout.txt 2>&1; grep -c Traceback nbout.txt; cd  time python tools/entry.py all entries/semenov-2025 > $TMPDIR/all.txt 2>&1; tail -5 $TMPDIR/all.txt | cut -c1-500; ls -la executed/semenov-2025; date -u
```

```
#%% setup
import collections
import re
import time
import warnings
from itertools import product

import matplotlib.pyplot as plt
173 cells Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})
0

real	5m31.890s
user	5m58.834s
sys	0m46.725s
Installed kernelspec registry-semenov-2025 in executed/semenov-2025/.venv/share/jupyter/kernels/registry-semenov-2025
0 error(s)
pass  reproduce_semenov_2025.ipynb  (324 s)
total 2036
drwxr-xr-x 3 runner runner    4096 Dec 25 09:59 .
drwxr-xr-x 3 runner runner    4096 Dec 25 09:51 ..
[... 5 more lines not kept]
```

**Agent**

The clean run passes in 324 s. Now I'll compare its printed numbers with the ones behind my conclusions, and check its figures.

**Agent calls Bash**

```bash
cd  python - <<'E' > $TMPDIR/ex.txt
import json,base64,os
nb=json.load(open("executed/semenov-2025/reproduce_semenov_2025.ipynb")); n=0
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    print("\n########",i,c["metadata"].get("tags"))
    for o in c["outputs"]:
        if "text" in o: 
            print("".join(o["text"]) if o.get("name")!="stderr" else "STDERR "+"".join(o["text"]))
        if "image/png" in o.get("data",{}): n+=1; open(f"/tmp/claude-1001/nb/x{n:02d}.png","wb").write(base64.b64decode(o["data"]["image/png"]))
E
grep -n STDERR -A5 $TMPDIR/ex.txt | head; python3 - <<'E'
import os
strip=lambda p:[l.rstrip() for l in open(p) if l.strip() and not l.startswith("########") and "read in" not in l and "Run time" not in l]
a=strip(os.environ.get("TMPDIR","/tmp/claude-1001")+"/ex.txt"); b=strip("/tmp/claude-1001/nb/nbout.txt")
A,B=set(a),set(b); print(len(a),len(b)); print("only exec:"); [print(x[:230]) for x in a if x not in B][:40]; print("only dev:"); [print(x[:230]) for x in b if x not in A][:40]
E
```

```
898 898
only exec:
AP level by reading (b), half the median height of first APs, % dF: {'3_20240806': 2.36, '4_20240806': 2.03, '2_20240806': 1.87}
only dev:
AP level by reading (b), half the median height of first APs, % dF: {'3_20240806': 2.36, '2_20240806': 1.87, '4_20240806': 2.03}
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; ../v/bin/python -c "
from PIL import Image
import glob
fs=sorted(glob.glob('x*.png')); print(len(fs))
W=1000; ims=[Image.open(f).convert('RGB') for f in fs]; ims=[i.resize((W,int(i.height*W/i.width))) if i.width>700 else i for i in ims]
ims=[ims[k] for k in (2,3,7,8,9)]
o=Image.new('RGB',(W,sum(i.height for i in ims)),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save('c3.png'); print(o.size)"
```

```
12
(1000, 1417)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/c3.png"
}
```

Result: no output.

**Agent**

The clean run matches the cached one line for line. Next, a check of my written conclusions against the executed output.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "Extremes on opp\|Variant, centroid\|Median change over\|without a stated\|sustained depolarization in\|Electrode gap\|Correlation of each\|images without a flash\|Displacement" ex.txt | cut -c1-420; sed -n "/claim:fig4-polar/,/Extremes/p" ex.txt | grep -c True; sed -n "/claim:fig1-more/,/reproduced under/p" ex.txt | sed -n 2,4p; grep -n "Neurons in 001271\|recorded with Di-8\|Paired t test\|^fig.*adopted reading\|^ap-\|^figs.*adopted" ex.txt | cut -c1-220; grep -n "backward files\|forward files" ex.txt | cut -c1-250; sed -n "/finding-low-cond/,/finding-no-250/p" ex.txt | head -12 | cut -c1-300
```

```
427:Electrode gap in the files (the paper: 120 um): {'001030': [], '001031': [], '001032': ['140 μm inter-electrode gap'], '001033': ['140 μm inter-electrode gap'], '001035': [], '001271': [], '001272': []}
770:Correlation of each recording's mean image with that of its experiment: lowest 0.686, median over experiments of the lowest 0.994
772:Displacement of the mean image, over 3 pixels, by experiment: {'5_20240523': [(0, 0), (0, 0), (0, 0), (0, -1), (0, -1), (8, -7), (8, -7), (8, -7), (8, -7)], '7_20240523': [(0, 0), (0, 0), (0, -1), (0, -1), (0, -2), (0, -3), (0, -3), (0, -3), (0, -4)]}
797:001273: images without a flash: the first one acquired in 156 of 175 recordings, and 43 others, in 39 recordings. Emission of the cell in them 207 counts (range 166 to 211), in lit images 809
799:001274: images without a flash: the first one acquired in 38 of 70 recordings, and 54 others, in 36 recordings. Emission of the cell in them 208 counts (range 204 to 213), in lit images 467
827:Extremes on opposite sides of the centroid along the field: 13 of 13 experiments whose direction is given; of all 17, at least 13 (76%)
828:Variant, centroid over the whole outline, second neurons included: 7 of 13
829:The four without a stated direction: angle of the line between the extremes [72, 83, 86, 82] degrees (90 = vertical)
830:Median change over the parts of the cell more than 110 pixels from the centre (neurites): 1.0 %, at the extremes: 7.6 %
1111:001271, sessions with tetrodotoxin: mean dF of the last 100 ms of the stimulus -0.57% (against the end of the recording +0.29%), sustained depolarization in 0 of 71
13
        O1 O2 O3    outcome count rises duration to F0 rises (a) half-height width rises (b) outcome with (b)
reading  w  a  b reproduced       36/36                    24/36                       27/36       reproduced
reading  w  b  b reproduced       36/36                    25/36                       27/36       reproduced
164:ap-amplitude-duration: partially_reproduce
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^# WHERE THE PAPER/,/^schema/p' claims/semenov-2025.yaml | head -9; grep -n -i "photobleach\|background\|debris\|calibrat" paper/10.1016-j.xcrp.2025.102660.txt | cut -c1-300 | head; ls questions/semenov* 2>/dev/null; head -30 questions/README.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o -i ".\{160\}\(background\|debris\|subtract\|dark \|calibrated\|oscilloscope\|120-.m\|64 × 64\|laser flash\).\{160\}" paper/10.1016-j.xcrp.2025.102660.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; sed -i 's/changes by a median of 7.5% at/changes by a median of 7.6% at/' content.py
cat > record.py <<'E'
import sys,yaml,re
sys.path.insert(0,"/tmp/claude-1001/nb"); import content as K
ROOT=""
claims=yaml.safe_load(open(ROOT+"claims/semenov-2025.yaml"))["claims"]
V=dict(re.findall(r'"(\d{6})": "([\d.]+)"',open(ROOT+"entries/semenov-2025/membrane.py").read()))
NB="reproduce_semenov_2025.ipynb"; SER=["001032","001033","001034","001035"]
F=[]
def data(kind,sev,ds,text,cell=None,**k):
    F.append(dict(kind=kind,statement=text,severity=sev,datasets=ds,**(dict(notebook=NB,output=cell) if cell else {}),**k))
def paper(kind,text): F.append(dict(kind=kind,statement=text))
data("other","critical",["001034","001032"],"001034 (part 3 of the series) is a copy of 001032 (part 1). All 178 recordings have identical pixel values, start times and stimuli; only the subject names differ (1_3 for 1_1, and so on). An analysis that pools the parts counts 14 neurons twice, and the recordings that part 3 should hold are not in the archive.","finding-duplicate-dataset",about="data")
data("metadata_error","critical",["001032","001034"],"Some sessions are filed under the wrong subject. The nine 20-kHz sessions of 13_1 from 23:34 on and the first session of 14_1 (23:33) show one cell, which is neither the cell of the earlier sessions of 13_1 (image correlation 0.50) nor that of the later sessions of 14_1 (0.47). The first session of 5_1 (21:32) shows another cell than its other sessions (0.42). Correlations within a cell are 0.98 or more. The same sessions of 001034 are affected.","finding-neuron-labels")
data("metadata_insufficient","major",SER,"The volts in the files are not the amplitude that was delivered. The session descriptions say that it was somewhat smaller, and that frequency-dependent calibration factors \"will be reported separately after the calibration is completed\". They are not in the files. Fields and thresholds are therefore upper bounds, and the ratio of 20-kHz to 2-kHz thresholds cannot be corrected.","finding-voltage-scale")
data("metadata_insufficient","major",["001271","001272"],"The files do not say whether the volts are peak-to-peak or of one polarity, a factor of 2 in the field. 001030 uses one polarity and 001032 to 001035 peak-to-peak, all with the same factor of 36 V/cm per V. Only peak-to-peak volts give the fields printed in the paper's Figures S1 and S2 (13 of 13, against 4 of 13). The descriptions also say that the actual amplitude may be smaller.","finding-voltage-scale")
data("data_missing","major",["001032","001033","001035"],"The files hold no 250-ms sine-wave session in the low-conductivity sodium gluconate solution, so the experiments of the paper's Figures 3A and 3B are missing. Carriers between 2 and 20 kHz were recorded in one neuron only. They may be among the recordings that 001034 should hold.","finding-no-250-ms-sessions-in-gluconate")
data("data_missing","major",["001272"],"The dataset holds three neurons recorded with Di-8-ANEPPS. The paper reports eight.","claim:figs1-eight-neurons")
data("metadata_insufficient","major",["001271"],"The change to the vehicle solution is not marked. Sessions of the control neurons have the same text, \"without tetrodotoxin (vehicle control)\", before and after it. It can only be guessed from a pause of about 5 minutes, and in two of the 14 neurons without tetrodotoxin no such pause is seen.","finding-vehicle-not-marked")
data("metadata_error","major",["001271","001274"],"The text of every session with tetrodotoxin (71 in 001271, 112 in 001274) says that it \"abolished the action potentials and caused sustained depolarization\". The data of 001271 show no sustained depolarization in any of the 71, and the dataset's own description and the paper say that tetrodotoxin prevented it.","finding-tetrodotoxin-text")
data("metadata_insufficient","major",["001273","001274"],"The files hold no labels for the shape and orientation of the cells (Figure 4), for which recordings are the cells of Figures 5 and S3, and no ROIs. The position of the electrodes is given for only part of 001273 (not for the four cells of 2024-01-17) and not in 001274, and the polarity of the pulse is never given. The claims on orientation and on cells C7 and C8 cannot be tested.","finding-no-shape-cell-or-roi-labels")
data("metadata_insufficient","major",["001273","001274"],"Some images were taken without a laser flash and are not marked. They hold the camera's level only (about 208 counts). In the 245 recordings read, the first image acquired is one in 194, and 97 later images are. If they are averaged with the others they shift F0 and the time courses by several percent, which is the size of the response.","finding-images-without-flash")
data("metadata_insufficient","minor",["001273"],"Half of the recordings were made in a backward manner and store their images in that order, so their time axis runs against the event. Only the session description says so.","finding-backward-files")
data("other","minor",["001030","001031","001032","001033","001034","001035","001271","001272"],"The first frame of every movie is 2 to 4 times brighter than the next ones. This is not described and would raise F0. One session of 001035 (12_4, 20 kHz, 10 V) and one of 001272 (2_20240806, 5 V) were recorded nearly without light, and one of 001032 (3_1) loses its light before the end.","finding-unlit-and-first-frames",about="data")
data("metadata_error","major",["001030","001031"],"The files name E18 C57BL/6 mice as the source of the neurons. The paper used Sprague-Dawley rats only. Each combination of neuron and voltage is a subject of its own (17 subjects for 4 neurons, 10 for 2), so counting subjects gives the wrong number of neurons.","finding-low-conductivity-metadata")
data("metadata_error","minor",["001030","001031"],"Some recordings are shorter than the 2-s stimulus they describe. Those of 001030 with 6,000 frames last 1.91 s, and those of 001031 (600 frames) 0.19 s. The files do not say that the end is missing.","finding-low-conductivity-metadata")
data("metadata_error","minor",["001035"],"The subject description reads \"E18 C57BL/6 rat\". C57BL/6 is a mouse strain, the species field says Rattus norvegicus, and the paper used Sprague-Dawley rats.","finding-low-conductivity-metadata")
data("metadata_error","minor",["001032","001033","001034"],"The files give an electrode gap of 140 um. The Methods give 120 um.","finding-low-conductivity-metadata")
data("metadata_insufficient","minor",["001030","001032","001033","001035","001271","001272"],"The movies are 16 x 16 pixels and cropped to the soma. The Methods describe 64 x 64 pixels after binning. The soma cannot be outlined against a background in them, and the paper's own region cannot be rebuilt.","sanity")
data("metadata_error","minor",["001274"],"The names of the subjects of the last series end in 20240824, but their 136 sessions start on 2024-08-02.","finding-subject-dates")
data("data_missing","minor",["001273"],"The dataset holds 17 combinations of cell and field direction with a full set of recordings. The paper reports 19 experiments.","sanity")
data("other","minor",["001048"],"The archive record says that the dataset is published in this paper. It holds calcium imaging of HEK cells under strong hyperpolarization, which the paper does not describe, and the paper does not list it.","finding-unrelated-dataset",about="data")
paper("methods_unavailable","How were action potentials detected and their duration measured? The paper gives \"brief emission upticks\" above 5% dF of about 10 ms. Peaks above 5% over F0 give a ceiling of the firing rate of 59 to 62 Hz and rises of 5% one of 39 Hz. The mean duration is 20 to 23 ms to the return to F0 and 4 to 5 ms at half height, against 8 ms in the paper (ap-amplitude-duration, fig1-max-rate-ceiling).")
paper("methods_unavailable","Is F corrected for the camera's level without light, in particular in the strobe data? The Methods do not mention it. In 001274 this level is 45% of the recorded emission. Without a correction the pulse sensitivity is 13.7% per kV/cm, with it 25.8% (the paper 28%), and the sine sensitivity 5.2 and 9.9% (the paper 11.8%) (fig6b, fig6c, fig6d, threshold-depolarization-estimate).")
paper("methods_unavailable","Which neurons entered the mean thresholds of Figure 2D, is 57.7 V/cm the threshold for one or for five APs, and is the field computed from the generator's setting or from the amplitude measured at the electrodes? The settings in the files give 75.5 V/cm for one AP over all 28 neurons and 93.6 over the ten with a session just below threshold (fig1-20khz-needs-twice-the-field, fig2d claims, threshold-2khz-unmodulated).")
paper("methods_unavailable","What size were the ROIs, which debris region was used for scaling, were images without a laser flash removed, and were the fits of discharging made with a free amplitude and weights? The time constants depend on all of these (0.57 to 0.73 us for charging at the cathode pole and 0.96 to 1.01 at the anode pole when scaled, up to 6.5 us when not) (Figure 4 claims).")
paper("methods_unavailable","How was sustained depolarization judged, and against which baseline? With the level before the stimulus four of seven neurons show it at their highest field, with the level after the stimulus three of seven (fig1-excitation-block, figs1-culminates-in-sustained-depolarization).")
paper("methods_unavailable","Which dataset holds which figure, and which recordings are cells C1 to C9 and the 19 experiments of Figure 4? The paper lists ten dandisets without a mapping.")
paper("paper_inconsistency","The comparison of elongated cells parallel and perpendicular to the field is a paired t test with p < 0.001 in the Results and an unpaired one with p < 0.01 in the legend of Figure 4. The Results say that images run to 6 us after the pulse and the Methods to 5 us; the files of 001273 have 160 images, to 5 us after the end of the pulse.")
paper("paper_inconsistency","The adiabatic temperature rises (2.5, 1.24 and 4.1 C) follow from neither the peak field (3.89, 1.99 and 6.44 C) nor its RMS (1.95, 1.00 and 3.22 C). They match if E squared is scaled by 2/pi, the mean of a rectified sine wave and not of its square.")
out=[]
for c in claims:
    r=K.C[c["id"]]; o=dict(claim=c["id"],outcome=r["outcome"])
    if r["blocked"]: o["blocked_by"]=r["blocked"]
    o|=dict(notebook=NB,output=r["cell"])
    if r["measured"] is not None: o["measured"]=r["measured"]
    if r["assumed"]: o["assumed"]=True
    o["notes"]=r["text"]
    if r["dev"]: o["deviations"]=r["dev"]
    out.append(o)
rec=dict(schema_version=3,id="semenov-2025-06",datasets=[dict(archive="dandi",id=d,version=V[d],doi=f"10.48324/dandi.{d}/{V[d]}",relation="primary") for d in sorted(V)],
 paper="doi:10.1016/j.xcrp.2025.102660",date=__import__("datetime").date(2026,12,25),entry="semenov-2025",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51756464139")),
 outcomes=out,findings=F)
class D(yaml.SafeDumper): 
    def ignore_aliases(self,d): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
yaml.dump(rec,open(ROOT+"attempts/semenov-2025-06.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
print(len(out),len(F))
E
python3 build.py; python3 record.py; cd  sed -n 1,75p attempts/semenov-2025-06.yaml; python tools/entry.py check entries/semenov-2025 | tail; grep -c "—\|[Rr]ather" attempts/semenov-2025-06.yaml entries/semenov-2025/*.{md,py,ipynb,yaml}; grep -n "attempts" tools/*.py | grep -i "def \|valid" | head
```

```
173 cells Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})
44 28
schema_version: 3
id: semenov-2025-06
datasets:
-
archive: dandi
id: '001030'
version: 0.240520.1924
doi: 10.48324/dandi.001030/0.240520.1924
relation: primary
-
archive: dandi
id: '001031'
version: 0.240520.1924
doi: 10.48324/dandi.001031/0.240520.1924
relation: primary
-
archive: dandi
id: '001032'
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("record.py").read()
i=s.index("class D(yaml"); j=s.index("print(len(out)")
s=s[:i]+'''class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
class Q(str): pass
D.add_representer(Q,lambda d,x:d.represent_scalar("tag:yaml.org,2002:str",str(x),style="'"))
for d in rec["datasets"]: d["id"]=Q(d["id"])
for f in F:
    if "datasets" in f: f["datasets"]=[Q(x) for x in f["datasets"]]
yaml.dump(rec,open(ROOT+"attempts/semenov-2025-06.yaml","w"),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
'''+s[j:]
s=s.replace("In the 245 recordings read, the first image acquired is one in 194, and 97 later images are. If they are averaged with the others they shift F0 and the time courses by several percent, which is the size of the response.","Among the 245 recordings read, the first image acquired is such an image in 194, and 97 other images are. One of them among the 20 images before the pulse lowers F0 by about 3 to 4%, close to the size of the response.")
open("record.py","w").write(s)
E
python3 record.py; cd  python tools/entry.py check entries/semenov-2025 | tail; (time python tools/entry.py all entries/semenov-2025) > $TMPDIR/all.txt 2>&1; tail -7 $TMPDIR/all.txt | cut -c1-400; python tools/entry.py handover entries/semenov-2025; ls -R executed/semenov-2025/handover | head; date -u
```

```
44 28
0 error(s)
Installed kernelspec registry-semenov-2025 in executed/semenov-2025/.venv/share/jupyter/kernels/registry-semenov-2025
0 error(s)
pass  reproduce_semenov_2025.ipynb  (340 s)

real	5m48.108s
user	5m58.746s
sys	0m47.237s
wrote executed/semenov-2025/handover
executed/semenov-2025/handover:
membrane.py
reproduce_semenov_2025.ipynb
semenov-2025.yaml
Fri Dec 25 10:06:56 UTC 2026
```

**Agent calls Bash**

```bash
cd  rm -rf entries/semenov-2025/__pycache__; python - <<'E'
import json
nb=json.load(open("executed/semenov-2025/reproduce_semenov_2025.ipynb"))
t=[]
for c in nb["cells"]:
    if c["cell_type"]=="markdown": t.append("".join(c["source"])[:330])
    else: t+=["".join(o.get("text","")) if o.get("name")=="stderr" else "" for o in c["outputs"]]
print("\n--\n".join(x for x in t if x)[:16000])
h=json.load(open("executed/semenov-2025/handover/reproduce_semenov_2025.ipynb")); print("leaks", sum("**Result" in "".join(c["source"]) or "## Summary" in "".join(c["source"]) for c in h["cells"]))
E
find entries/semenov-2025 attempts/semenov-2025-06.yaml -newermt 2026-12-25 -type f; cat executed/semenov-2025/result.json; sed -n '/finding/,+22p' attempts/semenov-2025-06.yaml | tail -20
```

```
# Semenov et al. (2025): excitation of neurons by high-frequency sine waves

Reproduces findings of Semenov, Kim, Silkuniene and Pakhomov (2025), "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical Science 6, 102660, [doi:10.1016/j.xcrp.2025.
--
## Claims

| | Claim | |
|---|---|---|
| 1 | `ap-amplitude-duration` | tested |
| 2 | `fig1-pure-sine-excites-all` | tested |
| 3 | `fig1-onset-delay` | tested |
| 4 | `fig1-max-rate-ceiling` | tested |
| 5 | `fig1-more-and-longer-aps` | tested |
| 6 | `fig1-excitation-block` | tested |
| 7 | `fig1-20khz-needs-twice-the-field` |
--
## Data check: fast imaging

Every session of the eight datasets of fast imaging is read. A session is one movie of one neuron around one stimulus.
--
[... 249 more lines not kept]
```

**Agent**

One number in my text can't be right: 7 sessions with at most ten APs each can't add up to 112 APs. I'm checking that column.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; awk '/^#%% claim:fig2-mod/{p=1} /^#%% claim:fig2c/{p=0} p' fast.py | cut -c1-420; sed -n '/claim:fig2-mod/,+3p' nbout.txt
```

```
#%% claim:fig2-modulated-locks-to-beats
def test(**reading):
    peaks = reading.pop("peaks", "min")
    rows = [r for r in features("sine", **reading).rows if r["mod"] == 20]
    at = np.array([25, 75, 125, 175, 225]) if peaks == "min" else np.arange(0, 251, 50)
    many = [r["n"] > 10 for r in rows]
    share = {}
    for r in rows:
        if r["n"] >= 5:
            share.setdefault(r["cell"], []).append(np.abs(r["t"][:, None] - at).min(1) <= 12.5)
    s = np.array([np.concatenate(v).mean() for v in share.values()])
    p = stats.ttest_1samp(s, 0.5).pvalue
    total = np.concatenate([x for v in share.values() for x in v])
    locked = s.mean() > 0.5 and p < 0.05 and total.mean() > 0.5
    flat = [r["flat"] for r in rows]
    ok = locked and not any(many) and not any(flat)
    part = locked and np.mean(many) <= 0.1 and np.mean(flat) <= 0.1
    return ("reproduced" if ok else "partially_reproduced" if part else "not_reproduced"), {"beats peak at": "25, 75 ..." if peaks == "min" else "0, 50 ...",
            "sessions": len(rows), "over 10 APs": sum(many), "most APs": max(r["n"] for r in rows), "near a peak": f"{100 * total.mean():.0f}% of {len(total)}",
            "per neuron": f"{100 * s.mean():.0f}% (n={len(s)}, p={p:.1g})", "sustained depol.": sum(flat)}
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("fast.py").read()
a='"most APs": max(r["n"] for r in rows), "near a peak"'; assert a in s
s=s.replace(a,'"largest count": max(r["n"] for r in rows), "with 5 or more": sum(r["n"] >= 5 for r in rows), "of these near a peak"'); open("fast.py","w").write(s)
E
python3 build.py; ../v/bin/python nbdev.py > nbout.txt 2>&1; grep -c Traceback nbout.txt; sed -n '/claim:fig2-mod/,+2p' nbout.txt
```

```
173 cells Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})
0
######## 53 ['claim:fig2-modulated-locks-to-beats']
        O1 O2 O3 O4              outcome beats peak at  sessions  over 10 APs  largest count  with 5 or more of these near a peak          per neuron  sustained depol.
reading  w  a  b  b partially_reproduced    25, 75 ...        84            0              7              22           97% of 112 99% (n=11, p=3e-12)                 5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/nb; python3 - <<'E'
s=open("content.py").read()
a="No session of 84 has more than ten APs, and in the 7 sessions with five or more, 97% of 112 APs fall"; assert a in s
s=s.replace(a,"No session of 84 has more than ten APs (the most is 7), and in the 22 sessions with five or more, 97% of 112 APs fall"); open("content.py","w").write(s)
E
sed -i 's/"of these near a peak"/"their APs near a peak"/' fast.py
python3 build.py; python3 record.py; cd  (time python tools/entry.py all entries/semenov-2025) > $TMPDIR/all.txt 2>&1; tail -7 $TMPDIR/all.txt | cut -c1-300; python tools/entry.py handover entries/semenov-2025; rm -rf entries/semenov-2025/__pycache__; python tools/entry.py check entries/semenov-2025
python - <<'E'
import json
nb=json.load(open("executed/semenov-2025/reproduce_semenov_2025.ipynb"))
t="\n".join("".join(o.get("text","")) for c in nb["cells"] if c["cell_type"]=="code" for o in c["outputs"])
d=open("/tmp/claude-1001/nb/nbout.txt").read()
A=set(x.strip() for x in t.splitlines()); B=set(x.strip() for x in d.splitlines())
print([x[:150] for x in A-B][:12])
E
date -u
```

```
173 cells Counter({'not_reproduced': 14, 'reproduced': 11, 'partially_reproduced': 10, 'blocked': 9})
44 28
Installed kernelspec registry-semenov-2025 in executed/semenov-2025/.venv/share/jupyter/kernels/registry-semenov-2025
0 error(s)
pass  reproduce_semenov_2025.ipynb  (329 s)

real	5m37.280s
user	6m7.948s
sys	0m47.374s
wrote executed/semenov-2025/handover
0 error(s)
['reading  w  a  b  b partially_reproduced    25, 75 ...        84            0              7              22            97% of 112 99% (n=11, p=3e-12)', 'reading  w  b  b  b partially_reproduced    25, 75 ...        84            0              7              22            97% of 112 99% (n=11, p=3e-12)', 'Run time so far: 5.4 minutes', '245 strobe recordings read in 235 s', 'reading  w  b  a  b partially_reproduced    25, 75 ...        84            2             12              28            93% of 189 95% (n=12, p=2e-09)', 'variant  a  a  b  b       not_reproduced    25, 75 ...        84           28             35              53            58% of 804 77% (n=11, p=0.003)', 'variant  a  a  a  b       not_reproduced    25, 75 ...        84           14             33              35            67% of 412 84% (n=12, p=3e-05)', 'reading  w  b  a  a partially_reproduced    25, 75 ...        84            2             12              28            93% of 189 95% (n=12, p=2e-09)', 'O1 O2 O3 O4              outcome beats peak at  sessions  over 10 APs  largest count  with 5 or more their APs near a peak          per neuron  sustai', 'variant  w  a b0  b partially_reproduced    25, 75 ...        84            0              8              22            97% of 115 98% (n=11, p=2e-11)', "AP level by reading (b), half the median height of first APs, % dF: {'2_20240806': 1.87, '4_20240806': 2.03, '3_20240806': 2.36}", 'reading  w  a  b  a partially_reproduced    25, 75 ...        84            0              7              22            97% of 112 99% (n=11, p=3e-12)']
Fri Dec 25 10:13:53 UTC 2026
```

**Agent**

The repeat attempt on `semenov-2025` is finished: 11 of the 44 claims reproduced, 10 partially reproduced, 14 not reproduced and 9 blocked. The entry passes its checks with 0 errors, the notebook runs cleanly, and the handover is built. I did not verify my own work, and I saw no earlier attempt's results.

The paper's main finding holds. Unmodulated 2- and 20-kHz sine waves excite the neurons, stronger waves act sooner and give more APs, modulated waves give fewer APs, and tetrodotoxin (TTX) abolishes both the APs and the sustained depolarization. Many absolute values do not match.

## 1. Outcomes

An asterisk marks an outcome that rests on a recorded assumption.

| Claim | Outcome | Key numbers |
|---|---|---|
| ap-amplitude-duration | partial* | peak 10.0 to 11.0% (paper 11.3); duration 4 to 5 or 20 to 23 ms depending on measure (paper 8) |
| fig1-pure-sine-excites-all | not reproduced* | 28/29 neurons at 2 kHz, 15/17 at 20 kHz (90% needed) |
| fig1-onset-delay | not reproduced | median 62 ms (range asked 90 to 220) |
| fig1-max-rate-ceiling | not reproduced* | 39 Hz (paper 60 to 90) |
| fig1-more-and-longer-aps | reproduced | count rises in 36/36, duration in 24/36 |
| fig1-excitation-block | partial* | 3 of 7 neurons |
| fig1-20khz-needs-twice-the-field | not reproduced* | ratios 2.07, 2.40, 3.19, 2.97 (paper about 2) |
| fig2d-5ap-above-1ap | not reproduced* | fails for unmodulated 2 kHz only (93 vs 94 V/cm) |
| fig2d-modulated-thresholds-higher | partial* | significant for 20 kHz, 5 APs only |
| threshold-2khz-unmodulated | not reproduced | 93.6 V/cm, or 75.5 with every neuron (paper 57.7) |
| fig2-modulated-locks-to-beats | partial* | 97% of 112 APs near a beat peak |
| fig2c-pure-more-aps | reproduced | more APs in 47 of 49 pairs |
| fig3b-low-conductivity-halves-threshold, fig3-extrapolated-threshold | blocked, `data_missing` | |
| fig3-not-heating | blocked, `other` | no neuron tested in both solutions |
| fig3c-sustained-firing-2s | partial | firing 4/4, block 2/4 |
| figs1-eight-neurons | not reproduced | 3 neurons (paper 8) |
| figs1-aps-as-emission-decrease | reproduced | 3/3 neurons |
| figs1-near-threshold-delayed-aps | reproduced* | 3/3 neurons |
| figs1-stronger-field-shorter-delay-sustained-firing | reproduced | 3/3 neurons |
| figs1-culminates-in-sustained-depolarization | partial* | 1 of 3 |
| figs1-noisier-than-fluovolt | reproduced* | signal to noise 7.8 vs 12.8 |
| figs1-effects-same-as-fluovolt | partial* | two of its three parts hold |
| figs2-neurons-tested | reproduced | 6 TTX, 12 vehicle |
| figs2-before-firing-then-depolarization | reproduced* | 14 of 20 |
| figs2-depolarization-reversible | not reproduced* | 9 of 12 sessions (90% needed); 38/38 in 001271 |
| figs2-ttx-abolishes-aps | reproduced* | 278 APs before, 0 after |
| figs2-ttx-blocks-sustained-depolarization | reproduced | absent at all 9 fields |
| figs2-vehicle-keeps-response | not reproduced* | firing 12/12, depolarization 5/7 |
| fig4-polarized-poles-face-electrodes | reproduced* | 13 of 13 with a known direction |
| fig4-orientation-time-constants | blocked, `metadata_insufficient` | |
| fig4-no-pole-difference | not reproduced* | charging differs, p = 0.029 |
| fig4-discharging-slower | partial* | slower by 0.58 µs, 29 of 34 |
| fig4-pooled-time-constants | not reproduced | 0.57, 1.50, 0.96, 1.20 µs (paper 0.70, 0.91, 0.65, 0.80) |
| fig4-full-charge-within-3us | not reproduced | 29 of 34 poles, longest 7.4 µs |
| fig5-carrier-antiphasic, fig5-whole-cell-depolarization, fig5-sine-asymmetry-c7, figs3-sine-asymmetry-c8, fig5fg-no-migration | blocked, `metadata_insufficient` | cells C7 and C8 not named |
| fig6b-pulse-sensitivity | not reproduced | 13.7% per kV/cm (paper 28) |
| fig6c-sine-sensitivity | partial* | p < 0.0001 at both poles in 8 of 9 cells; one ROI below the range |
| fig6d-sine-less-than-pulse | partial | lower in 18/18; mean 5.2% (paper 11.8), 38% of the pulse value |
| threshold-depolarization-estimate | not reproduced | 0.49%, 4.9 mV (paper 0.68%, 6.8 mV) |

## 2. Datasets, assumptions and questions

**Critical findings**
- **Duplicate:** 001034 (part 3) is an exact copy of 001032: all 178 recordings match.
- **Wrong neuron:** some sessions of 001032 are filed under the wrong neuron (13_1, 14_1, 5_1).

**Major findings**
- **Field strength:** the files say the delivered amplitude was lower than stated, by a frequency-dependent factor they never give. 001271 and 001272 also don't say whether volts are peak-to-peak.
- **Missing data:** there are no 250-ms sessions in sodium gluconate, and five of the eight Di-8-ANEPPS neurons are absent.
- **TTX and vehicle:** the change to vehicle is not marked. The text of all 183 TTX recordings says TTX "caused sustained depolarization", which the paper contradicts, as do the 71 TTX sessions I could check in 001271.
- **Strobe data:** 001273 and 001274 have no shape, cell or ROI labels, and images taken without a laser flash are not marked.
- **Species:** 001030 and 001031 name mice where the paper used rats, and give each neuron and voltage its own subject.

The record holds 28 findings in all; the minor ones include 001048 (HEK cells), which is linked to this paper but isn't its data.

**Main assumptions**
- AP peaks are read on a 1-ms running mean.
- Only neurons with a session just below threshold enter the mean thresholds.
- The vehicle change is taken as the last pause over 150 s.
- ROIs and the reference region are rebuilt from the images.
- Where a claim's readings disagreed, I adopted the one the claims file calls best supported.

**Questions for the paper's authors**
- **Was the camera's level without light subtracted?** With it subtracted, the pulse sensitivity becomes 25.8% and Figures 6B and 6C reproduce.
- How were APs, their duration and sustained depolarization measured?
- Which neurons and which AP count give 57.7 V/cm, and was the field set or measured?
- What were the ROI size, debris region and fit settings?
- Which dataset and recordings belong to which figure?

**Questions for a reader:** none.

## 3. Where the protocol or claims file was unclear

1. The claims file asks for an Otsu soma outline, but the stored movies are 16 x 16 pixels, already cropped to the soma. I used the whole frame and show the outlines as variants.
2. The AP rule doesn't say how to read peaks from noise. Taken literally it finds APs in 35% of TTX or no-stimulus sessions, so I used the 1-ms mean.
3. The protocol doesn't say if a non-criterion variant that changes the outcome makes it "assumed". I marked it so for AP detection and soma outline, but not for the camera-level variant (Figure 6B).
4. The claims file blocks C7 and C8 without labels, although one cell (`7_20240523`) behaves like C7. I blocked the claims, since choosing the cell by its behaviour would be circular.
5. `figs1-eight-neurons` tests what was deposited, not the paper. I recorded "not reproduced" as its criterion says, plus a missing-data finding.
6. `measured` takes one number per expected value, but some values cover several groups. I gave the first group's ratio for the 20-kHz claim and the lower percentage for `fig1-pure-sine-excites-all`.
7. The protocol wants finding cells that can be copied and run, but reloading the data in each would be slow. Mine reuse what the notebook has already loaded.
8. No rule covers a dataset that is listed for the paper but isn't its data (001048). I pinned it, looked at one file and recorded a finding.

## 4. Runtime and failures

- **Runtime:** the final clean run took 329 s, about four minutes of it streaming the strobe files. Work ran from 08:38 to 10:14 UTC, well inside the limit, and nothing was blocked for time or size.
- **Failed run:** the first full run stopped on a cell-order error, which I fixed.
- **Missed flashes:** I found the images without a laser flash late, from a figure, and recomputed all strobe results without them.
- **Text error:** my last read-through caught a miscounted number in one conclusion. I corrected it and reran everything.

The analysis is in `entries/semenov-2025/`, the record is `attempts/semenov-2025-06.yaml`, and the handover is in `executed/semenov-2025/handover/`.

## End of run

118 turns, 80 minutes, $11.93 at API prices, result: success.
