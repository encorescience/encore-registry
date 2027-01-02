# direito-2021 · author · run 53134473955

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives entries paper attempts claims; nproc; free -g; df -h . | tail -1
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/direito-2021.yaml"
}
```

```
1	# Claims for Direito et al. (2021), "Directly Exploring the Neural Correlates of Feedback-Related
2	# Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback", Frontiers in Human
3	# Neuroscience, doi:10.3389/fnhum.2020.578119.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the full text served by PubMed Central (PMC7893090, JATS), with its Methods, legends
9	# and Table 1. The text cites no supplement, and a search of the publisher's page found none. No PDF
10	# was supplied, so the images of Figures 1 to 9 were viewed on the publisher's site, for what only
11	# they show. Values called "read from the figure" are approximate and are not expected values.
12	#
13	# Code: the paper links none. It names Turbo-BrainVoyager 3.2, BrainVoyager 21.2, Psychtoolbox-3 and
14	# "custom MATLAB scripts" that it does not share. Nothing below is settled by code.
15	#
16	# Dataset: not opened. Seen before writing: the registry's match record and report, which say that
17	# ds004142 has ten subjects with one session, a T1w image, one run named loc and four named nf each.
18	#
19	# Data the paper used
20	# - 10 healthy volunteers (5 male, 19 to 35 years, mean 26, SD 5.25; one left-handed), one session.
[... 521 more lines not kept]
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25/tool-results/bp5ao6gzc.txt

Preview (first 2KB):
Fri Jan  1 12:10:24 UTC 2027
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; wc paper/*; cat README.md | head -150; cat docs/archives/openneuro.md; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers; ls papers/author-notes questions | head -20; cat papers/datasets/direito-2021.yaml; ls -d targets/*4142* targets/*direito* queue/*direito* questions/*direito*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml; wc docs/design.md; head -c 9000 docs/design.md
```

```
<persisted-output>
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25/tool-results/bov51k0jy.txt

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
cut -c1-3000 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cut -c1-3000 paper/*.txt | tail -c +29001 | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004142", tag: "1.0.1") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"python"})
d=json.load(urllib.request.urlopen(r)); s=d["data"]["snapshot"]; print(s["description"])
for f in s["files"]: print(f["filename"],f["size"],f["annexed"],f["id"][:40])
json.dump(s,open("/dev/stderr","w")) if 0 else None
for f in s["files"]:
  if f["size"]<20000 and not f["directory"] and (f["filename"].count("/")==0 or "sub-01" in f["filename"]):
    print("=====",f["filename"]); print(urllib.request.urlopen(f["urls"][0]).read().decode("utf8","replace")[:2500])
q='{ dataset(id:"ds004142"){ snapshots { tag created } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"python"})
print(urllib.request.urlopen(r).read())
E
python3 $TMPDIR/ls.py > $TMPDIR/ls.txt; wc $TMPDIR/ls.txt; head -c 27000 $TMPDIR/ls.txt
```

```
621  2343 36108 /tmp/claude-1001/ls.txt
{'Name': 'Exploring the Neural Correlates of Feedback-Related Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback', 'ReferencesAndLinks': ['https://www.frontiersin.org/articles/10.3389/fnhum.2020.578119/full'], 'HowToAcknowledge': 'doi: https://doi.org/10.3389/fnhum.2020.578119'}
CHANGES 488 False f18b4ca792430db82794770ff0b6c04777772bae
README 2232 False abbbee69ecb0d7a221aff418948e2dfdfd733737
dataset_description.json 1104 False f2a5fdd75d9a4a807e0b84c6ac9d841701a003ee
.gitattributes 284 False f4b5faabcd70025b58df65a8077562d51ee70247
participants.json 405 False 0d9e3ad577b75c5ce8e156064555404908bc71dd
participants.tsv 228 False f45a2396d27253bf134d6ebed473169d2b49fd3f
scans.json 339 False 8733b9e8ce09935c609fceb0b49b0f726b82996f
task-loc_bold.json 2394 False df310832d0592eacaab9647b0bc4db4add6e20fd
task-nf_bold.json 2047 False e10541ed5531e3b303300185eaef704a047dc487
sub-10/ses-01/sub-10_ses-01_scans.tsv 550 False 44f82fd83e7881cf461a5ae37c9476b3671872b2
sub-10/ses-01/func/sub-10_ses-01_task-loc_run-01_bold.json 21628 False 3f11317de19d6a15fde75008740768429a6ee933
sub-10/ses-01/func/sub-10_ses-01_task-loc_run-01_bold.nii.gz 27374902 True MD5E-s27374902--8f5332b48b5694507644f2bd
sub-10/ses-01/func/sub-10_ses-01_task-loc_run-01_events.tsv 551 False edd0b8513b950596fed11394223f973343463828
sub-10/ses-01/func/sub-10_ses-01_task-nf_run-01_bold.json 27781 False a9a6186f9dde494862a6865174470ae12711da19
sub-10/ses-01/func/sub-10_ses-01_task-nf_run-01_bold.nii.gz 37789747 True MD5E-s37789747--07a9bf12dec5431cca32d914
sub-10/ses-01/func/sub-10_ses-01_task-nf_run-01_events.tsv 404 False 2e8fe0512adb74c93420e4929d283f504eb0b30e
sub-10/ses-01/func/sub-10_ses-01_task-nf_run-02_bold.json 27781 False 5deccb52695c66d24f6d47c1a94f78ca04830069
sub-10/ses-01/func/sub-10_ses-01_task-nf_run-02_bold.nii.gz 37754385 True MD5E-s37754385--148944383ea0e520dec79798
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 9500 $TMPDIR/ls.txt; cat > $TMPDIR/ev.py <<'E'
import json,urllib.request,re
q='{ snapshot(datasetId: "ds004142", tag: "1.0.1") { files(recursive: true) { filename size id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"python"})
s=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
seen={}
for f in sorted(s["files"],key=lambda f:f["filename"]):
  n=f["filename"]
  if n.endswith("events.tsv"):
    t=urllib.request.urlopen(f["urls"][0]).read().decode()
    if "task-nf_run-02" in n or "task-nf_run-03" in n:
      rows=[l.split("\t") for l in t.strip().split("\n")]
      print(n[-36:], rows[0]); print("  ", " ".join("/".join(r[:3]) if i<12 else r[2] for i,r in enumerate(rows[1:])))
    else:
      print(n[-36:], f["id"][:8], hash(t)); 
      if f["id"] not in seen: print(t.replace("\t","/").replace("\n"," "))
      seen[f["id"]]=1
  if n.endswith("bold.json") and "sub-" in n:
    d=json.loads(urllib.request.urlopen(f["urls"][0]).read())
    print("   ",n[-34:],{k:d.get(k) for k in ("RepetitionTime","EchoTime","SliceThickness","AcquisitionTime","TaskName","SeriesDescription","ProtocolName","ImageComments","PatientPosition")}, (d.get("SliceTiming") or [])[:6], len(d.get("SliceTiming") or []))
E
python3 $TMPDIR/ev.py > $TMPDIR/ev.txt; head -c 30000 $TMPDIR/ev.txt
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25/tool-results/baan1nvqi.txt

Preview (first 2KB):
",
    "ND",
    "NORM",
    "MOSAIC"
],
  "ImagingFrequency": 123.261,
  "InPlanePhaseEncodingDirectionDICOM": "COL",
  "InstitutionAddress": "Azinhaga Santa Comba StreetNo,Coimbra,District,PT,3000",
  "InstitutionName": "ICNAS",
  "MRAcquisitionType": "2D",
  "MagneticFieldStrength": 3,
  "Manufacturer": "Siemens",
  "ManufacturersModelName": "Prisma_fit",
  "MatrixCoilMode": "SENSE",
  "Modality": "MR",
  "PartialFourier": 1,
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 2600 $TMPDIR/ls.txt; cut -c1-1400 $TMPDIR/ev.txt | sed -E "s/'(EchoTime|PatientPosition|SliceThickness|ImageComments)': [^,}]*,? ?//g" | grep -v "bold.json" | head -c 28000
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25/tool-results/buaasrb8a.txt

Preview (first 2KB):
eutral
472	1	CrossMovingImageryNegative
480	1	CrossMovingImageryNegative
494	1	StationaryImageryNegative
502	1	StationaryImageryNeutral
516	1	VerticalMovingImageryPositive
524	1	VerticalMovingImageryPositive
538	1	StationaryImageryNeutral
546	1	StationaryImageryNegative

===== sub-01/ses-01/func/sub-01_ses-01_task-nf_run-03_events.tsv
onset	duration	trial_type
32	1	CrossMovingImageryPositive
40	1	CrossMovingImageryPositive
54	1	StationaryImageryPositive
62	1	StationaryImageryNeutral
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
grep "bold.json" $TMPDIR/ev.txt | sed -E "s/.*(sub-.._|ses)/\1/" | cut -c1-60,60-700 | head -12; grep -o "'RepetitionTime.*" $TMPDIR/ev.txt | sed -E "s/'AcquisitionTime': '[^']*', //; s/'TaskName': '[^']*'/TN/"| sort | uniq -c | cut -c1-500; grep -oE "^.*bold.json|'AcquisitionTime': '[^']*'" $TMPDIR/ev.txt | paste - - | cut -c1-90
```

```
ses-01_task-loc_run-01_bold.json {'RepetitionTime': 2, 'EchoTime': 0.03, 'SliceThickness': 3, 'AcquisitionTime': '17:33:53.125000', 'TaskName': 'loc', 'SeriesDescription': 'rtfmri_neurofeedback_MTLoc', 'ProtocolName': 'rtfmri_neurofeedback_MTLoc', 'ImageComments': None, 'PatientPosition': 'HFS'} [0, 1.02, 0.06, 1.08, 0.12, 1.14] 33
ses-01_task-nf_run-01_bold.json {'RepetitionTime': 2, 'EchoTime': 0.03, 'SliceThickness': 3, 'AcquisitionTime': '17:54:10.905000', 'TaskName': 'nf', 'SeriesDescription': 'rtfmri_neurofeedback_MTRun1', 'ProtocolName': 'rtfmri_neurofeedback_MTRun1', 'ImageComments': None, 'PatientPosition': 'HFS'} [0, 1.02, 0.06, 1.08, 0.12, 1.14] 33
ses-01_task-nf_run-02_bold.json {'RepetitionTime': 2, 'EchoTime': 0.03, 'SliceThickness': 3, 'AcquisitionTime': '18:05:33.932500', 'TaskName': 'nf', 'SeriesDescription': 'rtfmri_neurofeedback_MTRun1', 'ProtocolName': 'rtfmri_neurofeedback_MTRun1', 'ImageComments': None, 'PatientPosition': 'HFS'} [0, 1.02, 0.06, 1.08, 0.12, 1.14] 33
ses-01_task-nf_run-03_bold.json {'RepetitionTime': 2, 'EchoTime': 0.03, 'SliceThickness': 3, 'AcquisitionTime': '18:21:48.937500', 'TaskName': 'nf', 'SeriesDescription': 'rtfmri_neurofeedback_MTRun2', 'ProtocolName': 'rtfmri_neurofeedback_MTRun2', 'ImageComments': None, 'PatientPosition': 'HFS'} [0, 1.02, 0.06, 1.08, 0.12, 1.14] 33
ses-01_task-nf_run-04_bold.json {'RepetitionTime': 2, 'EchoTime': 0.03, 'SliceThickness': 3, 'AcquisitionTime': '18:48:10.920000', 'TaskName': 'nf', 'SeriesDescription': 'rtfmri_neurofeedback_MTRun4', 'ProtocolName': 'rtfmri_neurofeedback_MTRun4', 'ImageComments': None, 'PatientPosition': 'HFS'} [0, 1.02, 0.06, 1.08, 0.12, 1.14] 33
ses-01_task-loc_run-01_bold.json {'RepetitionTime': 2, 'EchoTime': 0.03, 'SliceThickness': 3, 'AcquisitionTime': '16:48:55.977500', 'TaskName': 'loc', 'SeriesDescription': 'rtfmri_neurofeedback_MTLoc', 'ProtocolName': 'rtfmri_neurofeedback_MTLoc', 'ImageComments': None, 'PatientPosition': 'HFS'} [0, 1.02, 0.06, 1.08, 0.12, 1.14]
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "bold.json" $TMPDIR/ev.txt > $TMPDIR/ev2.txt; grep -A1 -E "task-loc|run-01|run-04" $TMPDIR/ev2.txt | cut -c1-900
```

```
01_ses-01_task-loc_run-01_events.tsv 0f5a1f45 6148941007331591000
onset/duration/trial_type 0/16/rest_stim 16/16/two_directions_stim 32/16/rest_stim 48/16/two_directions_imagery 64/16/rest_stim 80/16/vertical_stim 96/16/rest_stim 112/16/vertical_stim 128/16/rest_stim 144/16/two_directions_stim 160/16/rest_stim 176/16/two_directions_imagery 192/16/rest_stim 208/16/two_directions_imagery 224/16/rest_stim 240/16/vertical_stim 256/16/rest_stim 272/16/two_directions_stim 288/16/rest_stim 304/16/vertical_stim 320/16/rest_stim 336/16/two_directions_stim 352/16/rest_stim 368/16/two_directions_imagery 384/16/rest_stim 
-01_ses-01_task-nf_run-01_events.tsv 7eef1e7a -2722225588651589102
onset/duration/trial_type 0/22/rest 22/22/vertical 44/22/rest 66/22/two_directions 88/22/rest 110/22/two_directions 132/22/rest 154/22/vertical 176/22/rest 198/22/two_directions 220/22/rest 242/22/vertical 264/22/rest 286/22/two_directions 308/22/rest 330/22/vertical 352/22/rest 374/22/two_directions 396/22/rest 418/22/vertical 440/22/rest 462/22/vertical 484/22/rest 506/22/two_directions 528/22/rest 
--
-01_ses-01_task-nf_run-04_events.tsv af88bda7 3182355222000601638
onset/duration/trial_type 0/22/rest 22/22/vertical 44/22/rest 66/22/two_directions 88/22/rest 110/22/two_directions 132/22/rest 154/22/vertical 176/22/rest 198/22/vertical 220/22/rest 242/22/two_directions 264/22/rest 286/22/vertical 308/22/rest 330/22/two_directions 352/22/rest 374/22/vertical 396/22/rest 418/22/two_directions 440/22/rest 462/22/vertical 484/22/rest 506/22/two_directions 528/22/rest 
02_ses-01_task-loc_run-01_events.tsv edd0b851 -1809046470631141483
onset/duration/trial_type 0/16/rest_stim 16/16/two_directions_imagery 32/16/rest_stim 48/16/vertical_stim 64/16/rest_stim 80/16/two_directions_stim 96/16/rest_stim 112/16/two_directions_imagery 128/16/rest_stim 144/16/two_directions_stim 160/16/rest_stim 176/16/vertical_stim 192/16/rest_stim 208/16/vertical_stim 224/16/rest_stim 240/16/two_directions_stim 256/16/rest
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ev3.py <<'E'
import json,urllib.request,collections,re
q='{ snapshot(datasetId: "ds004142", tag: "1.0.1") { files(recursive: true) { filename size id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"python"})
s=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
ab=lambda t:(t.replace("StationaryImagery","S").replace("CrossMovingImagery","4").replace("VerticalMovingImagery","2").replace("Positive","+").replace("Negative","-").replace("Neutral","0"))
for f in sorted(s["files"],key=lambda f:f["filename"]):
  n=f["filename"]
  if re.search("nf_run-0[23]_events",n):
    L=[l.split("\t") for l in urllib.request.urlopen(f["urls"][0]).read().decode().strip().split("\n")][1:]
    print(n[:6],n[-13:-11],len(L),L[0][:2],L[-1][:2],set(int(a[0])%22 for a in L)," ".join(ab(a[2]) for a in L))
    print("    ",dict(collections.Counter(ab(a[2]) for a in L)))
E
python3 $TMPDIR/ev3.py; python3 -c "
import urllib.request,json
"
```

```
sub-01 02 48 ['32', '1'] ['546', '1'] {10, 18} 4- 40 S0 S0 20 20 S0 S0 4- 4- S0 S- 2+ 2+ S0 S0 2- 20 S0 S- 4- 40 S0 S0 4- 4- S- S0 20 2+ S+ S0 2- 2- S0 S0 4- 40 S+ S0 4- 4- S- S0 2+ 2+ S0 S-
     {'4-': 9, '40': 3, 'S0': 17, '20': 4, 'S-': 5, '2+': 5, '2-': 3, 'S+': 2}
sub-01 03 48 ['32', '1'] ['546', '1'] {10, 18} 4+ 4+ S+ S0 2- 2- S0 S0 4- 4- S0 S- 2- 2- S0 S- 20 20 S+ S0 40 4- S+ S0 4- 4- S0 S0 2- 2- S0 S- 2- 2- S+ S0 4- 4- S0 S0 4- 40 S+ S0 2- 2- S0 S-
     {'4+': 2, 'S+': 5, 'S0': 15, '2-': 10, '4-': 8, 'S-': 4, '20': 2, '40': 2}
sub-02 02 48 ['32', '1'] ['546', '1'] {10, 18} 40 40 S0 S0 20 2+ S0 S0 4- 4- S0 S0 20 2- S0 S0 40 4- S0 S0 2+ 20 S0 S0 2- 2- S0 S0 40 40 S0 S0 2- 2- S0 S0 40 40 S0 S0 2- 2- S0 S0 4- 4- S0 S-
     {'40': 7, 'S0': 23, '20': 3, '2+': 2, '4-': 5, '2-': 7, 'S-': 1}
sub-02 03 48 ['32', '1'] ['546', '1'] {10, 18} 4+ 40 S+ S0 2+ 20 S+ S+ 40 40 S0 S+ 20 2- S0 S0 2+ 20 S0 S+ 4- 4- S0 S0 40 4- S0 S0 20 2- S0 S0 2- 20 S0 S0 4- 4- S- S0 4- 4- S- S0 20 2- S0 S0
     {'4+': 1, '40': 4, 'S+': 5, 'S0': 17, '2+': 2, '20': 6, '2-': 4, '4-': 7, 'S-': 2}
sub-03 02 48 ['32', '1'] ['546', '1'] {10, 18} 2+ 2+ S+ S0 4- 40 S0 S0 40 40 S0 S0 2+ 20 S0 S0 4- 4- S0 S+ 2- 2- S- S0 40 4- S0 S0 2+ 2- S0 S0 40 4- S0 S- 2+ 2+ S+ S+ 2- 2- S0 S0 4- 40 S- S-
     {'2+': 6, 'S+': 4, 'S0': 16, '4-': 6, '40': 6, '20': 1, '2-': 5, 'S-': 4}
sub-03 03 48 ['32', '1'] ['546', '1'] {10, 18} 40 40 S0 S0 2+ 2- S0 S0 40 4- S0 S0 2+ 2- S0 S- 40 4- S0 S0 2+ 2- S0 S- 2- 2- S+ S0 4+ 4- S0 S+ 2- 2- S- S- 40 4- S0 S+ 2- 2- S- S- 40 4+ S+ S0
     {'40': 6, 'S0': 14, '2+': 3, '2-': 9, '4-': 4, 'S-': 6, 'S+': 4, '4+': 2}
sub-04 02 48 ['32', '1'] ['546', '1'] {10, 18} 40 40 S+ S0 20 2+ S+ S0 40 40 S+ S- 2+ 2+ S+ S0 40 40 S+ S0 20 2+ S0 S0 2- 2- S- S0 4+ 4+ S0 S- 20 2+ S0 S- 4+ 4+ S+ S0 2+ 2- S- S- 40 4+ S- S0
     {'40': 7, 'S+': 6, 'S0': 11, '20': 3, '2+': 6, 'S-': 7, '2-': 3, '4+': 5}
sub-04 03 48 ['32', '1'] ['546', '1'] {10, 18} 20 2- S0 S0 40 4- S0 S0 20 2+ S0 S0 40 40 S0 S0 4- 4- S- S0 20
[... 25 more lines not kept]
```

**Agent**

Feedback cues are logged per run, so valence doesn't need recomputing. No masks or thresholds are in the dataset. Next: the environment and the pipeline building blocks.

**Agent calls Bash**

```bash
date -u; sed -n 1,60p tools/entry.py; grep -n "python" tools/entry.py | head -40; uv --version; python3 --version; cat entries/fouke-2025/README.md | head -60; ls schemas tools; ls entries | xargs -I{} sh -c 'grep -lE "nibabel|nilearn|antspyx|atlasreader" entries/{}/requirements.in 2>/dev/null' | wc -l
```

```
Fri Jan  1 12:12:12 UTC 2027
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; uv venv -q --python 3.13 v 2>&1 | tail -1; VIRTUAL_ENV=$PWD/v uv pip install -q nibabel nilearn antspyx atlasreader fsspec aiohttp pandas matplotlib numpy scipy jupyter 2>&1 | tail -5; v/bin/python -I -c "
import atlasreader,os,ants,nilearn,numpy,scipy
p=os.path.dirname(atlasreader.__file__)
for r,d,f in os.walk(p): print(r,f)
print(ants.__version__,nilearn.__version__,numpy.__version__,scipy.__version__)"; VIRTUAL_ENV=$PWD/v uv pip list 2>/dev/null | grep -iE "ants|atlasr|nilearn|nibabel|numpy"
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import atlasreader,os,ants,nilearn,numpy,scipy
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/atlasreader/__init__.py", line 4, in <module>
    from atlasreader.atlasreader import create_output, get_statmap_info
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/atlasreader/atlasreader.py", line 13, in <module>
    from nilearn._utils import check_niimg
ImportError: cannot import name 'check_niimg' from 'nilearn._utils' (/tmp/claude-1001/w/v/lib/python3.13/site-packages/nilearn/_utils/__init__.py)
antspyx                   0.6.3
atlasreader               0.3.2
nibabel                   5.5.0
nilearn                   0.14.1
numpy                     2.3.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; A=v/lib/python3.13/site-packages/atlasreader; ls -R $A | head -60; for a in talairach_ba talairach_gyrus juelich harvard_oxford; do echo "== $a"; grep -iE "44|13|insula|inferior frontal|V5|accumb|putamen|middle temporal" $A/data/atlases/labels_$a.csv | head -40; done
```

```
v/lib/python3.13/site-packages/atlasreader:
__init__.py
__pycache__
_version.py
atlasreader.py
cli.py
data
tests

v/lib/python3.13/site-packages/atlasreader/__pycache__:
__init__.cpython-313.pyc
_version.cpython-313.pyc
atlasreader.cpython-313.pyc

v/lib/python3.13/site-packages/atlasreader/data:
README.md
atlases
prepare_atlases.py
templates

[... 74 more lines not kept]
```

**Agent**

Atlases come bundled in a pip package, so the lock file can pin them. Writing the helper module now.

**Agent calls Bash**

```bash
mkdir -p entries/direito-2021 && cat > entries/direito-2021/nfmt.py <<'E'
"""Loading, preprocessing and measures for OpenNeuro ds004142 (Direito et al. 2021), snapshot 1.0.1.

Everything is streamed from the snapshot's pinned URLs into memory. Where a parameter comes from:

- "M1" to "M6" are the shared methods in the opening comment of claims/direito-2021.yaml, which cite
  the paper's Methods.
- Slice timing, motion correction to the first volume of the session, linear trend removal, high pass
  with 2 Fourier cycles, Talairach space and 8 mm smoothing: Methods, Data Processing (M1).
- GLM with a constant, six realignment parameters and spike predictors: Methods, Statistical Analysis
  (M3). The two-gamma function is BrainVoyager's default (peak 5 s, undershoot 15 s, ratio 6).
- BrainVoyager and Turbo-BrainVoyager cannot run in a locked Python environment. Their steps are
  written here (slice timing, motion correction, filter, GLM) or done with ANTs (registration).
- Standard choices that the paper does not state: cubic interpolation, a 3 mm analysis grid,
  Juelich and Harvard-Oxford outlines (files of the atlasreader package, pinned by the lock file).
- Choices that could matter are arguments, and the notebook runs each reading: smoothing of the
  target region's data, region rule, spike rule, serial correlation.
"""
import gzip
import importlib.util
import io
import json
import os
import time
import urllib.request

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, stats

DATASET, TAG = "ds004142", "1.0.1"  # openneuro:ds004142/1.0.1
SUBS = [f"sub-{i:02d}" for i in range(1, 11)]
RUNS = ["loc", "nf1", "nf2", "nf3", "nf4"]
RUN_LABEL = {"loc": "localizer", "nf1": "training", "nf2": "NF1", "nf3": "NF2", "nf4": "transfer"}
TR = 2.0
FWHM = 8.0        # mm, Methods, Data Processing
T_LOC = 5.0       # Methods, Neurofeedback Target Delineation
FD_SPIKE = 0.5    # mm, a stated framewise-displacement rule (Power et al. 2012); reading of M3

# Talairach coordinates of Table 1 (x, y, z, size in mm3, label)
TABLE1 = [
    (60, -40, 19, 1172, "R superior temporal"),
    (24, -13, 49, 9436, "R precentral / IFG / ant. insula"),
    (18, -67, 46, 13485, "R precuneus"),
    (45, 35, 34, 739, "R middle frontal"),
    (15, -7, 4, 325, "R thalamus / putamen"),
    (3, -52, 28, 1239, "R posterior cingulate"),
    (-24, -13, 52, 10913, "L precentral"),
    (-3, 14, -2, 581, "L caudate / accumbens"),
    (-18, -82, 40, 19627, "L precuneus / cuneus"),
    (-21, -4, 13, 1553, "L putamen"),
    (-15, -25, 13, 629, "L thalamus"),
    (-36, 44, 37, 1820, "L middle frontal"),
    (-41, -1, -20, 1165, "L temporopolar / STG"),
    (-48, 5, 19, 901, "L IFG / ant. insula"),
    (-48, -16, -17, 1527, "L middle temporal"),
]


# ---------------------------------------------------------------- files
def _post(query):
    req = urllib.request.Request("https://openneuro.org/crn/graphql",
                                 data=json.dumps({"query": query}).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "python"})
    return json.load(urllib.request.urlopen(req, timeout=120))["data"]


def list_files(tag=TAG):
    """{filename: {size, id, url}} of one snapshot."""
    q = f'{{ snapshot(datasetId: "{DATASET}", tag: "{tag}") {{ files(recursive: true) {{ filename size annexed id urls }} }} }}'
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in _post(q)["snapshot"]["files"] if f.get("urls")}


def read_bytes(url, tries=4):
    for k in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=300).read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def stem(sub, run):
    task = "task-loc_run-01" if run == "loc" else f"task-nf_run-0{run[2]}"
    return f"{sub}/ses-01/func/{sub}_ses-01_{task}"


def read_events(files, sub, run):
    return pd.read_csv(io.BytesIO(read_bytes(files[stem(sub, run) + "_events.tsv"]["url"])), sep="\t")


def read_sidecar(files, sub, run):
    return json.loads(read_bytes(files[stem(sub, run) + "_bold.json"]["url"]))


def read_nifti(url):
    raw = gzip.decompress(read_bytes(url))
    img = nib.Nifti1Image.from_bytes(raw)
    return np.asarray(img.dataobj, dtype=np.float32), img.affine


def atlas(name):
    """(labels volume, affine, {index: name}) of an atlas in the atlasreader package (MNI152 space)."""
    d = os.path.join(importlib.util.find_spec("atlasreader").submodule_search_locations[0], "data", "atlases")
    img = nib.load(os.path.join(d, f"atlas_{name}.nii.gz"))
    lab = pd.read_csv(os.path.join(d, f"labels_{name}.csv"))
    return np.asarray(img.dataobj), img.affine, dict(zip(lab.iloc[:, 0], lab.iloc[:, 1]))


def template_path():
    d = importlib.util.find_spec("atlasreader").submodule_search_locations[0]
    return os.path.join(d, "data", "templates", "MNI152_T1_1mm_brain.nii.gz")


# ---------------------------------------------------------------- conditions
def blocks(ev, run):
    """Blocks of a run as (onset s, duration s, condition). Conditions are named as in the paper.

    The files name the four-direction condition "two_directions" or "CrossMoving" and the
    two-direction one "vertical" or "VerticalMoving". The localizer's only imagery condition is
    four-direction (Methods, Localizer Run) and is called two_directions_imagery, which fixes the
    mapping. Feedback runs list only the cues, at 10 and 18 s of every block after the first
    (Methods, Imagery Runs), so their blocks are rebuilt from the cues' names."""
    if run == "loc":
        m = {"rest_stim": "SS", "vertical_stim": "2OMS", "two_directions_stim": "4OMS",
             "two_directions_imagery": "4OMI"}
        return [(o, d, m[t]) for o, d, t in zip(ev.onset, ev.duration, ev.trial_type)]
    if ev.trial_type.isin(["rest", "vertical", "two_directions"]).all():
        m = {"rest": "SI", "vertical": "2OMI", "two_directions": "4OMI"}
        return [(o, d, m[t]) for o, d, t in zip(ev.onset, ev.duration, ev.trial_type)]
    out = [(0, 22, "SI")]
    for o, t in zip(ev.onset, ev.trial_type):
        if int(o) % 22 == 10:
            c = "SI" if t.startswith("Stationary") else "4OMI" if t.startswith("Cross") else "2OMI"
            out.append((int(o) - 10, 22, c))
    return out


def cues(ev):
    """Feedback cues of a feedback run: onset, condition, valence (1, 0, -1)."""
    t = ev.trial_type
    return pd.DataFrame({
        "onset": ev.onset.astype(float),
        "cond": np.where(t.str.startswith("Stationary"), "SI", np.where(t.str.startswith("Cross"), "4OMI", "2OMI")),
        "valence": np.where(t.str.endswith("Positive"), 1, np.where(t.str.endswith("Negative"), -1, 0))})


# ---------------------------------------------------------------- preprocessing (M1)
def slice_time(data, slice_times):
    """Cubic interpolation of every slice to the start of its volume."""
    out = np.empty_like(data)
    for z, st in enumerate(slice_times):
        out[:, :, z] = ndimage.shift(data[:, :, z], (0, 0, st / TR), order=3, mode="nearest") if st else data[:, :, z]
    return out


def rigid(p, c):
    """4x4 world transform: rotations p[3:] (rad) about c, then shifts p[:3] (mm)."""
    from scipy.spatial.transform import Rotation
    m = np.eye(4)
    m[:3, :3] = Rotation.from_euler("xyz", p[3:]).as_matrix()
    m[:3, 3] = c + p[:3] - m[:3, :3] @ c
    return m


def rigid_params(m, c):
    from scipy.spatial.transform import Rotation
    r = Rotation.from_matrix(m[:3, :3]).as_euler("xyz")
    return np.r_[m[:3, 3] - c + m[:3, :3] @ c, r]


class Motion:
    """Rigid least-squares alignment of volumes to one reference volume (Gauss-Newton)."""

    def __init__(self, ref, aff):
        self.aff, self.shape = aff, ref.shape
        r = ndimage.gaussian_filter(ref, 1.0)
        mask = r > 0.35 * np.percentile(r, 98)
        idx = np.array(np.nonzero(mask))
        self.ijk = idx
        self.xyz = (aff[:3, :3] @ idx).T + aff[:3, 3]
        self.c = self.xyz.mean(0)
        g = np.stack([np.gradient(r, axis=a)[mask] for a in range(3)], 1) @ np.linalg.inv(aff[:3, :3])
        d = self.xyz - self.c
        J = np.c_[g, g[:, 2] * d[:, 1] - g[:, 1] * d[:, 2], g[:, 0] * d[:, 2] - g[:, 2] * d[:, 0],
                  g[:, 1] * d[:, 0] - g[:, 0] * d[:, 1], r[mask]]
        self.r = r[mask]
        self.P = np.linalg.pinv(J)

    def fit(self, vol, aff, T0=None, n=12):
        v = ndimage.gaussian_filter(vol, 1.0)
        inv = np.linalg.inv(aff)
        T = np.eye(4) if T0 is None else T0.copy()
        for _ in range(n):
            M = inv @ T
            s = ndimage.map_coordinates(v, (M[:3, :3] @ self.xyz.T) + M[:3, 3:4], order=1, mode="nearest")
            dp = -(self.P @ (s * (self.r.mean() / s.mean()) - self.r))
            T = T @ rigid(dp[:6], self.c)
            if np.abs(dp[:3]).max() < 1e-3 and np.abs(dp[3:6]).max() < 2e-5:
                break
        return T

    def resample(self, vol, aff, T):
        M = np.linalg.inv(aff) @ T @ self.aff
        return ndimage.affine_transform(vol, M[:3, :3], M[:3, 3], output_shape=self.shape, order=3, mode="nearest")


def realign(mot, data, aff):
    """(aligned data, n x 6 parameters in mm and rad)."""
    out = np.empty(mot.shape + (data.shape[3],), np.float32)
    par, T = [], None
    for k in range(data.shape[3]):
        T = mot.fit(data[..., k], aff, T)
        out[..., k] = mot.resample(data[..., k], aff, T)
        par.append(rigid_params(T, mot.c))
    return out, np.array(par)


def fd(par):
    """Framewise displacement (Power et al. 2012), mm, rotations on a 50 mm sphere."""
    d = np.abs(np.diff(par, axis=0))
    return np.r_[0, d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)]


def smooth(data, aff, fwhm=FWHM):
    s = fwhm / 2.3548 / np.sqrt((aff[:3, :3] ** 2).sum(0))
    return ndimage.gaussian_filter(data, tuple(s) + (0,))


def highpass(Y):
    """Remove a linear trend and 2 Fourier cycles, keep the mean. Y: time in the last axis."""
    n = Y.shape[-1]
    t = np.arange(n) / n
    X = np.c_[np.ones(n), t - t.mean()] if False else np.c_[t - t.mean(), np.sin(2 * np.pi * t), np.cos(2 * np.pi * t),
                                                           np.sin(4 * np.pi * t), np.cos(4 * np.pi * t)]
    X = X - X.mean(0)
    X = X.astype(np.float32)
    return Y - (Y @ np.linalg.pinv(X).T) @ X.T


# ---------------------------------------------------------------- GLM (M3)
def hrf(dt=0.1):
    t = np.arange(0, 32, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def regressor(onsets, durations, n, dt=0.1):
    """Two-gamma response to boxcars (duration 0: a brief event), sampled at the volume starts."""
    x = np.zeros(int(round(n * TR / dt)))
    for o, d in zip(onsets, durations):
        a = int(round(o / dt))
        x[a:a + max(1, int(round(d / dt)))] += 1 if d > 0 else 1 / dt
    return np.convolve(x, hrf(dt))[:len(x)][::int(round(TR / dt))]


def nuisance(par, spikes):
    """Constant, six realignment parameters and, when asked, one predictor per spike volume."""
    n = len(par)
    X = [np.ones(n)[:, None], par - par.mean(0)]
    if spikes:
        X.append(np.eye(n)[:, fd(par) > FD_SPIKE])
    return np.hstack(X)


def design(bl, conds, par, spikes=False):
    """Condition predictors (the baseline is implicit) and the nuisance predictors."""
    n = len(par)
    C = [regressor([b[0] for b in bl if b[2] == c], [b[1] for b in bl if b[2] == c], n) for c in conds]
    return np.c_[np.array(C).T, nuisance(par, spikes)]


def glm(Y, X, ar=False):
    """Least squares of Y (voxels x time). Returns betas, residual variance, covariance factors and df.

    ar: second-order autoregressive prewhitening, coefficients from the OLS residuals, rounded to
    0.05 so that voxels share a whitening."""
    Y = np.atleast_2d(Y).astype(float)
    n, k = X.shape
    k = np.linalg.matrix_rank(X)
    B = Y @ np.linalg.pinv(X).T
    R = Y - B @ X.T
    if not ar:
        return B, (R ** 2).sum(1) / (n - k), np.broadcast_to(np.linalg.pinv(X.T @ X), (len(Y),) + (X.shape[1],) * 2), n - k
    g = np.stack([(R[:, j:] * R[:, :n - j]).sum(1) for j in range(3)], 1) / (R ** 2).sum(1)[:, None]
    den = 1 - g[:, 1] ** 2
    a = np.round(np.c_[g[:, 1] * (1 - g[:, 2]) / den, (g[:, 2] - g[:, 1] ** 2) / den] / 0.05) * 0.05
    S, V = np.empty(len(Y)), np.empty((len(Y),) + (X.shape[1],) * 2)
    for u in np.unique(a, axis=0):
        i = (a == u).all(1)
        w = lambda M: M[2:] - u[0] * M[1:-1] - u[1] * M[:-2]
        Xw, Yw = w(X), w(Y[i].T).T
        B[i] = Yw @ np.linalg.pinv(Xw).T
        S[i] = ((Yw - B[i] @ Xw.T) ** 2).sum(1) / (n - 2 - k)
        V[i] = np.linalg.pinv(Xw.T @ Xw)
    return B, S, V, n - 2 - k


def tcontrast(fit, c):
    B, S, V, df = fit
    c = np.r_[c, np.zeros(B.shape[1] - len(c))]
    return (B @ c) / np.sqrt(S * np.einsum("i,nij,j->n", c, V, c)), df


# ---------------------------------------------------------------- space
def tal2mni(xyz):
    """Talairach to MNI152, inverse of Lancaster et al. (2007), 'other' (pooled) transform."""
    m = np.array([[0.9357, 0.0029, -0.0072, -1.0423], [-0.0065, 0.9396, -0.0726, -1.3940],
                  [0.0103, 0.0752, 0.8967, 3.6475], [0, 0, 0, 1]])
    return (np.linalg.inv(m) @ np.c_[np.atleast_2d(xyz), np.ones(len(np.atleast_2d(xyz)))].T).T[:, :3]


def mni_grid(mm=3.0):
    """Centers of a 3 mm grid inside the MNI152 brain: (xyz n x 3, mask, affine)."""
    t = nib.load(template_path())
    aff = np.array([[mm, 0, 0, -78.0], [0, mm, 0, -111.0], [0, 0, mm, -69.0], [0, 0, 0, 1]])
    shape = (53, 64, 53)
    ijk = np.indices(shape).reshape(3, -1)
    xyz = (aff[:3, :3] @ ijk).T + aff[:3, 3]
    v = np.linalg.inv(t.affine)
    d = ndimage.gaussian_filter((np.asarray(t.dataobj) > 0).astype(np.float32), 1)
    m = ndimage.map_coordinates(d, (v[:3, :3] @ xyz.T) + v[:3, 3:4], order=1) > 0.5
    return xyz[m], m.reshape(shape), aff


def sample(vol, aff, xyz, order=3, mode="constant"):
    v = np.linalg.inv(aff)
    return ndimage.map_coordinates(vol, (v[:3, :3] @ xyz.T) + v[:3, 3:4], order=order, mode=mode)


def atlas_mask(name, wanted, xyz):
    """True at the points xyz (MNI) whose label name contains any of `wanted`."""
    vol, aff, lab = atlas(name)
    keep = [i for i, l in lab.items() if any(w in l for w in wanted)]
    return np.isin(np.rint(sample(vol.astype(np.float32), aff, xyz, order=0)).astype(int), keep)


def to_ants(vol, aff):
    import ants
    d = np.diag([-1, -1, 1, 1]) @ aff
    sp = np.sqrt((d[:3, :3] ** 2).sum(0))
    return ants.from_numpy(vol.astype(np.float32), origin=list(d[:3, 3]), spacing=list(sp), direction=d[:3, :3] / sp)


def ants_points(xyz, tx):
    """Map RAS points through ANTs transforms (fixed space to moving space)."""
    import ants
    p = pd.DataFrame(np.asarray(xyz) * [-1, -1, 1], columns=["x", "y", "z"])
    q = ants.apply_transforms_to_points(3, p, tx)
    return q[["x", "y", "z"]].values * [-1, -1, 1]


def register(t1, t1aff, epi, epiaff):
    """ANTs: MNI152 brain to T1 (affine, 12 parameters, in two passes so that the second sees only
    brain), and T1 to the mean EPI (rigid). Returns point maps (MNI to T1, T1 to EPI, EPI to MNI)."""
    import ants
    tpl = ants.image_read(template_path())
    tmask = ants.threshold_image(tpl, 1, 1e9)
    T = ants.n4_bias_field_correction(to_ants(t1, t1aff), shrink_factor=4)
    T = ants.resample_image(T, (1.5, 1.5, 1.5), False, 0)
    kw = dict(random_seed=1, aff_metric="mattes")
    r1 = ants.registration(tpl, T, "Affine", mask=ants.iMath(tmask, "MD", 3), **kw)
    m1 = ants.apply_transforms(T, tmask, r1["fwdtransforms"], "nearestNeighbor", whichtoinvert=[True])
    Tb = T * ants.iMath(m1, "MD", 1)
    r2 = ants.registration(tpl, Tb, "Affine", initial_transform=r1["fwdtransforms"][0], **kw)
    m2 = ants.apply_transforms(T, tmask, r2["fwdtransforms"], "nearestNeighbor", whichtoinvert=[True] * len(r2["fwdtransforms"]))
    Tb = T * m2
    E = ants.n4_bias_field_correction(to_ants(epi, epiaff), shrink_factor=2)
    r3 = ants.registration(Tb, E, "Rigid", mask=ants.iMath(m2, "MD", 2), **kw)
    return r2["fwdtransforms"], r3["fwdtransforms"], Tb
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t1.py <<'E'
import sys,os,time,resource; sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np
F=N.list_files()
import concurrent.futures as cf
# headers of every bold: first bytes only
import gzip,zlib,urllib.request,nibabel as nib
def hdr(f):
    r=urllib.request.Request(F[f]["url"],headers={"Range":"bytes=0-4000"}); b=zlib.decompressobj(31).decompress(urllib.request.urlopen(r).read())
    h=nib.Nifti1Header(b[:348]); return f,h.get_data_shape(),h.get_zooms(),h.get_best_affine().round(1)[:3].ravel().tolist(),h.get_data_dtype()
with cf.ThreadPoolExecutor(8) as e:
    for x in e.map(hdr,sorted(f for f in F if f.endswith(".nii.gz"))): print(x[0][-36:],*x[1:])
t=time.time(); d,a=N.read_nifti(F[N.stem("sub-02","loc")+"_bold.nii.gz"]["url"]); print("read",time.time()-t,d.shape,d.min(),d.max())
t=time.time(); s=N.slice_time(d,N.read_sidecar(F,"sub-02","loc")["SliceTiming"]); print("st",time.time()-t)
m=N.Motion(s[...,0],a); print("mask vox",len(m.r))
# synthetic check
T=N.rigid(np.array([1.2,-.7,.9,.02,-.015,.01]),m.c); v=m.resample(s[...,0],a,np.linalg.inv(T)); print("synthetic",N.rigid_params(m.fit(v,a),m.c).round(4))
t=time.time(); o,p=N.realign(m,s,a); print("moco",time.time()-t, np.abs(p).max(0).round(3), N.fd(p).max(), (N.fd(p)>.5).sum())
print("tsnr before/after",*[np.median((x.mean(-1)/x.std(-1))[tuple(m.ijk)]) for x in (s,o)])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w && v/bin/python t1.py; date -u
```

```
anat/sub-01_ses-01_run-01_T1w.nii.gz (176, 256, 256) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) [1.0, -0.1, 0.0, -83.7, 0.1, 1.0, 0.0, -110.4, -0.0, 0.0, 1.0, -117.6] int16
1_ses-01_task-loc_run-01_bold.nii.gz (64, 64, 33, 200) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.2, 0.0, 131.3, -0.2, 3.9, -0.5, -99.1, 0.0, 0.6, 3.0, -56.0] int16
01_ses-01_task-nf_run-01_bold.nii.gz (64, 64, 33, 275) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.2, 0.0, 131.3, -0.2, 3.9, -0.5, -99.1, 0.0, 0.6, 3.0, -56.0] int16
01_ses-01_task-nf_run-02_bold.nii.gz (64, 64, 33, 275) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.2, 0.0, 131.3, -0.2, 3.9, -0.5, -99.1, 0.0, 0.6, 3.0, -56.0] int16
01_ses-01_task-nf_run-03_bold.nii.gz (64, 64, 33, 275) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.2, 0.0, 131.3, -0.2, 3.9, -0.5, -99.1, 0.0, 0.6, 3.0, -56.0] int16
01_ses-01_task-nf_run-04_bold.nii.gz (64, 64, 33, 275) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.2, 0.0, 131.3, -0.2, 3.9, -0.5, -99.1, 0.0, 0.6, 3.0, -56.0] int16
anat/sub-02_ses-01_run-01_T1w.nii.gz (176, 256, 256) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) [1.0, -0.0, 0.0, -92.8, 0.0, 1.0, 0.0, -108.1, -0.0, 0.0, 1.0, -133.5] int16
2_ses-01_task-loc_run-01_bold.nii.gz (64, 64, 33, 200) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.0, 0.1, 125.7, -0.0, 3.9, -0.5, -96.3, 0.1, 0.6, 3.0, -76.8] int16
02_ses-01_task-nf_run-01_bold.nii.gz (64, 64, 33, 275) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.0, 0.1, 125.7, -0.0, 3.9, -0.5, -96.3, 0.1, 0.6, 3.0, -76.8] int16
02_ses-01_task-nf_run-02_bold.nii.gz (64, 64, 33, 275) (np.float32(4.0), np.float32(4.0), np.float32(3.0), np.float32(2.0)) [-4.0, -0.0, 0.1, 125.7, -0.0, 3.9, -0.5, -96.3, 0.1, 0.6, 3.0, -76.8] int16
02_ses-01_task-nf_run-03_bol
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
a=s.index("def slice_time("); b=s.index("def rigid(p, c)")
s=s[:a]+'''def slice_time(data, slice_times):
    """Cubic interpolation of every slice to the start of its volume."""
    n = data.shape[3]
    out = np.empty_like(data)
    for z, st in enumerate(slice_times):
        W = ndimage.shift(np.eye(n), (st / TR, 0), order=3, mode="nearest").astype(np.float32)
        out[:, :, z] = data[:, :, z] @ W.T
    return out


'''+s[b:]
s=s.replace('''    X = np.c_[np.ones(n), t - t.mean()] if False else np.c_[t - t.mean(), np.sin(2 * np.pi * t), np.cos(2 * np.pi * t),
                                                           np.sin(4 * np.pi * t), np.cos(4 * np.pi * t)]
''','''    X = np.c_[t, np.sin(2 * np.pi * t), np.cos(2 * np.pi * t), np.sin(4 * np.pi * t), np.cos(4 * np.pi * t)]
''')
s=s.replace('''brain), and T1 to the mean EPI (rigid). Returns point maps (MNI to T1, T1 to EPI, EPI to MNI)."""''','''brain), and T1 to the mean EPI (rigid). Returns the 4x4 matrix from MNI to EPI world coordinates,
    and the brain-masked T1 with the matrix from MNI to T1, for the check of the alignment."""''')
s=s.replace('''    return r2["fwdtransforms"], r3["fwdtransforms"], Tb
''','''    p = np.array([[0, 0, 0], [50, 0, 0], [0, 50, 0], [0, 0, 50.]])
    q = ants_points(p, r2["fwdtransforms"])
    e = ants_points(q, r3["fwdtransforms"])
    mat = lambda q: np.r_[np.c_[((q[1:] - q[0]) / 50).T, q[0]], [[0, 0, 0, 1]]]
    return mat(e), mat(q), Tb


# ---------------------------------------------------------------- one participant
SIDES = ("L", "R")


def apply(m, xyz):
    return xyz @ m[:3, :3].T + m[:3, 3]


def process(sub, files):
    """Stream and preprocess one participant. Returns, all in memory:

    par, blocks, cues: motion parameters, blocks and logged cues per run;
    loc_t: localizer t-maps (native grid) per smoothing, spike rule and serial correlation;
    ts: per run and smoothing, filtered time courses of the voxels near hMT+/V5 (`near`);
    mni: filtered, smoothed NF1 and NF2 data on the 3 mm MNI grid; mean: mean volume."""
    out = {"sub": sub, "par": {}, "blocks": {}, "cues": {}, "ts": {}, "mni": {}, "raw_mean": {}}
    t1, t1aff = read_nifti(files[f"{sub}/ses-01/anat/{sub}_ses-01_run-01_T1w.nii.gz"]["url"])
    grid = mni_grid()[0]
    for run in RUNS:
        d, aff = read_nifti(files[stem(sub, run) + "_bold.nii.gz"]["url"])
        d = slice_time(d, read_sidecar(files, sub, run)["SliceTiming"])
        if run == "loc":
            mot = Motion(d[..., 0], aff)
        d, out["par"][run] = realign(mot, d, aff)
        ev = read_events(files, sub, run)
        out["blocks"][run] = blocks(ev, run)
        if run in ("nf2", "nf3"):
            out["cues"][run] = cues(ev)
        if run == "loc":
            mean = d.mean(-1)
            M, M_t1, _ = register(t1, t1aff, mean, mot.aff)
            out.update(M=M, M_t1=M_t1, aff=mot.aff, shape=mot.shape, mean=mean, t1=t1, t1aff=t1aff)
            ijk = np.indices(mot.shape).reshape(3, -1)
            nat = apply(mot.aff, ijk.T)
            mni = apply(np.linalg.inv(M), nat)
            brain = (sample((mean > 0.35 * np.percentile(mean, 98)).astype(np.float32), mot.aff, nat, 0) > 0)
            # lateral occipito-temporal voxels: within 30 mm of the atlas center of V5, either side
            near = brain & (np.minimum(*[np.linalg.norm(mni - v5_center(s), axis=1) for s in SIDES]) < 30)
            out.update(near=ijk[:, near].T, near_mni=mni[near], brain_n=int(brain.sum()))
            idx = tuple(ijk[:, near])
        for sm in (False, True):
            x = smooth(d, mot.aff) if sm else d
            out["ts"][run, sm] = highpass(x[idx]).astype(np.float32)
        if run in ("nf2", "nf3"):   # x holds the smoothed data here
            vox = apply(np.linalg.inv(mot.aff) @ M, grid).T
            y = np.stack([ndimage.map_coordinates(x[..., k], vox, order=1, mode="constant") for k in range(x.shape[3])], 1)
            out["mni"][run] = highpass(y).astype(np.float32)
    return out


_V5 = {}


def v5_center(side):
    """Center of gravity of the Juelich outline of hOc5 (V5/MT+), MNI mm."""
    if side not in _V5:
        vol, aff, lab = atlas("juelich")
        i = [k for k, l in lab.items() if l == f"GM_Visual_cortex_V5_{side}"][0]
        _V5[side] = apply(aff, np.argwhere(np.rint(vol) == i)).mean(0)
    return _V5[side]
''')
open("nfmt.py","w").write(s)
E
cat > $TMPDIR/w/run1.py <<'E'
import os,sys,pickle,time,resource
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N
F=N.list_files()
for s in sys.argv[1:]:
    t=time.time(); r=N.process(s,F); pickle.dump(r,open(f"{os.environ['TMPDIR']}/w/{s}.pkl","wb"),protocol=4)
    print(s,round(time.time()-t),"s",round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),"GB",flush=True)
E
cd $TMPDIR/w; python3 -m py_compile entries/direito-2021/nfmt.py
(v/bin/python run1.py sub-01 2>&1 | tail -5) & (v/bin/python run1.py sub-02 2>&1| tail -5) & wait; date -u
```

```
~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/direito-2021/nfmt.py", line 386, in apply
    return xyz @ m[:3, :3].T + m[:3, 3]
           ~~~~^~~~~~~~~~~~~
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 3 is different from 4)
                ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/direito-2021/nfmt.py", line 386, in apply
    return xyz @ m[:3, :3].T + m[:3, 3]
           ~~~~^~~~~~~~~~~~~
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 3 is different from 4)
Fri Jan  1 12:18:44 UTC 2027
Shell cwd was reset to
```

**Agent**

The Juelich atlas file is 4D. I'll squeeze it, and time each step to find the slow one.

**Agent calls Bash**

```bash
cd entries/direito-2021 && sed -i 's/    return np.asarray(img.dataobj), img.affine, dict(zip/    return np.squeeze(np.asarray(img.dataobj)), img.affine, dict(zip/' nfmt.py
cat > $TMPDIR/w/t2.py <<'E'
import os,sys,time
n=sys.argv[1]
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]=n
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np, ants
for nm in ("juelich","harvard_oxford","talairach_ba","talairach_gyrus"): print(nm,N.atlas(nm)[0].shape)
F=N.list_files(); s="sub-02"
t=time.time(); t1,ta=N.read_nifti(F[f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz"]["url"]); d,a=N.read_nifti(F[N.stem(s,"loc")+"_bold.nii.gz"]["url"]); print("read",time.time()-t)
t=time.time(); d=N.slice_time(d,N.read_sidecar(F,s,"loc")["SliceTiming"]); print("st",time.time()-t)
m=d[...,:20].mean(-1)
t=time.time(); T=ants.n4_bias_field_correction(N.to_ants(t1,ta),shrink_factor=4); print("n4",time.time()-t,flush=True)
t=time.time(); M,Mt,_=N.register(t1,ta,m,a); print("reg",time.time()-t); print(M.round(3))
E
cd $TMPDIR/w; timeout 170 v/bin/python t2.py 4; date -u
```

```
juelich (149, 169, 154, 121)
harvard_oxford (151, 194, 159, 113)
talairach_ba (141, 172, 110)
talairach_gyrus (141, 172, 110)
read 1.4786474704742432
st 0.5155627727508545
n4 40.26974940299988
reg 69.0536642074585
[[ 9.570e-01 -2.000e-03  1.000e-02 -5.940e-01]
 [-7.000e-03  9.260e-01 -2.390e-01  2.396e+01]
 [ 1.500e-02  2.700e-01  8.490e-01 -9.350e+00]
 [ 0.000e+00  0.000e+00  0.000e+00  1.000e+00]]
Fri Jan  1 12:20:52 UTC 2027
Shell cwd was reset to
```

**Agent**

N4 bias correction at full resolution is the slow part, so I'll downsample first. Juelich and Harvard-Oxford turn out to be probabilistic maps, so I'll threshold them at 25%.

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
a=s.index("def atlas(name):"); b=s.index("def template_path()")
s=s[:a]+'''P_ATLAS = 25  # percent, the usual threshold of the probabilistic atlases


def atlas(name, wanted):
    """(boolean volume, affine) of the labels whose name contains any of `wanted`, MNI152 space.

    Files of the atlasreader package. Juelich and Harvard-Oxford are probability maps, one volume
    per label, and are thresholded at P_ATLAS; the Talairach ones are label volumes."""
    d = os.path.join(importlib.util.find_spec("atlasreader").submodule_search_locations[0], "data", "atlases")
    img = nib.load(os.path.join(d, f"atlas_{name}.nii.gz"))
    lab = pd.read_csv(os.path.join(d, f"labels_{name}.csv"))
    keep = [int(i) for i, l in zip(lab.iloc[:, 0], lab.iloc[:, 1]) if any(w in l for w in wanted)]
    assert keep, wanted
    data = np.asanyarray(img.dataobj)
    if data.ndim == 4:
        return np.any([data[..., i] >= P_ATLAS for i in keep], axis=0), img.affine
    return np.isin(np.rint(data).astype(int), keep), img.affine


'''+s[b:]
a=s.index("def atlas_mask("); b=s.index("def to_ants(")
s=s[:a]+'''def atlas_mask(name, wanted, xyz):
    """True at the points xyz (MNI) that lie in any label whose name contains any of `wanted`."""
    vol, aff = atlas(name, wanted)
    return sample(vol.astype(np.float32), aff, xyz, order=0) > 0.5


'''+s[b:]
s=s.replace('''        vol, aff, lab = atlas("juelich")
        i = [k for k, l in lab.items() if l == f"GM_Visual_cortex_V5_{side}"][0]
        _V5[side] = apply(aff, np.argwhere(np.rint(vol) == i)).mean(0)
''','''        vol, aff = atlas("juelich", [f"GM_Visual_cortex_V5_{side}"])
        _V5[side] = apply(aff, np.argwhere(vol)).mean(0)
''')
s=s.replace('''    T = ants.n4_bias_field_correction(to_ants(t1, t1aff), shrink_factor=4)
    T = ants.resample_image(T, (1.5, 1.5, 1.5), False, 0)
''','''    T = ants.resample_image(to_ants(t1, t1aff), (2, 2, 2), False, 0)
    T = ants.n4_bias_field_correction(T, shrink_factor=3, convergence={"iters": [30, 30, 20], "tol": 1e-6})
''').replace("to_ants(epi, epiaff), shrink_factor=2)",'to_ants(epi, epiaff), shrink_factor=2, convergence={"iters": [30, 20], "tol": 1e-6})')
open("nfmt.py","w").write(s)
E
cat > $TMPDIR/w/t3.py <<'E'
import os,sys,time
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np, ants, importlib.util, pandas as pd
for h in N.SIDES: print("V5",h,N.v5_center(h))
for nm,w in (("harvard_oxford",["Left_Putamen"]),("harvard_oxford",["Left_Accumbens"]),("talairach_ba",["Brodmann_area_44"]),("talairach_gyrus",["Insula"])):
    v,a=N.atlas(nm,w); x=N.apply(a,np.argwhere(v)); print(nm,w,len(x),x.mean(0).round(),x.min(0),x.max(0))
F=N.list_files(); s=sys.argv[1]
t1,ta=N.read_nifti(F[f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz"]["url"]); d,a=N.read_nifti(F[N.stem(s,"loc")+"_bold.nii.gz"]["url"]); m=d[...,:20].mean(-1)
t=time.time(); M,Mt,_=N.register(t1,ta,m,a); print("reg",time.time()-t); print(M.round(3))
E
cd $TMPDIR/w; timeout 170 v/bin/python t3.py sub-02; date -u
```

```
V5 L [-41.91895803 -74.14327062   5.48408104]
V5 R [ 49.2637206  -65.9914469    4.40912331]
harvard_oxford ['Left_Putamen'] 8391 [-25.   0.   0.] [-33. -24. -13.] [-13.  21.  15.]
harvard_oxford ['Left_Accumbens'] 1116 [-10.  12.  -7.] [-16.   5. -14.] [-5. 20. -1.]
talairach_ba ['Brodmann_area_44'] 3180 [ 1. 11. 12.] [-61.  -2.   6.] [63. 18. 21.]
talairach_gyrus ['Insula'] 29520 [ 1. -7.  9.] [-57. -44.  -6.] [58. 25. 21.]
reg 72.47772550582886
[[ 9.5100e-01 -6.0000e-03  8.0000e-03 -6.3000e-01]
 [-4.0000e-03  9.2000e-01 -2.4600e-01  2.3864e+01]
 [ 1.8000e-02  2.7500e-01  8.4000e-01 -9.1880e+00]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]]
Fri Jan  1 12:22:32 UTC 2027
Shell cwd was reset to
```

**Agent**

Results are stable across resolutions. The template is still at 1 mm, so dropping it to 2 mm should speed registration up a lot.

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
s=s.replace('''    tpl = ants.image_read(template_path())
''','''    tpl = ants.resample_image(ants.image_read(template_path()), (2, 2, 2), False, 0)
''')
open("nfmt.py","w").write(s)
E
cd $TMPDIR/w; timeout 170 v/bin/python t3.py sub-02 | tail -5; 
cat > prof.sh <<'E'
E
(timeout 400 v/bin/python run1.py sub-01 2>&1 | tail -5) & (timeout 400 v/bin/python run1.py sub-02 2>&1| tail -5) & (timeout 400 v/bin/python run1.py sub-06 2>&1| tail -5) & wait; date -u
```

```
reg 27.370888710021973
[[ 9.450e-01  4.000e-03  7.000e-03 -3.110e-01]
 [-1.100e-02  9.190e-01 -2.370e-01  2.373e+01]
 [ 1.400e-02  2.680e-01  8.350e-01 -9.192e+00]
 [ 0.000e+00  0.000e+00  0.000e+00  1.000e+00]]
    raw = gzip.decompress(read_bytes(url))
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/gzip.py", line 633, in decompress
    raise EOFError("Compressed file ended before the end-of-stream "
                   "marker was reached")
EOFError: Compressed file ended before the end-of-stream marker was reached
sub-01 110 s 1.47 GB
sub-02 113 s 1.48 GB
Fri Jan  1 12:25:11 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t6.py <<'E'
import sys,zlib,hashlib,concurrent.futures as cf; sys.path.insert(0,"entries/direito-2021")
import nfmt as N
F=N.list_files()
def chk(f):
    b=N.read_bytes(F[f]["url"]); d=zlib.decompressobj(31); o=d.decompress(b)
    return f[-36:],len(b)==F[f]["size"],hashlib.md5(b).hexdigest() in F[f]["id"],d.eof,len(o),len(d.unused_data)
fs=[f for f in F if f.endswith("nii.gz") and ("sub-06" in f or "sub-05" in f)]
with cf.ThreadPoolExecutor(3) as e:
    for r in e.map(chk,fs): print(*r)
print("expect", 64*64*33*275*2+352, 64*64*33*200*2+352)
E
cd $TMPDIR/w; timeout 170 v/bin/python t6.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; printf '%s\n' sub-03 sub-04 sub-05 sub-07 | timeout 900 xargs -P4 -n1 v/bin/python run1.py 2>&1 | tail -8; date -u
```

```
6_ses-01_task-loc_run-01_bold.nii.gz True True False 52136232 0
06_ses-01_task-nf_run-01_bold.nii.gz True True False 51556029 0
06_ses-01_task-nf_run-02_bold.nii.gz True True False 51694794 0
06_ses-01_task-nf_run-03_bold.nii.gz True True False 52193354 0
06_ses-01_task-nf_run-04_bold.nii.gz True True False 51842110 0
anat/sub-06_ses-01_run-01_T1w.nii.gz True True True 23069024 0
5_ses-01_task-loc_run-01_bold.nii.gz True True True 54067552 0
05_ses-01_task-nf_run-01_bold.nii.gz True True True 74342752 0
05_ses-01_task-nf_run-02_bold.nii.gz True True True 74342752 0
05_ses-01_task-nf_run-03_bold.nii.gz True True True 74342752 0
05_ses-01_task-nf_run-04_bold.nii.gz True True True 74342752 0
anat/sub-05_ses-01_run-01_T1w.nii.gz True True True 23069024 0
expect 74342752 54067552
Fri Jan  1 12:25:23 UTC 2027
Shell cwd was reset to
```

```
sub-07 192 s 1.48 GB
sub-05 193 s 1.48 GB
sub-03 193 s 1.48 GB
sub-04 195 s 1.47 GB
Fri Jan  1 12:28:40 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
a=s.index("def read_nifti("); b=s.index("P_ATLAS = 25")
s=s[:a]+'''def gunzip(raw):
    """(bytes, complete): what a gzip stream holds, and whether it reaches its end marker."""
    d = zlib.decompressobj(31)
    return d.decompress(raw), d.eof


def read_nifti(url):
    """(data, affine). A file whose compressed stream is cut off gives its complete volumes only."""
    b, complete = gunzip(read_bytes(url))
    if complete:
        img = nib.Nifti1Image.from_bytes(b)
        return np.asarray(img.dataobj, dtype=np.float32), img.affine
    h = nib.Nifti1Header(b[:348])
    off, shape = int(h["vox_offset"]), h.get_data_shape()
    vol = int(np.prod(shape[:3]))
    n = (len(b) - off) // (vol * h.get_data_dtype().itemsize)
    d = np.frombuffer(b, h.get_data_dtype(), vol * n, off).reshape(shape[:3] + (n,), order="F")
    slope, inter = h.get_slope_inter()
    return d.astype(np.float32) * (slope or 1) + (inter or 0), h.get_best_affine()


'''+s[b:]
s=s.replace("import urllib.request\n","import urllib.request\nimport zlib\n").replace("import gzip\n","")
open("nfmt.py","w").write(s)
E
cat > $TMPDIR/w/v.py <<'E'
import sys; sys.path.insert(0,"entries/direito-2021")
import nfmt as N
print(N._post('{ dataset(id:"ds004142"){ snapshots { tag created } } }'))
a,b=N.list_files("1.0.0"),N.list_files()
print("only old",set(a)-set(b),"only new",set(b)-set(a)); print("changed",[f for f in a if f in b and a[f]["id"]!=b[f]["id"]])
E
cd $TMPDIR/w; v/bin/python v.py; printf '%s\n' sub-06 sub-08 sub-09 sub-10 | timeout 900 xargs -P4 -n1 v/bin/python run1.py 2>&1 | tail -8; date -u
```

```
{'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2022-05-30T16:38:56.000Z'}, {'tag': '1.0.1', 'created': '2022-06-13T14:18:47.000Z'}]}}
only old set() only new set()
changed ['CHANGES', 'dataset_description.json', 'task-loc_bold.json', 'task-nf_bold.json']
sub-06 150 s 1.47 GB
sub-08 176 s 1.48 GB
sub-09 181 s 1.48 GB
sub-10 183 s 1.47 GB
Fri Jan  1 12:32:00 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/aud.py <<'E'
import os,sys,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np
from scipy import ndimage
F=N.list_files(); g,mask,ga=N.mni_grid(); aud=N.atlas_mask("juelich",["Primary_auditory"],g)
out={}
s=sys.argv[1]; r=pickle.load(open(s+".pkl","rb"))
import concurrent.futures as cf
v=N.apply(np.linalg.inv(r["aff"])@r["M"],g).T
for run in N.RUNS[1:]:
    d,a=N.read_nifti(F[N.stem(s,run)+"_bold.nii.gz"]["url"]); d=N.slice_time(d,N.read_sidecar(F,s,run)["SliceTiming"])
    d=N.smooth(d,a); y=np.stack([ndimage.map_coordinates(d[...,k],v,order=1) for k in range(d.shape[3])],1)
    out[run]=N.highpass(y).astype(np.float32)
res={}
for run in out:
    Y=out[run]; n=Y.shape[1]; p=r["par"][run]; ok=Y.mean(1)>200
    # order match: mean explained F over brain for 2OMI/4OMI design from each run's log
    fit={}
    for ev in N.RUNS[1:]:
        X=N.design(r["blocks"][ev],["2OMI","4OMI"],p); X0=X[:,2:]
        rss=lambda X:((Y[ok]-Y[ok]@np.linalg.pinv(X).T@X.T)**2).sum(1)
        a1,a0=rss(X),rss(X0); fit[ev]=round(float(np.mean(((a0-a1)/2)/(a1/(n-X.shape[1])))),2)
    # evoked auditory response at block onset (instruction) and to cue times 10,18 s: FIR over 22 s block
    y=Y[aud&ok].mean(0); y=100*(y/y.mean()-1); k=[int(b[0]/2) for b in r["blocks"][run][1:] if b[0]/2+13<=n]
    res[run]=(fit,np.mean([y[i:i+11]-y[i:i+11].mean() for i in k],0).round(2))
for run in res: print(s,run,res[run][0],res[run][1],flush=True)
pickle.dump({k:v[aud].mean(0) for k,v in out.items()},open(s+"_aud.pkl","wb"))
E
cat > $TMPDIR/w/regfig.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ax=np.array([[x,y,z] for z in (0,) for y in range(80,-112,-2) for x in range(-76,78,2)],float); sg=np.array([[2,y,z] for z in range(80,-60,-2) for y in range(-110,80,2)],float)
v,a=N.atlas("harvard_oxford",["Putamen","Lateral_Ventric","Accumb"]); 
import nibabel as nib
t=nib.load(N.template_path()); td=np.asarray(t.dataobj,dtype=np.float32)
f,A=plt.subplots(4,10,figsize=(22,9))
for i,s in enumerate(N.SUBS):
    r=pickle.load(open(s+".pkl","rb"))
    for j,(p,sh) in enumerate(((ax,(96,77)),(sg,(70,95)))):
        b=(N.sample(td,t.affine,p,1)>0).reshape(sh)
        for k,(im,M,aff) in enumerate(((r["mean"],r["M"],r["aff"]),(r["t1"],r["M_t1"],r["t1aff"]))):
            q=A[2*j+k,i]; q.imshow(N.sample(im,aff,N.apply(M,p),1).reshape(sh),cmap="gray"); q.contour(b,[.5],colors="r",linewidths=.6); q.axis("off")
            if j==0: q.contour((N.sample(v.astype("f4"),a,p,0)>.5).reshape(sh),[.5],colors="c",linewidths=.6)
    A[0,i].set_title(s)
plt.tight_layout(); plt.savefig("reg.png",dpi=60)
E
cd $TMPDIR/w; v/bin/python regfig.py & cd $TMPDIR/w; printf '%s\n' sub-0{1..9} sub-10 | timeout 600 xargs -P3 -n1 v/bin/python aud.py 2>&1 | sort; wait; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg.png"
}
```

```
sub-01 nf1 {'nf1': 11.18, 'nf2': 8.39, 'nf3': 8.39, 'nf4': 8.11} [-0.02 -0.01  0.17  0.23  0.02 -0.09 -0.12 -0.11 -0.02 -0.03 -0.03]
sub-01 nf2 {'nf1': 12.04, 'nf2': 13.19, 'nf3': 13.19, 'nf4': 12.68} [ 0.05  0.04  0.08 -0.01 -0.07 -0.05  0.01  0.15  0.02 -0.14 -0.09]
sub-01 nf3 {'nf1': 13.7, 'nf2': 15.64, 'nf3': 15.64, 'nf4': 14.15} [ 0.13  0.03  0.07  0.04 -0.05 -0.09 -0.06  0.08 -0.01 -0.11 -0.03]
sub-01 nf4 {'nf1': 11.21, 'nf2': 10.16, 'nf3': 10.16, 'nf4': 10.87} [-0.   -0.01  0.09 -0.06 -0.1  -0.03  0.    0.04  0.07  0.03 -0.04]
sub-02 nf1 {'nf1': 3.59, 'nf2': 3.53, 'nf3': 3.54, 'nf4': 4.18} [-0.02 -0.    0.21  0.17 -0.07 -0.07 -0.02 -0.06 -0.06 -0.05 -0.03]
sub-02 nf2 {'nf1': 4.25, 'nf2': 6.37, 'nf3': 4.32, 'nf4': 4.93} [ 0.13  0.12  0.18  0.07 -0.04 -0.08 -0.1   0.02 -0.05 -0.18 -0.08]
sub-02 nf3 {'nf1': 3.91, 'nf2': 3.55, 'nf3': 4.9, 'nf4': 4.13} [ 0.17  0.12  0.07 -0.02 -0.08 -0.08 -0.03  0.1  -0.   -0.17 -0.07]
sub-02 nf4 {'nf1': 8.34, 'nf2': 7.83, 'nf3': 7.87, 'nf4': 8.92} [-0.    0.02  0.17  0.07 -0.11 -0.06  0.01  0.02 -0.02 -0.06 -0.03]
sub-03 nf1 {'nf1': 10.9, 'nf2': 11.66, 'nf3': 11.82, 'nf4': 11.66} [-0.21 -0.12  0.25  0.33  0.25  0.04 -0.09 -0.13 -0.11 -0.08 -0.13]
sub-03 nf2 {'nf1': 6.73, 'nf2': 9.26, 'nf3': 6.52, 'nf4': 9.26} [ 0.13  0.25  0.47  0.27 -0.19 -0.45 -0.41  0.11  0.21 -0.11 -0.28]
sub-03 nf3 {'nf1': 5.16, 'nf2': 4.92, 'nf3': 10.18, 'nf4': 4.92} [ 0.17  0.44  0.63  0.15 -0.38 -0.58 -0.42  0.12  0.15 -0.14 -0.14]
sub-03 nf4 {'nf1': 13.9, 'nf2': 14.45, 'nf3': 13.27, 'nf4': 14.45} [-0.08  0.03  0.32  0.26 -0.07 -0.17 -0.13 -0.04  0.01 -0.01 -0.12]
sub-04 nf1 {'nf1': 3.13, 'nf2': 2.9, 'nf3': 2.97, 'nf4': 7.18} [ 0.06 -0.03  0.   -0.08 -0.13 -0.08 -0.03 -0.06 -0.01  0.18  0.18]
sub-04 nf2 {'nf1': 14.01, 'nf2': 14.48, 'nf3': 14.23, 'nf4': 21.29} [ 0.01  0.1   0.24  0.19 -0.03 -0.03 -0.16 -0.12 -0.05 -0.09 -0.06]
sub-04 nf3 {'nf1': 7.9, 'nf2': 12.31, 'nf3': 5.64, 'nf4': 6.56} [-0.02  0.07  0.05  0.16 -0.1   0.05  0.03 -0.08 -0.05 -0.03 -0.07]
[... 27 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
a=s.index("def register("); b=s.index("    E = ants.n4_bias_field_correction(to_ants(epi")
s=s[:a]+'''def register(t1, t1aff, epi, epiaff):
    """ANTs: MNI152 brain to T1, and T1 to the mean EPI (rigid, 6 parameters).

    The T1 includes the skull and the template does not. So the first pass is rigid (no scaling, which
    could stretch the template to the skull), and its brain mask is used for two affine passes (12
    parameters), each of which sees only the brain given by the pass before. Returns the 4x4 matrix
    from MNI to EPI world coordinates, and the matrix from MNI to T1 and the brain-masked T1, for the
    check of the alignment."""
    import ants
    tpl = ants.resample_image(ants.image_read(template_path()), (2, 2, 2), False, 0)
    tmask = ants.threshold_image(tpl, 1, 1e9)
    T = ants.resample_image(to_ants(t1, t1aff), (2, 2, 2), False, 0)
    T = ants.n4_bias_field_correction(T, shrink_factor=3, convergence={"iters": [30, 30, 20], "tol": 1e-6})
    kw = dict(random_seed=1, aff_metric="mattes")
    # start from the brain's position: the EPI, in the same scanner space, shows brain only
    e = ndimage.gaussian_filter(epi, 1)
    c = apply(epiaff, np.argwhere(e > 0.35 * np.percentile(e, 98)))
    top = np.percentile(c, 99, axis=0), np.percentile(c, 1, axis=0)
    shift = (top[0] + top[1]) / 2 - np.array([0, -17, 8])  # the template brain's middle
    init = ants.create_ants_transform(transform_type="Euler3DTransform", translation=list(shift * [-1, -1, 1]))
    f = os.path.join(tempfile.mkdtemp(), "init.mat")
    ants.write_transform(init, f)
    mk = lambda tx, k: ants.iMath(ants.apply_transforms(T, tmask, tx, "nearestNeighbor", whichtoinvert=[True] * len(tx)), "MD", k)
    r = ants.registration(tpl, T, "Rigid", initial_transform=f, mask=ants.iMath(tmask, "ME", 2), **kw)
    for grow in (2, 1):
        r = ants.registration(tpl, T * mk(r["fwdtransforms"], grow), "Affine", initial_transform=r["fwdtransforms"][0], **kw)
    r2 = r
    m2 = mk(r2["fwdtransforms"], 1)
    Tb = T * m2
'''+s[b:]
s=s.replace("import os\nimport time","import os\nimport tempfile\nimport time")
open("nfmt.py","w").write(s)
E
cat > $TMPDIR/w/reg1.py <<'E'
import os,sys,pickle,time
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np
s=sys.argv[1]; r=pickle.load(open(s+".pkl","rb")); t=time.time()
M,Mt,_=N.register(r["t1"],r["t1aff"],r["mean"],r["aff"])
print(s,round(time.time()-t),"s scales",np.linalg.svd(Mt[:3,:3])[1].round(3),"T1-EPI shift at center",(N.apply(M,np.zeros((1,3)))-N.apply(Mt,np.zeros((1,3)))).round(1), "old scales",np.linalg.svd(r["M_t1"][:3,:3])[1].round(3),flush=True)
pickle.dump((M,Mt),open(s+"_reg.pkl","wb"))
E
cd $TMPDIR/w; printf '%s\n' sub-02 sub-06 sub-01 sub-04 | timeout 400 xargs -P4 -n1 v/bin/python reg1.py 2>&1 | tail -12; date -u
```

```
sub-04 42 s scales [1.106 1.075 1.053] T1-EPI shift at center [[ 0.1 -1.2 -1.6]] old scales [0.936 0.882 0.839]
sub-02 43 s scales [1.112 1.104 1.077] T1-EPI shift at center [[ 0.1 -0.7  3.5]] old scales [1.271 1.136 1.125]
sub-06 44 s scales [1.119 1.066 1.062] T1-EPI shift at center [[0.  1.3 3.8]] old scales [1.105 1.069 1.045]
sub-01 44 s scales [1.1   1.068 0.977] T1-EPI shift at center [[ 0.9 -2.2  5.4]] old scales [0.914 0.899 0.837]
Fri Jan  1 12:35:24 UTC 2027
Shell cwd was reset to
```

**Agent**

The rigid pass reached the skull because the MNI brain is about 10% larger than a typical one. The eight good fits all scaled by 0.84 to 0.94, so I'll start from a scaled template.

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
s=s.replace('''    The T1 includes the skull and the template does not. So the first pass is rigid (no scaling, which
    could stretch the template to the skull), and its brain mask is used for two affine passes (12
    parameters), each of which sees only the brain given by the pass before.''','''    The T1 includes the skull and the template does not. So the first pass is rigid (fitted scaling
    could stretch the template to the skull) from a template shrunk to 0.9, as the MNI brain is about
    10% larger than most, and its brain mask is used for two affine passes (12 parameters), each of
    which sees only the brain given by the pass before.''')
a=s.index("    init = ants.create_ants_transform("); b=s.index("    mk = lambda tx, k")
s=s[:a]+'''    lps, mid = np.array([-1, -1, 1]), np.array([0, -17, 8])
    init = ants.create_ants_transform(transform_type="AffineTransform", matrix=0.9 * np.eye(3), center=list(mid * lps * 1.0),
                                      translation=list(shift * lps))
    f = os.path.join(tempfile.mkdtemp(), "init.mat")
    ants.write_transform(init, f)
'''+s[b:]
s=s.replace('''    r = ants.registration(tpl, T, "Rigid", initial_transform=f, mask=ants.iMath(tmask, "ME", 2), **kw)
    for grow in (2, 1):
        r = ants.registration(tpl, T * mk(r["fwdtransforms"], grow), "Affine", initial_transform=r["fwdtransforms"][0], **kw)
''','''    r = ants.registration(tpl, T, "Rigid", initial_transform=f, mask=tmask, **kw)
    for grow in (2, 1):
        r = ants.registration(tpl, T * mk(r["fwdtransforms"], grow), "Affine", initial_transform=r["fwdtransforms"], **kw)
''')
open("nfmt.py","w").write(s)
E
cat >> $TMPDIR/w/reg1.py <<'E'
E
cd $TMPDIR/w; printf '%s\n' sub-02 sub-06 sub-01 sub-04 | timeout 400 xargs -P4 -n1 v/bin/python reg1.py 2>&1 | tail -12; date -u
```

```
sub-01 44 s scales [0.919 0.901 0.87 ] T1-EPI shift at center [[-0.1 -1.   3.4]] old scales [0.914 0.899 0.837]
sub-06 44 s scales [0.992 0.952 0.912] T1-EPI shift at center [[0.1 0.7 5.8]] old scales [1.105 1.069 1.045]
sub-04 45 s scales [0.948 0.936 0.914] T1-EPI shift at center [[-0.  -1.  -1.9]] old scales [0.936 0.882 0.839]
sub-02 45 s scales [0.955 0.952 0.917] T1-EPI shift at center [[ 0.1 -0.9  3.9]] old scales [1.271 1.136 1.125]
Fri Jan  1 12:36:22 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; printf '%s\n' sub-03 sub-05 sub-07 sub-08 sub-09 sub-10 | timeout 400 xargs -P4 -n1 v/bin/python reg1.py 2>&1 | tail -12
sed -i 's/    r=pickle.load(open(s+".pkl","rb"))/    r=pickle.load(open(s+".pkl","rb")); r["M"],r["M_t1"]=pickle.load(open(s+"_reg.pkl","rb"))/' regfig.py; v/bin/python regfig.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg.png"
}
```

```
sub-08 42 s scales [0.99  0.973 0.929] T1-EPI shift at center [[0.5 0.4 2.7]] old scales [0.989 0.974 0.898]
sub-07 44 s scales [0.98  0.94  0.918] T1-EPI shift at center [[0.2 1.2 6.1]] old scales [0.972 0.925 0.904]
sub-05 44 s scales [0.956 0.95  0.903] T1-EPI shift at center [[-0.2 -0.   3.9]] old scales [0.956 0.946 0.881]
sub-03 45 s scales [0.989 0.962 0.955] T1-EPI shift at center [[ 0.3 -0.9  4.3]] old scales [0.999 0.947 0.894]
sub-09 34 s scales [0.993 0.972 0.964] T1-EPI shift at center [[ 0.7 -1.5  2.2]] old scales [1.048 0.948 0.934]
sub-10 34 s scales [0.98  0.967 0.952] T1-EPI shift at center [[-0.7  0.6  3.9]] old scales [0.992 0.923 0.88 ]
Fri Jan  1 12:37:54 UTC 2027
Shell cwd was reset to
```

Result: no output.

**Agent**

All ten registrations are now good. I'll add the auditory time course to the per-subject pass and re-run everyone with the fixed registration.

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
s=s.replace('''        if run in ("nf2", "nf3"):   # x holds the smoothed data here
            vox = apply(np.linalg.inv(mot.aff) @ M, grid).T
''','''        vox = apply(np.linalg.inv(mot.aff) @ M, grid).T   # x holds the smoothed data from here on
        if run != "loc":
            y = [ndimage.map_coordinates(x[..., k], vox[:, aud], order=1).mean() for k in range(x.shape[3])]
            out["aud"][run] = highpass(np.array(y))
        if run in ("nf2", "nf3"):
''').replace('"mni": {}, "raw_mean": {}}','"mni": {}, "aud": {}}').replace('''    grid = mni_grid()[0]
    for run''','''    grid = mni_grid()[0]
    aud = atlas_mask("juelich", ["Primary_auditory"], grid)
    for run''').replace('''    mni: filtered, smoothed NF1 and NF2 data on the 3 mm MNI grid; mean: mean volume."""''','''    aud: filtered mean time course of primary auditory cortex (Juelich), imagery runs;
    mni: filtered, smoothed NF1 and NF2 data on the 3 mm MNI grid; mean: mean localizer volume."""''')
open("nfmt.py","w").write(s)
E
cd $TMPDIR/w; printf '%s\n' sub-0{1..9} sub-10 | timeout 900 xargs -P4 -n1 v/bin/python run1.py 2>&1 | tail -12; date -u
```

```
sub-02 199 s 1.41 GB
sub-01 201 s 1.4 GB
sub-04 202 s 1.46 GB
sub-03 204 s 1.42 GB
sub-06 158 s 1.4 GB
sub-07 197 s 1.4 GB
sub-05 200 s 1.4 GB
sub-08 198 s 1.41 GB
sub-09 130 s 1.46 GB
sub-10 119 s 1.41 GB
Fri Jan  1 12:46:48 UTC 2027
Shell cwd was reset to
```

**Agent**

Now the target region: localizer maps, and where the motion peaks fall.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/loc.py <<'E'
import os,sys,pickle
os.environ["OMP_NUM_THREADS"]="4"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np
for s in N.SUBS:
    r=pickle.load(open(s+".pkl","rb")); m=r["near_mni"]; p=r["par"]["loc"]
    v5={h:N.atlas_mask("juelich",[f"GM_Visual_cortex_V5_{h}"],m) for h in N.SIDES}
    lot=N.atlas_mask("harvard_oxford",["Lateral_Occipital_Cortex_inferior","Middle_Temporal_Gyrus_temporooccipital","Inferior_Temporal_Gyrus_temporooccipital"],m)
    txt=[s,f"fdmax {max(N.fd(r['par'][q]).max() for q in N.RUNS):.2f} nsp {[int((N.fd(r['par'][q])>.5).sum()) for q in N.RUNS]}"]
    for sm in (False,True):
        t,df=N.tcontrast(N.glm(r["ts"]["loc",sm],N.design(r["blocks"]["loc"],["2OMS","4OMS","4OMI"],p)),[1,1,0])
        for h in N.SIDES:
            sd=(m[:,0]<0)==(h=="L"); q=sd&lot; k=np.flatnonzero(q)[t[q].argmax()]
            txt.append(f"{'sm' if sm else 'un'}{h} pk {t[k]:.1f} {m[k].round().astype(int).tolist()} n>5 lot {int((t[q]>5).sum())} v5 {int((t[v5[h]]>5).sum())}/{v5[h].sum()} side {int((t[sd]>5).sum())}")
    print("\n   ".join(txt))
E
cd $TMPDIR/w; v/bin/python loc.py; date -u
```

```
sub-01
   fdmax 0.39 nsp [0, 0, 0, 0, 0]
   unL pk 17.3 [-47, -75, 2] n>5 lot 65 v5 12/23 side 137
   unR pk 9.7 [48, -63, -2] n>5 lot 31 v5 9/28 side 66
   smL pk 15.4 [-52, -75, 5] n>5 lot 133 v5 22/23 side 328
   smR pk 11.6 [44, -57, 3] n>5 lot 58 v5 22/28 side 138
sub-02
   fdmax 0.40 nsp [0, 0, 0, 0, 0]
   unL pk 12.9 [-47, -69, 1] n>5 lot 29 v5 2/26 side 59
   unR pk 12.4 [50, -64, 0] n>5 lot 21 v5 2/20 side 40
   smL pk 12.7 [-47, -69, 1] n>5 lot 83 v5 12/26 side 136
   smR pk 11.0 [50, -64, 0] n>5 lot 64 v5 12/20 side 110
sub-03
   fdmax 1.53 nsp [4, 13, 0, 1, 0]
   unL pk 21.4 [-44, -64, 8] n>5 lot 120 v5 14/27 side 297
   unR pk 19.7 [48, -54, 5] n>5 lot 156 v5 17/28 side 279
   smL pk 18.0 [-48, -64, 6] n>5 lot 263 v5 27/27 side 740
   smR pk 17.2 [48, -58, 6] n>5 lot 309 v5 28/28 side 621
sub-04
   fdmax 13.43 nsp [15, 5, 16, 18, 7]
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/direito-2021 && cat >> nfmt.py <<'E'


# ---------------------------------------------------------------- target region (M2) and its measures
def loc_map(r, sm, spikes=False, ar=False):
    """t of 2OMS + 4OMS > SS (balanced) in the localizer, for the voxels near hMT+/V5."""
    X = design(r["blocks"]["loc"], ["2OMS", "4OMS", "4OMI"], r["par"]["loc"], spikes)
    return tcontrast(glm(r["ts"]["loc", sm], X, ar), [1, 1, 0])[0]


LOT = ["Lateral_Occipital_Cortex_inferior", "Middle_Temporal_Gyrus_temporooccipital",
       "Inferior_Temporal_Gyrus_temporooccipital"]   # Harvard-Oxford, lateral occipito-temporal patch


def region(r, rule, box=(2, 2, 3)):
    """Indices (into r['near']) of the rebuilt target region, both sides, and the peak of each side.

    The authors drew a box by hand over the strongest motion cluster around the middle temporal area
    on the online map, which had motion correction only. Here the box is centered on the largest t
    of the unsmoothed map inside the lateral occipito-temporal patch of each side (a choice, M2).
    rule "t5" (reading a): voxels with t > 5 in a box of 5 x 5 x 7 voxels (20 x 20 x 21 mm; the half
    sizes are `box`; the size is a choice, and the notebook varies it). rule "box" (reading b): every
    voxel of a box of 3 x 3 x 3 voxels, with a fourth slice, the one of higher t next to it, on the
    side with the higher peak, which gives 63 voxels = 3,024 mm3, the paper's mean volume."""
    t, m, ijk = r["loc_t"], r["near_mni"], r["near"]
    lot = r["lot"]
    out, peaks = [], {}
    for h in SIDES:
        q = ((m[:, 0] < 0) == (h == "L")) & lot
        peaks[h] = np.flatnonzero(q)[t[q].argmax()]
    best = max(SIDES, key=lambda h: t[peaks[h]])
    for h in SIDES:
        d = ijk - ijk[peaks[h]]
        if rule == "t5":
            i = (np.abs(d) <= box).all(1) & (t > T_LOC)
        else:
            i = (np.abs(d) <= 1).all(1)
            if h == best:
                flat = (np.abs(d[:, :2]) <= 1).all(1)
                dz = max((-2, 2), key=lambda z: t[flat & (d[:, 2] == z)].max(initial=-9))
                i |= flat & (d[:, 2] == dz)
        out.append(np.flatnonzero(i))
    return out, peaks


def prepare(r):
    r["lot"] = atlas_mask("harvard_oxford", LOT, r["near_mni"])
    r["loc_t"] = loc_map(r, False)
    r["roi"] = {rule: region(r, rule)[0] for rule in ("t5", "box")}
    r["peaks"] = region(r, "box")[1]
    return r


def roi_ts(r, run, sm, rule):
    return r["ts"][run, sm][np.concatenate(r["roi"][rule])].mean(0)


def base_index(bl, cond, n, shift=0):
    """Volumes inside the blocks of a condition as timed, moved by `shift` volumes, below n."""
    k = np.concatenate([np.arange(int(o / TR), int((o + d) / TR)) + shift for o, d, c in bl if c == cond])
    return k[(k >= 0) & (k < n)]


def psc(y, bl, base="SI"):
    """Percent change from the mean signal of the baseline condition's volumes (M5)."""
    return 100 * (y / y[base_index(bl, base, len(y))].mean() - 1)


def pct(y):
    return 100 * (y / y.mean() - 1)


IMAG = ["2OMI", "4OMI"]


def stack(Xs, k):
    """Designs of several runs in one GLM: the first k columns shared, the rest separate per run."""
    from scipy.linalg import block_diag
    return np.c_[np.vstack([X[:, :k] for X in Xs]), block_diag(*[X[:, k:] for X in Xs])]


def modulation(r, runs, sm, rule, spikes, ar):
    """(t, df, betas of 2OMI and 4OMI in percent) of 4OMI + 2OMI > SI on the region's mean (M4).

    Several runs: one GLM on percent-transformed runs with separate nuisance predictors. With `ar`,
    the whitening crosses the one boundary between the runs, which touches two volumes."""
    y = np.concatenate([pct(roi_ts(r, q, sm, rule)) for q in runs])
    X = stack([design(r["blocks"][q], IMAG, r["par"][q], spikes) for q in runs], 2)
    f = glm(y, X, ar)
    t, df = tcontrast(f, [1, 1])
    return t[0], df, f[0][0, :2]
E
cat > $TMPDIR/w/roi.py <<'E'
import os,sys,pickle,itertools
os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np, concurrent.futures as cf
from scipy import stats
def one(s):
    r=N.prepare(pickle.load(open(s+".pkl","rb")))
    o={"vol":{k:[len(x)*48 for x in v] for k,v in r["roi"].items()},"t":{}}
    for sm,rule,sp,ar in itertools.product((True,False),("t5","box"),(False,True),(False,True)):
        for q in (("nf1",),("nf2",),("nf3",),("nf4",),("nf2","nf3")):
            o["t"][sm,rule,sp,ar,q]=N.modulation(r,q,sm,rule,sp,ar)
    # tau
    o["tau"]={}
    for sm,rule in itertools.product((False,True),("t5","box")):
        y=N.roi_ts(r,"loc",sm,rule); bl=r["blocks"]["loc"]; n=len(y)
        ys=np.convolve(np.pad(y,1,mode="edge"),np.ones(3)/3,"valid")
        for base in ("all","last"):
            if base=="all": p=100*(ys/y[N.base_index(bl,"SS",n)].mean()-1)
            else:
                p=np.full(n,np.nan); 
                for (o0,d0,c0),(o1,d1,c1) in zip(bl[:-1],bl[1:]):
                    if c0=="SS":
                        b=y[int(o0/2):int((o0+d0)/2)].mean(); k=np.arange(int(o1/2),min(n,int((o1+d1)/2)+3)); p[k]=100*(ys[k]/b-1)
            for sh in (0,3): o["tau"][sm,rule,base,sh]=np.nanmax(p[N.base_index(bl,"4OMI",n,sh)])/2
    return o
if __name__=="__main__":
    with cf.ProcessPoolExecutor(4) as e: R=list(e.map(one,N.SUBS))
    pickle.dump(R,open("roi_res.pkl","wb"))
    V={k:np.array([sum(o["vol"][k]) for o in R]) for k in ("t5","box")}; print({k:(v.mean(),v.std(ddof=1),v.min(),v.max()) for k,v in V.items()}, V["t5"])
    for key in R[0]["tau"]:
        v=np.array([o["tau"][key] for o in R]); print("tau",key,v.round(2),f"mean {v.mean():.2f} sd {v.std(ddof=1):.2f} min {v.min():.2f} max {v.max():.2f}")
    for k in itertools.product((True,False),("t5","box"),(False,True),(False,True)):
        T={q:np.array([o["t"][k+(q,)][0] for o in R]) for q in (("nf1",),("nf2",),("nf3",),("nf4",),("nf2","nf3"))}
        df={q:np.array([o["t"][k+(q,)][1] for o in R]) for q in T}
        cnt=[]
        for sd in (1,2):
            sig={q:(T[q]>stats.t.ppf(1-.05/sd,df[q])) for q in T}; a,b=sig[("nf2",)],sig[("nf3",)]
            cnt.append([int(x.sum()) for x in (sig[("nf2","nf3")],a&b,a|b,a,b)])
        m=[T[(q,)].mean().round(2) for q in N.RUNS[1:]]
        print(k,"means",m,"desc" if all(np.diff(m)<0) else "","counts 1s",cnt[0],"2s",cnt[1])
        if k[2:]==(False,False): print("   NF1",T[("nf2",)].round(1),"NF2",T[("nf3",)].round(1),"both",T[("nf2","nf3")].round(1))
E
cd $TMPDIR/w; time v/bin/python roi.py; date -u
```

```
{'t5': (np.float64(4084.8), np.float64(1635.3612444961511), np.int64(1776), np.int64(6672)), 'box': (np.float64(2947.2), np.float64(93.84242111113716), np.int64(2736), np.int64(3024))} [3648 1776 6672 4848 3264 3024 4704 6480 2256 4176]
tau (False, 't5', 'all', 0) [0.7  0.35 0.48 0.26 0.41 0.37 0.06 0.45 0.37 0.28] mean 0.37 sd 0.17 min 0.06 max 0.70
tau (False, 't5', 'all', 3) [0.7  0.27 0.48 0.4  0.41 0.69 0.47 0.45 0.37 0.28] mean 0.45 sd 0.14 min 0.27 max 0.70
tau (False, 't5', 'last', 0) [0.72 0.35 0.23 0.18 0.32 0.53 0.04 0.6  0.43 0.11] mean 0.35 sd 0.22 min 0.04 max 0.72
tau (False, 't5', 'last', 3) [0.72 0.15 0.23 0.18 0.32 0.84 0.43 0.6  0.5  0.11] mean 0.41 sd 0.25 min 0.11 max 0.84
tau (False, 'box', 'all', 0) [0.48 0.23 0.37 0.17 0.35 0.25 0.05 0.39 0.16 0.23] mean 0.27 sd 0.13 min 0.05 max 0.48
tau (False, 'box', 'all', 3) [0.48 0.15 0.37 0.3  0.35 0.45 0.33 0.38 0.2  0.23] mean 0.32 sd 0.11 min 0.15 max 0.48
tau (False, 'box', 'last', 0) [0.48 0.19 0.2  0.14 0.29 0.33 0.03 0.49 0.23 0.12] mean 0.25 sd 0.15 min 0.03 max 0.49
tau (False, 'box', 'last', 3) [0.48 0.07 0.2  0.14 0.29 0.53 0.3  0.49 0.33 0.12] mean 0.30 sd 0.17 min 0.07 max 0.53
tau (True, 't5', 'all', 0) [0.46 0.16 0.38 0.16 0.32 0.24 0.01 0.33 0.19 0.19] mean 0.24 sd 0.13 min 0.01 max 0.46
tau (True, 't5', 'all', 3) [0.46 0.12 0.38 0.23 0.32 0.43 0.36 0.33 0.19 0.19] mean 0.30 sd 0.11 min 0.12 max 0.46
tau (True, 't5', 'last', 0) [0.49 0.16 0.21 0.15 0.3  0.31 0.01 0.42 0.3  0.11] mean 0.25 sd 0.15 min 0.01 max 0.49
tau (True, 't5', 'last', 3) [0.49 0.06 0.21 0.15 0.3  0.51 0.35 0.42 0.3  0.11] mean 0.29 sd 0.16 min 0.06 max 0.51
tau (True, 'box', 'all', 0) [0.46 0.16 0.35 0.14 0.3  0.22 0.02 0.33 0.13 0.2 ] mean 0.23 sd 0.13 min 0.02 max 0.46
tau (True, 'box', 'all', 3) [0.46 0.11 0.35 0.25 0.3  0.39 0.31 0.33 0.14 0.2 ] mean 0.28 sd 0.11 min 0.11 max 0.46
tau (True, 'box', 'last', 0) [ 0.48  0.16  0.2   0.13  0.29  0.28 -0.    0.44  0.24  0.13] mean 0.23 sd 0.15 min -0.00 max 0.48
tau (
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
s=s.replace('''        d, aff = read_nifti(files[stem(sub, run) + "_bold.nii.gz"]["url"])
        d = slice_time(d,''','''        raw, aff = read_nifti(files[stem(sub, run) + "_bold.nii.gz"]["url"])
        d = slice_time(raw,''')
s=s.replace('''        d, out["par"][run] = realign(mot, d, aff)
''','''        d, out["par"][run], T = realign(mot, d, aff)
''')
s=s.replace('''    par, T = [], None
    for k''','''    par, Ts, T = [], [], None
    for k''').replace('''        par.append(rigid_params(T, mot.c))
    return out, np.array(par)''','''        par.append(rigid_params(T, mot.c))
        Ts.append(T)
    return out, np.array(par), Ts''').replace('"""(aligned data, n x 6 parameters in mm and rad)."""','"""(aligned data, n x 6 parameters in mm and rad, the n transforms)."""')
s=s.replace('''        for sm in (False, True):
            x = smooth(''','''        if run in ("loc", "nf2", "nf3"):   # the online steps: motion correction only
            out["online"][run] = np.stack([mot.resample(raw[..., k], aff, T[k])[idx] for k in range(len(T))], 1)
        for sm in (False, True):
            x = smooth(''').replace('"mni": {}, "aud": {}}','"mni": {}, "aud": {}, "online": {}}')
s=s.replace('''    aud: filtered mean''','''    online: the same voxels with motion correction only, for the localizer, NF1 and NF2;
    aud: filtered mean''')
s+='''

# ---------------------------------------------------------------- whole brain
def first_level(r, spikes=False, ar=False):
    """Percent betas of 2OMI and 4OMI (against SI) per voxel, averaged over NF1 and NF2."""
    b = []
    for q in ("nf2", "nf3"):
        Y = r["mni"][q]
        m = np.maximum(Y.mean(1, keepdims=True), 1)
        b.append(glm(100 * (Y / m - 1), design(r["blocks"][q], IMAG, r["par"][q], spikes), ar)[0][:, :2])
    return np.mean(b, 0)


def rm_anova(Y):
    """One-way repeated-measures ANOVA. Y: participants x levels x voxels. Returns F, p."""
    n, k = Y.shape[:2]
    g = Y.mean((0, 1))
    ssc = n * ((Y.mean(0) - g) ** 2).sum(0)
    sse = ((Y - Y.mean(1, keepdims=True) - Y.mean(0, keepdims=True) + g) ** 2).sum((0, 1))
    F = (ssc / (k - 1)) / (sse / ((n - 1) * (k - 1)))
    return F, stats.f.sf(F, k - 1, (n - 1) * (k - 1))


def fdr_threshold(p, q=0.05):
    """Largest p that passes Benjamini-Hochberg at q (0 when none does)."""
    s = np.sort(p)
    ok = s <= q * np.arange(1, len(s) + 1) / len(s)
    return s[ok].max() if ok.any() else 0.0


def clusters(sig, mask, min_vox):
    """Label volume of the clusters (faces or edges touching) of at least min_vox voxels, on the grid."""
    vol = np.zeros(mask.shape, bool)
    vol[mask] = sig
    lab, n = ndimage.label(vol, ndimage.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    lab[np.isin(lab, np.flatnonzero(size < min_vox))] = 0
    return lab[mask]
'''
open("nfmt.py","w").write(s)
E
cat > $TMPDIR/w/wb.py <<'E'
import os,sys,pickle,itertools
os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np, concurrent.futures as cf
def one(s):
    r=pickle.load(open(s+".pkl","rb")); cov=np.min([r["mni"][q].mean(1) for q in ("nf2","nf3")],0)
    return cov,{k:N.first_level(r,*k) for k in ((False,False),(True,False),(True,True))}
if __name__=="__main__":
    with cf.ProcessPoolExecutor(4) as e: R=list(e.map(one,N.SUBS))
    g,mask,a=N.mni_grid(); cov=np.array([c for c,_ in R]); ok=(cov>300).all(0); print("grid",len(g),"covered",ok.sum(),"z range",g[ok][:,2].min(),g[ok][:,2].max(),[int((c>300).sum()) for c in cov])
    pickle.dump((ok,[b for _,b in R]),open("wb.pkl","wb"))
    P=N.tal2mni(np.array(N.TABLE1,dtype=object)[:,:3].astype(float))
    for k in R[0][1]:
        for drop in (None,5):
            B=np.stack([b[k] for i,(_,b) in enumerate(R) if i!=drop]); Y=np.stack([np.zeros_like(B[...,0]),B[...,0],B[...,1]],1)[:,:,ok]
            F,p=N.rm_anova(Y); th=N.fdr_threshold(p); sig=p<=th
            full=np.zeros(len(g),bool); full[np.flatnonzero(ok)]=sig; lab=N.clusters(full,mask,10)
            print(k,"drop",drop,"F max",F.max().round(1),"min p",p.min(),"FDR thr p",th,"nsig",sig.sum(),"clusters>=10",len(np.unique(lab))-1, "unc .001",(p<.001).sum(), "unc .01",(p<.01).sum(),"of",len(p))
            d=np.array([[F[np.linalg.norm(g[ok]-q,axis=1)<8].max(initial=0), np.linalg.norm(g[lab>0]-q,axis=1).min(initial=999)] for q in P]); print("  maxF within 8mm / dist to cluster:",[f"{x:.1f}/{y:.0f}" for x,y in d])
E
cd $TMPDIR/w; time v/bin/python wb.py; date -u
```

**Agent calls WebSearch**

```json
{
 "query": "BrainVoyager GLM \"serial correlations\" AR(2) default correction option users guide single-run GLM"
}
```

```
grid 67702 covered 45738 z range -42.0 54.0 [51194, 56599, 55914, 57013, 57561, 60728, 56411, 57094, 55960, 52978]
(False, False) drop None F max 128.9 min p 2.1430968832411645e-11 FDR thr p 0.0039757156868225965 nsig 3637 clusters>=10 21 unc .001 1701 unc .01 5699 of 45738
  maxF within 8mm / dist to cluster: ['9.1/22', '75.4/3', '34.9/2', '2.2/19', '13.1/1', '9.7/2', '128.9/7', '15.0/2', '5.1/17', '8.9/1', '7.6/15', '0.0/16', '16.0/2', '12.2/2', '6.5/13']
(False, False) drop 5 F max 109.0 min p 4.785297160932491e-10 FDR thr p 0.0036455825650169344 nsig 3337 clusters>=10 21 unc .001 1530 unc .01 5580 of 45738
  maxF within 8mm / dist to cluster: ['8.6/23', '64.5/3', '29.3/2', '2.8/30', '14.6/1', '8.1/8', '109.0/7', '11.5/2', '6.3/10', '11.3/1', '10.2/3', '0.0/19', '12.9/2', '12.3/2', '7.8/17']
(True, False) drop None F max 123.6 min p 3.0565604567212926e-11 FDR thr p 0.004436898916532972 nsig 4061 clusters>=10 20 unc .001 1791 unc .01 5941 of 45738
  maxF within 8mm / dist to cluster: ['9.6/1', '69.7/3', '31.4/2', '1.9/19', '13.7/1', '9.8/4', '123.6/7', '16.7/2', '4.5/17', '10.7/1', '7.8/15', '0.0/16', '17.7/2', '13.0/2', '6.9/13']
(True, False) drop 5 F max 104.2 min p 6.682548214947723e-10 FDR thr p 0.004114637906901137 nsig 3770 clusters>=10 20 unc .001 1626 unc .01 5774 of 45738
  maxF within 8mm / dist to cluster: ['9.0/23', '59.0/3', '26.2/2', '2.4/30', '15.3/1', '7.9/7', '104.2/7', '12.6/2', '5.7/10', '13.7/1', '10.4/3', '0.0/19', '14.3/2', '13.2/2', '7.9/16']
(True, True) drop None F max 128.6 min p 2.190069839935402e-11 FDR thr p 0.0057660443339349375 nsig 5276 clusters>=10 20 unc .001 2067 unc .01 6740 of 45738
  maxF within 8mm / dist to cluster: ['10.5/1', '82.7/3', '30.6/2', '2.0/19', '12.7/1', '11.0/2', '128.6/7', '13.0/2', '6.6/13', '11.3/1', '9.9/1', '0.0/14', '19.0/2', '13.4/2', '5.8/13']
(True, True) drop 5 F max 111.4 min p 4.04825884928258e-10 FDR thr p 0.00547989287310249 nsig 5015 clusters>=10 19 unc .001 1909 unc .01 6614 of 45738
  maxF with
[... 6 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.brainvoyager.com/bv/doc/UsersGuide/StatisticalAnalysis/TheGeneralLinearModel.html",
 "prompt": "Quote verbatim every sentence about serial correlation correction, AR(1), AR(2) and which is the default and since which version."
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -hE "Right|Cing|Precun" v/lib/python3.13/site-packages/atlasreader/data/atlases/labels_harvard_oxford.csv | tr '\n' ' '; cat v/lib/python3.13/site-packages/atlasreader/data/atlases/labels_talairach_gyrus.csv | tr '\n' ' '; printf '%s\n' sub-0{1..9} sub-10 | timeout 1200 xargs -P4 -n1 v/bin/python run1.py 2>&1 | tail -12; date -u
```

Result: the fetched text is not kept.

```
1,Right_Frontal_Pole 3,Right_Insular_Cortex 5,Right_Superior_Frontal_Gyrus 7,Right_Middle_Frontal_Gyrus 9,Right_Inferior_Frontal_Gyrus_pars_triangularis 11,Right_Inferior_Frontal_Gyrus_pars_opercularis 13,Right_Precentral_Gyrus 15,Right_Temporal_Pole 17,Right_Superior_Temporal_Gyrus_anterior_division 19,Right_Superior_Temporal_Gyrus_posterior_division 21,Right_Middle_Temporal_Gyrus_anterior_division 23,Right_Middle_Temporal_Gyrus_posterior_division 25,Right_Middle_Temporal_Gyrus_temporooccipital_part 27,Right_Inferior_Temporal_Gyrus_anterior_division 29,Right_Inferior_Temporal_Gyrus_posterior_division 31,Right_Inferior_Temporal_Gyrus_temporooccipital_part 33,Right_Postcentral_Gyrus 35,Right_Superior_Parietal_Lobule 37,Right_Supramarginal_Gyrus_anterior_division 39,Right_Supramarginal_Gyrus_posterior_division 41,Right_Angular_Gyrus 43,Right_Lateral_Occipital_Cortex_superior_division 45,Right_Lateral_Occipital_Cortex_inferior_division 47,Right_Intracalcarine_Cortex 49,Right_Frontal_Medial_Cortex 51,Right_Juxtapositional_Lobule_Cortex_(formerly_Supplementary_Motor_Cortex) 53,Right_Subcallosal_Cortex 55,Right_Paracingulate_Gyrus 56,Left_Cingulate_Gyrus_anterior_division 57,Right_Cingulate_Gyrus_anterior_division 58,Left_Cingulate_Gyrus_posterior_division 59,Right_Cingulate_Gyrus_posterior_division 60,Left_Precuneous_Cortex 61,Right_Precuneous_Cortex 63,Right_Cuneal_Cortex 65,Right_Frontal_Orbital_Cortex 67,Right_Parahippocampal_Gyrus_anterior_division 69,Right_Parahippocampal_Gyrus_posterior_division 71,Right_Lingual_Gyrus 73,Right_Temporal_Fusiform_Cortex_anterior_division 75,Right_Temporal_Fusiform_Cortex_posterior_division 77,Right_Temporal_Occipital_Fusiform_Cortex 79,Right_Occipital_Fusiform_Gyrus 81,Right_Frontal_Operculum_Cortex 83,Right_Central_Opercular_Cortex 85,Right_Parietal_Operculum_Cortex 87,Right_Planum_Polare 89,Right_Heschl's_Gyrus_(includes_H1_and_H2) 91,Right_Planum_Temporale 93,Right_Supracalcarine_Cortex 95,Right_Occipital_Pole 105,Right_Lateral_Ve
[... 11 more lines not kept]
```

**Agent**

The page confirms it: "Since BrainVoyager QX 2.4, the AR(2) model is therefore used as the default approach". Next, the code for cluster matching, block curves, cue responses and valence GLMs.

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
s=s.replace('''            out["online"][run] = np.stack([mot.resample(raw[..., k], aff, T[k])[idx] for k in range(len(T))], 1)''','''            inv, world = np.linalg.inv(aff), apply(mot.aff, out["near"])
            out["online"][run] = np.stack([ndimage.map_coordinates(raw[..., k], apply(inv @ T[k], world).T, order=3,
                                                                   mode="nearest") for k in range(len(T))], 1)''')
s+='''

# Regions of the named areas for matching rule (b), Harvard-Oxford (ho) and Talairach gyrus (tg)
_ho = lambda *w: ("harvard_oxford", list(w))
NAMED = [
    [_ho("Right_Superior_Temporal_Gyrus")],
    [_ho("Right_Precentral_Gyrus")],
    [_ho("Right_Precuneous_Cortex")],
    [_ho("Right_Middle_Frontal_Gyrus")],
    [_ho("Right_Thalamus", "Right_Putamen")],
    [("talairach_gyrus", ["Posterior_Cingulate"]), _ho("Right_Cingulate_Gyrus_posterior")],
    [_ho("Left_Precentral_Gyrus")],
    [_ho("Left_Caudate", "Left_Accumbens")],
    [_ho("Left_Precuneous_Cortex", "Left_Cuneal_Cortex")],
    [_ho("Left_Putamen")],
    [_ho("Left_Thalamus")],
    [_ho("Left_Middle_Frontal_Gyrus")],
    [_ho("Left_Temporal_Pole", "Left_Superior_Temporal_Gyrus")],
    [_ho("Left_Inferior_Frontal_Gyrus", "Left_Insular_Cortex")],
    [_ho("Left_Middle_Temporal_Gyrus")],
]
IFG_INS = {"L": _ho("Left_Inferior_Frontal_Gyrus", "Left_Insular_Cortex", "Left_Frontal_Operculum"),
           "R": _ho("Right_Inferior_Frontal_Gyrus", "Right_Insular_Cortex", "Right_Frontal_Operculum")}


def named_masks(grid):
    """One boolean mask on the grid per Table 1 cluster: the region its name gives, on its side."""
    out = []
    for (x, *_), parts in zip(TABLE1, NAMED):
        m = np.any([atlas_mask(a, w, grid) for a, w in parts], axis=0)
        out.append(m & (grid[:, 0] * np.sign(x) > 0))
    return out


def ifg_insula(side, grid):
    """Inferior frontal gyrus, frontal operculum and anterior (y > 0) insula of one side."""
    return atlas_mask(*IFG_INS[side], grid) & (grid[:, 1] > 0)


def curves(ys, onsets, conds, pre, post):
    """Windows of a series around onsets, by condition: {cond: windows x (pre + post + 1)}. Windows
    that leave the run (or its truncated part) are dropped."""
    k = np.rint(np.asarray(onsets) / TR).astype(int)
    out = {}
    for c in set(conds):
        w = [ys[i - pre:i + post + 1] for i, d in zip(k, conds) if d == c and i - pre >= 0 and i + post < len(ys)]
        out[c] = np.array(w).reshape(len(w), pre + post + 1)
    return out


def average(per_sub, pooled):
    """Mean curve over participants' means, or over all windows pooled (M5). per_sub: list of arrays."""
    per_sub = [w for w in per_sub if len(w)]
    return np.concatenate(per_sub).mean(0) if pooled else np.mean([w.mean(0) for w in per_sub], 0)


def first_peak(y):
    """Index of the first local maximum of a curve after its first point."""
    for i in range(1, len(y) - 1):
        if y[i] > y[i - 1] and y[i] >= y[i + 1]:
            return i
    return int(np.argmax(y))


def valence_design(r, q, active_only, with_conditions, spikes):
    """Brief events at the logged cues (positive, negative, neutral), with or without the imagery
    conditions, and the nuisance predictors (reading list of fig9-valence-betas)."""
    c, n = r["cues"][q], len(r["par"][q])
    if active_only:
        c = c[c.cond != "SI"]
    X = [regressor(c.onset[c.valence == v], [0] * int((c.valence == v).sum()), n) for v in (1, -1, 0)]
    if with_conditions:
        X += [regressor([b[0] for b in r["blocks"][q] if b[2] == k], [b[1] for b in r["blocks"][q] if b[2] == k], n)
              for k in IMAG]
    return np.c_[np.array(X).T, nuisance(r["par"][q], spikes)]
'''
open("nfmt.py","w").write(s)
E
cat > $TMPDIR/w/an2.py <<'E'
import os,sys,pickle,itertools
os.environ["OMP_NUM_THREADS"]="4"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np
from scipy import stats
R=[pickle.load(open(s+".pkl","rb")) for s in N.SUBS]
g,mask,a=N.mni_grid()
mu=np.array([np.min([r["mni"][q].mean(1) for q in ("nf2","nf3")],0) for r in R]); thr=np.array([.35*np.percentile(r["mean"],98) for r in R])
ok=(mu>thr[:,None]).all(0); print("thr",thr.round(),"cov",ok.sum(),[(m>t).sum() for m,t in zip(mu,thr)])
import concurrent.futures as cf
K=[(False,False),(True,False),(False,True),(True,True)]
from threadpoolctl import threadpool_limits
with threadpool_limits(1), cf.ThreadPoolExecutor(4) as e:
    B={k:np.stack(list(e.map(lambda r:N.first_level(r,*k),R))) for k in K}
P=N.tal2mni(np.array([t[:3] for t in N.TABLE1],float)); nm=N.named_masks(g)
print("named sizes",[int((m&ok).sum()) for m in nm],"covered within 8mm",[int((ok&(np.linalg.norm(g-q,axis=1)<8)).sum()) for q in P])
for k in K:
    Y=np.stack([0*B[k][...,0],B[k][...,0],B[k][...,1]],1)[:,:,ok]; F,p=N.rm_anova(Y); th=N.fdr_threshold(p)
    full=np.zeros(len(g),bool); full[np.flatnonzero(ok)]=p<=th; FF=np.zeros(len(g)); FF[ok]=F
    for mv in (10,1):
        lab=N.clusters(full,mask,mv); d=np.array([np.linalg.norm(g[lab>0]-q,axis=1).min() for q in P]); hitb=[int((lab[m]>0).sum()) for m in nm]
        print(k,mv,"ncl",len(np.unique(lab))-1,"(a)",sum(d<=8),[i for i in range(15) if d[i]>8],"(b)",sum(np.array(hitb)>0),hitb)
lab=N.clusters(full,mask,10); near=[np.flatnonzero(lab>0)[np.linalg.norm(g[lab>0]-q,axis=1).argmin()] for q in P]
print("sizes of matched clusters",[(t[4],int((lab==lab[i]).sum())) for t,i in zip(N.TABLE1,near)])
print("R prec cluster reaches ifg/ins",((lab==lab[near[1]])&N.ifg_insula("R",g)).sum(),"L ifg",((lab==lab[near[13]])&N.ifg_insula("L",g)).sum())
pickle.dump((ok,lab,near,P,F),open("an.pkl","wb"))
regs={}
for nme,i in (("Lput",9),("Rput",4),("Lins",13),("Rins",1),("Lmtg",14),("Rpcc",5),("Lnac",7)):
    di=np.linalg.norm(g-P[i],axis=1); regs[nme,"sph"]=ok&(di<=8)
    if di[near[i]]<=8: regs[nme,"clu"]=lab==lab[near[i]]
regs["Rins","part"]=regs["Rins","clu"]&N.ifg_insula("R",g); regs["Lins","part"]=regs["Lins","clu"]&N.ifg_insula("L",g)
for h,n in (("L","Left_Putamen"),("R","Right_Putamen")): regs[h+"put","clu&putamen"]=regs[h+"put","clu"]&N.atlas_mask("harvard_oxford",[n],g)
for key,m in regs.items():
    W={c:[] for c in N.IMAG}; E={1:[],-1:[]}; PV=[]
    for r in R:
        w={c:[] for c in W}; ev={1:[],-1:[],0:[]}
        for q in ("nf2","nf3"):
            y=r["mni"][q][m].mean(0); b=r["blocks"][q]; c=N.curves(N.psc(y,b),[x[0] for x in b],[x[2] for x in b],1,12)
            for z in w: w[z].append(c[z])
            cu=r["cues"][q]; cu=cu[cu.cond!="SI"]; c=N.curves(N.pct(y),cu.onset,list(cu.valence),2,8)
            for z in ev: ev[z].append(c.get(z,np.zeros((0,11))))
        for z in W: W[z].append(np.concatenate(w[z]))
        for z in E: E[z].append(np.concatenate(ev[z]))
    o=[]
    for pool in (False,True):
        c2,c4=[N.average(W[z],pool)[1:] for z in N.IMAG]; f=N.first_peak
        o.append(f"{'pool' if pool else 'subj'} 2/4 peak {c2.max():.2f}/{c4.max():.2f} mean {c2.mean():.2f}/{c4.mean():.2f} min {c2.min():.2f}/{c4.min():.2f} postpk {c2[f(c2):].mean():.2f}/{c4[f(c4):].mean():.2f} | ev pos/neg")
        p_,n_=[N.average(E[v],pool)[2:] for v in (1,-1)]; o[-1]+=f" peak {p_.max():.2f}/{n_.max():.2f} mean {p_.mean():.2f}/{n_.mean():.2f}"
    print(key,m.sum(),"\n   "+"\n   ".join(o))
    for act,wc in itertools.product((True,False),(False,True)):
        bb=[];ffx_num=0
        Ys=[];Xs=[]
        for r in R:
            y=[N.pct(r["mni"][q][m].mean(0)) for q in ("nf2","nf3")]; X=[N.valence_design(r,q,act,wc,True) for q in ("nf2","nf3")]
            XX=N.stack(X,5 if wc else 3); fit=N.glm(np.concatenate(y),XX,True); e=abs(XX[:,0]).sum()>0
            bb.append(fit[0][0,:2] if e else [np.nan]*2)
            c=np.r_[1,-1,np.zeros(XX.shape[1]-2)]; 
            if e: Ys.append(c@fit[0][0]); Xs.append(fit[1][0]*(c@fit[2][0]@c))
        bb=np.array(bb); q=~np.isnan(bb[:,0]); t=stats.ttest_rel(bb[q,0],bb[q,1]); z=np.sum(Ys)/np.sqrt(np.sum(Xs))
        print(f"   beta act={act} cond={wc} n={q.sum()} pos {bb[q,0].mean():.2f} neg {bb[q,1].mean():.2f} t={t.statistic:.2f} p={t.pvalue:.3f}  ffx z={z:.2f}")
E
cd $TMPDIR/w; time v/bin/python an2.py; date -u
```

```
thr [364. 277. 343. 337. 369. 358. 332. 317. 319. 312.] cov 43010 [np.int64(49423), np.int64(56129), np.int64(54988), np.int64(50950), np.int64(55942), np.int64(59287), np.int64(55790), np.int64(56764), np.int64(55514), np.int64(52304)]
named sizes [142, 482, 715, 365, 755, 603, 606, 251, 768, 305, 417, 442, 558, 883, 541] covered within 8mm [12, 19, 41, 2, 80, 80, 7, 80, 21, 81, 81, 0, 75, 74, 72]
(False, False) 10 ncl 19 (a) 8 [0, 3, 8, 9, 10, 11, 14] (b) 12 [0, 163, 28, 20, 12, 47, 221, 0, 28, 0, 7, 7, 28, 83, 10]
(False, False) 1 ncl 36 (a) 11 [3, 8, 11, 14] (b) 13 [0, 163, 28, 20, 12, 47, 221, 0, 28, 4, 8, 7, 28, 83, 10]
(True, False) 10 ncl 20 (a) 10 [3, 8, 10, 11, 14] (b) 13 [0, 165, 29, 28, 26, 57, 226, 0, 30, 15, 10, 7, 36, 133, 10]
(True, False) 1 ncl 39 (a) 11 [3, 8, 11, 14] (b) 13 [0, 165, 29, 28, 26, 58, 227, 0, 30, 15, 13, 7, 36, 133, 10]
(False, True) 10 ncl 18 (a) 12 [3, 11, 14] (b) 13 [0, 184, 80, 26, 23, 108, 254, 0, 90, 10, 29, 7, 35, 113, 12]
(False, True) 1 ncl 31 (a) 12 [3, 11, 14] (b) 13 [0, 184, 80, 26, 25, 108, 254, 0, 90, 10, 29, 7, 35, 113, 12]
(True, True) 10 ncl 19 (a) 11 [3, 8, 11, 14] (b) 13 [0, 190, 71, 31, 33, 129, 257, 0, 74, 18, 33, 7, 45, 129, 14]
(True, True) 1 ncl 39 (a) 11 [3, 8, 11, 14] (b) 13 [0, 190, 71, 31, 37, 129, 257, 0, 74, 18, 33, 7, 45, 129, 14]
sizes of matched clusters [('R superior temporal', 19), ('R precentral / IFG / ant. insula', 1231), ('R precuneus', 486), ('R middle frontal', 51), ('R thalamus / putamen', 105), ('R posterior cingulate', 170), ('L precentral', 1231), ('L caudate / accumbens', 32), ('L precuneus / cuneus', 1692), ('L putamen', 136), ('L thalamus', 15), ('L middle frontal', 59), ('L temporopolar / STG', 64), ('L IFG / ant. insula', 1231), ('L middle temporal', 64)]
R prec cluster reaches ifg/ins 180 L ifg 109
('Lput', 'sph') 81 
   subj 2/4 peak 0.18/0.24 mean 0.02/0.06 min -0.07/-0.05 postpk 0.03/0.08 | ev pos/neg peak 0.17/0.01 mean 0.06/-0.01
   pool 2/4 peak 0.18/0.24 mean 0.02/0.07 min -0.
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/direito-2021 && cat >> nfmt.py <<'E'


# ---------------------------------------------------------------- threshold (text-threshold-tau)
def last_baseline_psc(y, bl, base, smooth3, tail=0):
    """Percent change of every volume of an active block from the mean of the baseline block before
    it; `tail` more volumes after the block use the same baseline. Other volumes are NaN."""
    ys = three_point(y) if smooth3 else y
    p = np.full(len(y), np.nan)
    for (o0, d0, c0), (o1, d1, c1) in zip(bl[:-1], bl[1:]):
        if c0 == base:
            b = y[int(o0 / TR):int((o0 + d0) / TR)]
            k = np.arange(int(o1 / TR), min(len(y), int((o1 + d1) / TR) + tail))
            if len(b) and len(k):
                p[k] = 100 * (ys[k] / b.mean() - 1)
    return p


def three_point(y):
    return np.convolve(np.pad(y, 1, mode="edge"), np.ones(3) / 3, "valid")


SHIFT = 3  # volumes (6 s), the delay to the two-gamma peak (5 s) rounded up to whole volumes


def tau(r, prep, rule, base, shift):
    """Half of the largest smoothed percent change of the region during 4OMI in the localizer.
    prep: "online" (motion correction only) or "smoothed" (M1)."""
    i = np.concatenate(r["roi"][rule])
    y = (r["online"]["loc"] if prep == "online" else r["ts"]["loc", True])[i].mean(0)
    bl = r["blocks"]["loc"]
    if base == "all":
        p = 100 * (three_point(y) / y[base_index(bl, "SS", len(y))].mean() - 1)
    else:
        p = last_baseline_psc(y, bl, "SS", True, SHIFT)
    return 0.5 * np.nanmax(p[base_index(bl, "4OMI", len(y), shift)])
E
cat > $TMPDIR/w/an3.py <<'E'
import os,sys,pickle,itertools
os.environ["OMP_NUM_THREADS"]="2"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np
from scipy import stats
R=[N.prepare(pickle.load(open(s+".pkl","rb"))) for s in N.SUBS]
RR=pickle.load(open("roi_res.pkl","rb"))
O=list(itertools.product((True,False),("t5","box"),(True,False),(True,False)))
Tq={k:np.array([N.modulation(r,("nf2","nf3"),*k)[:2] for r in R]) for k in O}
TT={k:np.array([[N.modulation(r,(q,),*k)[:3:2] if 0 else N.modulation(r,(q,),*k)[0] for q in N.RUNS[1:]] for r in R]) for k in O}
for k in O:
    s=[N.SUBS[i][-2:] for i in range(10) if Tq[k][i,0]>stats.t.ppf(.95,Tq[k][i,1])]; print(k,s,"rise NF2->transfer",TT[k].mean(0).round(2))
taus={}
for pr,ru,ba,sh in itertools.product(("online","smoothed"),("t5","box"),("all","last"),(0,3)):
    v=np.array([N.tau(r,pr,ru,ba,sh) for r in R]); taus[pr,ru,ba,sh]=v
    print("tau",pr,ru,ba,sh,v.round(2),f"m {v.mean():.2f} sd {v.std(ddof=1):.2f} [{v.min():.2f},{v.max():.2f}]")
ps=[]; rs=[]
for v in taus.values():
    for k in O:
        for j in (1,2):
            a=stats.pearsonr(v,TT[k][:,j]); ps.append(a.pvalue); rs.append((j,a.statistic))
print("fig6 n",len(ps),"sig",sum(p<.05 for p in ps),"min p",min(ps),"r NF1",min(r for j,r in rs if j==1),max(r for j,r in rs if j==1),"NF2",min(r for j,r in rs if j==2),max(r for j,r in rs if j==2))
# box sensitivity
for bx in ((1,1,1),(1,1,2),(2,2,3),(3,3,4)):
    for r in R: r["roi"]["t5"]=N.region(r,"t5",bx)[0]
    v=np.array([N.tau(r,"online","t5","all",0) for r in R]); vol=np.array([48*sum(map(len,r["roi"]["t5"])) for r in R])
    print("box",bx,"vol",vol.mean(),vol.min(),vol.max(),"tau",v.mean().round(2),v.std(ddof=1).round(2),v.min().round(2),v.max().round(2))
for r in R: r["roi"]["t5"]=N.region(r,"t5")[0]
# ANOVA
for k in O:
    b=np.array([np.mean([N.modulation(r,(q,),*k)[2] for q in ("nf2","nf3")],0) for r in R]); Y=np.stack([0*b[:,0],b[:,0],b[:,1]],1)[...,None]; F,p=N.rm_anova(Y); t=stats.ttest_rel(b[:,0],b[:,1])
    print("anova betas",k,F.round(2),p.round(3),b.mean(0).round(3),"pair p",round(t.pvalue,3))
for sm,ru in itertools.product((True,False),("t5","box")):
    b=np.array([np.mean([[N.psc(N.roi_ts(r,q,sm,ru),r["blocks"][q])[N.base_index(r["blocks"][q],c,len(r["par"][q]))].mean() for c in ("SI","2OMI","4OMI")] for q in ("nf2","nf3")],0) for r in R]); F,p=N.rm_anova(b[...,None]); print("anova psc",sm,ru,F.round(2),p.round(3),b.mean(0).round(3))
# fig5
for sm,ru,su in itertools.product((True,False),("t5","box"),((0,6,8,9),(6,8,9))):
    W={c:[] for c in N.IMAG}
    for i in su:
        w={c:[] for c in W}
        for q in ("nf2","nf3"):
            b=R[i]["blocks"][q]; c=N.curves(N.psc(N.roi_ts(R[i],q,sm,ru),b),[x[0] for x in b],[x[2] for x in b],1,12)
            for z in w: w[z].append(c[z])
        for z in W: W[z].append(np.concatenate(w[z]))
    for pool in (False,True):
        for z in N.IMAG: print("fig5",sm,ru,su,pool,z,N.average(W[z],pool).round(2))
# logged cues vs recomputed online PSC
for act in (True,False):
  for i,r in enumerate(R):
    o=[]
    for q,l in itertools.product(("nf2","nf3"),("nf2","nf3")):
        y=r["online"][q][np.concatenate(r["roi"]["box"])].mean(0); c=r["cues"][l]; c=c[(c.cond!="SI")==act]; k=(c.onset/2).astype(int).values
        if act: p=N.last_baseline_psc(y,r["blocks"][q],"SI",False)
        else:
            p=100*(y/np.array([y[:max(j,5)].mean() for j in range(len(y))])-1)
        bst=[]
        for lag in (-2,-1,0,1,2):
            kk=k+lag; u=(kk<len(p))&(kk>=0); pp=p[kk[u]]; vv=c.valence.values[u]; g=~np.isnan(pp); bst.append(stats.spearmanr(pp[g],vv[g]).statistic)
        o.append(f"bold {q} log {l}: "+" ".join(f"{b:.2f}" for b in bst))
    print("act" if act else "SI",N.SUBS[i]," | ".join(o))
# auditory: cue regressor t, all runs, cues at 10 and 18 s
for i,r in enumerate(R):
    o=[]
    for q in N.RUNS[1:]:
        y=N.pct(r["aud"][q]); n=len(y); bl=r["blocks"][q][1:]; on=[b[0] for b in bl]
        X=np.c_[N.regressor([a+d for a in on for d in (10,18)],[0]*2*len(on),n),N.regressor(on,[0]*len(on),n),N.design(r["blocks"][q],N.IMAG,r["par"][q])]
        o.append(round(float(N.tcontrast(N.glm(y,X,True),[1])[0][0]),1))
    print("aud cue t",N.SUBS[i],o)
E
cd $TMPDIR/w; time v/bin/python an3.py; date -u
```

```
(True, 't5', True, True) ['01', '07', '09', '10'] rise NF2->transfer [ 1.24  0.85 -0.21  0.1 ]
(True, 't5', True, False) ['07', '09', '10'] rise NF2->transfer [ 1.01  0.53 -0.22  0.18]
(True, 't5', False, True) ['01', '07', '09', '10'] rise NF2->transfer [ 1.17  0.81 -0.11  0.06]
(True, 't5', False, False) ['07', '09', '10'] rise NF2->transfer [ 1.14  0.53 -0.06  0.15]
(True, 'box', True, True) ['07', '09', '10'] rise NF2->transfer [ 1.01  0.46 -0.49 -0.09]
(True, 'box', True, False) ['07', '09', '10'] rise NF2->transfer [ 0.71  0.14 -0.46  0.03]
(True, 'box', False, True) ['07', '09', '10'] rise NF2->transfer [ 0.98  0.39 -0.43 -0.05]
(True, 'box', False, False) ['07', '09', '10'] rise NF2->transfer [ 0.84  0.15 -0.38  0.01]
(False, 't5', True, True) ['01', '07', '09', '10'] rise NF2->transfer [ 1.52  1.32 -0.14  0.52]
(False, 't5', True, False) ['07', '09', '10'] rise NF2->transfer [1.55 1.15 0.15 0.92]
(False, 't5', False, True) ['01', '07', '09', '10'] rise NF2->transfer [ 1.51  1.28 -0.02  0.53]
(False, 't5', False, False) ['07', '09', '10'] rise NF2->transfer [1.67 1.16 0.36 0.89]
(False, 'box', True, True) ['07', '09', '10'] rise NF2->transfer [ 1.02  0.58 -0.41  0.15]
(False, 'box', True, False) ['07', '09', '10'] rise NF2->transfer [ 0.82  0.43 -0.48  0.42]
(False, 'box', False, True) ['07', '09', '10'] rise NF2->transfer [ 0.99  0.51 -0.35  0.17]
(False, 'box', False, False) ['07', '09', '10'] rise NF2->transfer [ 0.94  0.45 -0.35  0.41]
tau online t5 all 0 [0.72 0.37 0.39 0.44 0.38 0.48 0.26 0.64 0.42 0.15] m 0.43 sd 0.17 [0.15,0.72]
tau online t5 all 3 [0.72 0.09 0.36 0.5  0.29 0.64 0.49 0.58 0.42 0.28] m 0.44 sd 0.19 [0.09,0.72]
tau online t5 last 0 [0.71 0.31 0.26 0.17 0.37 0.63 0.08 0.56 0.48 0.11] m 0.37 sd 0.22 [0.08,0.71]
tau online t5 last 3 [0.71 0.41 0.23 0.56 0.28 1.08 0.43 0.57 0.64 0.11] m 0.50 sd 0.28 [0.11,1.08]
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL -m 60 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0155961&type=manuscript" -o sousa.xml; ls -la sousa.xml; python3 -I - <<'E'
import re
t=open("sousa.xml",encoding="utf8",errors="replace").read()
p=re.sub(r"<[^>]+>"," ",t); p=re.sub(r"\s+"," ",p)
for k in ("t-value","t value","t(","Data Availability","data are available","Supporting Information","S1 ","success","85%","mean t"):
    for m in list(re.finditer(re.escape(k),p))[:9]: print(f"[{k}]",p[max(0,m.start()-200):m.start()+260]); print()
print(re.findall(r"<supplementary-material.*?</supplementary-material>",t,re.S)[:5]); print(re.findall(r"<table-wrap .*?</table-wrap>",t,re.S)[:4])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/direito-2021 && cat >> nfmt.py <<'E'


# ---------------------------------------------------------------- all participants
def _job(a):
    r = process(*a)
    r["t1"] = r["t1"].astype(np.int16)
    return r


def load_all(files, workers=4):
    """process() for every participant, in parallel processes, with the target region added."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return [prepare(r) for r in ex.map(_job, [(s, files) for s in SUBS])]


def group_map(R, spikes, ar, grid, mask, ok, min_vox):
    """Whole-brain ANOVA over SI, 2OMI and 4OMI. Returns F on the grid, FDR p threshold, clusters."""
    B = np.stack([first_level(r, spikes, ar) for r in R])
    Y = np.stack([0 * B[..., 0], B[..., 0], B[..., 1]], 1)[:, :, ok]
    F, p = rm_anova(Y)
    th = fdr_threshold(p)
    FF, sig = np.zeros(len(grid)), np.zeros(len(grid), bool)
    FF[ok], sig[ok] = F, p <= th
    return FF, th, {m: clusters(sig, mask, m) for m in min_vox}


def block_curves(series, R, subs=None, pre=1, post=12):
    """{condition: list over participants of block windows} from series[i][run], percent of SI (M5)."""
    W = {c: [] for c in IMAG}
    for i in subs if subs is not None else range(len(R)):
        w = {c: [] for c in IMAG}
        for q in ("nf2", "nf3"):
            b = R[i]["blocks"][q]
            c = curves(psc(series[i][q], b), [x[0] for x in b], [x[2] for x in b], pre, post)
            for k in IMAG:
                w[k].append(c[k])
        for k in IMAG:
            W[k].append(np.concatenate(w[k]))
    return W


def cue_curves(series, R, pre=2, post=8):
    """{valence: list over participants of windows} around cues in 2OMI and 4OMI blocks, percent of
    the run's mean (Results, Interpreting the Valence of the Feedback, paragraph 1)."""
    W = {1: [], -1: []}
    for i, r in enumerate(R):
        w = {1: [], -1: []}
        for q in ("nf2", "nf3"):
            cu = r["cues"][q]
            cu = cu[cu.cond != "SI"]
            c = curves(pct(series[i][q]), cu.onset, list(cu.valence), pre, post)
            for v in w:
                w[v].append(c.get(v, np.zeros((0, pre + post + 1))))
        for v in w:
            W[v].append(np.concatenate(w[v]))
    return W


def valence_betas(series, R, active_only, with_conditions, spikes, ar):
    """Positive and negative beta per participant (NaN without positive cues) and, for the fixed-effects
    test, the contrast and its variance."""
    out = []
    for i, r in enumerate(R):
        X = stack([valence_design(r, q, active_only, with_conditions, spikes) for q in ("nf2", "nf3")],
                  5 if with_conditions else 3)
        if not (np.abs(X[:, 0]).sum() and np.abs(X[:, 1]).sum()):
            out.append([np.nan] * 4)
            continue
        B, S, V, _ = glm(np.concatenate([pct(series[i][q]) for q in ("nf2", "nf3")]), X, ar)
        c = np.r_[1, -1, np.zeros(X.shape[1] - 2)]
        out.append([B[0, 0], B[0, 1], c @ B[0], S[0] * (c @ V[0] @ c)])
    return np.array(out)


def valence_tests(b):
    """(mean positive beta, mean negative beta, paired t, its p, fixed-effects z, its p)."""
    b = b[~np.isnan(b[:, 0])]
    t = stats.ttest_rel(b[:, 0], b[:, 1])
    z = b[:, 2].sum() / np.sqrt(b[:, 3].sum())
    return b[:, 0].mean(), b[:, 1].mean(), t.statistic, t.pvalue, z, 2 * stats.norm.sf(abs(z))
E
grep -n "python\|3\.1[0-9]" ../../tools/entry.py | sed -n 40,60p; grep -rh "^python:" ../*/entry.yaml | sort | uniq -c; python3 -c "
import json;d=json.load(open('../../schemas/attempt.schema.json'));print(json.dumps(d)[:200]);print(list(d['properties']))
import json;print(json.dumps(d['properties'].get('findings'))[:2500]);print(json.dumps(d['properties']['outcomes'])[:3500]);print(json.dumps(d['properties']['provenance'])[:1500])"
```

```
778:            parser.error("upgrade-python needs --python VERSION")
780:        return upgrade_python(entry_dir, args.python, before, output_dir.with_name(output_dir.name + f"-py{args.python}"),
      1 python: "3.10"
      2 python: "3.12"
    503 python: "3.13"
      1 python: "3.8"
      1 python: '3.12'
     19 python: '3.13'
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded w
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` 
[... 2 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/c7fae26f0d9aaba816f5141e6fb8dc6c/dataviz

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
D=/tmp/claude-1001/bundled-skills/2.1.354/c7fae26f0d9aaba816f5141e6fb8dc6c/dataviz; grep -nE "#[0-9a-fA-F]{6}" $D/references/palette.md | head -40; node $D/scripts/validate_palette.js "#2a78d6,#1baf7a,#eda100" --mode light | tail -12
```

```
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
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 30 more lines not kept]
```

**Agent**

I'll use the skill's two prevalidated colors (blue and orange) plus gray for references. Writing the notebook's code cells now, tested first against the in-memory results.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cells.py <<'PYEOF'
# list of (kind, tags, source). Result texts come from RES, filled after the numbers are known.
C = []
def code(tags, s): C.append(("code", tags, s.strip("\n")))
def md(s): C.append(("md", [], s.strip("\n")))

md("@@HEADER@@")
code([], '''
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[k] = "1"   # one thread per process: four participants run at a time
import itertools
import time
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import nfmt as N

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
BLUE, ORANGE, GRAY, INK = "#257de0", "#f47230", "#9c9c9c", "#191919"   # 2OMI or negative, 4OMI or positive, reference
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.titlesize": 10,
                     "legend.frameon": False, "axes.edgecolor": "#666666"})
print("dataset openneuro:ds004142/1.0.1")
files = N.list_files()          # the file list of snapshot 1.0.1, each address pinned to it
t0 = time.time()
R = N.load_all(files)           # stream and preprocess the ten participants
print(f"ten participants streamed and preprocessed in {(time.time() - t0) / 60:.1f} min")
''')
code([], '''
# Method readings. Each is (smoothed data, region rule, spike predictors, AR(2) correction).
READINGS = list(itertools.product((True, False), ("t5", "box"), (True, False), (True, False)))
PRIMARY = (True, "t5", True, True)
def name(k):
    return (f"{'smoothed' if k[0] else 'unsmoothed':<10} {'t>5 voxels' if k[1] == 't5' else '3,024 mm3 box':<13} "
            f"{'spikes' if k[2] else 'no spikes':<9} {'AR(2)' if k[3] else 'no AR':<5}")
ids = [s[-2:] for s in N.SUBS]
# modulation t (M4) per reading, participant and run, and for NF1 and NF2 in one GLM
RUNSET = [("nf1",), ("nf2",), ("nf3",), ("nf4",), ("nf2", "nf3")]
MOD = {k: [[N.modulation(r, q, *k) for q in RUNSET] for r in R] for k in READINGS}
TVAL = {k: np.array([[m[0] for m in row] for row in v]) for k, v in MOD.items()}
DF = {k: np.array([[m[1] for m in row] for row in v]) for k, v in MOD.items()}
''')

md("## Data check")
code(["sanity"], '''
used = [f for f in files if f.endswith((".nii.gz", "_bold.json", "events.tsv")) and "sub-" in f]
print(f"{len(files)} files in the snapshot, {len(used)} used. Checksums (the archive's ids) of the files used:")
for s in N.SUBS:
    print(s, "; ".join(f"{f.split('ses-01_')[-1]} {files[f]['id'].split('--')[-1][:12]}" for f in sorted(used) if f.startswith(s)))
ids_nii = [files[f]["id"] for f in used if f.endswith(".nii.gz")]
print(f"\\nrecordings deposited twice: {len(ids_nii) - len(set(ids_nii))} of {len(ids_nii)} image files share a checksum")

import io
pt = pd.read_csv(io.BytesIO(N.read_bytes(files["participants.tsv"]["url"])), sep="\\t")
print(f"\\nparticipants: {len(pt)}, {(pt.sex == 'M').sum()} male, age {pt.age.min()} to {pt.age.max()}, mean {pt.age.mean():.1f}, "
      f"SD {pt.age.std(ddof=0):.2f} (n) or {pt.age.std():.2f} (n-1). Paper: 10, 5 male, 19 to 35, mean 26, SD 5.25")
rows = []
for r in R:
    for q in N.RUNS:
        n, b = len(r["par"][q]), r["blocks"][q]
        f = N.fd(r["par"][q])
        rows.append(dict(sub=r["sub"][-2:], run=N.RUN_LABEL[q], volumes=n, seconds=n * 2, blocks=len(b),
                         **{c: sum(x[2] == c for x in b) for c in ("SS", "2OMS", "4OMS", "SI", "2OMI", "4OMI")},
                         max_move_mm=np.abs(r["par"][q][:, :3]).max().round(1), fd_max=f.max().round(2), spikes=int((f > N.FD_SPIKE).sum())))
tab = pd.DataFrame(rows)
print("\\nruns: volumes read, blocks per condition in the event files, and motion\\n", tab.to_string(index=False))
c = pd.concat([r["cues"][q].assign(sub=r["sub"][-2:], run=N.RUN_LABEL[q], inside=lambda d, q=q, r=r: d.onset + 16 < 2 * len(r["par"][q]))
               for r in R for q in ("nf2", "nf3")])
v = c.assign(v=c.valence.map({1: "pos", 0: "neutral", -1: "neg"}))
print("\\nlogged cues:", len(c), "; times after block onset:", sorted(set(c.onset.astype(int) % 22)), "s")
act = v[v.cond != "SI"]
print("cues in 2OMI and 4OMI blocks, and how many lie in the recorded volumes\\n",
      act.groupby(["sub", "v"]).size().unstack(fill_value=0).join(act[act.inside].groupby(["sub", "v"]).size().unstack(fill_value=0), rsuffix="_recorded").fillna(0).astype(int).to_string())
sig = [np.median(r["mean"][tuple(r["near"].T)]) for r in R]
print("\\nmedian image intensity near hMT+/V5, scanner units:", np.round(sig).astype(int))
''')
code([], '''
# Alignment: mean EPI of each participant on the MNI152 grid, with the template brain's outline.
import nibabel as nib
t = nib.load(N.template_path()); td = np.asarray(t.dataobj, dtype=np.float32)
p = np.array([[x, y, 4.0] for y in range(76, -110, -3) for x in range(-75, 77, 3)]); sh = (62, 51)
va, aa = N.atlas("harvard_oxford", ["Putamen", "Lateral_Ventric"])
fig, ax = plt.subplots(2, 5, figsize=(9, 4.6))
for a, r in zip(ax.ravel(), R):
    a.imshow(N.sample(r["mean"], r["aff"], N.apply(r["M"], p), 1).reshape(sh), cmap="gray")
    a.contour((N.sample(td, t.affine, p, 1) > 0).reshape(sh), [.5], colors=ORANGE, linewidths=.8)
    a.contour((N.sample(va.astype("f4"), aa, p, 0) > .5).reshape(sh), [.5], colors=BLUE, linewidths=.7)
    a.set_title(r["sub"]); a.axis("off")
fig.suptitle("Mean EPI at z = 4 mm (MNI), with the template's brain (orange), putamen and ventricles (blue)")
plt.tight_layout(); plt.show()
print("scaling from MNI to each brain (x, y, z):")
for r in R: print(r["sub"], np.linalg.svd(r["M_t1"][:3, :3])[1].round(2), end="; ")
''')
code([], '''
# Do scans, event files and logged cues share one clock, run by run?
# (1) Auditory cortex: t of brief events at 10 and 18 s of each block, where only feedback runs had a cue.
aud = np.zeros((10, 4))
for i, r in enumerate(R):
    for j, q in enumerate(N.RUNS[1:]):
        b = r["blocks"][q][1:]; on = [x[0] for x in b]; n = len(r["par"][q])
        X = np.c_[N.regressor([o + d for o in on for d in (10, 18)], [0] * 2 * len(on), n), N.regressor(on, [0] * len(on), n),
                  N.design(r["blocks"][q], N.IMAG, r["par"][q])]
        aud[i, j] = N.tcontrast(N.glm(N.pct(r["aud"][q]), X, True), [1])[0][0]
print("t of the cue times in primary auditory cortex\\n", pd.DataFrame(aud.round(1), index=ids, columns=["training", "NF1", "NF2", "transfer"]).to_string())
both = aud[:, 1:3].min(1) > aud[:, [0, 3]].max(1)
print("both feedback runs above both control runs in", both.sum(), "of 10:", [i for i, x in zip(ids, both) if x])
# (2) Target region: rank correlation of the logged valence with the region's online percent change one
# volume before the cue, with the run's own log and with the log of the other feedback run.
rho = np.zeros((10, 2, 2))
for i, r in enumerate(R):
    for a, q in enumerate(("nf2", "nf3")):
        y = r["online"][q][np.concatenate(r["roi"]["box"])].mean(0)
        pc = N.last_baseline_psc(y, r["blocks"][q], "SI", False)
        for b, l in enumerate((q, "nf3" if q == "nf2" else "nf2")):
            cu = r["cues"][l]; cu = cu[cu.cond != "SI"]; k = (cu.onset / 2).astype(int).values - 1
            u = k < len(pc); u[u] &= ~np.isnan(pc[k[u]])
            rho[i, a, b] = stats.spearmanr(pc[k[u]], cu.valence.values[u]).statistic
print("\\nrank correlation of logged valence with the region's percent change\\n",
      pd.DataFrame(rho.reshape(10, 4).round(2), index=ids, columns=["NF1 own log", "NF1 other log", "NF2 own log", "NF2 other log"]).to_string())
print(f"own log above the other log in {(rho[..., 0] > rho[..., 1]).sum()} of 20 runs; mean {rho[..., 0].mean():.2f} against {rho[..., 1].mean():.2f}")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.3))
for i in range(10):
    ax[0].plot(range(4), aud[i], color=INK if i == 0 else GRAY, lw=2 if i == 0 else 1, marker="o", ms=5, label="sub-01" if i == 0 else "others" if i == 1 else None)
ax[0].set_xticks(range(4), ["training\\n(no cue)", "NF1\\n(cue)", "NF2\\n(cue)", "transfer\\n(no cue)"]); ax[0].set_ylabel("t of the cue times")
ax[0].set_title("Auditory cortex responds to cues in NF1 and NF2"); ax[0].legend()
for a in range(2):
    ax[1].scatter(np.arange(10) + (a - .5) * .25, rho[:, a, 0], color=ORANGE, s=36, marker="os"[a], label=f"{['NF1', 'NF2'][a]}, own log")
    ax[1].scatter(np.arange(10) + (a - .5) * .25, rho[:, a, 1], facecolor="none", edgecolor=GRAY, s=36, marker="os"[a], label=f"{['NF1', 'NF2'][a]}, other run's log")
ax[1].axhline(0, color=GRAY, lw=.8); ax[1].set_xticks(range(10), ids); ax[1].set_xlabel("participant"); ax[1].set_ylabel("rank correlation")
ax[1].set_title("Logged valence follows the target region of its own run"); ax[1].legend(fontsize=7, ncol=2, loc="lower left"); ax[1].set_ylim(-1, 1)
plt.tight_layout(); plt.show()
''')
md("@@CHECK@@")

md("### Problems found in the files\n\nEach cell below loads only what it needs, and can be copied and run with `nfmt.py` beside it.")
code(["finding-sub06-truncated"], '''
import hashlib
import matplotlib.pyplot as plt
import nibabel as nib
import nfmt as N
files = N.list_files()
old = N.list_files("1.0.0")
frac = {}
for sub in ("sub-05", "sub-06"):
    for run in N.RUNS:
        f = N.stem(sub, run) + "_bold.nii.gz"
        raw = N.read_bytes(files[f]["url"])
        data, complete = N.gunzip(raw)
        h = nib.Nifti1Header(data[:348]); x, y, z, n = h.get_data_shape()
        vols = (len(data) - int(h["vox_offset"])) / (x * y * z * 2)
        frac[sub, run] = vols, n
        print(f"{f[-38:]} {len(raw)} bytes, checksum as listed: {hashlib.md5(raw).hexdigest() in files[f]['id']}, "
              f"gzip end reached: {complete}, volumes held: {vols:.1f} of {n}, same file in 1.0.0: {old[f]['id'] == files[f]['id']}")
fig, ax = plt.subplots(figsize=(7, 2.9))
for i, ((s, r), (v, n)) in enumerate(frac.items()):
    ax.barh(i, n, color="#efefef", height=.7); ax.barh(i, v, color="#f47230" if s == "sub-06" else "#257de0", height=.7)
    ax.text(n + 3, i, f"{v:.0f} of {n}", va="center")
ax.set_yticks(range(10), [f"{s} {N.RUN_LABEL[r]}" for s, r in frac]); ax.invert_yaxis(); ax.set_xlim(0, 320)
ax.set_xlabel("volumes (gray: number the header states)"); ax.set_title("All five functional files of sub-06 stop early; sub-05 is complete")
plt.tight_layout(); plt.show()
''')
code(["finding-no-masks-thresholds"], '''
# No plot: the finding is that files are absent.
import nfmt as N
files = N.list_files()
print("files that are not a T1w image, a BOLD image, a sidecar, an event file or a scans table:")
for f in files:
    if not f.endswith(("_T1w.nii.gz", "_bold.nii.gz", "_T1w.json", "_bold.json", "_events.tsv", "_scans.tsv")): print("  ", f)
hits = [f for f in files if any(w in f.lower() for w in ("mask", "roi", "voi", "deriv", "thresh", "tau", "sourcedata", "phenotype", "stim"))]
print("names with mask, roi, voi, deriv, thresh, tau, sourcedata, phenotype or stim:", hits)
print("columns of a feedback run's event file:", list(N.read_events(files, "sub-01", "nf2").columns))
''')
code(["finding-condition-names"], '''
# No plot: the labels are text.
import nfmt as N
files = N.list_files()
for run in N.RUNS[:3]:
    print(N.stem("sub-02", run).split("ses-01_")[-1], sorted(set(N.read_events(files, "sub-02", run).trial_type)))
print("event descriptions (events.json) in the dataset:", [f for f in files if f.endswith("events.json")])
print("The localizer has one imagery condition, two_directions_imagery. The paper's only localizer imagery is of FOUR directions (4OMI).")
''')
code(["finding-cues-only"], '''
import nfmt as N
files = N.list_files()
for run in ("nf1", "nf2"):
    e = N.read_events(files, "sub-02", run)
    print(f"{N.RUN_LABEL[run]}: {len(e)} events, first\\n{e.head(4).to_string(index=False)}\\n")
''')
code(["finding-sub01-protocol-name"], '''
import nfmt as N
files = N.list_files()
for sub in ("sub-01", "sub-02"):
    for run in N.RUNS:
        j = N.read_sidecar(files, sub, run)
        print(sub, N.stem(sub, run)[-15:], j["ProtocolName"], j["AcquisitionTime"])
''')
md("@@FINDINGS@@")

md("@@Q:fig2-target-identified@@")
code(["claim:fig2-target-identified"], '''
v5 = [{h: N.atlas_mask("juelich", [f"GM_Visual_cortex_V5_{h}"], r["near_mni"]) for h in N.SIDES} for r in R]
side = [{h: (r["near_mni"][:, 0] < 0) == (h == "L") for h in N.SIDES} for r in R]
print("participants with voxels above t = 5 in BOTH hemispheres, for every reading of the map (smoothing, spikes, AR)")
for sm, sp, ar in itertools.product((True, False), (True, False), (True, False)):
    n = {"atlas": [], "patch": []}
    for r, v, s in zip(R, v5, side):
        t = N.loc_map(r, sm, sp, ar)
        n["atlas"].append([int((t[v[h]] > 5).sum()) for h in N.SIDES]); n["patch"].append([int((t[s[h] & r["lot"]] > 5).sum()) for h in N.SIDES])
    A, P = np.array(n["atlas"]), np.array(n["patch"])
    print(f"{'smoothed' if sm else 'unsmoothed':<11}{'spikes' if sp else 'no spikes':<10}{'AR(2)' if ar else 'no AR':<6} "
          f"(a) atlas outline {(A > 0).all(1).sum()} of 10 (fewest voxels {A.min()}); (b) lateral patch {(P > 0).all(1).sum()} of 10 (fewest {P.min()})")
pk = pd.DataFrame([{"sub": r["sub"], **{f"{h} {k}": v for h in N.SIDES for k, v in (("t", r["loc_t"][r["peaks"][h]].round(1)),
      ("MNI", tuple(r["near_mni"][r["peaks"][h]].round().astype(int).tolist())))}} for r in R])
print("\\npeak of the unsmoothed map, without spikes or AR (the map used to place the target boxes)\\n", pk.to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.9), width_ratios=[1, 1.3])
p = np.array([[x, y, 4.0] for y in range(-30, -106, -1) for x in range(-75, 76)], float); sh = (76, 151)
ax[0].imshow(N.sample(td, t_aff := nib.load(N.template_path()).affine, p, 1).reshape(sh), cmap="gray", extent=(-75.5, 75.5, -105.5, -29.5))
for h in N.SIDES:
    vv, a2 = N.atlas("juelich", [f"GM_Visual_cortex_V5_{h}"])
    ax[0].contour(np.arange(-75, 76), np.arange(-30, -106, -1), (N.sample(vv.astype("f4"), a2, p, 0) > .5).reshape(sh), [.5], colors=BLUE, linewidths=1.5)
q = np.array([r["near_mni"][r["peaks"][h]] for r in R for h in N.SIDES])
ax[0].scatter(q[:, 0], q[:, 1], color=ORANGE, edgecolor="white", s=36); ax[0].set_xlabel("x (mm, MNI)"); ax[0].set_ylabel("y (mm)")
ax[0].set_title("Peaks (orange), atlas V5 at z = 4 (blue)")
for j, h in enumerate(N.SIDES):
    ax[1].scatter(np.arange(10) + (j - .5) * .25, [r["loc_t"][r["peaks"][h]] for r in R], color=(BLUE, ORANGE)[j], s=40, label={"L": "left", "R": "right"}[h])
ax[1].axhline(5, color=GRAY, ls="--"); ax[1].text(9.5, 5.2, "t = 5", ha="right", color="#666666"); ax[1].set_ylim(0, 25)
ax[1].set_xticks(range(10), ids); ax[1].set_xlabel("participant"); ax[1].set_ylabel("peak t, seen motion > static dot"); ax[1].legend(ncol=2)
ax[1].set_title("Localizer peak in each hemisphere")
plt.tight_layout(); plt.show()
''')
md("@@R:fig2-target-identified@@")

md("@@Q:text-threshold-tau@@")
code(["claim:text-threshold-tau"], '''
TAU = {k: np.array([N.tau(r, *k) for r in R]) for k in itertools.product(("online", "smoothed"), ("t5", "box"), ("all", "last"), (0, N.SHIFT))}
T0 = ("online", "t5", "all", 0)
want = [(0.52, .16), (0.34, .034), (0.74, .074)]
def fits(v): return [abs(m - w) <= tol for m, (w, tol) in zip((v.mean(), v.min(), v.max()), want)]
print("paper: mean 0.52 (accepted 0.36 to 0.68), lowest 0.34 (0.306 to 0.374), highest 0.74 (0.666 to 0.814)")
for k, v in TAU.items():
    print(f"{'motion correction only' if k[0] == 'online' else 'smoothed (M1)':<23}{'t>5 voxels' if k[1] == 't5' else '3,024 mm3 box':<14}"
          f"{'all SS' if k[2] == 'all' else 'last SS block':<14}{'as timed' if not k[3] else 'shifted 6 s':<12} mean {v.mean():.2f} SD {v.std(ddof=1):.2f} "
          f"lowest {v.min():.2f} highest {v.max():.2f}  in range: {fits(v)}{'  <- first reading' if k == T0 else ''}")
print("readings that match all three values:", sum(all(fits(v)) for v in TAU.values()), "of", len(TAU))
print("per participant, first reading:", dict(zip(ids, TAU[T0].round(2).tolist())))
print("\\nbox of the t > 5 region varied (first reading):")
for bx in ((1, 1, 1), (1, 1, 2), (2, 2, 3), (3, 3, 4)):
    idx = [np.concatenate(N.region(r, "t5", bx)[0]) for r in R]
    v = np.array([N.tau({**r, "roi": {"t5": [i]}}, *T0) for r, i in zip(R, idx)])
    vol = [48 * len(i) for i in idx]
    print(f"  {[2 * b + 1 for b in bx]} voxels: region {np.mean(vol):.0f} mm3 ({min(vol)} to {max(vol)}), tau mean {v.mean():.2f} lowest {v.min():.2f} highest {v.max():.2f}  in range: {fits(v)}")
fig, ax = plt.subplots(figsize=(9, 4.3))
for j, (k, v) in enumerate(TAU.items()):
    ax.scatter(v, np.full(10, j), color=BLUE if k[0] == "online" else GRAY, s=18, alpha=.8); ax.plot([v.mean()] * 2, [j - .35, j + .35], color=INK, lw=2)
ax.axvspan(.34, .74, color=ORANGE, alpha=.15, lw=0); ax.axvline(.52, color=ORANGE, lw=2)
ax.text(.53, -1.1, "paper: mean 0.52, range 0.34 to 0.74", color="#666666")
ax.set_yticks(range(16), [f"{k[0]}, {k[1]}, {k[2]} SS, {'timed' if not k[3] else 'shifted'}" for k in TAU]); ax.invert_yaxis(); ax.set_ylim(15.6, -1.7)
ax.set_xlabel("threshold (percent signal change); black bar: mean"); ax.set_title("Threshold of each participant under each reading")
plt.tight_layout(); plt.show()
''')
md("@@R:text-threshold-tau@@")

md("@@Q:text-target-no-condition-difference@@")
code(["claim:text-target-no-condition-difference"], '''
def rm(b):   # b: participants x (SI, 2OMI, 4OMI)
    F, p = N.rm_anova(b[..., None]); t = stats.ttest_rel(b[:, 1], b[:, 2]); return F[0], p[0], t.statistic ** 2, t.pvalue
beta = {k: np.array([[0, *np.mean([m[2] for m in row[1:3]], 0)] for row in MOD[k]]) for k in READINGS}
print("paper: F(2, 18) = 0.527, p = 0.599. Betas and percent change are relative to SI.")
print("(a) condition estimates of the region's GLM, mean of NF1 and NF2")
for k in READINGS:
    F, p, F1, p1 = rm(beta[k]); m = beta[k].mean(0)
    print(f"  {name(k)} F(2,18) = {F:.3f}, p = {p:.3f}; 2OMI {m[1]:+.3f}%, 4OMI {m[2]:+.3f}%; 2OMI against 4OMI F(1,9) = {F1:.2f}, p = {p1:.3f}{'  <- primary' if k == PRIMARY else ''}")
print("(b) mean percent change over the volumes of the blocks")
for sm, ru in itertools.product((True, False), ("t5", "box")):
    b = np.array([np.mean([[N.psc(y := N.roi_ts(r, q, sm, ru), r["blocks"][q])[N.base_index(r["blocks"][q], c, len(y))].mean() for c in ("SI", "2OMI", "4OMI")]
                           for q in ("nf2", "nf3")], 0) for r in R])
    F, p, F1, p1 = rm(b); m = b.mean(0)
    print(f"  {'smoothed' if sm else 'unsmoothed':<11}{ru:<4} F(2,18) = {F:.3f}, p = {p:.3f}; 2OMI {m[1]:+.3f}%, 4OMI {m[2]:+.3f}%; 2OMI against 4OMI F(1,9) = {F1:.2f}, p = {p1:.3f}")
b = beta[PRIMARY]; fig, ax = plt.subplots(figsize=(5, 3.4))
ax.plot(range(3), b.T, color=GRAY, lw=1); ax.plot(range(3), b.mean(0), color=BLUE, lw=3, marker="o"); ax.text(2.06, b[:, 2].mean(), "mean", va="center")
ax.set_xticks(range(3), ["SI (reference)", "2OMI", "4OMI"]); ax.set_ylabel("beta (% signal change)"); ax.set_title("Target region: no common difference between conditions\\n(gray: participants, primary reading)")
plt.tight_layout(); plt.show()
''')
md("@@R:text-target-no-condition-difference@@")

md("@@Q:fig4-success-declines@@")
code(["claim:fig4-success-declines"], '''
fig4 = [1.6, 1.1, 0.5, 0.3]   # the paper's group means, read from Figure 4 by the reader (claims file), shown for reference only
print("group mean of the modulation t: training, NF1, NF2, transfer. Paper (read from Figure 4): about", fig4)
falls = part = 0
for k in READINGS:
    m = TVAL[k][:, :4].mean(0); sl = np.array([np.polyfit(range(4), x, 1)[0] for x in TVAL[k][:, :4]]); t = stats.ttest_1samp(sl, 0)
    a, b = bool((np.diff(m) < 0).all()), bool(m[3] < m[0]); falls += a; part += b
    print(f"  {name(k)} {m.round(2)}  falls at every step: {a}; transfer below training: {b}; slope {sl.mean():+.2f} per run, p = {t.pvalue:.2f}{'  <- primary' if k == PRIMARY else ''}")
print(f"falls at every step in {falls} of 16 readings; transfer below training in {part} of 16")
k = PRIMARY; no6 = np.delete(TVAL[k][:, :4], 5, 0).mean(0); print("primary reading without sub-06 (truncated runs):", no6.round(2))
fig, ax = plt.subplots(figsize=(6, 3.5)); x = np.arange(4)
ax.plot(x, TVAL[k][:, :4].T, color=GRAY, lw=.6, marker="o", ms=4); ax.errorbar(x, TVAL[k][:, :4].mean(0), TVAL[k][:, :4].std(0, ddof=1) / 10 ** .5, color=BLUE, lw=3, marker="o", label="mean and SEM here")
ax.plot(x, fig4, color=ORANGE, lw=2, ls="--", marker="s", label="paper's mean (about, Figure 4)"); ax.axhline(0, color=GRAY, lw=.8)
ax.set_xticks(x, ["training", "NF1", "NF2", "transfer"]); ax.set_ylabel("t, motion > static imagery"); ax.legend(loc="lower left", fontsize=8); ax.set_title("Modulation of the target region over the session (gray: participants)")
plt.tight_layout(); plt.show()
''')
md("@@R:fig4-success-declines@@")

md("@@Q:text-four-of-ten-modulate@@")
code(["claim:text-four-of-ten-modulate"], '''
def sig(k, j, sides): return TVAL[k][:, j] > stats.t.ppf(1 - .05 / sides, DF[k][:, j])
def counts(k, sides):
    a, b = sig(k, 1, sides), sig(k, 2, sides); return [sig(k, 4, sides), a & b, a | b, a, b]
lab = ["(a) one GLM", "(b) both runs", "(c) either run", "(d) NF1", "(e) NF2"]
tab = pd.DataFrame([[name(k), f"{s}-sided", *[int(c.sum()) for c in counts(k, s)]] for k in READINGS for s in (1, 2)], columns=["method", "test"] + lab)
tab["any is 4"] = (tab[lab] == 4).any(axis=1)
print("participants with significant modulation, of 10. Paper: 4\\n", tab.to_string(index=False))
print(f"\\na count of exactly 4 under at least one combination of the runs: {tab['any is 4'].sum()} of {len(tab)} method choices")
ok4 = {s: [i for i, c in zip(ids, counts(PRIMARY, s)[0]) if c] for s in (1, 2)}
print("primary reading, NF1 and NF2 in one GLM: one-sided", ok4[1], " two-sided", ok4[2])
print("t per participant, primary reading\\n", pd.DataFrame(TVAL[PRIMARY].round(1), index=ids, columns=["training", "NF1", "NF2", "transfer", "NF1+NF2"]).T.to_string())
SUCC = [i for i, c in enumerate(counts(PRIMARY, 1)[0]) if c]
fig, ax = plt.subplots(figsize=(8, 3.3)); x = np.arange(10)
ax.bar(x, TVAL[PRIMARY][:, 4], color=[ORANGE if i in SUCC else "#c9c9c9" for i in x], width=.55)
ax.scatter(x - .12, TVAL[PRIMARY][:, 1], color=INK, s=22, label="NF1", zorder=3); ax.scatter(x + .12, TVAL[PRIMARY][:, 2], facecolor="white", edgecolor=INK, s=22, label="NF2", zorder=3)
ax.axhline(1.65, color=GRAY, ls="--"); ax.text(9.6, 1.9, "p = 0.05", ha="right", color="#666666"); ax.axhline(0, color=GRAY, lw=.8)
ax.set_xticks(x, ids); ax.set_xlabel("participant (bars: both runs in one GLM; orange: significant)"); ax.set_ylabel("t, motion > static imagery"); ax.legend(ncol=2); ax.set_title("Who modulated the target region (primary reading)")
plt.tight_layout(); plt.show()
''')
md("@@R:text-four-of-ten-modulate@@")

md("@@Q:fig5-response-shape@@")
code(["claim:fig5-response-shape"], '''
sec = np.arange(-1, 13) * 2
def target_curves(k, subs, pooled):
    W = N.block_curves([{q: N.roi_ts(r, q, k[0], k[1]) for q in ("nf2", "nf3")} for r in R], R, subs)
    return {c: N.average(W[c], pooled) for c in N.IMAG}, W
def shape(y):   # y starts at -2 s; volumes 0 to 10 are the block, volume 11 is at 22 s
    w = y[1:13]; pk = int(w.argmax()); last4 = w[7:11].mean(); return pk, w[pk], last4, w[0], bool(0 < pk < 10 and w[0] < last4 < w[pk])
shapes, peaks = {}, {}
for k in READINGS:
    subs = [i for i, c in enumerate(counts(k, 1)[0]) if c]
    for pooled in (False, True):
        cv, _ = target_curves(k, subs, pooled); shapes[k, pooled] = {c: shape(cv[c]) for c in N.IMAG}; peaks[k, pooled] = [cv[c][1:13].max() for c in N.IMAG]
        if not pooled: print(f"{name(k)} participants {[ids[i] for i in subs]}{'  <- primary' if k == PRIMARY else ''}")
        print(f"   {'blocks pooled' if pooled else 'by participant'}: " + "; ".join(f"{c} peak {s[1]:.3f}% at {2 * s[0]} s, last four volumes {s[2]:.3f}, onset {s[3]:.3f}, holds {s[4]}" for c, s in shapes[k, pooled].items()))
h = {c: sum(v[c][4] for v in shapes.values()) for c in N.IMAG}
print("\\nthe shape holds, of", len(shapes), "readings:", h, "; in both conditions:", sum(all(v[c][4] for c in N.IMAG) for v in shapes.values()))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4), sharey=True)
for a, k, ttl in zip(ax, (PRIMARY, (False,) + PRIMARY[1:]), ("smoothed (primary)", "unsmoothed")):
    subs = [i for i, c in enumerate(counts(k, 1)[0]) if c]; cv, _ = target_curves(k, subs, False)
    for c, col in zip(N.IMAG, (BLUE, ORANGE)): a.plot(sec, cv[c], color=col, lw=2, marker="o", ms=4, label=c)
    a.axhline(0, color=GRAY, lw=.8); a.axvline(0, color=GRAY, lw=.8, ls=":"); a.axvline(22, color=GRAY, lw=.8, ls=":"); a.set_xlabel("time from block onset (s); dotted: block"); a.set_title(f"{ttl}, n = {len(subs)}"); a.legend()
ax[0].set_ylabel("% change from SI"); fig.suptitle("Target region of the participants who modulated it"); plt.tight_layout(); plt.show()
''')
md("@@R:fig5-response-shape@@")
md("@@Q:fig5-peak-4omi-higher@@")
code(["claim:fig5-peak-4omi-higher"], '''
for k in READINGS:
    print(f"{name(k)} " + "; ".join(f"{'pooled' if p else 'by participant'} 2OMI {peaks[k, p][0]:.3f}%, 4OMI {peaks[k, p][1]:.3f}%, 4OMI higher {peaks[k, p][1] > peaks[k, p][0]}" for p in (False, True)) + ("  <- primary" if k == PRIMARY else ""))
print("4OMI higher in", sum(p[1] > p[0] for p in peaks.values()), "of", len(peaks), "readings. Paper (read from Figure 5): about 0.27 and 0.18%")
_, W = target_curves(PRIMARY, SUCC, False)
ind = np.array([[W[c][j].mean(0)[1:13].max() for c in N.IMAG] for j in range(len(SUCC))])
print("per participant, primary reading:", {ids[i]: (x[0].round(2).item(), x[1].round(2).item()) for i, x in zip(SUCC, ind)}, "; 4OMI higher in", int((ind[:, 1] > ind[:, 0]).sum()), "of", len(SUCC))
early = {c: N.average(W[c], False)[1:9].max() for c in N.IMAG}; print("primary reading, highest value from onset to 14 s only (variant):", {c: round(float(v), 3) for c, v in early.items()})
P = np.array([peaks[k, False] for k in READINGS]); fig, ax = plt.subplots(figsize=(4.6, 3.6)); m = P.max() * 1.1
ax.plot([0, m], [0, m], color=GRAY, lw=1); ax.scatter(P[:, 0], P[:, 1], color=[BLUE if k[0] else ORANGE for k in READINGS], s=36, alpha=.8)
ax.scatter(*peaks[PRIMARY, False], facecolor="none", edgecolor=INK, s=130); ax.scatter([], [], color=BLUE, label="smoothed"); ax.scatter([], [], color=ORANGE, label="unsmoothed"); ax.scatter([], [], facecolor="none", edgecolor=INK, s=100, label="primary")
ax.set_xlim(0, m); ax.set_ylim(0, m); ax.set_xlabel("peak in 2OMI (%)"); ax.set_ylabel("peak in 4OMI (%)"); ax.legend(loc="lower right", fontsize=8); ax.set_title("Peak by reading (above the line: 4OMI higher)"); plt.tight_layout(); plt.show()
''')
md("@@R:fig5-peak-4omi-higher@@")

md("@@Q:fig6-threshold-unrelated-to-success@@")
code(["claim:fig6-threshold-unrelated-to-success"], '''
rows = []
for k, v in TAU.items():
    for m in READINGS:
        if m[1] == k[1]:   # threshold and modulation from the same region
            a, b = (stats.pearsonr(v, TVAL[m][:, j]) for j in (1, 2)); rows.append((k, m, a.statistic, a.pvalue, b.statistic, b.pvalue))
c = pd.DataFrame(rows, columns=["tau", "mod", "r1", "p1", "r2", "p2"])
print(f"{len(c)} combinations of readings: r NF1 {c.r1.min():.2f} to {c.r1.max():.2f}, lowest p {c.p1.min():.3f}; r NF2 {c.r2.min():.2f} to {c.r2.max():.2f}, lowest p {c.p2.min():.3f}")
bad = c[(c.p1 < .05) | (c.p2 < .05)]; print("combinations with a significant correlation in either run:", len(bad)); 
for _, x in bad.iterrows(): print("  ", x.tau, name(x["mod"]), f"r1 {x.r1:.2f} (p {x.p1:.3f}), r2 {x.r2:.2f} (p {x.p2:.3f})")
pr = c[(c.tau == T0) & (c["mod"] == PRIMARY)].iloc[0]; print(f"primary: NF1 r = {pr.r1:.3f}, p = {pr.p1:.2f}; NF2 r = {pr.r2:.3f}, p = {pr.p2:.2f}. Paper: 0.032 and 0.229, n.s.")
print("with 10 participants, r must exceed", round(float((lambda t: t / (8 + t * t) ** .5)(stats.t.ppf(.975, 8))), 2), "in size to be significant")
fig, ax = plt.subplots(1, 2, figsize=(8, 3.3), sharey=True)
for a, j, r_, n_ in zip(ax, (1, 2), (pr.r1, pr.r2), ("NF1", "NF2")):
    a.scatter(TVAL[PRIMARY][:, j], TAU[T0], color=BLUE, s=40); [a.annotate(i, (x, y), xytext=(4, 4), textcoords="offset points", fontsize=7, color="#666666") for i, x, y in zip(ids, TVAL[PRIMARY][:, j], TAU[T0])]
    a.set_title(f"{n_}: r = {r_:.2f} (paper {dict(NF1=0.032, NF2=0.229)[n_]})"); a.set_xlabel("t, motion > static imagery")
ax[0].set_ylabel("threshold (%)"); plt.tight_layout(); plt.show()
''')
md("@@R:fig6-threshold-unrelated-to-success@@")

md("@@Q:table1-condition-clusters@@")
code(["claim:table1-condition-clusters"], '''
grid, mask, gaff = N.mni_grid()
mu = np.array([np.min([r["mni"][q].mean(1) for q in ("nf2", "nf3")], 0) for r in R]); thr = np.array([.35 * np.percentile(r["mean"], 98) for r in R])
covered = (mu > thr[:, None]).all(0)
P1 = N.tal2mni(np.array([t[:3] for t in N.TABLE1], float)); names = N.named_masks(grid); near8 = [np.linalg.norm(grid - q, axis=1) <= 8 for q in P1]
print(f"{covered.sum()} of {len(grid)} brain voxels (3 mm) are covered in all ten participants; z from {grid[covered][:, 2].min():.0f} to {grid[covered][:, 2].max():.0f} mm")
MAPS = {k: N.group_map(R, *k, grid, mask, covered, (10, 1)) for k in itertools.product((True, False), (True, False))}
def found(lab):
    d = np.array([np.linalg.norm(grid[lab > 0] - q, axis=1).min() for q in P1]); return d <= 8, np.array([(lab[m] > 0).any() for m in names]), d
for (sp, ar), (F, th, L) in MAPS.items():
    for mv in (10, 1):
        a, b, d = found(L[mv]); print(f"{'spikes' if sp else 'no spikes':<10}{'AR(2)' if ar else 'no AR':<6} clusters of at least {mv:>2} voxels: FDR p < {th:.4f}, {int((L[mv] > 0).sum())} voxels, {len(np.unique(L[mv])) - 1} clusters; "
              f"found of 15: (a) within 8 mm {a.sum()}, (b) in the named region {b.sum()}{'  <- primary' if (sp, ar, mv) == (True, True, 10) else ''}")
F, th, L = MAPS[True, True]; lab = L[10]; a, b, d = found(lab)
rows = []
for i, t in enumerate(N.TABLE1):
    j = np.flatnonzero(lab > 0)[np.linalg.norm(grid[lab > 0] - P1[i], axis=1).argmin()]
    rows.append([t[4], t[:3], t[3], int((near8[i] & covered).sum()), F[near8[i] & covered].max(initial=np.nan) if (near8[i] & covered).any() else np.nan, d[i].round(1), a[i], b[i], int((lab == lab[j]).sum()) * 27])
print("\\nprimary map\\n", pd.DataFrame(rows, columns=["Table 1", "Talairach", "mm3", "covered voxels in 8 mm", "peak F in 8 mm", "distance", "(a)", "(b)", "nearest cluster mm3"]).round(1).to_string(index=False))
dist = np.array([np.linalg.norm(grid[lab > 0] - q, axis=1).min() for q in grid[covered][::7]])
print(f"\\nreference: {100 * (lab > 0).sum() / covered.sum():.0f}% of the covered voxels survive, and {100 * (dist <= 8).mean():.0f}% of all covered positions lie within 8 mm of a surviving cluster, so {15 * (dist <= 8).mean():.1f} of 15 positions taken at random would")
B6 = [r for i, r in enumerate(R) if i != 5]; F6, th6, L6 = N.group_map(B6, True, True, grid, mask, covered, (10,)); a6, b6, _ = found(L6[10]); print("without sub-06 (truncated runs, F(2,16)): (a)", a6.sum(), " (b)", b6.sum())
zs = [-15, -2, 7, 20, 34, 46]; fig, ax = plt.subplots(1, 6, figsize=(11, 2.9)); vol = np.zeros(mask.shape); vol[mask] = np.where(lab > 0, F, 0); cov = np.zeros(mask.shape); cov[mask] = covered
q = np.array([[x, y, 0.] for y in range(76, -110, -3) for x in range(-75, 77, 3)]); sh = (62, 51); ext = (-76.5, 76.5, -108.5, 77.5); ta = nib.load(N.template_path()).affine
for s, z in zip(ax, zs):
    g = q + [0, 0, z]; s.imshow(N.sample(td, ta, g, 1).reshape(sh), cmap="gray", extent=ext); m = N.sample(vol, gaff, g, 0).reshape(sh)
    im = s.imshow(np.ma.masked_less(m, .01), cmap="Blues", vmin=0, vmax=25, extent=ext, alpha=.85)
    s.contour(np.arange(-75, 77, 3), np.arange(76, -110, -3), N.sample(cov, gaff, g, 0).reshape(sh), [.5], colors="#9c9c9c", linewidths=.5)
    for p, hit in zip(P1, a):
        if abs(p[2] - z) <= 7: s.plot(p[0], p[1], "o", ms=7, mfc=ORANGE if hit else "none", mec=ORANGE, mew=1.6)
    s.set_title(f"z = {z}"); s.axis("off")
fig.suptitle("Surviving clusters (blue, F; gray line: covered in all). Table 1 positions: filled orange within 8 mm of a cluster, open not", fontsize=9)
fig.colorbar(im, ax=ax, shrink=.6, label="F(2,18), cut at 25"); plt.show(); print("largest F", F.max().round(1), ";", int((F > 25).sum()), "voxels are above the color scale's limit")
''')
md("@@R:table1-condition-clusters@@")
md("@@Q:fig3-reward-salience-clusters@@")
code(["claim:fig3-reward-salience-clusters"], '''
five = {"left striatum (caudate, accumbens)": 7, "left putamen": 9, "right thalamus/putamen": 4, "left IFG/anterior insula": 13, "right precentral/IFG/anterior insula": 1}
reach = N.ifg_insula("R", grid)
def five_found(lab):
    a, b, _ = found(lab); j = np.flatnonzero(lab > 0)[np.linalg.norm(grid[lab > 0] - P1[1], axis=1).argmin()]; ra = ((lab == lab[j]) & reach).any()
    rb = any(((lab == l) & reach).any() for l in np.unique(lab[names[1]]) if l); return [[bool(x[i]) and (i != 1 or bool(rr)) for i in five.values()] for x, rr in ((a, ra), (b, rb))]
for (sp, ar), (_, _, L_) in MAPS.items():
    for mv in (10, 1):
        for rule, f5 in zip(("(a)", "(b)"), five_found(L_[mv])): print(f"{'spikes' if sp else 'no spikes':<10}{'AR(2)' if ar else 'no AR':<6} at least {mv:>2} voxels, rule {rule}: {sum(f5)} of 5; missing {[n for n, x in zip(five, f5) if not x]}{'  <- primary' if (sp, ar, mv, rule) == (True, True, 10, '(a)') else ''}")
cid = {}
for n, i in five.items():
    j = np.flatnonzero(lab > 0)[np.linalg.norm(grid[lab > 0] - P1[i], axis=1).argmin()]; cid[i] = lab[j]; m = lab == lab[j]
    print(f"{n}: nearest cluster {int(m.sum()) * 27} mm3, x {grid[m][:, 0].min():.0f} to {grid[m][:, 0].max():.0f}; peak F within 8 mm {F[near8[i] & covered].max():.1f} (threshold {F[lab > 0].min():.1f})")
print("the two insular entries fall in one and the same cluster:", cid[13] == cid[1], "; its voxels in right IFG/anterior insula", int(((lab == cid[1]) & reach).sum()), ", left", int(((lab == cid[13]) & N.ifg_insula("L", grid)).sum()))
fig, ax = plt.subplots(1, 3, figsize=(9, 3.6))
for s, z in zip(ax, (-3, 5, 14)):
    g = q + [0, 0, z]; s.imshow(N.sample(td, ta, g, 1).reshape(sh), cmap="gray", extent=ext); s.imshow(np.ma.masked_less(N.sample(vol, gaff, g, 0).reshape(sh), .01), cmap="Blues", vmin=0, vmax=25, extent=ext, alpha=.85)
    for at, w in (("harvard_oxford", ["Putamen", "Accumbens", "Caudate"]), ("harvard_oxford", ["Insular_Cortex"])):
        vv, a2 = N.atlas(at, w); s.contour(np.arange(-75, 77, 3), np.arange(76, -110, -3), (N.sample(vv.astype("f4"), a2, g, 0) > .5).reshape(sh), [.5], colors=ORANGE, linewidths=1, linestyles="-" if "Putamen" in w else ":")
    s.set_title(f"z = {z}"); s.axis("off")
fig.suptitle("Surviving clusters (blue) with striatum (solid) and insula (dotted) outlines"); plt.tight_layout(); plt.show()
''')
md("@@R:fig3-reward-salience-clusters@@")

md("@@REGIONS@@")
code([], '''
idx = {"Lput": 9, "Rput": 4, "Lins": 13, "Rins": 1, "Lmtg": 14, "Rpcc": 5, "Lnac": 7}
LONG = {"Lput": "left putamen", "Rput": "right putamen", "Lins": "left IFG/insula", "Rins": "right IFG/insula", "Lmtg": "left middle temporal", "Rpcc": "right post. cingulate", "Lnac": "left ventral striatum"}
ROI = {}
for n, i in idx.items():
    ROI[n, "sphere"] = near8[i] & covered
    j = np.flatnonzero(lab > 0)[np.linalg.norm(grid[lab > 0] - P1[i], axis=1).argmin()]
    ROI[n, "cluster"] = lab == lab[j] if d[i] <= 8 else None
ROI["Rins", "part"] = ROI["Rins", "cluster"] & N.ifg_insula("R", grid)
# reading sets: which mask each region takes. Where no cluster was found near a Table 1 position, the sphere stands in.
SETS = {"clusters": "cluster", "clusters, right insula part": "cluster", "8 mm spheres": "sphere", "8 mm spheres, right insula part": "sphere"}
def pick(st, n):
    if n == "Rins" and st.endswith("part"): return ("Rins", "part")
    k = (n, SETS[st]); return k if ROI[k] is not None else (n, "sphere")
for k, m in ROI.items(): print(f"{LONG[k[0]]:<24}{k[1]:<8}", "no cluster within 8 mm" if m is None else f"{int(m.sum())} voxels, {int(m.sum()) * 27} mm3")
SER = {k: [{q_: r["mni"][q_][m].mean(0) for q_ in ("nf2", "nf3")} for r in R] for k, m in ROI.items() if m is not None}
BC = {k: N.block_curves(s, R) for k, s in SER.items()}
CC = {k: N.cue_curves(s, R) for k, s in SER.items()}
def bc(k, pooled): return [N.average(BC[k][c], pooled) for c in N.IMAG]
def meas(y, how):   # y from -2 s; window from block onset to 22 s
    w = y[1:13]; return {"peak": w.max(), "lowest": w.min(), "mean": w.mean(), "after first peak": w[N.first_peak(w):].mean()}[how]
def curve_panels(ns, st):
    fig, ax = plt.subplots(1, len(ns), figsize=(4.3 * len(ns), 3.2), sharey=True)
    for a, n in zip(ax, ns):
        for c, col in zip(N.IMAG, (BLUE, ORANGE)):
            w = np.array([x.mean(0) for x in BC[pick(st, n)][c]]); m, e = w.mean(0), w.std(0, ddof=1) / len(w) ** .5
            a.fill_between(sec, m - e, m + e, color=col, alpha=.15, lw=0); a.plot(sec, m, color=col, lw=2, marker="o", ms=3, label=c)
        a.axhline(0, color=GRAY, lw=.8); [a.axvline(x, color=GRAY, lw=.8, ls=":") for x in (0, 22)]; a.set_title(f"{LONG[n]} ({pick(st, n)[1]})"); a.set_xlabel("time from block onset (s)"); a.legend(fontsize=8)
    ax[0].set_ylabel("% change from SI (mean, SEM, n = 10)"); plt.tight_layout(); plt.show()
''')
md("@@Q:fig7ab-putamen-active@@")
code(["claim:fig7ab-putamen-active"], '''
res = []
for st, pooled, how in itertools.product(("clusters", "8 mm spheres"), (False, True), ("peak", "mean")):
    v = {n: [meas(y, how) for y in bc(pick(st, n), pooled)] for n in ("Lput", "Rput")}; ok = [min(x) > 0 for x in v.values()]; res.append(ok)
    print(f"{st:<13}{'pooled' if pooled else 'by participant':<15}{how:<5} " + "; ".join(f"{LONG[n]} 2OMI {x[0]:+.3f}%, 4OMI {x[1]:+.3f}%" for n, x in v.items()) + f"  above zero in both conditions: {ok}")
print("both putamina in", sum(map(all, res)), "of", len(res), "readings")
for n in ("Lput", "Rput"):
    w = np.array([[x.mean(0)[1:13].mean() for x in BC[n, "sphere"][c]] for c in N.IMAG]); print(f"{LONG[n]} (sphere), mean over the block per participant: above zero in {(w > 0).sum(1)} of 10 (2OMI, 4OMI); t against zero", stats.ttest_1samp(w, 0, axis=1).statistic.round(2), "p", stats.ttest_1samp(w, 0, axis=1).pvalue.round(3))
curve_panels(("Lput", "Rput"), "clusters")
''')
md("@@R:fig7ab-putamen-active@@")
md("@@Q:fig7ab-putamen-4omi-greater@@")
code(["claim:fig7ab-putamen-4omi-greater"], '''
res = []
for st, pooled, how in itertools.product(("clusters", "8 mm spheres"), (False, True), ("peak", "mean")):
    v = {n: np.diff([meas(y, how) for y in bc(pick(st, n), pooled)])[0] for n in ("Lput", "Rput")}; res.append([x > 0 for x in v.values()])
    print(f"{st:<13}{'pooled' if pooled else 'by participant':<15}{how:<5} 4OMI minus 2OMI: " + "; ".join(f"{LONG[n]} {x:+.3f}%" for n, x in v.items()))
print("4OMI greater in both putamina in", sum(map(all, res)), "of", len(res), "readings")
fig, ax = plt.subplots(1, 2, figsize=(7, 3.3), sharey=True)
for a, n in zip(ax, ("Lput", "Rput")):
    for how in ("peak", "mean"):
        w = np.array([[meas(x.mean(0), how) for x in BC[n, "cluster"][c]] for c in N.IMAG]); t = stats.ttest_rel(w[1], w[0]); print(f"{LONG[n]} (cluster), {how} per participant: 4OMI greater in {(w[1] > w[0]).sum()} of 10, paired t(9) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
    a.plot([0, 1], w, color=GRAY, lw=1, marker="o", ms=4); a.plot([0, 1], w.mean(1), color=ORANGE, lw=3, marker="o"); a.axhline(0, color=GRAY, lw=.8); a.set_xticks([0, 1], N.IMAG); a.set_xlim(-.3, 1.3); a.set_title(LONG[n])
ax[0].set_ylabel("mean over the block (% from SI)"); fig.suptitle("Gray: participants; orange: mean"); plt.tight_layout(); plt.show()
''')
md("@@R:fig7ab-putamen-4omi-greater@@")
md("@@Q:fig7cd-insula-4omi-greater@@")
code(["claim:fig7cd-insula-4omi-greater"], '''
out = []
for how in ("mean", "after first peak", "peak"):
    for st, pooled in itertools.product(SETS, (False, True)):
        v = {n: [meas(y, how) for y in bc(pick(st, n), pooled)] for n in ("Lput", "Rput", "Lins", "Rins")}; D = {n: x[1] - x[0] for n, x in v.items()}
        act_ = all(min(v[n]) > 0 for n in ("Lins", "Rins")); up = [D[n] > 0 for n in ("Lins", "Rins")]; ins, put = (D["Lins"] + D["Rins"]) / 2, (D["Lput"] + D["Rput"]) / 2
        o = "reproduced" if act_ and all(up) and ins < put else "partially" if any(up) else "not"; out.append((how, o))
        print(f"{how:<17}{st:<32}{'pooled' if pooled else 'by participant':<15} left {v['Lins'][0]:+.3f}/{v['Lins'][1]:+.3f}, right {v['Rins'][0]:+.3f}/{v['Rins'][1]:+.3f} (2OMI/4OMI); difference: insula {ins:+.4f}, putamen {put:+.4f} -> {o}{' (variant)' if how == 'peak' else ''}")
for how in ("mean", "after first peak"): print(how, pd.Series([o for h, o in out if h == how]).value_counts().to_dict())
curve_panels(("Lins", "Rins"), "clusters, right insula part")
''')
md("@@R:fig7cd-insula-4omi-greater@@")
md("@@Q:fig7ef-dmn-deactivation@@")
code(["claim:fig7ef-dmn-deactivation"], '''
res = []
for st, pooled, how in itertools.product(("clusters", "8 mm spheres"), (False, True), ("lowest", "mean")):
    v = {n: [meas(y, how) for y in bc(pick(st, n), pooled)] for n in ("Rpcc", "Lmtg")}; ok = [max(x) < 0 for x in v.values()]; res.append(ok)
    print(f"{st:<13}{'pooled' if pooled else 'by participant':<15}{how:<7} " + "; ".join(f"{LONG[n]} ({pick(st, n)[1]}) 2OMI {x[0]:+.3f}%, 4OMI {x[1]:+.3f}%" for n, x in v.items()) + f"  below zero: {ok}")
print("both regions below zero in", sum(map(all, res)), "of", len(res), "readings")
for n in ("Rpcc", "Lmtg"):
    w = np.array([[x.mean(0)[1:13].mean() for x in BC[n, "sphere"][c]] for c in N.IMAG]); t = stats.ttest_1samp(w, 0, axis=1); print(f"{LONG[n]} (sphere), block mean per participant below zero in {(w < 0).sum(1)} of 10 (2OMI, 4OMI); t {t.statistic.round(2)}, p {t.pvalue.round(3)}")
curve_panels(("Rpcc", "Lmtg"), "8 mm spheres")
''')
md("@@R:fig7ef-dmn-deactivation@@")
md("@@Q:fig8-positive-stronger@@")
code(["claim:fig8-positive-stronger"], '''
n_ev = {v: [len(x) for x in CC["Lput", "sphere"][v]] for v in (1, -1)}; print("events used per participant: positive", dict(zip(ids, n_ev[1])), "total", sum(n_ev[1]), "; negative", dict(zip(ids, n_ev[-1])), "total", sum(n_ev[-1]))
res = []; four = ("Lput", "Rput", "Lins", "Rins")
for st, pooled, how in itertools.product(SETS, (False, True), ("peak", "mean")):
    v = {n: [(lambda w: w.max() if how == "peak" else w.mean())(N.average(CC[pick(st, n)][s], pooled)[2:]) for s in (1, -1)] for n in four}; ok = [x[0] > x[1] for x in v.values()]; res.append(sum(ok))
    print(f"{st:<32}{'pooled' if pooled else 'by participant':<15}{how:<5} positive/negative: " + "; ".join(f"{LONG[n]} {x[0]:+.3f}/{x[1]:+.3f}" for n, x in v.items()) + f"  positive higher in {sum(ok)} of 4")
print("positive higher in all four regions in", sum(x == 4 for x in res), "of", len(res), "readings")
fig, ax = plt.subplots(1, 4, figsize=(12, 3), sharey=True); s_ = np.arange(-2, 9) * 2
for a, n in zip(ax, four):
    for v, col, l in ((1, ORANGE, "positive"), (-1, BLUE, "negative")):
        w = np.array([x.mean(0) for x in CC[pick("clusters, right insula part", n)][v] if len(x)]); m, e = w.mean(0), w.std(0, ddof=1) / len(w) ** .5
        a.fill_between(s_, m - e, m + e, color=col, alpha=.15, lw=0); a.plot(s_, m, color=col, lw=2, label=f"{l} (n = {len(w)})")
    a.axhline(0, color=GRAY, lw=.8); a.axvline(0, color=GRAY, lw=.8, ls=":"); a.set_title(LONG[n]); a.set_xlabel("time from cue (s)")
ax[0].legend(fontsize=8); ax[0].set_ylabel("% from the run's mean (mean, SEM)"); plt.tight_layout(); plt.show()
''')
md("@@R:fig8-positive-stronger@@")
md("@@Q:fig9-valence-betas@@")
code(["claim:fig9-valence-betas"], '''
six = ("Lput", "Rput", "Lins", "Rins", "Lmtg", "Rpcc"); paper9 = {"Lput": (.06, -.38), "Rput": (.37, .03), "Lins": (.93, .47), "Rins": (.69, .18), "Lmtg": (.87, .41), "Rpcc": (.37, .08)}
BET = {}
def vt(k, act_, wc, sp, ar):
    key = (k, act_, wc, sp, ar)
    if key not in BET: BET[key] = N.valence_betas(SER[k], R, act_, wc, sp, ar)
    return N.valence_tests(BET[key])
def judge(T, test):
    hi = [t[0] > t[1] for t in T]; s = [h and t[3 if test == "paired t" else 5] < .05 for h, t in zip(hi, T)]
    return "reproduced" if all(s) else "partially" if all(hi) or sum(s) >= 3 else "not", sum(hi), sum(s)
tal = {}
for act_, wc, st in itertools.product((True, False), (False, True), SETS):
    T = [vt(pick(st, n), act_, wc, True, True) for n in six]
    print(f"{'motion-imagery cues' if act_ else 'all cues':<20}{'with conditions' if wc else 'events only':<16}{st:<32} " + "; ".join(f"{n} {t[0]:+.2f}/{t[1]:+.2f} p {t[3]:.3f}|{t[5]:.3f}" for n, t in zip(six, T)))
    for test in ("paired t", "fixed effects"): o = judge(T, test); tal.setdefault((act_, test), []).append(o[0]); print(f"      {test}: higher in {o[1]}, significant in {o[2]} of 6 -> {o[0]}")
print("(positive/negative beta in %, p of the paired t-test | p of the fixed-effects contrast)\\n")
for k, v in tal.items(): print("motion-imagery cues" if k[0] else "all cues", k[1], pd.Series(v).value_counts().to_dict())
print("\\nspike predictors and serial correlation varied (motion-imagery cues, events only, clusters):")
for sp, ar in itertools.product((True, False), (True, False)):
    T = [vt(pick("clusters", n), True, False, sp, ar) for n in six]; print(f"  {'spikes' if sp else 'no spikes':<10}{'AR(2)' if ar else 'no AR':<6}", {t: judge(T, t) for t in ("paired t", "fixed effects")})
print("participants with a positive and a negative beta:", int((~np.isnan(BET[("Lput", "sphere"), True, False, True, True][:, 0])).sum()), "of 10; without:", [i for i, x in zip(ids, BET[("Lput", "sphere"), True, False, True, True][:, 0]) if np.isnan(x)])
fig, ax = plt.subplots(figsize=(9, 3.5))
for i, n in enumerate(six):
    b_ = BET[pick("clusters", n), True, False, True, True]; b_ = b_[~np.isnan(b_[:, 0])]
    for j, (col, l) in enumerate(((ORANGE, "positive"), (BLUE, "negative"))):
        x = i + (j - .5) * .38; ax.bar(x, b_[:, j].mean(), width=.34, color=col, label=l if i == 0 else None); ax.errorbar(x, b_[:, j].mean(), b_[:, j].std(ddof=1) / len(b_) ** .5, color=INK, lw=1)
        ax.plot([x - .17, x + .17], [paper9[n][j]] * 2, color=INK, lw=2, ls=":", label="paper (about, Figure 9)" if i + j == 0 else None)
    ax.text(i, 1.45, f"p = {stats.ttest_rel(b_[:, 0], b_[:, 1]).pvalue:.3f}", ha="center")
ax.axhline(0, color=GRAY, lw=.8); ax.set_xticks(range(6), [LONG[n] for n in six], fontsize=8); ax.set_ylabel("beta (%), mean and SEM, n = 9"); ax.set_ylim(-.6, 1.6); ax.legend(fontsize=8, ncol=3, loc="lower right"); ax.set_title("Cue betas, cues in motion-imagery blocks (paired t-test)"); plt.tight_layout(); plt.show()
''')
md("@@R:fig9-valence-betas@@")
md("@@Q:text-ventral-striatum-valence@@")
code(["claim:text-ventral-striatum-valence"], '''
print("(a) response to the cue, positive/negative")
A = {}
for st, pooled, how in itertools.product(("cluster", "sphere"), (False, True), ("peak", "mean")):
    x = [(lambda w: w.max() if how == "peak" else w.mean())(N.average(CC["Lnac", st][s], pooled)[2:]) for s in (1, -1)]; A[st, pooled, how] = x[0] > x[1]; print(f"   {st:<8}{'pooled' if pooled else 'by participant':<15}{how:<5} {x[0]:+.3f}/{x[1]:+.3f}  positive higher: {x[0] > x[1]}")
print("(b) betas"); V = {}
for act_, st, wc, sp, ar in itertools.product((True, False), ("cluster", "sphere"), (False, True), (True, False), (True, False)):
    t = vt(("Lnac", st), act_, wc, sp, ar); al = all(v for k, v in A.items() if k[0] == st)
    for test, p in (("paired t", t[3]), ("fixed effects", t[5])): V.setdefault((act_, test), []).append("reproduced" if al and t[0] > t[1] and p < .05 else "partially" if al and t[0] > t[1] else "not")
    if sp and ar: print(f"   {'motion-imagery cues' if act_ else 'all cues':<20}{st:<8}{'with conditions' if wc else 'events only':<16} {t[0]:+.2f}/{t[1]:+.2f}, paired t = {t[2]:.2f}, p = {t[3]:.3f}; fixed effects z = {t[4]:.2f}, p = {t[5]:.3f}")
for k, v in V.items(): print("motion-imagery cues" if k[0] else "all cues", k[1], "(region, other predictors, spikes and AR varied):", pd.Series(v).value_counts().to_dict())
fig, ax = plt.subplots(1, 2, figsize=(8.5, 3.2))
for v, col, l in ((1, ORANGE, "positive"), (-1, BLUE, "negative")):
    w = np.array([x.mean(0) for x in CC["Lnac", "cluster"][v] if len(x)]); m, e = w.mean(0), w.std(0, ddof=1) / len(w) ** .5; ax[0].fill_between(s_, m - e, m + e, color=col, alpha=.15, lw=0); ax[0].plot(s_, m, color=col, lw=2, label=f"{l} (n = {len(w)})")
ax[0].axhline(0, color=GRAY, lw=.8); ax[0].axvline(0, color=GRAY, lw=.8, ls=":"); ax[0].legend(fontsize=8); ax[0].set_xlabel("time from cue (s)"); ax[0].set_ylabel("% from the run's mean"); ax[0].set_title("Left ventral striatum (cluster), response to cues")
b_ = BET[("Lnac", "cluster"), True, False, True, True]; ax[1].plot([0, 1], b_[:, :2].T, color=GRAY, lw=1, marker="o", ms=4); ax[1].plot([0, 1], np.nanmean(b_[:, :2], 0), color=ORANGE, lw=3, marker="o"); ax[1].axhline(0, color=GRAY, lw=.8)
ax[1].set_xticks([0, 1], ["positive", "negative"]); ax[1].set_xlim(-.3, 1.3); ax[1].set_ylabel("beta (%)"); ax[1].set_title("Betas (gray: participants; orange: mean)"); plt.tight_layout(); plt.show()
''')
md("@@R:text-ventral-striatum-valence@@")
md("@@SUMMARY@@")
PYEOF
cat > $TMPDIR/w/dev.py <<'E'
import os,sys,pickle,re,io
sys.path.insert(0,"entries/direito-2021"); sys.path.insert(0,os.environ["TMPDIR"]+"/w")
import matplotlib; matplotlib.use("Agg")
import nfmt as N, matplotlib.pyplot as plt, time
W=os.environ["TMPDIR"]+"/w/"
N.load_all=lambda f,workers=4:[N.prepare(pickle.load(open(W+s+".pkl","rb"))) for s in N.SUBS]
from cells import C
n=[0]; cur=[""]
def show():
    n[0]+=1; plt.savefig(f"{W}fig_{n[0]:02d}.png",dpi=70,bbox_inches="tight"); plt.close("all")
plt.show=show; g={}
for k,t,s in C:
    if k!="code": continue
    print("\n#####",t,flush=True); t0=time.time(); exec(compile(s,str(t),"exec"),g); print(f"[{time.time()-t0:.0f}s, fig {n[0]}]")
E
cd $TMPDIR/w; time v/bin/python dev.py > dev.txt 2>dev.err; tail -5 dev.err; wc dev.txt; date -u
```

```
real	3m40.651s
user	6m19.272s
sys	0m42.559s
  687 10031 73995 dev.txt
Fri Jan  1 13:12:34 UTC 2027
Shell cwd was reset to
```

**Agent**

It ran end to end on the first pass. Reading the output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "^#####\|^\[" dev.txt | head -60; awk '/participants: 10/{f=1} f' dev.txt | sed '/^##### .*fig2/q' | cut -c1-260 | head -c 26000
```

```
2:##### []
5:[22s, fig 0]
7:##### []
8:[2s, fig 0]
10:##### ['sanity']
96:[0s, fig 0]
98:##### []
102:##### []
130:[1s, fig 2]
132:##### ['finding-sub06-truncated']
143:[10s, fig 3]
145:##### ['finding-no-masks-thresholds']
156:[0s, fig 3]
158:##### ['finding-condition-names']
164:[0s, fig 3]
166:##### ['finding-cues-only']
181:[0s, fig 3]
183:##### ['finding-sub01-protocol-name']
194:[2s, fig 3]
196:##### ['claim:fig2-target-identified']
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/^##### .*fig2/,/^##### .*fig5-response/p' dev.txt | cut -c1-330 | head -c 28000
```

```
##### ['claim:fig2-target-identified']
participants with voxels above t = 5 in BOTH hemispheres, for every reading of the map (smoothing, spikes, AR)
smoothed   spikes    AR(2)  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 38)
smoothed   spikes    no AR  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 57)
smoothed   no spikes AR(2)  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 22)
smoothed   no spikes no AR  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 57)
unsmoothed spikes    AR(2)  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 9)
unsmoothed spikes    no AR  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 21)
unsmoothed no spikes AR(2)  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 9)
unsmoothed no spikes no AR  (a) atlas outline 10 of 10 (fewest voxels 1); (b) lateral patch 10 of 10 (fewest 21)

peak of the unsmoothed map, without spikes or AR (the map used to place the target boxes)
    sub  L t          L MNI  R t         R MNI
sub-01 17.3  (-47, -76, 3) 10.6 (48, -51, -6)
sub-02 12.9  (-48, -69, 2) 12.4  (49, -65, 1)
sub-03 20.0  (-52, -64, 6) 19.7  (47, -55, 5)
sub-04 14.0 (-46, -70, 13) 11.8 (46, -59, 10)
sub-05 17.4  (-43, -69, 4) 12.2 (41, -70, -5)
sub-06 12.2  (-41, -70, 3) 11.9 (52, -65, -1)
sub-07 22.7  (-40, -68, 8) 18.2  (40, -65, 8)
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/^##### .*fig5-response/,/^##### .*fig7ab-putamen-active/p' dev.txt | cut -c1-420 | head -c 29000
```

```
##### ['claim:fig5-response-shape']
smoothed   t>5 voxels    spikes    AR(2) participants ['01', '07', '09', '10']  <- primary
   by participant: 2OMI peak 0.128% at 22 s, last four volumes 0.029, onset -0.167, holds False; 4OMI peak 0.128% at 10 s, last four volumes 0.084, onset -0.143, holds True
   blocks pooled: 2OMI peak 0.128% at 22 s, last four volumes 0.029, onset -0.167, holds False; 4OMI peak 0.128% at 10 s, last four volumes 0.084, onset -0.143, holds True
smoothed   t>5 voxels    spikes    no AR participants ['07', '09', '10']
   by participant: 2OMI peak 0.157% at 22 s, last four volumes 0.045, onset -0.201, holds False; 4OMI peak 0.150% at 10 s, last four volumes 0.095, onset -0.210, holds True
   blocks pooled: 2OMI peak 0.157% at 22 s, last four volumes 0.045, onset -0.201, holds False; 4OMI peak 0.150% at 10 s, last four volumes 0.095, onset -0.210, holds True
smoothed   t>5 voxels    no spikes AR(2) participants ['01', '07', '09', '10']
   by participant: 2OMI peak 0.128% at 22 s, last four volumes 0.029, onset -0.167, holds False; 4OMI peak 0.128% at 10 s, last four volumes 0.084, onset -0.143, holds True
   blocks pooled: 2OMI peak 0.128% at 22 s, last four volumes 0.029, onset -0.167, holds False; 4OMI peak 0.128% at 10 s, last four volumes 0.084, onset -0.143, holds True
smoothed   t>5 voxels    no spikes no AR participants ['07', '09', '10']
   by participant: 2OMI peak 0.157% at 22 s, last four volumes 0.045, onset -0.201, holds False; 4OMI peak 0.150% at 10 s, last four volumes 0.095, onset -0.210, holds True
   blocks pooled: 2OMI peak 0.157% at 22 s, last four volumes 0.045, onset -0.201, holds False; 4OMI peak 0.150% at 10 s, last four volumes 0.095, onset -0.210, holds True
smoothed   3,024 mm3 box spikes    AR(2) participants ['07', '09', '10']
   by participant: 2OMI peak 0.132% at 22 s, last four volumes 0.033, onset -0.178, holds False; 4OMI peak 0.129% at 10 s, last four volumes 0.047, onset -0.189, holds True
   blocks pooled: 2OMI
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/^##### .*fig7ab-putamen-active/,$p' dev.txt | cut -c1-420 | head -c 29500
```

```
##### ['claim:fig7ab-putamen-active']
clusters     by participant peak  left putamen 2OMI +0.171%, 4OMI +0.248%; right putamen 2OMI +0.162%, 4OMI +0.268%  above zero in both conditions: [np.True_, np.True_]
clusters     by participant mean  left putamen 2OMI +0.028%, 4OMI +0.076%; right putamen 2OMI +0.021%, 4OMI +0.074%  above zero in both conditions: [np.True_, np.True_]
clusters     pooled         peak  left putamen 2OMI +0.170%, 4OMI +0.245%; right putamen 2OMI +0.161%, 4OMI +0.268%  above zero in both conditions: [np.True_, np.True_]
clusters     pooled         mean  left putamen 2OMI +0.028%, 4OMI +0.079%; right putamen 2OMI +0.021%, 4OMI +0.077%  above zero in both conditions: [np.True_, np.True_]
8 mm spheres by participant peak  left putamen 2OMI +0.182%, 4OMI +0.235%; right putamen 2OMI +0.139%, 4OMI +0.237%  above zero in both conditions: [np.True_, np.True_]
8 mm spheres by participant mean  left putamen 2OMI +0.019%, 4OMI +0.061%; right putamen 2OMI +0.022%, 4OMI +0.072%  above zero in both conditions: [np.True_, np.True_]
8 mm spheres pooled         peak  left putamen 2OMI +0.181%, 4OMI +0.235%; right putamen 2OMI +0.137%, 4OMI +0.236%  above zero in both conditions: [np.True_, np.True_]
8 mm spheres pooled         mean  left putamen 2OMI +0.019%, 4OMI +0.064%; right putamen 2OMI +0.023%, 4OMI +0.074%  above zero in both conditions: [np.True_, np.True_]
both putamina in 8 of 8 readings
left putamen (sphere), mean over the block per participant: above zero in [6 8] of 10 (2OMI, 4OMI); t against zero [0.82 3.44] p [0.434 0.007]
right putamen (sphere), mean over the block per participant: above zero in [8 9] of 10 (2OMI, 4OMI); t against zero [0.84 3.12] p [0.423 0.012]
[0s, fig 14]

##### ['claim:fig7ab-putamen-4omi-greater']
clusters     by participant peak  4OMI minus 2OMI: left putamen +0.076%; right putamen +0.107%
clusters     by participant mean  4OMI minus 2OMI: left putamen +0.049%; right putamen +0.053%
clusters     pooled         peak  4OMI min
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/direito-2021 && python3 - <<'E'
import os
s=open("nfmt.py").read()
s=s.replace('''def _job(a):
    r = process(*a)
    r["t1"] = r["t1"].astype(np.int16)
    return r
''','''def derive(r):
    """The slow voxelwise fits of one participant: target region, localizer maps under every reading
    (smoothing, spikes, AR), and first-level betas under every reading (spikes, AR)."""
    from itertools import product
    prepare(r)
    r["loc_maps"] = {k: loc_map(r, *k) for k in product((True, False), repeat=3)}
    r["beta"] = {k: first_level(r, *k) for k in product((True, False), repeat=2)}
    r.pop("t1"), r.pop("t1aff")
    return r


def _job(a):
    return derive(process(*a))
''')
s=s.replace('''        return [prepare(r) for r in ex.map(_job, [(s, files) for s in SUBS])]''','''        return list(ex.map(_job, [(s, files) for s in SUBS]))''').replace('in parallel processes, with the target region added."""','in parallel processes, with derive() added."""')
s=s.replace('''    B = np.stack([first_level(r, spikes, ar) for r in R])''','''    B = np.stack([r["beta"][spikes, ar] for r in R])''')
open("nfmt.py","w").write(s)
p=os.environ["TMPDIR"]+"/w/cells.py"; c=open(p).read()
c=c.replace("t = N.loc_map(r, sm, sp, ar)","t = r[\"loc_maps\"][sm, sp, ar]")
c=c.replace("return [abs(m - w) <= tol for","return [bool(abs(m - w) <= tol) for")
c=c.replace("F[near8[i] & covered].max(initial=np.nan)","F[near8[i] & covered].max()")
c=c.replace("ok = [min(x) > 0 for x in v.values()]","ok = [bool(min(x) > 0) for x in v.values()]").replace("ok = [max(x) < 0 for x in v.values()]","ok = [bool(max(x) < 0) for x in v.values()]")
c=c.replace("sum(hi), sum(s)\n","int(sum(hi)), int(sum(s))\n")
c=c.replace("{ids[i]: (x[0].round(2).item(), x[1].round(2).item()) for i, x in zip(SUCC, ind)}","{ids[i]: (round(float(x[0]), 2), round(float(x[1]), 2)) for i, x in zip(SUCC, ind)}")
c=c.replace("""2OMI {peaks[k, p][0]:.3f}%, 4OMI {peaks[k, p][1]:.3f}%, 4OMI higher {peaks[k, p][1] > peaks[k, p][0]}\"""","""2OMI {peaks[k, p][0]:.3f}%, 4OMI {peaks[k, p][1]:.3f}%, difference {peaks[k, p][1] - peaks[k, p][0]:+.4f}\"""")
open(p,"w").write(c)
d=os.environ["TMPDIR"]+"/w/dev.py"; x=open(d).read()
x=x.replace('N.load_all=lambda f,workers=4:[N.prepare(pickle.load(open(W+s+".pkl","rb"))) for s in N.SUBS]','''def one(s):
    return N.derive(pickle.load(open(W+s+".pkl","rb")))
def la(f,workers=4):
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(4) as e: return list(e.map(one,N.SUBS))
N.load_all=la''')
open(d,"w").write(x)
E
cd $TMPDIR/w; time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 v/bin/python dev.py > dev.txt 2>dev.err; tail -3 dev.err; grep -n "^\[" dev.txt | tr '\n' ' '; grep -A17 "claim:fig5-peak" dev.txt | cut -c1-220; grep -A17 "^primary map" dev.txt; date -u
v/bin/python - <<'E'
from PIL import Image
import glob
fs=sorted(glob.glob("fig_*.png")); 
for n,(a,b) in enumerate(((0,7),(7,14),(14,20))):
    im=[Image.open(f).convert("RGB") for f in fs[a:b]]; W=1500; cols=2
    rows=[im[i:i+2] for i in range(0,len(im),2)]; H=sum(max(x.height for x in r) for r in rows); o=Image.new("RGB",(W,H+20),"white"); y=0
    for r in rows:
        x=0
        for i in r: o.paste(i,(x,y)); x+=i.width+20
        y+=max(i.height for i in r)
    o.save(f"sheet{n}.png")
E
```

```
real	2m24.427s
user	2m44.446s
sys	0m47.289s
5:[31s, fig 0] 8:[2s, fig 0] 96:[0s, fig 0] 130:[1s, fig 2] 143:[10s, fig 3] 156:[0s, fig 3] 164:[1s, fig 3] 181:[0s, fig 3] 194:[2s, fig 3] 219:[35s, fig 4] 247:[0s, fig 5] 273:[0s, fig 6] 295:[0s, fig 7] 342:[0s, fig 8] 395:[0s, fig 9] 417:[0s, fig 10] 427:[0s, fig 11] 461:[29s, fig 12] 486:[15s, fig 13] 504:[2s, fig 13] 518:[0s, fig 14] 534:[0s, fig 15] 563:[0s, fig 16] 577:[0s, fig 17] 598:[0s, fig 18] 662:[6s, fig 19] 687:[3s, fig 20] ##### ['claim:fig5-peak-4omi-higher']
smoothed   t>5 voxels    spikes    AR(2) by participant 2OMI 0.128%, 4OMI 0.128%, difference +0.0006; pooled 2OMI 0.128%, 4OMI 0.128%, difference +0.0006  <- primary
smoothed   t>5 voxels    spikes    no AR by participant 2OMI 0.157%, 4OMI 0.150%, difference -0.0067; pooled 2OMI 0.157%, 4OMI 0.150%, difference -0.0067
smoothed   t>5 voxels    no spikes AR(2) by participant 2OMI 0.128%, 4OMI 0.128%, difference +0.0006; pooled 2OMI 0.128%, 4OMI 0.128%, difference +0.0006
smoothed   t>5 voxels    no spikes no AR by participant 2OMI 0.157%, 4OMI 0.150%, difference -0.0067; pooled 2OMI 0.157%, 4OMI 0.150%, difference -0.0067
smoothed   3,024 mm3 box spikes    AR(2) by participant 2OMI 0.132%, 4OMI 0.129%, difference -0.0037; pooled 2OMI 0.132%, 4OMI 0.129%, difference -0.0037
smoothed   3,024 mm3 box spikes    no AR by participant 2OMI 0.132%, 4OMI 0.129%, difference -0.0037; pooled 2OMI 0.132%, 4OMI 0.129%, difference -0.0037
smoothed   3,024 mm3 box no spikes AR(2) by participant 2OMI 0.132%, 4OMI 0.129%, difference -0.0037; pooled 2OMI 0.132%, 4OMI 0.129%, difference -0.0037
smoothed   3,024 mm3 box no spikes no AR by participant 2OMI 0.132%, 4OMI 0.129%, difference -0.0037; pooled 2OMI 0.132%, 4OMI 0.129%, difference -0.0037
unsmoothed t>5 voxels    spikes    AR(2) by participant 2OMI 0.198%, 4OMI 0.265%, difference +0.0663; pooled 2OMI 0.198%, 4OMI 0.265%, difference +0.0663
unsmoothed t>5 voxels    spikes    no AR by participant 2OMI 0.273%, 4OMI 0.
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

The plots agree with the numbers. Three small layout fixes, then the prose: header, conclusions and summary, and the notebook build.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/texts.py <<'PYEOF'
T = {}
T["HEADER"] = """
# Reproducing Direito et al. (2021) from OpenNeuro ds004142

**Paper.** Direito et al. (2021), "Directly Exploring the Neural Correlates of Feedback-Related Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback", *Frontiers in Human Neuroscience*, [doi:10.3389/fnhum.2020.578119](https://doi.org/10.3389/fnhum.2020.578119). The claims file was written from the full text served by PubMed Central (PMC7893090). The paper links no code.

**Dataset.** openneuro:ds004142/1.0.1, doi:10.18112/openneuro.ds004142.v1.0.1. The paper cites no version, so this is the most recent one. Version 1.0.0 differs only in `CHANGES`, `dataset_description.json` and the two task sidecars; all images and event files are the same. The checksum of every file used is printed by the data check. Files are streamed from the addresses pinned to the snapshot, and nothing is written to disk.

**How it is done.** The paper used Turbo-BrainVoyager and BrainVoyager, which cannot run here. `nfmt.py` repeats the steps of the Methods: slice timing, motion correction to the first volume of the session, removal of a linear trend and 2 Fourier cycles, 8 mm smoothing, and one GLM per run with six motion parameters. Brains are aligned to MNI152 with a 12-parameter affine (ANTs) in place of the Talairach transform, and Table 1's coordinates are moved to MNI (Lancaster et al. 2007). The target regions the authors drew by hand are not in the dataset, so they are rebuilt.

**Open method details.** Where the paper leaves a detail open, every reading named in the claims file is run. The one marked *primary* is used when readings disagree:

| Detail | Primary reading | Why |
|---|---|---|
| Smoothing of the target region's data | smoothed | Methods, Data Processing describes one offline pipeline for all functional data |
| Region | voxels with t > 5 in a box at the localizer peak | Methods, Neurofeedback Target Delineation: a box over the cluster "defined according to t-statistic > 5" |
| Spike predictors | framewise displacement above 0.5 mm | Methods, Statistical Analysis includes spike predictors but not their rule; this is a common one |
| Serial correlation | AR(2) | the paper is silent; AR(2) is BrainVoyager's default since QX 2.4 (its [User's Guide](https://www.brainvoyager.com/bv/doc/UsersGuide/StatisticalAnalysis/TheGeneralLinearModel.html)) |
| Side of the modulation test | one-sided | the contrast is written "4OMI + 2OMI > SI" |

Conditions: SS static dot, 2OMS and 4OMS seen motion in two and four directions, SI static imagery, 2OMI and 4OMI imagery of motion in two and four directions. NF1 and NF2 are the two runs with feedback.

| Claim | Tested | Outcome |
|---|---|---|
@@TABLE@@
"""
T["CHECK"] = """
**What was checked.** The participants' number, sex and ages match the paper, including the SD of 5.25. Every run has the blocks the paper describes, and cues fall at 10 and 18 s of the blocks, as in the Methods. No image file is deposited twice. In all ten participants the auditory cortex responds more to the cue times in both feedback runs than in either control run, so the runs are in the stated order and share the clock of the cue logs. The logged valence follows the target region's signal in its own run better than the log of the other run does in 18 of 20 runs. This supports the pairing of logs and scans, but for sub-02 (NF2), sub-06 (NF1) and sub-10 the correlation is near zero or negative, so for these it is not shown by this second check alone.

**Limits of the data.** The functional volumes do not cover the top of the head, and the covered part shared by all ten ends at z = 54 mm. sub-04 moves by up to 18 mm. sub-06's runs are cut short (next section): its complete volumes are used, and its last blocks are missing. It has no positive cue in a motion-imagery block within the recorded part, so comparisons of valence rest on nine participants.
"""
T["FINDINGS"] = """
**What these show.**

- All five functional files of sub-06 are cut off. The compressed stream has no end, and holds about 191 to 193 volumes of the 275 (200 in the localizer) that the header states. The checksums match the archive's, so the files were deposited this way, in both versions.
- The target regions, the thresholds and any derived data are absent. The regions were drawn by hand, so the analysis of the target region cannot be repeated exactly.
- No file describes the event labels. `two_directions` stands for the condition the paper calls **four** directions (two axes of motion), and `vertical` for its two directions. Read literally, the labels swap the paper's two conditions. Training and transfer use these names, and the feedback runs use `CrossMoving` and `VerticalMoving`.
- The event files of the feedback runs list only the cues, not the blocks. Blocks can be rebuilt from the cues' names and times.
- The sidecar of sub-01's NF1 names the protocol `MTRun1`, and that of NF2 `MTRun2`; all others have `MTRun2` and `MTRun3`. The checks above show that both are feedback runs paired with their own logs, so this is only a name.
"""
R = {}
R["fig2-target-identified"] = ("reproduced", """
**Result: reproduced.** All ten participants have voxels above t = 5 in both hemispheres, inside the atlas outline of V5 and in the lateral occipito-temporal patch, under all eight readings of the map. Peaks range from t = 10.6 to 22.7. The atlas test is met narrowly in some: the smallest count inside the outline is one voxel, because the peak lies at the outline's edge.""")
R["text-threshold-tau"] = ("not_reproduced", """
**Result: not reproduced.** None of the 16 readings gives all three values. With the first reading (motion correction only, voxels above t = 5, mean of all SS, blocks as timed) the mean is 0.43 (paper 0.52) and the highest 0.72 (paper 0.74), both in range, but the lowest is 0.15 against 0.34. The lowest value is too low in every reading, and for every box size tried. With smoothed data or the smaller box the mean is too low as well in all but none of the readings. The authors' own regions and thresholds are not in the dataset, so the difference may come from the rebuilt region.""")
R["text-target-no-condition-difference"] = ("reproduced", """
**Result: reproduced.** The three-level test finds no difference: F(2,18) = 0.465, p = 0.636 in the primary reading (paper 0.527, 0.599), and p is at least 0.189 in all 20 readings. The effects are small: -0.020% for 2OMI and +0.022% for 4OMI against SI. 2OMI against 4OMI alone is not significant either (p at least 0.093).""")
R["fig4-success-declines"] = ("partially_reproduced", """
**Result: partially reproduced.** The group mean falls from training through NF1 to NF2 and then rises a little in the transfer run (primary: 1.24, 0.85, -0.21, 0.10), so it does not fall at every step in any of the 16 readings. The transfer mean is below the training mean in all 16. No slope over runs is significant (lowest p = 0.12); the paper reports no test and calls it a trend.""")
R["text-four-of-ten-modulate"] = ("reproduced", """
**Result: reproduced, on an assumption.** In the primary reading, with both runs in one GLM and a one-sided test, 4 participants modulate the region (01, 07, 09, 10). The count depends on choices the paper does not state: 18 of 32 combinations of smoothing, region, spikes, serial correlation and side give exactly 4 for some way of combining the runs, and the others give 2, 3, 5 or 6. In the primary reading a two-sided test gives 3, because sub-01 is at t = 1.7. Three participants (07, 09, 10) are significant in every reading.""")
R["fig5-response-shape"] = ("partially_reproduced", """
**Result: partially reproduced.** For 4OMI the response rises, peaks at 10 s and falls to a lower plateau in all 32 readings. For 2OMI it does not in any: there is a small early peak near 8 s, but the highest value comes at the end of the block (20 or 22 s).""")
R["fig5-peak-4omi-higher"] = ("reproduced", """
**Result: reproduced, on an assumption, and weakly.** In the primary reading the two peaks are almost tied (4OMI higher by 0.0006%), and 4OMI is higher in 2 of 4 participants. The other smoothed readings, apart from the one that selects the same participants without spike predictors, put 2OMI higher by up to 0.007%. With unsmoothed data 4OMI is higher in all 16 readings, by 0.024 to 0.066%, which breaks the near tie in favor of the claim. The 2OMI maximum is the late rise at the end of the block; up to 14 s, 4OMI reaches 0.128% and 2OMI 0.040%.""")
R["fig6-threshold-unrelated-to-success"] = ("reproduced", """
**Result: reproduced, on an assumption.** In the primary reading neither correlation is significant: r = -0.215 (p = 0.55) in NF1 and -0.592 (p = 0.07) in NF2. The paper has 0.032 and 0.229. The absence is not firm: with ten participants only |r| above 0.63 is significant, and the NF2 correlation is negative and passes p = 0.05 in 3 of the 128 combinations of readings. The thresholds are rebuilt here and do not match the paper's (text-threshold-tau).""")
R["table1-condition-clusters"] = ("partially_reproduced", """
**Result: partially reproduced, on an assumption.** The map has many surviving clusters, and 11 of the 15 positions of Table 1 lie within 8 mm of one (rule a; 8 to 12 over the eight readings of the map). By the named atlas region (rule b) 13 are found, which would count as reproduced. Rule (a) is adopted because it uses the positions the paper prints, and because large clusters overlap a broad region easily. Not found under rule (a) are the two middle frontal positions, left precuneus and left middle temporal. The middle frontal ones can hardly be tested: 2 and 0 voxels near them are covered in all ten participants. As a reference, 47% of all covered positions are within 8 mm of a cluster, so about 7 of 15 would be expected by chance. Without sub-06 the count is also 11.""")
R["fig3-reward-salience-clusters"] = ("reproduced", """
**Result: reproduced, on an assumption.** All five clusters are found in the primary map under rule (a), the rule adopted for Table 1: peak F within 8 mm is 13.1 (left ventral striatum), 10.5 (left putamen), 12.5 (right thalamus/putamen), 14.4 (left IFG/insula) and 61.6 (right precentral), against a threshold of 6.9. Under rule (b) the left striatal cluster is missed, as it lies at the midline beside the atlas outline, which would make the outcome partial. The two insular entries belong to one large cluster here, which spans both hemispheres and reaches the inferior frontal gyrus or anterior insula on each side.""")
R["fig7ab-putamen-active"] = ("reproduced", """
**Result: reproduced.** Both putamina are above the SI mean in both conditions in all 8 readings. Peaks are 0.14 to 0.27%. Averaged over the block the increase is small for 2OMI (0.02 to 0.03%, not different from zero over participants, p = 0.43 and 0.42) and clearer for 4OMI (0.06 to 0.08%, p = 0.007 and 0.012).""")
R["fig7ab-putamen-4omi-greater"] = ("reproduced", """
**Result: reproduced.** 4OMI exceeds 2OMI in both putamina in all 8 readings, by 0.04 to 0.11%. In the clusters the difference is also consistent over participants (8 to 10 of 10; paired t-tests p = 0.003 to 0.010). The clusters were selected by a test of differences between the conditions, so these p-values are optimistic; the sphere readings do not depend on that selection.""")
R["fig7cd-insula-4omi-greater"] = ("partially_reproduced", """
**Result: partially reproduced, on an assumption.** Both insular regions are active in both conditions, and 4OMI exceeds 2OMI on both sides, in all 16 readings of the two measures. The effect is not weaker than in the putamen in 12 of them, including all with the clusters found here (0.054 against 0.051% for the block mean), which are the regions the paper describes. Only with spheres on the left and the frontal and insular part on the right is it smaller, as the paper says (4 readings). The differences between insula and putamen are small, at most 0.017%.""")
R["fig7ef-dmn-deactivation"] = ("reproduced", """
**Result: reproduced.** Both regions are below the SI mean in both conditions in all 8 readings. The block mean is -0.13 to -0.19% in the right posterior cingulate and -0.04 to -0.07% in the left middle temporal gyrus. The second is weak: over participants it differs from zero for 2OMI (p = 0.049) and not for 4OMI (p = 0.22). No cluster was found near the middle temporal position, so its region is the sphere in every reading.""")
R["fig8-positive-stronger"] = ("reproduced", """
**Result: reproduced.** The response to positive cues exceeds that to negative cues in all four regions in all 16 readings, from 77 positive and 242 negative cues. sub-06 has no positive cue in its recorded volumes, so positive curves come from nine participants. Part of the difference is present before the cue, which is expected, as the valence was chosen from the signal of the preceding seconds: the cue is not assigned at random, and this comparison cannot separate a response to the cue from the activity that caused it.""")
R["fig9-valence-betas"] = ("partially_reproduced", """
**Result: partially reproduced, on an assumption.** With cues in motion-imagery blocks, the positive beta is higher in all six regions in all readings. In the clusters the paired difference is significant in 5 of 6, and not in the right posterior cingulate (p = 0.153). With all cues, static blocks included, there is no consistent difference, and the claim would not be reproduced. Cues in motion-imagery blocks are adopted because the panels of Figure 8, which Figure 9 complements, are labelled so. The result rests on nine participants. A fixed-effects test over all runs reaches significance in all six regions in some readings (two with AR(2), and the cluster reading without it).""")
R["text-ventral-striatum-valence"] = ("reproduced", """
**Result: reproduced, on an assumption.** In the left ventral striatum the response to positive cues is higher in all 8 readings, and with cues in motion-imagery blocks the betas differ (cluster 0.17 against -0.41%, paired p = 0.023; sphere p = 0.038; n = 9). The significance needs the AR(2) correction and the motion-imagery cues: over the 16 paired readings with those cues it holds in 8, and with all cues in none. As for the other regions, the difference starts before the cue: the curve for negative cues is lowest 2 s before it.""")
T["REGIONS"] = """
## Regions of the network analyses

Two readings of each region: the surviving cluster nearest to its Table 1 position, and the covered voxels within 8 mm of that position. The left and right insular clusters are one and the same cluster here, so a third reading takes the right side's part in the inferior frontal gyrus and anterior insula.
"""
BLOCKED = {
 "text-target-volume": "the regions drawn by the authors are not in the dataset",
 "text-worse-than-previous-study": "the t-values of Sousa et al. (2016) are not public",
 "text-debriefing-distracting": "the debriefing reports are not in the dataset"}
T["SUMMARY"] = """
## Summary

| Claim | Outcome |
|---|---|
@@SUMTABLE@@

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Blocked.** The volume of the hand-drawn regions can only be tested on those regions, which are not in the dataset. The comparison with Sousa et al. (2016) needs that study's t-values: its article prints none and states that its data cannot be made public. The debriefing reports are not in the dataset.

**Differences from the paper's method.** The BrainVoyager pipeline is rebuilt in Python and ANTs, with an affine alignment to MNI in place of the Talairach transform. The target regions are rebuilt around the localizer's peak. About 30% of sub-06's imagery runs is missing. Details the paper leaves open were run in every reading, and outcomes that depend on one are marked as resting on an assumption.

**About the dataset.** sub-06's five functional files are truncated. The target regions and thresholds are missing. The condition labels are not described, and `two_directions` means the paper's four directions. The feedback runs' event files list cues but not blocks. One protocol name of sub-01 is repeated.
"""
PYEOF
cat > $TMPDIR/w/build.py <<'E'
import os,sys,yaml,nbformat as nf,re
W=os.environ["TMPDIR"]+"/w/"; sys.path.insert(0,W)
from cells import C; from texts import T,R,BLOCKED
ROOT=""
cl=yaml.safe_load(open(ROOT+"claims/direito-2021.yaml"))["claims"]; S={c["id"]:c for c in cl}
L={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
ass={k for k,v in R.items() if "on an assumption" in v[1]}
out=lambda i: f"Blocked: {BLOCKED[i]}" if i in BLOCKED else L[R[i][0]]+(" (assumption)" if i in ass else "")
T["HEADER"]=T["HEADER"].replace("@@TABLE@@","\n".join(f"| {c['id']} | {'no' if c['id'] in BLOCKED else 'yes'} | {out(c['id'])} |" for c in cl))
T["SUMMARY"]=T["SUMMARY"].replace("@@SUMTABLE@@","\n".join(f"| {c['statement'].strip()} | {out(c['id'])} |" for c in cl))
nb=nf.v4.new_notebook(); n=0
for k,t,s in C:
    if k=="md":
        m=re.fullmatch(r"@@(?:(Q|R):)?([\w-]+)@@",s)
        if m and m[1]=="Q": c=S[m[2]]; s=f"## {m[2]}\n\n> {c['statement'].strip()}\n\n{c['source']}."
        elif m and m[1]=="R": s=R[m[2]][1].strip()
        elif m: s=T[m[2]].strip()
        cell=nf.v4.new_markdown_cell(s)
    else: cell=nf.v4.new_code_cell(s); cell.metadata["tags"]=t
    n+=1; cell["id"]=f"c{n:03d}"; nb.cells.append(cell)
nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
nf.write(nb,ROOT+"entries/direito-2021/reproduce_direito_2021.ipynb")
json_={k:(v[0],k in ass) for k,v in R.items()}; print(json_, set(S)-set(R)-set(BLOCKED))
E
cd $TMPDIR/w; python3 - <<'E'
p="cells.py"; c=open(p).read()
c=c.replace("fig, ax = plt.subplots(2, 5, figsize=(9, 4.6))","fig, ax = plt.subplots(2, 5, figsize=(9, 5.4))")
c=c.replace('ax.text(9.6, 1.9, "p = 0.05", ha="right", color="#666666")','ax.text(4.5, 1.85, "p = 0.05", ha="center", color="#666666")')
c=c.replace("fig, ax = plt.subplots(1, 6, figsize=(11, 2.9)); vol","fig, ax = plt.subplots(2, 3, figsize=(8, 6.2)); vol").replace("for s, z in zip(ax, zs):","for s, z in zip(ax.ravel(), zs):")
c=c.replace('linewidths=1, linestyles="-" if "Putamen" in w else ":")','linewidths=1 if "Putamen" in w else 1.8, linestyles="-" if "Putamen" in w else ":")')
open(p,"w").write(c)
t=open("texts.py").read()
t=t.replace("With smoothed data or the smaller box the mean is too low as well in all but none of the readings.","With smoothed data, or with the smaller box, the mean is below its range as well.")
open("texts.py","w").write(t)
E
cd ~/work/encore-registry/encore-registry
cat > entries/direito-2021/requirements.in <<'E'
antspyx
atlasreader
matplotlib
nibabel
numpy
pandas
scipy
E
cat > entries/direito-2021/entry.yaml <<'E'
schema_version: 1
name: direito-2021
type: reproduction
title: Neurofeedback of hMT+/V5 with reward feedback (Direito et al. 2021)
description: Tests the findings of Direito and colleagues (2021) on OpenNeuro ds004142, which holds the
  localizer and four imagery runs of ten participants in a real-time fMRI neurofeedback study of
  hMT+/V5. It rebuilds the target region, measures its modulation in each run, maps the whole-brain
  differences between imagery conditions, and compares the responses of reward and salience regions to
  positive and negative feedback.
license: Apache-2.0
notebooks:
- path: reproduce_direito_2021.ipynb
  title: Reproducing Direito et al. (2021) from OpenNeuro ds004142
  runtime_minutes: 15
helpers:
- nfmt.py
related:
- id: openneuro:ds004142/1.0.1
  relation: uses_data
- id: doi:10.3389/fnhum.2020.578119
  relation: reproduces
E
python3 $TMPDIR/w/build.py && python3 tools/entry.py lock entries/direito-2021 && python3 tools/entry.py check entries/direito-2021; cat entries/direito-2021/entry.yaml | grep python; grep -E "^(antspyx|atlasreader|numpy|scipy|nilearn)==" entries/direito-2021/requirements.lock.txt
```

```
{'fig2-target-identified': ('reproduced', False), 'text-threshold-tau': ('not_reproduced', False), 'text-target-no-condition-difference': ('reproduced', False), 'fig4-success-declines': ('partially_reproduced', False), 'text-four-of-ten-modulate': ('reproduced', True), 'fig5-response-shape': ('partially_reproduced', False), 'fig5-peak-4omi-higher': ('reproduced', True), 'fig6-threshold-unrelated-to-success': ('reproduced', True), 'table1-condition-clusters': ('partially_reproduced', True), 'fig3-reward-salience-clusters': ('reproduced', True), 'fig7ab-putamen-active': ('reproduced', False), 'fig7ab-putamen-4omi-greater': ('reproduced', False), 'fig7cd-insula-4omi-greater': ('partially_reproduced', True), 'fig7ef-dmn-deactivation': ('reproduced', False), 'fig8-positive-stronger': ('reproduced', False), 'fig9-valence-betas': ('partially_reproduced', True), 'text-ventral-striatum-valence': ('reproduced', True)} set()
wrote direito-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
python: "3.13"
antspyx==0.6.3 \
atlasreader==0.3.2 \
nilearn==0.14.1 \
numpy==2.3.5 \
scipy==1.15.3 \
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="cells.py"; c=open(p).read()
a='''print("positive higher in all four regions in", sum(x == 4 for x in res), "of", len(res), "readings")
'''
assert a in c
c=c.replace(a,a+'''print("before the cue (mean of -4 and -2 s, by participant, clusters), positive/negative:", "; ".join(f"{LONG[n]} " + "/".join(f"{N.average(CC[pick('clusters, right insula part', n)][s], False)[:2].mean():+.3f}" for s in (1, -1)) for n in four))
''')
a='''print("(b) betas"); V = {}'''
assert a in c
c=c.replace(a,'''for s, l in ((1, "positive"), (-1, "negative")): print(f"   cluster, by participant, {l} cues, -4 to 16 s:", N.average(CC["Lnac", "cluster"][s], False).round(2).tolist())
print("(b) betas"); V, W2 = {}, {}''')
c=c.replace('''    for test, p in (("paired t", t[3]), ("fixed effects", t[5])): V''','''    if act_: W2.setdefault("AR(2)" if ar else "no AR", []).append(bool(t[3] < .05))
    for test, p in (("paired t", t[3]), ("fixed effects", t[5])): V''')
a='''for k, v in V.items(): print("motion-imagery cues" if'''
assert a in c
c=c.replace(a,'''print("paired t-test significant, motion-imagery cues:", {k: f"{sum(v)} of {len(v)}" for k, v in W2.items()})
'''+a)
open(p,"w").write(c)
t=open("texts.py").read()
t=t.replace("The other smoothed readings, apart from the one that selects the same participants without spike predictors, put 2OMI higher by up to 0.007%.","The smoothed readings disagree: 4 of 16 give this near tie, and 12 put 2OMI higher, by up to 0.007%.")
t=t.replace("Three participants (07, 09, 10) are significant in every reading.","Participants 07, 09 and 10 pass both tests in the primary reading.")
t=t.replace("For 2OMI it does not in any: there is a small early peak near 8 s, but the highest value comes at the end of the block (20 or 22 s).","For 2OMI it does not in any: the highest value comes at the end of the block (20 or 22 s).")
open("texts.py","w").write(t)
E
cd ~/work/encore-registry/encore-registry; python3 $TMPDIR/w/build.py >/dev/null; date -u; time python3 tools/entry.py all entries/direito-2021 2>&1 | tail -15; ls -la executed/direito-2021; date -u
```

```
Fri Jan  1 13:17:22 UTC 2027
Installed kernelspec registry-direito-2021 in executed/direito-2021/.venv/share/jupyter/kernels/registry-direito-2021
0 error(s)
pass  reproduce_direito_2021.ipynb  (690 s)

real	11m51.014s
user	32m54.601s
sys	1m14.229s
total 1896
drwxr-xr-x 3 runner runner    4096 Jan  1 13:29 .
drwxr-xr-x 3 runner runner    4096 Jan  1 13:17 ..
-rw-r--r-- 1 runner runner     318 Jan  1 13:29 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 13:17 .venv
-rw-r--r-- 1 runner runner 1920974 Jan  1 13:29 reproduce_direito_2021.ipynb
-rw-r--r-- 1 runner runner     172 Jan  1 13:29 result.json
Fri Jan  1 13:29:13 UTC 2027
```

**Agent**

The clean run passed in 11.5 minutes. Now I'll compare its text output to my development run, and extract the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w; rm -rf ex; mkdir ex; v/bin/python - <<'E'
import json,base64,re,os
nb=json.load(open("executed/direito-2021/reproduce_direito_2021.ipynb"))
o=open("exec.txt","w"); k=0
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    t=c["metadata"].get("tags",[]); o.write(f"##### {t}\n")
    for x in c["outputs"]:
        if x["output_type"]=="stream": o.write(f"{'STDERR ' if x['name']=='stderr' else ''}"+"".join(x["text"])+"\n")
        elif "image/png" in x.get("data",{}): k+=1; open(f"ex/f{k:02d}.png","wb").write(base64.b64decode(x["data"]["image/png"]))
o.close(); print(k,"figures")
E
grep -n STDERR exec.txt | head; grep -v "^\[\|^$" dev.txt | sed 's/, \[[0-9]*s, fig.*//' > a; grep -v "^$" exec.txt > b; diff a b | grep "^[<>]" | cut -c1-230 | head -70
```

```
20 figures
94:STDERR /tmp/claude-1001/ipykernel_37/3187366514.py:28: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.
< ten participants streamed and preprocessed in 0.5 min
> ten participants streamed and preprocessed in 9.5 min
< median image intensity near hMT+/V5, scanner units: [892 668 819 830 923 898 819 757 784 777]
> median image intensity near hMT+/V5, scanner units: [891 667 818 827 923 897 820 757 783 776]
> STDERR /tmp/claude-1001/ipykernel_37/3187366514.py:28: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.
>   act.groupby(["sub", "v"]).size().unstack(fill_value=0).join(act[act.inside].groupby(["sub", "v"]).size().unstack(fill_value=0), rsuffix="_recorded").fillna(0).astype(int).to_string())
< sub-01 [0.99 0.93 0.92]; sub-02 [0.96 0.95 0.93]; sub-03 [0.98 0.96 0.95]; sub-04 [0.97 0.94 0.93]; sub-05 [0.96 0.95 0.91]; sub-06 [0.94 0.9  0.84]; sub-07 [0.98 0.94 0.92]; sub-08 [0.99 0.98 0.93]; sub-09 [0.99 0.97 0.96]; sub
> sub-01 [0.99 0.93 0.92]; sub-02 [0.96 0.95 0.92]; sub-03 [0.98 0.96 0.95]; sub-04 [0.97 0.95 0.93]; sub-05 [0.96 0.95 0.91]; sub-06 [0.94 0.9  0.84]; sub-07 [0.98 0.94 0.92]; sub-08 [0.99 0.97 0.93]; sub-09 [0.99 0.97 0.96]; sub
< 01       1.8   5.3   5.2       1.2
< 02       3.5   6.1   4.9       4.8
< 03      -0.6  14.4  11.1       0.2
< 04      -0.4   3.3   1.6      -0.1
< 05       3.0   5.8   5.4       2.6
< 06       0.6   5.4   4.4       2.1
> 01       1.8   5.6   5.4       1.3
> 02       3.6   6.1   5.0       4.8
> 03      -0.7  14.2  11.1       0.2
> 04      -0.3   3.6   1.7      -0.1
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
from PIL import Image
import glob
fs=sorted(glob.glob("ex/f*.png")); print(len(fs))
for n,(a,b) in enumerate(((0,7),(7,14),(14,21))):
    im=[Image.open(f).convert("RGB") for f in fs[a:b]]; im=[i.resize((int(i.width*.85),int(i.height*.85))) for i in im]
    rows=[im[i:i+2] for i in range(0,len(im),2)]; H=sum(max(x.height for x in r) for r in rows); o=Image.new("RGB",(1700,H),"white"); y=0
    for r in rows:
        x=0
        for i in r: o.paste(i,(x,y)); x+=i.width+10
        y+=max(i.height for i in r)
    o.save(f"ex/s{n}.png")
E
```

```
20
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=~/work/encore-registry/encore-registry/executed/direito-2021/.venv/bin/python
cat > det.py <<'E'
import os,sys
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N, numpy as np, scipy, hashlib
F=N.list_files(); s="sub-01"; h=lambda a: hashlib.md5(np.ascontiguousarray(a).tobytes()).hexdigest()[:8]
t,ta=N.read_nifti(F[f"{s}/ses-01/anat/{s}_ses-01_run-01_T1w.nii.gz"]["url"]); d,a=N.read_nifti(F[N.stem(s,"loc")+"_bold.nii.gz"]["url"]); d=d[...,:30]
d=N.slice_time(d,N.read_sidecar(F,s,"loc")["SliceTiming"]); m=N.Motion(d[...,0],a); o,p,_=N.realign(m,d,a); mean=o.mean(-1)
M,Mt,_=N.register(t,ta,mean,a)
print(sys.argv[1],"scipy",scipy.__version__,"st",h(d),"moco",h(p),p[-1].round(6),"mean",h(mean),"M",M[:3,3].round(4),"Mt",Mt[:3,3].round(4))
E
(v/bin/python det.py devA)& (v/bin/python det.py devB)& ($E det.py entA)& ($E det.py entB)& wait
diff a b | grep "^[<>]" | cut -c1-200 | sed -n '71,400p' | grep -E "primary|falls|count|r NF1|found|slope.*primary|sided|holds, of|higher in|per part" | head -60
```

```
devA scipy 1.15.3 st 7c86c4dc moco d2345a91 [-0.019092 -0.035949 -0.161874  0.001763  0.000882  0.000434] mean 4301db42 M [-2.2207 10.7785  6.3899] Mt [-2.5735 12.0047  2.0253]
devB scipy 1.15.3 st 7c86c4dc moco d2345a91 [-0.019092 -0.035949 -0.161874  0.001763  0.000882  0.000434] mean 4301db42 M [-2.8895 11.0051  6.509 ] Mt [-2.8029 12.285   1.7618]
entB scipy 1.15.3 st 7c86c4dc moco d2345a91 [-0.019092 -0.035949 -0.161874  0.001763  0.000882  0.000434] mean 4301db42 M [-2.858  11.0413  6.3559] Mt [-2.8133 12.2848  1.792 ]
entA scipy 1.15.3 st 7c86c4dc moco d2345a91 [-0.019092 -0.035949 -0.161874  0.001763  0.000882  0.000434] mean 4301db42 M [-2.6611 10.8751  6.5308] Mt [-2.6781 12.2221  2.0804]
< per participant, first reading: {'01': 0.72, '02': 0.37, '03': 0.39, '04': 0.44, '05': 0.38, '06': 0.48, '07': 0.26, '08': 0.64, '09': 0.42, '10': 0.15}
> per participant, first reading: {'01': 0.62, '02': 0.37, '03': 0.39, '04': 0.42, '05': 0.38, '06': 0.48, '07': 0.26, '08': 0.64, '09': 0.42, '10': 0.15}
<   smoothed   t>5 voxels    spikes    AR(2) F(2,18) = 0.465, p = 0.636; 2OMI -0.020%, 4OMI +0.022%; 2OMI against 4OMI F(1,9) = 3.03, p = 0.116  <- primary
>   smoothed   t>5 voxels    spikes    AR(2) F(2,18) = 0.462, p = 0.637; 2OMI -0.017%, 4OMI +0.024%; 2OMI against 4OMI F(1,9) = 3.15, p = 0.109  <- primary
<   smoothed   t>5 voxels    spikes    AR(2) [ 1.24  0.85 -0.21  0.1 ]  falls at every step: False; transfer below training: True; slope -0.45 per run, p = 0.12  <- primary
<   smoothed   t>5 voxels    spikes    no AR [ 1.01  0.53 -0.22  0.18]  falls at every step: False; transfer below training: True; slope -0.32 per run, p = 0.28
<   smoothed   t>5 voxels    no spikes AR(2) [ 1.17  0.81 -0.11  0.06]  falls at every step: False; transfer below training: True; slope -0.42 per run, p = 0.14
<   smoothed   t>5 voxels    no spikes no AR [ 1.14  0.53 -0.06  0.15]  falls at every step: False; transfer below training: True; slope -0.36 per run, p = 0.20
<   smoothed  
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/direito-2021 2>/dev/null || cd ~/work/encore-registry/encore-registry/entries/direito-2021
grep -n "random\|sampling" ../../executed/direito-2021/.venv/lib/python3.13/site-packages/ants/registration/registration.py | head -40
sed -i 's/kw = dict(random_seed=1, aff_metric="mattes")/kw = dict(random_seed=1, aff_metric="mattes", aff_random_sampling_rate=1.0)/' nfmt.py; grep -n "kw = dict" nfmt.py
cd $TMPDIR/w; E=~/work/encore-registry/encore-registry/executed/direito-2021/.venv/bin/python; for x in A B; do ($E det.py dense$x)& done; (ANTS_RANDOM_SEED=1 $E det.py denseEnvA)& (ANTS_RANDOM_SEED=1 $E det.py denseEnvB)& wait; date -u
```

```
33:    aff_sampling=32,
34:    aff_random_sampling_rate=0.2,
36:    syn_sampling=32,
102:    aff_sampling : scalar
105:    aff_random_sampling_rate : scalar
112:    syn_sampling : scalar
138:        samplingParam. the list of lists should be of the form ( (
189:                        Employs dense sampling during metric estimation.'
335:        aff_random_sampling_rate = 1.0
481:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
487:            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
502:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
508:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
514:            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
529:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
535:            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
550:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
556:            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),
571:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
577:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/direito-2021 && python3 - <<'E'
s=open("nfmt.py").read()
# registration with a seed
s=s.replace("def register(t1, t1aff, epi, epiaff):","def register(t1, t1aff, epi, epiaff, seed):")
s=s.replace('''for the
    check of the alignment."""
    import ants
''','''for the
    check of the alignment.

    ANTs draws the voxels it compares at random. It reads its seed from ANTS_RANDOM_SEED, and with
    one thread the result is then repeatable (the random_seed argument alone does not make it so)."""
    import ants
    os.environ["ANTS_RANDOM_SEED"] = str(seed)
''')
s=s.replace('kw = dict(random_seed=1, aff_metric="mattes", aff_random_sampling_rate=1.0)','kw = dict(random_seed=seed, aff_metric="mattes")')
# seeds
s=s.replace("# Talairach coordinates of Table 1","""# Every claim rests on the registration, which draws voxels at random. Its seed is that of the first
# claim that uses it, kept to 31 bits for ANTs, and SEEDS adds the four the protocol asks for.
SEED = zlib.crc32(b"direito-2021/fig2-target-identified") % 2 ** 31
SEEDS = [(SEED + 1000 * k) % 2 ** 31 for k in range(5)]

# Talairach coordinates of Table 1""")
# process: split
a=s.index("def process(sub, files):"); b=s.index("_V5 = {}")
s=s[:a]+'''def process(sub, files):
    """Stream and preprocess one participant. Returns, all in memory:

    par, blocks, cues: motion parameters, blocks and logged cues per run;
    ts: per run and smoothing, filtered time courses of the voxels near hMT+/V5 (`near`);
    online: the same voxels with motion correction only, for the localizer, NF1 and NF2;
    aud: filtered mean time course of primary auditory cortex (Juelich), imagery runs;
    native: smoothed NF1 and NF2 data in the participant's space; mean: mean localizer volume;
    and what align() adds for the first seed."""
    out = {"sub": sub, "par": {}, "blocks": {}, "cues": {}, "ts": {}, "aud": {}, "online": {}, "native": {}}
    t1, t1aff = read_nifti(files[f"{sub}/ses-01/anat/{sub}_ses-01_run-01_T1w.nii.gz"]["url"])
    grid = mni_grid()[0]
    aud = atlas_mask("juelich", ["Primary_auditory"], grid)
    for run in RUNS:
        raw, aff = read_nifti(files[stem(sub, run) + "_bold.nii.gz"]["url"])
        d = slice_time(raw, read_sidecar(files, sub, run)["SliceTiming"])
        if run == "loc":
            mot = Motion(d[..., 0], aff)
        d, out["par"][run], T = realign(mot, d, aff)
        ev = read_events(files, sub, run)
        out["blocks"][run] = blocks(ev, run)
        if run in ("nf2", "nf3"):
            out["cues"][run] = cues(ev)
        if run == "loc":
            mean = d.mean(-1)
            out.update(aff=mot.aff, mean=mean, t1=t1.astype(np.int16), t1aff=t1aff)
            out["M"], out["M_t1"], _ = register(t1, t1aff, mean, mot.aff, SEED)
            ijk = np.indices(mot.shape).reshape(3, -1)
            nat = apply(mot.aff, ijk.T)
            brain = sample((mean > brain_threshold(mean)).astype(np.float32), mot.aff, nat, 0) > 0
            near = brain & (v5_distance(apply(np.linalg.inv(out["M"]), nat)) < NEAR + 6)
            out["near"] = ijk[:, near].T
            idx = tuple(ijk[:, near])
            vox = apply(np.linalg.inv(mot.aff) @ out["M"], grid[aud]).T
        if run in ("loc", "nf2", "nf3"):   # the online steps: motion correction only
            inv, world = np.linalg.inv(aff), apply(mot.aff, out["near"])
            out["online"][run] = np.stack([ndimage.map_coordinates(raw[..., k], apply(inv @ T[k], world).T, order=3,
                                                                   mode="nearest") for k in range(len(T))], 1)
        out["ts"][run, False] = highpass(d[idx]).astype(np.float32)
        d = smooth(d, mot.aff)
        out["ts"][run, True] = highpass(d[idx]).astype(np.float32)
        if run != "loc":
            out["aud"][run] = highpass(np.array([ndimage.map_coordinates(d[..., k], vox, order=1).mean() for k in range(d.shape[3])]))
        if run in ("nf2", "nf3"):
            out["native"][run] = d
    return out


NEAR = 30.0  # mm: voxels this close to the atlas center of V5, either side, are searched for the target


def brain_threshold(mean):
    return 0.35 * np.percentile(mean, 98)


def v5_distance(xyz):
    return np.minimum(*[np.linalg.norm(xyz - v5_center(s), axis=1) for s in SIDES])


def to_grid(r, run, xyz):
    """Filtered, smoothed series of NF1 or NF2 at MNI points (linear interpolation)."""
    d = r["native"][run]
    vox = apply(np.linalg.inv(r["aff"]) @ r["M"], xyz).T
    return highpass(np.stack([ndimage.map_coordinates(d[..., k], vox, order=1, mode="constant") for k in range(d.shape[3])], 1)).astype(np.float32)


def align(r, full):
    """What depends on the alignment: the target region, and the first-level betas and mean signal on
    the MNI grid. full: under every reading of the GLM, not only the primary one."""
    from itertools import product
    r["near_mni"] = apply(np.linalg.inv(r["M"]), apply(r["aff"], r["near"]))
    prepare(r)
    r["loc_maps"] = {k: loc_map(r, *k) for k in (product((True, False), repeat=3) if full else [(True, True, True)])}
    mni = {q: to_grid(r, q, mni_grid()[0]) for q in ("nf2", "nf3")}
    r["beta"] = {k: first_level({**r, "mni": mni}, *k) for k in (product((True, False), repeat=2) if full else [(True, True)])}
    r["grid_mean"] = np.min([mni[q].mean(1) for q in mni], 0)
    return r


'''+s[b:]
s=s.replace('''    r["lot"] = atlas_mask("harvard_oxford", LOT, r["near_mni"])''','''    r["lot"] = atlas_mask("harvard_oxford", LOT, r["near_mni"]) & (v5_distance(r["near_mni"]) < NEAR)''')
a=s.index("def derive(r):"); b=s.index("def group_map(")
s=s[:a]+'''def _job(a):
    return align(process(*a), True)


def load_all(files, workers=4):
    """process() and align() for every participant, in parallel processes."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_job, [(s, files) for s in SUBS]))


_SHARED = {}   # participants' data, inherited by forked workers without a copy


def _realign_job(a):
    i, seed = a
    r = dict(_SHARED["R"][i])
    r["M"], r["M_t1"], _ = register(r["t1"].astype(np.float32), r["t1aff"], r["mean"], r["aff"], seed)
    r = align(r, False)
    return {k: r[k] for k in ("M", "near_mni", "lot", "loc_t", "roi", "peaks", "loc_maps", "beta", "grid_mean")}


def _series_job(a):
    i, M, masks = a
    r = {**_SHARED["R"][i], "M": M}
    grid = mni_grid()[0]
    u = np.any(list(masks.values()), axis=0)
    y = {q: to_grid(r, q, grid[u]) for q in ("nf2", "nf3")}
    return {k: {q: y[q][m[u]].mean(0) for q in y} for k, m in masks.items()}


def fork_map(f, jobs, R, workers=4):
    import multiprocessing as mp
    _SHARED["R"] = R
    with mp.get_context("fork").Pool(workers) as p:
        return p.map(f, jobs, chunksize=1)


def reseed(R, seed):
    """The participants with the alignment drawn again under another seed (primary readings only)."""
    new = fork_map(_realign_job, [(i, seed) for i in range(len(R))], R)
    return [{**r, **n} for r, n in zip(R, new)]


def region_series(R, masks):
    """{region: [{run: mean series} per participant]} of boolean masks on the MNI grid."""
    out = fork_map(_series_job, [(i, r["M"], masks) for i, r in enumerate(R)], R)
    return {k: [o[k] for o in out] for k in masks}


'''+s[b:]
s+='''

# ---------------------------------------------------------------- network regions and Table 1
REGION = {"Lput": 9, "Rput": 4, "Lins": 13, "Rins": 1, "Lmtg": 14, "Rpcc": 5, "Lnac": 7}   # index in TABLE1


def coverage(R):
    """Voxels of the grid with signal in every participant, in both feedback runs."""
    return np.all([r["grid_mean"] > brain_threshold(r["mean"]) for r in R], axis=0)


def nearest_cluster(lab, grid, xyz):
    """(distance, label) of the surviving voxel nearest to a point."""
    k = np.flatnonzero(lab > 0)
    d = np.linalg.norm(grid[k] - xyz, axis=1)
    return d.min(), lab[k[d.argmin()]]


def network_regions(lab, grid, covered):
    """Masks per (region, reading): "cluster", the cluster within 8 mm of the Table 1 position (None
    when there is none), "sphere", covered voxels within 8 mm, and "part" of the right insula."""
    P = tal2mni(np.array([t[:3] for t in TABLE1], float))
    out = {}
    for n, i in REGION.items():
        out[n, "sphere"] = covered & (np.linalg.norm(grid - P[i], axis=1) <= 8)
        d, l = nearest_cluster(lab, grid, P[i])
        out[n, "cluster"] = lab == l if d <= 8 else None
    if out["Rins", "cluster"] is not None:
        out["Rins", "part"] = out["Rins", "cluster"] & ifg_insula("R", grid)
    return out


def outcomes(R):
    """(measured value as text, outcome) of every tested claim under the primary readings. The
    notebook uses it to compare the five seeds of the alignment; the claims' own cells apply the
    criteria to every reading."""
    o, n = {}, len(R)
    v5 = [[(r["loc_maps"][True, True, True][atlas_mask("juelich", [f"GM_Visual_cortex_V5_{h}"], r["near_mni"])] > T_LOC).sum() for h in SIDES] for r in R]
    k = int((np.array(v5) > 0).all(1).sum())
    o["fig2-target-identified"] = f"{k} of 10", "reproduced" if k == 10 else "partially" if k > 5 else "not"
    ta = np.array([tau(r, "online", "t5", "all", 0) for r in R])
    ok = abs(ta.mean() - .52) <= .16 and abs(ta.min() - .34) <= .034 and abs(ta.max() - .74) <= .074
    o["text-threshold-tau"] = f"{ta.mean():.2f}, {ta.min():.2f}, {ta.max():.2f}", "reproduced" if ok else "not"
    m = [[modulation(r, q, True, "t5", True, True) for q in (("nf1",), ("nf2",), ("nf3",), ("nf4",), ("nf2", "nf3"))] for r in R]
    t = np.array([[x[0] for x in row] for row in m])
    b = np.array([[0, *np.mean([x[2] for x in row[1:3]], 0)] for row in m])
    F, p = rm_anova(b[..., None])
    o["text-target-no-condition-difference"] = f"F {F[0]:.2f}, p {p[0]:.2f}", "reproduced" if p[0] >= .05 else "not"
    g = t[:, :4].mean(0)
    o["fig4-success-declines"] = " ".join(f"{x:.2f}" for x in g), "reproduced" if (np.diff(g) < 0).all() else "partially" if g[3] < g[0] else "not"
    win = [i for i in range(n) if t[i, 4] > stats.t.ppf(.95, m[i][4][1])]
    o["text-four-of-ten-modulate"] = f"{len(win)} ({' '.join(R[i]['sub'][-2:] for i in win)})", "reproduced" if len(win) == 4 else "not"
    W = block_curves([{q: roi_ts(r, q, True, "t5") for q in ("nf2", "nf3")} for r in R], R, win)
    c = {k: average(W[k], False)[1:13] for k in IMAG}
    h = [bool(0 < y.argmax() < 10 and y[0] < y[7:11].mean() < y.max()) for y in c.values()]
    o["fig5-response-shape"] = f"2OMI {h[0]}, 4OMI {h[1]}", "reproduced" if all(h) else "partially" if any(h) else "not"
    x = c["4OMI"].max() - c["2OMI"].max()
    o["fig5-peak-4omi-higher"] = f"{x:+.4f}", "reproduced" if x > 0 else "not"
    rr = [stats.pearsonr(ta, t[:, j]) for j in (1, 2)]
    o["fig6-threshold-unrelated-to-success"] = f"r {rr[0].statistic:.2f}, {rr[1].statistic:.2f}", "reproduced" if min(x.pvalue for x in rr) >= .05 else "not"
    grid, mask, _ = mni_grid()
    cov = coverage(R)
    _, _, L = group_map(R, True, True, grid, mask, cov, (10,))
    lab, P = L[10], tal2mni(np.array([t[:3] for t in TABLE1], float))
    near = np.array([nearest_cluster(lab, grid, q)[0] for q in P]) <= 8
    k = int(near.sum())
    o["table1-condition-clusters"] = f"{k} of 15", "reproduced" if k >= 12 else "partially" if k >= 8 else "not"
    reg = network_regions(lab, grid, cov)
    f = {n: reg[n, "cluster"] is not None for n in ("Lnac", "Lput", "Rput", "Lins", "Rins")}
    f["Rins"] = f["Rins"] and bool(reg["Rins", "part"].any())
    k = sum(f.values())
    o["fig3-reward-salience-clusters"] = f"{k} of 5", "reproduced" if k == 5 else "partially" if (f["Lnac"] or f["Lput"] or f["Rput"]) and (f["Lins"] or f["Rins"]) else "not"
    use = {n: reg[n, "cluster"] if reg[n, "cluster"] is not None else reg[n, "sphere"] for n in REGION}
    S = region_series(R, use)
    B = {n: [average(w, False)[1:13] for w in block_curves(S[n], R).values()] for n in REGION}
    mean = {n: [y.mean() for y in B[n]] for n in REGION}
    up = [min(mean[n]) > 0 for n in ("Lput", "Rput")]
    o["fig7ab-putamen-active"] = ", ".join(f"{min(mean[n]):+.3f}" for n in ("Lput", "Rput")), "reproduced" if all(up) else "partially" if any(up) else "not"
    D = {n: mean[n][1] - mean[n][0] for n in REGION}
    up = [D[n] > 0 for n in ("Lput", "Rput")]
    o["fig7ab-putamen-4omi-greater"] = f"{D['Lput']:+.3f}, {D['Rput']:+.3f}", "reproduced" if all(up) else "partially" if any(up) else "not"
    up, ins, put = [D[n] > 0 for n in ("Lins", "Rins")], (D["Lins"] + D["Rins"]) / 2, (D["Lput"] + D["Rput"]) / 2
    act = min(min(mean[n]) for n in ("Lins", "Rins")) > 0
    o["fig7cd-insula-4omi-greater"] = f"insula {ins:+.3f}, putamen {put:+.3f}", "reproduced" if act and all(up) and ins < put else "partially" if any(up) else "not"
    up = [max(mean[n]) < 0 for n in ("Rpcc", "Lmtg")]
    o["fig7ef-dmn-deactivation"] = f"{max(mean['Rpcc']):+.3f}, {max(mean['Lmtg']):+.3f}", "reproduced" if all(up) else "partially" if any(up) else "not"
    E = {n: [average(w, False)[2:].mean() for w in cue_curves(S[n], R).values()] for n in REGION}
    k = sum(E[n][0] > E[n][1] for n in ("Lput", "Rput", "Lins", "Rins"))
    o["fig8-positive-stronger"] = f"{k} of 4", "reproduced" if k == 4 else "partially" if k >= 2 else "not"
    V = {n: valence_tests(valence_betas(S[n], R, True, False, True, True)) for n in REGION}
    six = ("Lput", "Rput", "Lins", "Rins", "Lmtg", "Rpcc")
    hi, sg = sum(V[n][0] > V[n][1] for n in six), sum(V[n][0] > V[n][1] and V[n][3] < .05 for n in six)
    o["fig9-valence-betas"] = f"higher {hi}, significant {sg} of 6", "reproduced" if sg == 6 else "partially" if hi == 6 or sg >= 3 else "not"
    v = V["Lnac"]
    up = E["Lnac"][0] > E["Lnac"][1] and v[0] > v[1]
    o["text-ventral-striatum-valence"] = f"{v[0]:+.2f}/{v[1]:+.2f}, p {v[3]:.3f}", "reproduced" if up and v[3] < .05 else "partially" if up else "not"
    return o
'''
open("nfmt.py","w").write(s)
E
python3 -m py_compile nfmt.py; grep -n '"mni"\]' nfmt.py
cat > $TMPDIR/w/run1.py <<'E'
import os,sys,pickle,time,resource
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,"entries/direito-2021")
import nfmt as N
F=N.list_files()
for s in sys.argv[1:]:
    t=time.time(); r=N._job((s,F)); pickle.dump(r,open(f"{os.environ['TMPDIR']}/w/{s}.pkl","wb"),protocol=4)
    print(s,round(time.time()-t),"s",round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),"GB",flush=True)
E
cd $TMPDIR/w; date -u; printf '%s\n' sub-0{1..9} sub-10 | timeout 1500 xargs -P4 -n1 v/bin/python run1.py 2>&1 | tail -12; ls -la sub-01.pkl; free -g | head -2; date -u
```

```
626:        Y = r["mni"][q]
Fri Jan  1 13:33:52 UTC 2027
sub-01 221 s 1.73 GB
sub-02 225 s 1.74 GB
sub-03 226 s 1.74 GB
sub-04 227 s 1.74 GB
sub-06 178 s 1.64 GB
sub-05 218 s 1.73 GB
sub-07 219 s 1.74 GB
sub-08 222 s 1.75 GB
sub-09 149 s 1.75 GB
sub-10 137 s 1.75 GB
-rw-r--r-- 1 runner runner 378322654 Jan  1 13:37 sub-01.pkl
               total        used        free      shared  buff/cache   available
Mem:              15           1           3           0          10          13
Fri Jan  1 13:43:35 UTC 2027
Shell cwd was reset to
```

**Agent**

Now updating the notebook cells to the new structure, and adding the cell that repeats every claim under the five seeds.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
p="cells.py"; c=open(p).read()
def rep(a,b):
    global c
    assert a in c,a[:60]; c=c.replace(a,b)
a=c.index("mu = np.array([np.min([r[\"mni\"]"); b=c.index("\n",c.index("covered = (mu"))
c=c[:a]+"covered = N.coverage(R)"+c[b:]
a=c.index('idx = {"Lput": 9'); b=c.index("LONG = {"); c=c[:a]+c[b:]
a=c.index("ROI = {}\nfor n, i in idx.items()"); b=c.index("# reading sets: which mask"); c=c[:a]+"ROI = N.network_regions(lab, grid, covered)\n"+c[b:]
a=c.index("SER = {k: [{q_:"); b=c.index("\n",a); c=c[:a]+"SER = N.region_series(R, {k: m for k, m in ROI.items() if m is not None})"+c[b:]
rep("join(act[act.inside].groupby([\"sub\", \"v\"]).size().unstack(fill_value=0), rsuffix=\"_recorded\").fillna(0)","join(act[act.inside].groupby([\"sub\", \"v\"]).size().unstack(fill_value=0).add_suffix(\" recorded\")).fillna(0)")
rep("ten participants streamed and preprocessed in {(time.time() - t0) / 60:.1f} min\")","ten participants streamed and preprocessed in {(time.time() - t0) / 60:.1f} min; seed of the alignment {N.SEED}\")")
rep('md("@@SUMMARY@@")','''md("@@SEEDS@@")
code(["seeds"], \'\'\'
import zlib
print("seed: crc32 of 'direito-2021/fig2-target-identified', 31 bits:", zlib.crc32(b"direito-2021/fig2-target-identified") % 2 ** 31, "; all five:", N.SEEDS)
t0 = time.time(); OUT = {}; shift = {}
for s in N.SEEDS:
    Q = R if s == N.SEED else N.reseed(R, s)
    OUT[s] = N.outcomes(Q)
    shift[s] = [float(np.linalg.norm(r["near_mni"] - r0["near_mni"], axis=1).mean()) for r, r0 in zip(Q, R)]
print(f"five alignments judged in {(time.time() - t0) / 60:.1f} min")
print("mean distance of the target area's voxels from their place under the first seed, mm, largest participant:", {s: round(max(v), 2) for s, v in shift.items()})
for cl in OUT[N.SEED]:
    o = [OUT[s][cl][1] for s in N.SEEDS]
    print(f"\\\\n{cl}: {'same outcome under all five' if len(set(o)) == 1 else 'OUTCOME DEPENDS ON THE SEED'}")
    for s in N.SEEDS: print(f"    {s}{' (claim seed)' if s == N.SEED else ''}: {OUT[s][cl][0]} -> {OUT[s][cl][1]}")
\'\'\')
md("@@SUMMARY@@")''')
open(p,"w").write(c)
d=open("dev.py").read(); a=d.index("def one(s):"); b=d.index("from cells"); d=d[:a]+'''N.load_all=lambda f,workers=4:[pickle.load(open(W+s+".pkl","rb")) for s in N.SUBS]
'''+d[b:]
d=d.replace("import os,sys,pickle,re,io","import os,sys,pickle,re,io\nfor k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS'): os.environ[k]='1'")
open("dev.py","w").write(d)
E
date -u; time v/bin/python dev.py > dev.txt 2>dev.err; tail -5 dev.err; grep -n "^\[" dev.txt | tr '\n' ' '; sed -n "/^##### \['seeds'/,\$p" dev.txt; date -u
```

```
Fri Jan  1 13:43:54 UTC 2027

real	15m44.242s
user	37m50.953s
sys	2m32.514s
5:[2s, fig 0] 8:[2s, fig 0] 96:[0s, fig 0] 130:[1s, fig 2] 143:[10s, fig 3] 156:[0s, fig 3] 164:[1s, fig 3] 181:[0s, fig 3] 194:[2s, fig 3] 219:[36s, fig 4] 247:[0s, fig 5] 273:[0s, fig 6] 295:[0s, fig 7] 342:[0s, fig 8] 395:[0s, fig 9] 417:[0s, fig 10] 429:[0s, fig 11] 463:[30s, fig 12] 488:[15s, fig 13] 506:[4s, fig 13] 520:[0s, fig 14] 536:[0s, fig 15] 565:[0s, fig 16] 579:[0s, fig 17] 601:[0s, fig 18] 665:[6s, fig 19] 693:[3s, fig 20] 818:[825s, fig 20] ##### ['seeds']
seed: crc32 of 'direito-2021/fig2-target-identified', 31 bits: 1997642600 ; all five: [1997642600, 1997643600, 1997644600, 1997645600, 1997646600]
five alignments judged in 13.8 min
mean distance of the target area's voxels from their place under the first seed, mm, largest participant: {1997642600: 0.0, 1997643600: 1.27, 1997644600: 1.56, 1997645600: 2.93, 1997646600: 1.84}

fig2-target-identified: same outcome under all five
    1997642600 (claim seed): 10 of 10 -> reproduced
    1997643600: 10 of 10 -> reproduced
    1997644600: 10 of 10 -> reproduced
    1997645600: 10 of 10 -> reproduced
    1997646600: 10 of 10 -> reproduced

text-threshold-tau: same outcome under all five
    1997642600 (claim seed): 0.41, 0.15, 0.64 -> not
    1997643600: 0.41, 0.15, 0.64 -> not
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
p="entries/direito-2021/nfmt.py"; s=open(p).read()
s=s.replace('''def atlas(name, wanted):
''','''def atlas(name, wanted):
    return _atlas(name, tuple(wanted))


@functools.lru_cache(maxsize=None)
def _atlas(name, wanted):
''').replace("import importlib.util\n","import functools\nimport importlib.util\n",1)
open(p,"w").write(s); print(s[:1800][-500:])
E
cd $TMPDIR/w; grep -vE "pooled  |sub-0[0-9] |^ [0-9][0-9]  " dev.txt | sed -n '/^t of the cue/,/claim:text-target-no/p' | grep -v "b-05\|^#####" | cut -c1-250 | sed -n '1,16p;40,100p'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/claim:text-target-no/,/claim:fig3-rew/p' dev.txt | grep -v "blocks pooled" | sed 's/falls at every step: False; //; s/; pooled.*%, diff/ ; pooled diff/' | cut -c1-260
```

```
lib.util
import io
import json
import os
import tempfile
import time
import urllib.request
import zlib

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, stats

DATASET, TAG = "ds004142", "1.0.1"  # openneuro:ds004142/1.0.1
SUBS = [f"sub-{i:02d}" for i in range(1, 11)]
RUNS = ["loc", "nf1", "nf2", "nf3", "nf4"]
RUN_LABEL = {"loc": "localizer", "nf1": "training", "nf2": "NF1", "nf3": "NF2", "nf4": "transfer"}
TR = 2.0
FWHM = 8.0        # mm, Methods, Data Pro
[... 78 more lines not kept]
```

```
##### ['claim:text-target-no-condition-difference']
paper: F(2, 18) = 0.527, p = 0.599. Betas and percent change are relative to SI.
(a) condition estimates of the region's GLM, mean of NF1 and NF2
  smoothed   t>5 voxels    spikes    AR(2) F(2,18) = 0.462, p = 0.637; 2OMI -0.017%, 4OMI +0.024%; 2OMI against 4OMI F(1,9) = 3.15, p = 0.109  <- primary
  smoothed   t>5 voxels    spikes    no AR F(2,18) = 0.245, p = 0.786; 2OMI -0.028%, 4OMI -0.003%; 2OMI against 4OMI F(1,9) = 1.40, p = 0.268
  smoothed   t>5 voxels    no spikes AR(2) F(2,18) = 0.281, p = 0.758; 2OMI -0.015%, 4OMI +0.017%; 2OMI against 4OMI F(1,9) = 1.87, p = 0.204
  smoothed   t>5 voxels    no spikes no AR F(2,18) = 0.234, p = 0.794; 2OMI -0.029%, 4OMI -0.009%; 2OMI against 4OMI F(1,9) = 0.91, p = 0.364
  smoothed   3,024 mm3 box spikes    AR(2) F(2,18) = 0.361, p = 0.702; 2OMI -0.008%, 4OMI +0.021%; 2OMI against 4OMI F(1,9) = 1.79, p = 0.214
  smoothed   3,024 mm3 box spikes    no AR F(2,18) = 0.146, p = 0.865; 2OMI -0.018%, 4OMI -0.004%; 2OMI against 4OMI F(1,9) = 0.48, p = 0.506
  smoothed   3,024 mm3 box no spikes AR(2) F(2,18) = 0.158, p = 0.855; 2OMI -0.006%, 4OMI +0.014%; 2OMI against 4OMI F(1,9) = 0.87, p = 0.376
  smoothed   3,024 mm3 box no spikes no AR F(2,18) = 0.162, p = 0.851; 2OMI -0.020%, 4OMI -0.011%; 2OMI against 4OMI F(1,9) = 0.21, p = 0.659
  unsmoothed t>5 voxels    spikes    AR(2) F(2,18) = 0.640, p = 0.539; 2OMI +0.005%, 4OMI +0.064%; 2OMI against 4OMI F(1,9) = 3.41, p = 0.098
  unsmoothed t>5 voxels    spikes    no AR F(2,18) = 0.192, p = 0.827; 2OMI -0.010%, 4OMI +0.028%; 2OMI against 4OMI F(1,9) = 1.73, p = 0.221
  unsmoothed t>5 voxels    no spikes AR(2) F(2,18) = 0.462, p = 0.637; 2OMI +0.006%, 4OMI +0.056%; 2OMI against 4OMI F(1,9) = 2.31, p = 0.163
  unsmoothed t>5 voxels    no spikes no AR F(2,18) = 0.134, p = 0.876; 2OMI -0.012%, 4OMI +0.021%; 2OMI against 4OMI F(1,9) = 1.23, p = 0.297
  unsmoothed 3,024 mm3 box spikes    AR(2) F(2,18) = 0.572, p = 0.574; 2OMI +0.003%, 4
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n "/claim:fig3-rew/,/^##### \['seeds/p" dev.txt | grep -vE "^(clusters|8 mm).*pooled|all cues  " | cut -c1-330; cat dev.err | head
```

```
##### ['claim:fig3-reward-salience-clusters']
spikes    AR(2)  at least 10 voxels, rule (a): 5 of 5; missing []  <- primary
spikes    AR(2)  at least 10 voxels, rule (b): 4 of 5; missing ['left striatum (caudate, accumbens)']
spikes    AR(2)  at least  1 voxels, rule (a): 5 of 5; missing []
spikes    AR(2)  at least  1 voxels, rule (b): 4 of 5; missing ['left striatum (caudate, accumbens)']
spikes    no AR  at least 10 voxels, rule (a): 5 of 5; missing []
spikes    no AR  at least 10 voxels, rule (b): 5 of 5; missing []
spikes    no AR  at least  1 voxels, rule (a): 5 of 5; missing []
spikes    no AR  at least  1 voxels, rule (b): 5 of 5; missing []
no spikes AR(2)  at least 10 voxels, rule (a): 5 of 5; missing []
no spikes AR(2)  at least 10 voxels, rule (b): 4 of 5; missing ['left striatum (caudate, accumbens)']
no spikes AR(2)  at least  1 voxels, rule (a): 5 of 5; missing []
no spikes AR(2)  at least  1 voxels, rule (b): 4 of 5; missing ['left striatum (caudate, accumbens)']
no spikes no AR  at least 10 voxels, rule (a): 5 of 5; missing []
no spikes no AR  at least 10 voxels, rule (b): 4 of 5; missing ['left striatum (caudate, accumbens)']
no spikes no AR  at least  1 voxels, rule (a): 5 of 5; missing []
no spikes no AR  at least  1 voxels, rule (b): 4 of 5; missing ['left striatum (caudate, accumbens)']
left striatum (caudate, accumbens): nearest cluster 1026 mm3, x -12 to 3; peak F within 8 mm 13.5 (threshold 6.9)
left putamen: nearest cluster 3618 mm3, x -24 to -3; peak F within 8 mm 10.9 (threshold 6.9)
right thalamus/putamen: nearest cluster 2565 mm3, x 9 to 24; peak F within 8 mm 12.3 (threshold 6.9)
[... 180 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** (protocol role) of a reproduction attempt in the reproduction registry (repo root ` branch `attempt/direito-2021`). Target: paper doi:10.3389/fnhum.2020.578119 (Direito et al. 2021) on OPENNEURO ds004142, snapshot 1.0.1. Do steps 1 to 5 of the Author section of `docs/protocol.md` (version `pilot-21`), then `python tools/entry.py handover entries/direito-2021` (step 6). Outputs: `entries/direito-2021/` (entry.yaml, requirements.in, lock, notebook, helper, README.md), `attempts/direito-2021-01.yaml`, executed copy and handover. Full user text in section 6. Final message must be a concise report with the 4 parts listed there.

**Time:** run started 11:57 UTC, stopped 16:57 UTC; at **16:12 UTC stop analysing and finish**. Last clock reading: 13:59:38 UTC.

## 2. Key Technical Concepts
- Protocol `pilot-21`: claims file binds; every reading the claims file names is run; when readings differ adopt best-supported as an assumption (`assumed: true` + a deviation saying what and why), and ask the paper's authors via claim notes + a `methods_unavailable` finding. Five-seed rule (claim seed + 1000..4000; `seed_sensitive: true` if outcomes differ; outcome is the one under the claim's own seed; notes give the value under each seed). Findings: `about`, `severity`, `notebook`, `output` (cell tag), `versions`; critical/major need a cell + plot (or comment why none).
- Pipeline (Python/ANTs in place of BrainVoyager): slice timing (cubic), own Gauss-Newton rigid realignment to first localizer volume, high-pass (linear + 2 Fourier cycles), 8 mm smoothing, GLM with two-gamma HRF, 6 motion params, FD>0.5 mm spike predictors, AR(2) prewhitening; 12-param affine ANTs MNI152→T1, rigid T1→EPI; Talairach→MNI by inverse Lancaster ("other") transform; RM ANOVA F(2,18), BH-FDR, 3 mm grid.
- PRIMARY reading = (smoothed, "t5" region, spikes, AR(2)), one-sided modulation test, NF1+NF2 in one GLM; cluster rule (a) within 8 mm; cues in motion-imagery blocks; paired t; clusters as regions. tau first reading = ("online","t5","all",0).
- AR(2) basis: BrainVoyager User's Guide (WebFetch-confirmed): "Since BrainVoyager QX 2.4, the AR(2) model is therefore used as the default approach" (https://www.brainvoyager.com/bv/doc/UsersGuide/StatisticalAnalysis/TheGeneralLinearModel.html).

## 3. Files and Code Sections
Repo files I created (nothing pre-existing in the repo was modified):
- `entries/direito-2021/nfmt.py`: helper. Loading (`list_files`, `read_nifti` tolerant of truncated gzip, `read_events`, `read_sidecar`), atlases (atlasreader package, 25% threshold), preprocessing, `glm`/`tcontrast`/`modulation`, `register(..., seed)` which sets `os.environ["ANTS_RANDOM_SEED"]`, `SEED = zlib.crc32(b"direito-2021/fig2-target-identified") % 2**31` = 1997642600, `SEEDS` (+1000..4000), `process`, `align(r, full)`, `load_all`, `fork_map`, `reseed`, `region_series`, `tau`, `group_map`, `block_curves`, `cue_curves`, `valence_betas/tests`, `coverage`, `network_regions`, `outcomes(R)` (primary outcome per claim). Compiles. Note one oddity: `first_level` still reads `r["mni"]`, which `align` passes in temporarily.
- `entries/direito-2021/reproduce_direito_2021.ipynb`: built by `$TMPDIR/w/build.py`; **currently on disk it is the OLD build** (before the seed restructure); must be rebuilt.
- `entries/direito-2021/entry.yaml` (runtime_minutes 15, to update to about 25 to 30; `python: "3.13"` added by lock), `requirements.in` (antspyx atlasreader matplotlib nibabel numpy pandas scipy), `requirements.lock.txt` (antspyx 0.6.3, atlasreader 0.3.2, numpy 2.3.5, scipy 1.15.3).
- `executed/direito-2021/`: executed copy of the OLD entry (stale).
- Not yet written: `entries/direito-2021/README.md`, `attempts/direito-2021-01.yaml`.

Working files in `$TMPDIR/w` = `/tmp/claude-1001/w`: `cells.py` (code/markdown cell list with placeholders `@@HEADER@@`, `@@CHECK@@`, `@@FINDINGS@@`, `@@Q:<claim>@@`, `@@R:<claim>@@`, `@@REGIONS@@`, `@@SEEDS@@`, `@@SUMMARY@@`), `texts.py` (dicts `T`, `R` claim→(outcome, result text), `BLOCKED`), `build.py` (assembles the notebook; marks a claim as assumed when its text contains "on an assumption"), `dev.py` (runs cells against pickles `sub-XX.pkl`; output `dev.txt`, figures `fig_NN.png`), `run1.py` (makes the pickles), venv `v/`. **`T["SEEDS"]` does not exist yet in texts.py, so build.py will KeyError until it is added** (needs a "## The alignment's seed" section, placed before "## Summary").

## 4. Errors and fixes
- Juelich/Harvard-Oxford atlases are 4D probability maps: thresholded at 25%.
- N4/registration slow: 2 mm working resolution.
- Registration of sub-02 and sub-06 fitted the skull: first pass rigid from a template shrunk to 0.9, then two masked affine passes; all ten inspected by eye in a figure and looked good (before the seed change).
- sub-06 gzip truncated: `gunzip`/`read_nifti` keep complete volumes.
- NaN peak F column, numpy booleans, pandas rsuffix warning, small plot layouts: fixed in cells.py.
- **ANTs registration was not repeatable** in spite of `random_seed`, also with dense sampling; with `ANTS_RANDOM_SEED` in the environment two runs were identical (test `det.py`, seed set from the shell). Setting it in-process through `os.environ` is what the code now does; it was not separately tested for repeatability in a second process (the next clean run compared with dev.txt will show it).
- System messages repeatedly said "One of your commands was slow. From now on, make slow commands finish sooner" while still running every check, splitting independent parts in parallel and not making results less reliable; keep to that.

## 5. Problem Solving / results so far

**Checks run and what they showed**
- `tools/entry.py lock` and `check`: 0 errors (old build). `tools/entry.py all`: pass, 690 s (old build, before the seed fix); its numbers differed slightly from dev because of the unseeded registration, including one fig2 reading (smoothed, no spikes, AR(2)) at 9 of 10 in the atlas outline. All 20 of its figures were extracted to `$TMPDIR/w/ex/` but the sheets were not looked at.
- New code: dev run of all cells completed without error (15m44s, of which the seeds cell 13.8 min); only the seeds cell's output has been read. **The per-claim cells' numbers in the new `dev.txt` and the new figures have not been read yet**, and no clean run of the new code exists.
- New per-participant pass: 137 to 227 s each, 1.75 GB peak, about 10 min for all ten with 4 workers. Expected clean run about 25 min.

**Data checks (old dev run):** 10 participants, 5 male, age mean 26.0, SD 5.25 (n-1), as in the paper; blocks as described; cues at 10 and 18 s; no duplicated image checksums; auditory cue t higher in both feedback runs than in both control runs in 10 of 10; logged valence follows own run better than the other run's log in 18 of 20 (mean rho 0.33 v 0.07/0.08); coverage shared by all ends at z = 54 mm; sub-04 moves up to 18 mm; sub-06 has no positive motion-imagery cue in its recorded volumes (n = 9 for valence). Versions 1.0.0 and 1.0.1 differ only in CHANGES, dataset_description.json, task-loc_bold.json, task-nf_bold.json.

**Seeds cell (new code; seeds 1997642600 claim seed, then +1000, +2000, +3000, +4000), primary reading:**
- fig2-target-identified: 10 of 10 in all → reproduced
- text-threshold-tau (mean, lowest, highest): 0.41/0.15/0.64; same; 0.42/0.15/0.72; 0.43/0.15/0.72; 0.42/0.15/0.72 → not reproduced in all. NB under the claim seed the highest (0.64) is now OUT of range (0.666 to 0.814); text must change
- text-target-no-condition-difference: F 0.46, .46, .44, .43, .44; p 0.64 to 0.65 → reproduced
- fig4-success-declines: 1.22 0.88 -0.18 0.14 (x2); 1.22 0.86 -0.21 0.07; 1.25 0.88 -0.21 0.10; 1.22 0.86 -0.21 0.07 → partially
- text-four-of-ten-modulate: 4 (01 07 09 10) in all → reproduced (assumed), measured 4
- fig5-response-shape: 2OMI False, 4OMI True in all → partially
- fig5-peak-4omi-higher: +0.0052, +0.0052, +0.0006, +0.0006, +0.0006 → reproduced (assumed, weak)
- **fig6-threshold-unrelated-to-success: SEED SENSITIVE.** r (NF1, NF2) -0.32/-0.63 → **not reproduced** under the claim seed and +1000; -0.22/-0.59 → reproduced under the other three. The outcome must be the claim seed's: **not_reproduced**, `assumed: true`, `seed_sensitive: true` (texts.py currently says reproduced)
- **table1-condition-clusters: SEED SENSITIVE.** 11, 11, 12, 11, 12 of 15 → partially under the claim seed; `seed_sensitive: true`, assumed (rule a)
- fig3-reward-salience-clusters: 5 of 5 in all → reproduced (assumed)
- fig7ab-putamen-active: lower condition's mean +0.026/+0.022 (range .026 to .028 / .020 to .022) → reproduced
- fig7ab-putamen-4omi-greater: +0.049/+0.054 → reproduced in all
- fig7cd-insula-4omi-greater: insula +0.054 (to .059) v putamen +0.051 → partially (assumed)
- fig7ef-dmn-deactivation: -0.117/-0.049 (ranges -.117 to -.127 / -.041 to -.049) → reproduced
- fig8-positive-stronger: 4 of 4 in all → reproduced
- fig9-valence-betas: higher 6; significant 3, 3, 5, 4, 5 of 6 → partially (assumed)
- text-ventral-striatum-valence: +0.15/-0.39 p 0.045; p .026, .022, .033, .021 → reproduced (assumed)
- Mean displacement of the target voxels between seeds, largest participant: 1.27, 1.56, 2.93, 1.84 mm.

**Blocked, `data_missing`:** text-target-volume (authors' masks not in the dataset; criterion says rebuilt masks cannot test it), text-worse-than-previous-study (data: with_inputs; Sousa et al. 2016 PLoS ONE 10.1371/journal.pone.0155961 was read: prints no t-values, its Data Availability says data cannot be made public; success there 17/20; rates 40% v 85% and 75%), text-debriefing-distracting (no reports in the dataset).

**Findings to record (cells exist, tags as named)**
1. format_error (or data_missing), about data, **major**, versions 1.0.0 and 1.0.1, `finding-sub06-truncated`: all five sub-06 BOLD files cut off (192.9 of 200; 190.7, 191.2, 193.1, 191.8 of 275 volumes), MD5 matches the archive's key.
2. data_missing, major, `finding-no-masks-thresholds`: target regions, thresholds, derived data absent.
3. metadata_insufficient, major, `finding-condition-names`: no events.json; `two_directions` = paper's FOUR directions, `vertical` = two; feedback runs use CrossMoving/VerticalMoving.
4. metadata_insufficient, minor, `finding-cues-only`: feedback runs' events list only cues, not blocks.
5. metadata_error, minor, `finding-sub01-protocol-name`: sub-01 NF1/NF2 sidecars say MTRun1/MTRun2; checks show they are feedback runs paired with their own logs.
6. About the paper: methods_unavailable questions (smoothing of target-region data; region rule/size; how two runs make one verdict; side of test; spike rule; serial correlation; tau baseline/volumes; which cues and which test behind Figure 9's asterisks; how insula/putamen responses were measured) and paper_inconsistency (two conditions named with F(2,18); Methods contrast "2OMS + 4OMS > baseline" for imagery runs; Figure 6 legend "<"; Table 1 "z-score" that fits F).

No question for a reader so far (no `questions/direito-2021.yaml`).

## 6. All user messages
1. The task prompt (verbatim essentials):
 - "You are the author of a reproduction attempt in the reproduction registry... Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
 - "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.1, DOI 10.18112/openneuro.ds004142.v1.0.1) anonymously ... open each file at its urls[0] ... reading into memory... Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
 - "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes."
 - "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53134473955". Date 2027-01-01."
 - "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently... Ask a reader only when you believe the claims file misreads the paper."
 - "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
 - "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset")."
 - "Time: this run started at 11:57 UTC and is stopped at 16:57 UTC ... Check the clock with `date -u` between steps. At 16:12 UTC stop analysing and finish ...: record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."
2. Loading of the dataviz skill (a skill body, not a request); used its prevalidated blue #257de0 and orange #f47230.

Standing constraints from the system setup: run in the sandbox, use `$TMPDIR`; do not put personal/project details in requests to outside services; use they/them for people; never `git add` placeholders; no commit or push.

## 7. Pending Tasks
1. Read the new `dev.txt` per-claim sections and new figures; update every number in `texts.py` (written from older, unseeded runs).
2. Change fig6 to not_reproduced (assumption, seed sensitive); mark table1 seed sensitive; fix the tau text (highest now 0.64 under the claim seed); add `T["SEEDS"]`; mention the seeded registration in the header; drop bold used other than the "**Result: ...**" openers (texts.py has bold such as "**Paper.**", "**What was checked.**", "**Blocked.**").
3. Rebuild, update runtime_minutes, run `check`, then a full clean `tools/entry.py all` (about 25 min), compare its text with dev.txt (repeatability) and look at each executed plot.
4. Write `README.md` (format as fouke-2025, with the required "A failure to reproduce here may be..." sentence) and `attempts/direito-2021-01.yaml` (schema_version 3; fields as in fouke-2025-01; deviations cite passages; one shared alignment seed recorded as a deviation; sub-06 truncation; BrainVoyager substitute; affine MNI in place of Talairach; measured for tau [mean, lowest, highest] and the count 4).
5. Run `check` again, then `handover`; final report. docs/design.md was only printed in a truncated command and not actually read.

## 8. Current Work
I had just finished the dev run of the restructured notebook code (one streaming pass, five seeded alignments, every claim judged under each). It ran without error and showed two seed-sensitive claims (fig6, table1). The texts and the notebook on disk do not reflect this yet.

## 9. Optional Next Step
Read `$TMPDIR/w/dev.txt` (claim sections) and the figures, update `texts.py` including `T["SEEDS"]` and the fig6 outcome, rebuild with `python3 $TMPDIR/w/build.py`, then run `python3 tools/entry.py all entries/direito-2021`. This continues the step I described as "one streaming pass, then five registrations of the same in-memory data, with every claim judged under each", under the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; ls -la *.py fig_*.png dev.txt; cat texts.py
```

```
Fri Jan  1 14:00:51 UTC 2027
-rw-r--r-- 1 runner runner   4382 Jan  1 13:02 an2.py
-rw-r--r-- 1 runner runner   4278 Jan  1 13:04 an3.py
-rw-r--r-- 1 runner runner   1645 Jan  1 12:32 aud.py
-rw-r--r-- 1 runner runner   1580 Jan  1 13:16 build.py
-rw-r--r-- 1 runner runner  50499 Jan  1 13:43 cells.py
-rw-r--r-- 1 runner runner    814 Jan  1 13:29 det.py
-rw-r--r-- 1 runner runner    833 Jan  1 13:43 dev.py
-rw-r--r-- 1 runner runner  79705 Jan  1 13:59 dev.txt
-rw-r--r-- 1 runner runner 184703 Jan  1 13:44 fig_01.png
-rw-r--r-- 1 runner runner  48706 Jan  1 13:44 fig_02.png
-rw-r--r-- 1 runner runner  25686 Jan  1 13:44 fig_03.png
-rw-r--r-- 1 runner runner  43362 Jan  1 13:44 fig_04.png
-rw-r--r-- 1 runner runner  45546 Jan  1 13:44 fig_05.png
-rw-r--r-- 1 runner runner  24189 Jan  1 13:44 fig_06.png
-rw-r--r-- 1 runner runner  35869 Jan  1 13:44 fig_07.png
-rw-r--r-- 1 runner runner  18600 Jan  1 13:44 fig_08.png
-rw-r--r-- 1 runner runner  38023 Jan  1 13:44 fig_09.png
-rw-r--r-- 1 runner runner  18152 Jan  1 13:44 fig_10.png
-rw-r--r-- 1 runner runner  17888 Jan  1 13:44 fig_11.png
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat build.py; grep -n "@@\|^md(\|^code(" cells.py | head -120; sed -n "/^##### \['seeds/,\$p" dev.txt | cut -c1-260
```

```
import os,sys,yaml,nbformat as nf,re
W=os.environ["TMPDIR"]+"/w/"; sys.path.insert(0,W)
from cells import C; from texts import T,R,BLOCKED
ROOT=""
cl=yaml.safe_load(open(ROOT+"claims/direito-2021.yaml"))["claims"]; S={c["id"]:c for c in cl}
L={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
ass={k for k,v in R.items() if "on an assumption" in v[1]}
out=lambda i: f"Blocked: {BLOCKED[i]}" if i in BLOCKED else L[R[i][0]]+(" (assumption)" if i in ass else "")
T["HEADER"]=T["HEADER"].replace("@@TABLE@@","\n".join(f"| {c['id']} | {'no' if c['id'] in BLOCKED else 'yes'} | {out(c['id'])} |" for c in cl))
T["SUMMARY"]=T["SUMMARY"].replace("@@SUMTABLE@@","\n".join(f"| {c['statement'].strip()} | {out(c['id'])} |" for c in cl))
nb=nf.v4.new_notebook(); n=0
for k,t,s in C:
    if k=="md":
        m=re.fullmatch(r"@@(?:(Q|R):)?([\w-]+)@@",s)
        if m and m[1]=="Q": c=S[m[2]]; s=f"## {m[2]}\n\n> {c['statement'].strip()}\n\n{c['source']}."
        elif m and m[1]=="R": s=R[m[2]][1].strip()
        elif m: s=T[m[2]].strip()
        cell=nf.v4.new_markdown_cell(s)
    else: cell=nf.v4.new_code_cell(s); cell.metadata["tags"]=t
    n+=1; cell["id"]=f"c{n:03d}"; nb.cells.append(cell)
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -nE "^ *(motion correction|smoothed \(M1\)|unsmoothed|smoothed) .*(in range)" dev.txt | cut -c1-230; sed -n '/^rank correlation/,/^$/p' dev.txt; sed -n '/^peak of the uns/,/fig 4/p' dev.txt; grep -n "finding-sub06" -A12 dev.txt | cut -c1-220;  grep -n "finding-sub01" -A12 dev.txt|cut -c1-200; grep -nE "not at|threshold|box size" dev.txt | head -20 | cut -c1-300
v/bin/python - <<'E'
from PIL import Image
for k,g in enumerate([(1,2,3,4),(5,6,7,8),(9,10,11,12),(13,14,15,16),(17,18,19,20)]):
    for a in (0,2):
        ims=[Image.open(f"fig_{i:02d}.png").convert("RGB") for i in g[a:a+2]]
        w=max(i.width for i in ims); s=Image.new("RGB",(w,sum(i.height for i in ims)+20),"white"); y=0
        for i in ims: s.paste(i,(0,y)); y+=i.height+20
        s.save(f"sh_{k}{a}.png"); print(s.size)
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat docs/protocol.md
```

```
223:motion correction only t>5 voxels    all SS        as timed     mean 0.41 SD 0.15 lowest 0.15 highest 0.64  in range: [True, False, False]  <- first reading
224:motion correction only t>5 voxels    all SS        shifted 6 s  mean 0.43 SD 0.17 lowest 0.09 highest 0.64  in range: [True, False, False]
225:motion correction only t>5 voxels    last SS block as timed     mean 0.37 SD 0.22 lowest 0.08 highest 0.71  in range: [True, False, True]
226:motion correction only t>5 voxels    last SS block shifted 6 s  mean 0.50 SD 0.28 lowest 0.11 highest 1.08  in range: [True, False, False]
227:motion correction only 3,024 mm3 box all SS        as timed     mean 0.30 SD 0.12 lowest 0.13 highest 0.51  in range: [False, False, False]
228:motion correction only 3,024 mm3 box all SS        shifted 6 s  mean 0.31 SD 0.12 lowest 0.02 highest 0.42  in range: [False, False, False]
229:motion correction only 3,024 mm3 box last SS block as timed     mean 0.26 SD 0.14 lowest 0.07 highest 0.49  in range: [False, False, False]
230:motion correction only 3,024 mm3 box last SS block shifted 6 s  mean 0.34 SD 0.19 lowest 0.09 highest 0.67  in range: [False, False, True]
231:smoothed (M1)          t>5 voxels    all SS        as timed     mean 0.24 SD 0.13 lowest 0.01 highest 0.46  in range: [False, False, False]
232:smoothed (M1)          t>5 voxels    all SS        shifted 6 s  mean 0.30 SD 0.11 lowest 0.12 highest 0.46  in range: [False, False, False]
233:smoothed (M1)          t>5 voxels    last SS block as timed     mean 0.25 SD 0.15 lowest 0.01 highest 0.49  in range: [False, False, False]
234:smoothed (M1)          t>5 voxels    last SS block shifted 6 s  mean 0.29 SD 0.16 lowest 0.06 highest 0.51  in range: [False, False, False]
235:smoothed (M1)          3,024 mm3 box all SS        as timed     mean 0.23 SD 0.13 lowest 0.02 highest 0.46  in range: [False, False, False]
236:smoothed (M1)          3,024 mm3 box all SS        shifted 6 s  mean 0.28 SD 0.11 lowest 0.11 highest 0.46  in r
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat attempts/fouke-2025-01.yaml entries/fouke-2025/README.md; cat entries/direito-2021/entry.yaml
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25/tool-results/bmj3g1gtm.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat claims/direito-2021.yaml
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d49d29c7-a38c-446e-b1f6-bfe6dab2de25/tool-results/ba7ryn1e1.txt

Preview (first 2KB):
# Claims for Direito et al. (2021), "Directly Exploring the Neural Correlates of Feedback-Related
# Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback", Frontiers in Human
# Neuroscience, doi:10.3389/fnhum.2020.578119.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text served by PubMed Central (PMC7893090, JATS), with its Methods, legends
# and Table 1. The text cites no supplement, and a search of the publisher's page found none. No PDF
# was supplied, so the images of Figures 1 to 9 were viewed on the publisher's site, for what only
# they show. Values called "read from the figure" are approximate and are not expected values.
#
# Code: the paper links none. It names Turbo-BrainVoyager 3.2, BrainVoyager 21.2, Psychtoolbox-3 and
# "custom MATLAB scripts" that it does not share. Nothing below is settled by code.
#
# Dataset: not opened. Seen before writing: the registry's match record and report, which say that
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; awk '/^## Author/{f=1} /^## Verif/{f=0} f' docs/protocol.md | head -c 29000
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

[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "^## " docs/protocol.md; cat attempts/fouke-2025-01.yaml | cut -c1-900 | head -c 22000
```

```
43:## Reader
199:## Author
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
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
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat entries/fouke-2025/README.md entries/direito-2021/entry.yaml; sed -n 40,1000p claims/direito-2021.yaml | head -c 15000
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 40,1000p claims/direito-2021.yaml | tail -c +15001
```

```
tions rises, peaks and then falls slightly to a plateau.
  source: Results, Neurofeedback Target Modulation, paragraph 4; Figure 5
  quote: >-
    In this subset of 4 participants, the response pattern for the motion imagery conditions, i.e.,
    4OMI and 2OMI, presents an increase, reaches a peak and then a slight decrease to a plateau
  criterion: >-
    Block responses (M5) of the target region in NF1 and NF2, averaged over the participants who
    succeed under text-four-of-ten-modulate. Reproduced when, for 2OMI and for 4OMI, the highest
    value from block onset to 22 s falls after onset and before the last volume of the block, and
    the mean of the block's last four volumes lies below that peak and above the value at onset.
    Partially reproduced when this holds for one condition. The paper does not define the plateau;
    the last four volumes are set here from Figure 5, where the curves are flat from about volume 8
    to 11.
  depends_on:
  - text-four-of-ten-modulate
- id: fig5-peak-4omi-higher
  statement: >-
    In the four participants who modulated the target region, the peak response is higher for
    four-direction than for two-direction motion imagery.
  source: Results, Neurofeedback Target Modulation, paragraph 4; Figure 5
[... 240 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_00.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_02.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_22.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_30.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_32.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_40.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sh_42.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,135p cells.py; sed -n 595,640p cells.py; cat dev.py
```

```
# list of (kind, tags, source). Result texts come from RES, filled after the numbers are known.
C = []
def code(tags, s): C.append(("code", tags, s.strip("\n")))
def md(s): C.append(("md", [], s.strip("\n")))

md("@@HEADER@@")
code([], '''
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[k] = "1"   # one thread per process: four participants run at a time
import itertools
import time
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import nfmt as N

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
BLUE, ORANGE, GRAY, INK = "#257de0", "#f47230", "#9c9c9c", "#191919"   # 2OMI or negative, 4OMI or positive, reference
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 239,246p dev.txt | cut -c1-400; grep -n "atlas(" ~/work/encore-registry/encore-registry/entries/direito-2021/nfmt.py cells.py | head -30; grep -n "peak of the uns" -B3 cells.py | cut -c1-200 | head; sed -n '/^def _atlas/,/^def /p' ~/work/encore-registry/encore-registry/entries/direito-2021/nfmt.py; grep -n "open not" cells.py | cut -c1-300; grep -n "max_move" -A52 dev.txt | cut -c1-110 | head -60; git -C ~/work/encore-registry/encore-registry status --short
```

```
readings that match all three values: 0 of 16
per participant, first reading: {'01': 0.62, '02': 0.37, '03': 0.39, '04': 0.42, '05': 0.38, '06': 0.48, '07': 0.26, '08': 0.64, '09': 0.42, '10': 0.15}

box of the t > 5 region varied (first reading):
  [3, 3, 3] voxels: region 1344 mm3 (816 to 1872), tau mean 0.44 lowest 0.19 highest 0.73  in range: [True, False, True]
  [3, 3, 5] voxels: region 1867 mm3 (1104 to 2976), tau mean 0.41 lowest 0.15 highest 0.66  in range: [True, False, False]
  [5, 5, 7] voxels: region 4085 mm3 (1776 to 6672), tau mean 0.41 lowest 0.15 highest 0.64  in range: [True, False, False]
  [7, 7, 9] voxels: region 6149 mm3 (2208 to 10080), tau mean 0.45 lowest 0.20 highest 0.70  in range: [True, False, True]
entries/direito-2021/nfmt.py:129:def atlas(name, wanted):
entries/direito-2021/nfmt.py:130:    return _atlas(name, tuple(wanted))
entries/direito-2021/nfmt.py:134:def _atlas(name, wanted):
entries/direito-2021/nfmt.py:375:    vol, aff = atlas(name, wanted)
entries/direito-2021/nfmt.py:532:        vol, aff = atlas("juelich", [f"GM_Visual_cortex_V5_{side}"])
cells.py:82:va, aa = N.atlas("harvard_oxford", ["Putamen", "Lateral_Ventric"])
cells.py:219:    vv, a2 = N.atlas("juelich", [f"GM_Visual_cortex_V5_{h}"])
cells.py:444:        vv, a2 = N.atlas(at, w); s.contour(np.arange(-75, 77, 3), np.arange(76, -110, -3), (N.sample(vv.astype("f4"), a2, g, 0) > .5).reshape(sh), [.5], colors=ORANGE, linewidths=1 if "Putamen" in w else 1.8, linestyles="-" if "Putamen" in w else ":")
211-          f"(a) atlas outline {(A > 0).all(1).sum()} of 10 (fewest voxels {A.min()}); (b) lateral patch {(P > 0).all(1).sum()} of 10 (fewest {P.min()})")
212-pk = pd.DataFrame([{"sub": r["sub"], **{f"{h} {k}": v for h in N.SIDES for k, v in (("t", r["loc_t"][r["peaks"][h]].round(1)),
213-      ("MNI", tuple(r["near_mni"][r["peaks"][h]].round().astype(int).tolist())))}} for r in R])
214:print("\\npeak of the unsmoothed map, without spikes or AR (the map used to place the targe
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
s=open("texts.py").read()
def setR(k,o,t):
    global s
    pat=re.compile(r'R\["'+re.escape(k)+r'"\] = \("\w+", """\n.*?"""\)',re.S)
    assert len(pat.findall(s))==1,k
    s=pat.sub(lambda m:f'R["{k}"] = ("{o}", """\n{t}""")',s)
def rep(a,b):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
for a,b in [("**Paper.**","Paper:"),("**Dataset.**","Dataset:"),("**How it is done.**","Method:"),("**Open method details.**","Open method details:"),
 ("**What was checked.**","What was checked:"),("**Limits of the data.**","Limits of the data:"),("**What these show.**","What these show:"),("**four**","four"),
 ("**Blocked.**","Blocked claims:"),("**Differences from the paper's method.**","Differences from the paper's method:"),("**About the dataset.**","About the dataset:")]: rep(a,b)
rep("The target regions the authors drew by hand are not in the dataset, so they are rebuilt.","The target regions the authors drew by hand are not in the dataset, so they are rebuilt. The alignment draws random samples, so it has a fixed seed, and every claim is also judged under four more seeds (section before the summary).")
rep("the covered part shared by all ten ends at z = 54 mm","the part covered in all ten participants ends at about z = 51 mm")
A="reproduced, on an assumption"
setR("fig2-target-identified","reproduced","""**Result: reproduced, on an assumption.** In the primary reading all ten participants have voxels above t = 5 in both hemispheres, inside the atlas outline of V5 (reading a) and in the lateral occipito-temporal patch (reading b). The patch gives 10 of 10 in all eight readings of the map. The outline gives 10 of 10 in six, and 9 of 10 in the two with AR(2) and no spike predictors, which would be partially reproduced. The outline is met narrowly in some participants: the smallest count inside it is one voxel, although the peaks nearby are strong (t = 9.7 to 22.7). The assumption is the use of spike predictors, which the Methods name without giving their rule.""")
setR("text-threshold-tau","not_reproduced","""**Result: not reproduced.** None of the 16 readings gives all three values. With the first reading (motion correction only, voxels above t = 5, mean of all SS, blocks as timed) the mean is 0.41 (paper 0.52), inside its range, but the lowest is 0.15 (paper 0.34) and the highest 0.64 (paper 0.74), both outside. The lowest value is too low in every reading and for every box size tried. With smoothed data, or with the smaller box, the mean is below its range as well. The authors' own regions and thresholds are not in the dataset, so the difference may come from the rebuilt region.""")
setR("text-target-no-condition-difference","reproduced","""**Result: reproduced.** The three-level test finds no difference: F(2,18) = 0.462, p = 0.637 in the primary reading (paper 0.527, 0.599), and p is at least 0.175 in all 20 readings. The effects are small: -0.017% for 2OMI and +0.024% for 4OMI against SI. 2OMI against 4OMI alone is not significant either (p at least 0.098).""")
setR("fig4-success-declines","partially_reproduced","""**Result: partially reproduced.** The group mean falls from training through NF1 to NF2 and then rises a little in the transfer run (primary: 1.22, 0.88, -0.18, 0.14). It does not fall at every step in any of the 16 readings. The transfer mean is below the training mean in all 16. No slope over runs is significant (lowest p = 0.13); the paper reports no test and calls it a trend.""")
setR("text-four-of-ten-modulate","reproduced","""**Result: reproduced, on an assumption.** In the primary reading, with both runs in one GLM, 4 participants modulate the region (01, 07, 09, 10), with a one-sided and with a two-sided test. The count depends on choices the paper does not state: 24 of 32 combinations of smoothing, region, spikes, serial correlation and side give exactly 4 for some way of combining the runs. The other 8, all with smoothed data and no correction for serial correlation, give only 3 or 5. The assumption is that correction, AR(2).""")
setR("fig5-response-shape","partially_reproduced","""**Result: partially reproduced.** For 4OMI the response rises, peaks at 10 s and falls to a lower plateau in all 32 readings. For 2OMI it does not in any: the highest value comes at the end of the block (20 or 22 s).""")
setR("fig5-peak-4omi-higher","reproduced","""**Result: reproduced, on an assumption, and weakly.** In the primary reading the two peaks are almost tied (0.135% for 4OMI, 0.130% for 2OMI), and 4OMI is higher in 2 of 4 participants. 4OMI is higher in 24 of 32 readings, by up to 0.060% with unsmoothed data. The other 8, smoothed and without AR(2), put 2OMI higher by 0.004 to 0.007%, in the three participants who succeed there. The 2OMI maximum is the late rise at the end of the block; up to 14 s, 4OMI reaches 0.135% and 2OMI 0.040%. The assumption is AR(2), which decides who counts as successful.""")
setR("fig6-threshold-unrelated-to-success","not_reproduced","""**Result: not reproduced, on an assumption, and by a hair.** In the primary reading the correlation is not significant in NF1 (r = -0.320, p = 0.37), and is just significant in NF2 (r = -0.633, p = 0.049), where the criterion allows neither to be. The paper has 0.032 and 0.229. Only 5 of the 128 combinations of readings give a significant correlation, and the primary one, fixed before this result was seen, is among them. Under three of the five seeds of the alignment the same reading gives r = -0.59 in NF2, which is not significant (section before the summary). The thresholds are rebuilt here and do not match the paper's (text-threshold-tau). This is weak evidence against the claim.""")
setR("table1-condition-clusters","partially_reproduced","""**Result: partially reproduced, on an assumption.** The map has many surviving clusters, and 11 of the 15 positions of Table 1 lie within 8 mm of one (rule a; 10 to 13 over the eight readings of the map). By the named atlas region (rule b) 13 are found, which would count as reproduced. Rule (a) is adopted because it uses the positions the paper prints, and because large clusters overlap a broad region easily. Not found under rule (a) are the two middle frontal positions, left precuneus and left middle temporal. The middle frontal ones cannot be tested by position: no voxel within 8 mm of them is covered in all ten participants. As a reference, 48% of all covered positions are within 8 mm of a cluster, so about 7 of 15 would be expected by chance. Without sub-06 the count is 12. The count is at the limit of the criterion: two of the five seeds of the alignment give 12, which is reproduced.""")
setR("fig3-reward-salience-clusters","reproduced","""**Result: reproduced, on an assumption.** All five clusters are found under rule (a), the rule adopted for Table 1, in all eight readings of the map. Peak F within 8 mm is 13.5 (left ventral striatum), 10.9 (left putamen), 12.3 (right thalamus/putamen), 13.6 (left IFG/insula) and 63.8 (right precentral), against a threshold of 6.9. The right precentral cluster reaches the inferior frontal gyrus or anterior insula, as the criterion asks (171 voxels). Under rule (b) the left striatal cluster is missed in six of the eight readings, as it lies at the midline beside the atlas outline, which would make the outcome partial.""")
setR("fig7ab-putamen-active","reproduced","""**Result: reproduced.** Both putamina are above the SI mean in both conditions in all 8 readings. Peaks are 0.14 to 0.28%. Averaged over the block the increase is small for 2OMI (0.02 to 0.03%, not different from zero over participants, p = 0.43 and 0.44) and clearer for 4OMI (0.06 to 0.08%, p = 0.008 and 0.012).""")
setR("fig7ab-putamen-4omi-greater","reproduced","""**Result: reproduced.** 4OMI exceeds 2OMI in both putamina in all 8 readings, by 0.04 to 0.11%. In the clusters the difference is also consistent over participants (8 to 10 of 10; paired t-tests p = 0.002 to 0.017). The clusters were selected by a test of differences between the conditions, so these p-values are optimistic; the sphere readings do not depend on that selection.""")
setR("fig7cd-insula-4omi-greater","partially_reproduced","""**Result: partially reproduced, on an assumption.** Both insular regions are active in both conditions, and 4OMI exceeds 2OMI on both sides, in all 16 readings of the two measures. The difference is not smaller than in the putamen in 12 of them, including all with the clusters found here (0.054 against 0.051% for the block mean), which are the regions the paper describes. Only with spheres on the left and the frontal and insular part on the right is it smaller, as the paper says (4 readings). The assumption is the use of the clusters. Insula and putamen differ little, by at most 0.018%.""")
setR("fig7ef-dmn-deactivation","reproduced","""**Result: reproduced.** Both regions are below the SI mean in both conditions in all 8 readings. The block mean is -0.12 to -0.19% in the right posterior cingulate and -0.05 to -0.08% in the left middle temporal gyrus. The second is weaker: over participants it differs from zero for 2OMI (p = 0.011) and not for 4OMI (p = 0.064). No cluster was found near the middle temporal position, so its region is the sphere in every reading.""")
setR("fig9-valence-betas","partially_reproduced","""**Result: partially reproduced, on an assumption.** With cues in motion-imagery blocks, the positive beta is higher in all six regions in all readings. In the primary reading (clusters, feedback events only, paired t-test) the difference is significant in 3 of 6: right putamen, right insula and left middle temporal. It is short of it in left putamen and left insula (both p = 0.056) and right posterior cingulate (p = 0.185). Other paired readings with these cues give 1 to 5 of 6. A fixed-effects test over all runs reaches significance in all six in some readings (2 of 8 with AR(2), and the cluster reading without it). With all cues, static blocks included, there is no consistent difference, and the claim would not be reproduced. Cues in motion-imagery blocks are adopted because the panels of Figure 8, which Figure 9 complements, are labelled so. The result rests on nine participants.""")
setR("text-ventral-striatum-valence","reproduced","""**Result: reproduced, on an assumption.** In the left ventral striatum the response to positive cues is higher in all 8 readings, and with cues in motion-imagery blocks the betas differ (cluster 0.15 against -0.39%, paired p = 0.045; sphere p = 0.032; n = 9). The significance needs the AR(2) correction and the motion-imagery cues: with those cues and a paired test it holds in all 8 readings with AR(2) and in none without, and with all cues in none. As for the other regions, the difference starts before the cue: the curve for negative cues is lowest 2 s before it.""")
rep("The left and right insular clusters are one and the same cluster here, so a third reading takes the right side's part in the inferior frontal gyrus and anterior insula.","The right insular entry is part of a large precentral cluster, in Table 1 and here, so a third reading takes only that cluster's part in the inferior frontal gyrus and anterior insula.")
s=s.replace('T["SUMMARY"] = """','''T["SEEDS"] = """
## The alignment's seed

The alignment to MNI space samples points at random. The cell below repeats it under the claim seed and four more (plus 1000, 2000, 3000 and 4000), and judges every claim again in its primary reading. One alignment serves all claims, so they share one seed, that of the first claim. The brains move by 1 to 3 mm in the target area between seeds. Two outcomes depend on this: fig6-threshold-unrelated-to-success, not reproduced under the claim seed and one other and reproduced under three, and table1-condition-clusters, partially reproduced under the claim seed and two others and reproduced under two. All others are the same under all five. The outcomes recorded are those of the claim seed.
"""
T["SUMMARY"] = """''')
rep("and outcomes that depend on one are marked as resting on an assumption.","and outcomes that depend on one are marked as resting on an assumption. Two outcomes also change with the seed of the alignment (previous section).")
open("texts.py","w").write(s)
c=open("cells.py").read()
c=c.replace('fig.suptitle("Surviving clusters (blue, F; gray line: covered in all). Table 1 positions: filled orange within 8 mm of a cluster, open not", fontsize=9)','fig.suptitle("Surviving clusters (blue, F; gray line: covered in all)\\\\nTable 1 positions: filled orange if within 8 mm of a cluster, open if not", fontsize=9)')
open("cells.py","w").write(c)
b=open("build.py").read(); open("build.py","w").write(b)
E
grep -n "Surviving clusters (blue, F" cells.py; grep -n "—\|rather\|\*\*" texts.py | grep -v "Result" ; grep -n "mean distance\|rule" cells.py | head
E=~/work/encore-registry/encore-registry; sed -i 's/runtime_minutes: 15/runtime_minutes: 25/' $E/entries/direito-2021/entry.yaml
cd $E; $TMPDIR/w/v/bin/python $TMPDIR/w/build.py && python3 tools/entry.py check entries/direito-2021; date -u
```

```
421:fig.suptitle("Surviving clusters (blue, F; gray line: covered in all)\\nTable 1 positions: filled orange if within 8 mm of a cluster, open if not", fontsize=9)
30:# Method readings. Each is (smoothed data, region rule, spike predictors, AR(2) correction).
434:        for rule, f5 in zip(("(a)", "(b)"), five_found(L_[mv])): print(f"{'spikes' if sp else 'no spikes':<10}{'AR(2)' if ar else 'no AR':<6} at least {mv:>2} voxels, rule {rule}: {sum(f5)} of 5; missing {[n for n, x in zip(five, f5) if not x]}{'  <- primary' if (sp, ar, mv, rule) == (True, True, 10, '(a)') else ''}")
610:print("mean distance of the target area's voxels from their place under the first seed, mm, largest participant:", {s: round(max(v), 2) for s, v in shift.items()})
{'fig2-target-identified': ('reproduced', True), 'text-threshold-tau': ('not_reproduced', False), 'text-target-no-condition-difference': ('reproduced', False), 'fig4-success-declines': ('partially_reproduced', False), 'text-four-of-ten-modulate': ('reproduced', True), 'fig5-response-shape': ('partially_reproduced', False), 'fig5-peak-4omi-higher': ('reproduced', True), 'fig6-threshold-unrelated-to-success': ('not_reproduced', True), 'table1-condition-clusters': ('partially_reproduced', True), 'fig3-reward-salience-clusters': ('reproduced', True), 'fig7ab-putamen-active': ('reproduced', False), 'fig7ab-putamen-4omi-greater': ('reproduced', False), 'fig7cd-insula-4omi-greater': ('partially_reproduced', True), 'fig7ef-dmn-deactivation': ('reproduced', False), 'fig8-positive-stronger': ('reproduced', False), 'fig9-valence-betas': ('partially_reproduced', True), 'text-ventral-striatum-valence': ('reproduced', True)} set()
0 error(s)
Fri Jan  1 14:02:37 UTC 2027
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/, on an assumption, and by a hair\./, on an assumption, and only just./; s/The brains move by 1 to 3 mm in the target area between seeds\./Between seeds the target area moves by up to 1 to 3 mm in the participant who changes most./' $TMPDIR/w/texts.py
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py >/dev/null
cat > entries/direito-2021/README.md <<'E'
# Direito et al. (2021) from OpenNeuro ds004142

Tests the findings of [Direito et al. (2021)](https://doi.org/10.3389/fnhum.2020.578119) on
[ds004142](https://openneuro.org/datasets/ds004142/versions/1.0.1), version 1.0.1, which holds the
localizer and four imagery runs of ten participants who learned to raise the activity of the visual
motion area hMT+/V5 with spoken feedback.

| Claim | Outcome |
|---|---|
| The localizer finds hMT+/V5 on both sides in all ten participants | Reproduced (assumption) |
| Mean feedback threshold 0.52%, from 0.34 to 0.74% | Not reproduced |
| Target region does not differ between two and four directions | Reproduced |
| Modulation weakens from run to run | Partially reproduced |
| 4 of 10 participants modulate the target region | Reproduced (assumption) |
| The response rises, peaks and falls to a plateau | Partially reproduced |
| The peak is higher for four directions | Reproduced (assumption) |
| The threshold is unrelated to modulation | Not reproduced (assumption, depends on the seed) |
| 15 clusters differ between the imagery conditions | Partially reproduced (assumption, depends on the seed) |
| Ventral striatum, putamen and anterior insula are among them | Reproduced (assumption) |
| Both putamina are active during motion imagery | Reproduced |
| Both putamina respond more to four directions | Reproduced |
| The same, less evident, in both anterior insulae | Partially reproduced (assumption) |
| Posterior cingulate and middle temporal gyrus are deactivated | Reproduced |
| Striatum and insula respond more to positive feedback | Reproduced |
| Cue betas are higher for positive feedback in six regions | Partially reproduced (assumption) |
| The ventral striatum tells positive from negative feedback | Reproduced (assumption) |
| Volume of the target masks; debriefing reports | Blocked: data missing |
| Weaker modulation than in Sousa et al. (2016) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on a choice the paper leaves open. The notebook shows the
result under every reading. The paper's software (BrainVoyager) cannot run here, so its steps are
rebuilt in Python and ANTs, and the hand-drawn target regions are rebuilt around each localizer
peak.

Checks made on the data: participants' sex and ages against the paper, blocks and cue times in every
run, duplicated images, auditory responses to the cue times in the runs with and without feedback,
and the logged valence against the target region's signal. Problems found: all five functional files
of sub-06 are cut short, the target regions and thresholds are absent, and the condition labels are
not described (`two_directions` is the paper's four directions). The attempt record, with the reasons
and the differences from the paper's method, is
[`attempts/direito-2021-01.yaml`](../../attempts/direito-2021-01.yaml).

- `reproduce_direito_2021.ipynb`: the analysis. It takes about 25 minutes: 10 to stream and
  preprocess the images, and most of the rest to repeat the alignment under five seeds.
- `nfmt.py`: loading the files, preprocessing, run models, target and network regions, and the group
  map. Other notebooks on this dataset can import it.
E
date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sleep 2; (time python3 tools/entry.py all entries/direito-2021) 2>&1 | tail -15; date -u
```

```
Fri Jan  1 14:02:54 UTC 2027
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/mkatt.py <<'E'
import yaml,os,sys
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
NB="reproduce_direito_2021.ipynb"
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
D.increase_indent=lambda s,flow=False,indentless=False: yaml.SafeDumper.increase_indent(s,flow,True)
SAME="Rebuilt pipeline, see fig2-target-identified."
REG="Regions are this attempt's clusters and 8 mm spheres at Table 1's coordinates (the criterion's readings), moved from Talairach to MNI with the inverse of the Lancaster et al. (2007) transform."
S06="sub-06 is analysed on its complete volumes, about 191 to 193 of 275 per imagery run, because its files are truncated."
AR="Assumed serial correlation correction AR(2). The paper is silent; the BrainVoyager User's Guide gives AR(2) as the default since QX 2.4, and the paper used BrainVoyager 21.2 (Methods)."
SPK="Assumed spike rule, one predictor per volume with framewise displacement above 0.5 mm. Methods, Statistical Analysis includes spike predictors and gives no rule."
CUE="Assumed events, cues in motion-imagery blocks, because Figure 8's panels are labelled \"in motion conditions\" and Figure 9 complements it. The criterion names all cues as the other reading."
CLU="Assumed regions, the clusters found here, because the legend of Figure 7 says the regions are the clusters of the ANOVA. Spheres are the other reading."
Q=" Question for the paper's authors, "
o=[]
def add(c,out,notes,dev=None,**k):
    d=dict(claim=c,outcome=out)
    if out=="blocked": d["blocked_by"]="data_missing"
    else: d["notebook"]=NB; d["output"]="claim:"+c
    d.update(k); d["notes"]=notes
    if dev: d["deviations"]=dev
    o.append(d)
R,P,N="reproduced","partially_reproduced","not_reproduced"
SS=" Same outcome under all five alignment seeds"
add("fig2-target-identified",R,"Primary reading (smoothed, spike predictors, AR(2)), voxels above t = 5 in both hemispheres in 10 of 10 participants, inside the atlas outline of V5 (reading a, fewest 1 voxel) and in the lateral occipito-temporal patch (reading b, fewest 38). Reading b gives 10 of 10 in all eight readings of the map. Reading a gives 10 in six and 9 in the two with AR(2) and no spike predictors, which would be partially reproduced. Peak t of the unsmoothed map is 9.7 to 22.7."+SS+" (10, 10, 10, 10, 10 of 10)."+Q+"which rule defined a spike, and was a correction for serial correlation used?",
 ["Turbo-BrainVoyager 3.2 and BrainVoyager 21.2 (Methods) cannot run here. Their steps are rebuilt in Python (slice timing, rigid motion correction to the first localizer volume, removal of a linear trend and 2 Fourier cycles, 8 mm smoothing, GLM with a two-gamma response and six motion parameters), with parameters from Methods, Data Processing and Statistical Analysis.",
  "Brains are aligned to MNI152 with a 12-parameter affine (ANTs), where the paper used Talairach space.",
  "The alignment samples at random. One seed serves all claims, crc32 of this claim's key modulo 2^31, as the software takes a 31-bit seed; the four others add 1000 to 4000.",
  "The atlas outline is the Juelich V5 map at 25% probability, a standard threshold.",SPK,AR,S06],assumed=True)
add("text-target-volume","blocked","The criterion tests the authors' own masks. Version 1.0.1 holds no mask, region or derived file (cell finding-no-masks-thresholds), and the paper links none. A rebuilt mask cannot test the volume, as its size is set from it.")
add("text-threshold-tau",N,"First reading (motion correction only, voxels above t = 5, all SS, blocks as timed), mean 0.41 (SD 0.15), lowest 0.15, highest 0.64. The mean is in its range and the two extremes are not. None of 16 readings matches all three values; the means run from 0.23 to 0.50, and the lowest value is at most 0.15, and at most 0.20 over four other box sizes. Mean, lowest and highest under the five seeds are 0.41, 0.15, 0.64; 0.41, 0.15, 0.64; 0.42, 0.15, 0.72; 0.43, 0.15, 0.72; 0.42, 0.15, 0.72, not reproduced in all. The thresholds the authors used are not in the dataset, and the difference may come from the rebuilt region."+Q+"what was the box's size and rule, and which baseline and volumes set tau? The individual thresholds would settle the claim.",
 ["The target region is rebuilt as the voxels above t = 5 in a box at the localizer peak on each side (criterion, M2 readings a and b), in place of a box drawn by hand (Methods, Neurofeedback Target Delineation).",SAME],measured=[0.41,0.15,0.64])
add("text-target-no-condition-difference",R,"Primary F(2,18) = 0.462, p = 0.637 (paper 0.527, 0.599). In 20 readings p is at least 0.175. 2OMI is -0.017% and 4OMI +0.024% against SI. 2OMI against 4OMI alone has p of at least 0.098. F under the five seeds 0.46, 0.46, 0.44, 0.43, 0.44 (p 0.64 to 0.65), reproduced in all.",
 ["Target region rebuilt, see text-threshold-tau.",SAME,S06])
add("fig4-success-declines",P,"Group mean t for training, NF1, NF2 and transfer is 1.22, 0.88, -0.18, 0.14 (paper about 1.6, 1.1, 0.5, 0.3). The transfer mean is above NF2 and below training in all 16 readings. Slope -0.43 per run, p = 0.13. Without sub-06 1.53, 1.01, -0.13, 0.40. Under the five seeds training is 1.22 to 1.25, NF1 0.86 to 0.88, NF2 -0.21 to -0.18 and transfer 0.07 to 0.14, partially reproduced in all.",
 ["Target region rebuilt, see text-threshold-tau.",SAME,S06])
add("text-four-of-ten-modulate",R,"4 participants (01, 07, 09, 10) with NF1 and NF2 in one GLM (reading a), one-sided and two-sided. In the primary reading significant in both runs 3, in either 5, NF1 5, NF2 3. Over 32 method choices, 24 give exactly 4 for some way of combining the runs; the 8 with smoothed data and no serial correlation correction give only 3 or 5."+SS+" (4, 4, 4, 4, 4)."+Q+"how did the two runs make one verdict, was the test one-sided, was the region's data smoothed, and was serial correlation corrected?",
 ["Target region rebuilt, see text-threshold-tau.",AR,"Assumed smoothed data for the target region, as Methods, Data Processing describes one offline pipeline; unsmoothed data also give 4.","Assumed a one-sided test, as the contrast is written with \">\"; two-sided also gives 4.",S06],measured=4,assumed=True)
add("fig5-response-shape",P,"Over participants 01, 07, 09 and 10, 4OMI peaks at 10 s (0.135%) and its last four volumes average 0.086, above onset (-0.145). 2OMI peaks at 22 s (0.130%), the last volume of the block, so it fails. The same in all 32 readings and under all five seeds (2OMI fails, 4OMI holds).",
 ["Target region rebuilt, see text-threshold-tau.",SAME])
add("fig5-peak-4omi-higher",R,"Peaks 0.135% for 4OMI and 0.130% for 2OMI (paper about 0.27 and 0.18%); 4OMI higher in 2 of 4 participants. 4OMI is higher in 24 of 32 readings, by up to 0.060%; in the 8 with smoothed data and no AR(2), 2OMI is higher by 0.004 to 0.007%. The difference under the five seeds is +0.0052, +0.0052, +0.0006, +0.0006, +0.0006, reproduced in all, by a very small margin. The 2OMI maximum is a late rise; up to 14 s the peaks are 0.135 and 0.040%."+Q+"which four participants enter Figure 5, and was their region's data smoothed?",
 ["Target region rebuilt, see text-threshold-tau.",AR+" It decides which participants enter the curves.",SAME],assumed=True)
add("fig6-threshold-unrelated-to-success",N,"Primary reading r = -0.320 (p = 0.37) in NF1 and -0.633 (p = 0.049) in NF2 (paper 0.032 and 0.229). The NF2 correlation is just past the limit of 0.63 for ten participants. 5 of 128 combinations of readings have a significant correlation. r in NF1 and NF2 under the five seeds is -0.32, -0.63; -0.32, -0.63; -0.22, -0.59; -0.22, -0.59; -0.22, -0.59, so the claim is reproduced under three. The thresholds are rebuilt and do not match the paper's (text-threshold-tau). Weak evidence against the claim."+Q+"the same as for text-threshold-tau and text-four-of-ten-modulate; the individual thresholds and t-values would settle it.",
 ["Thresholds and target region rebuilt, see text-threshold-tau.","Assumed the first reading of tau (motion correction only, as tau was set during the session) and the primary reading of the modulation t (smoothed, spike predictors, AR(2)). Both were fixed before this outcome was known; 123 of 128 combinations would reproduce the claim.",S06],assumed=True,seed_sensitive=True)
add("table1-condition-clusters",P,"11 of 15 Table 1 clusters have a surviving cluster within 8 mm (rule a), 13 by named region (rule b, which would be reproduced). Over eight readings of the map rule a gives 10 to 13 and rule b 13 or 14. Not found by rule a are right and left middle frontal, left precuneus/cuneus and left middle temporal; no voxel within 8 mm of the two middle frontal positions is covered in all ten participants. 48% of covered positions lie within 8 mm of a cluster, so about 7 of 15 are expected by chance. The map has 22 clusters of 10 voxels or more, F threshold 6.9. Rule a under the five seeds gives 11, 11, 12, 11, 12, so the claim is reproduced under two. Without sub-06 the count is 12. Table 1's peaks were not judged.",
 ["Assumed matching rule a. It uses the positions the paper prints, and large clusters overlap a broad region easily (rule b).",SPK,AR,"The map is made on a 3 mm grid. The 1 mm reading of the 10-voxel rule (10 mm3) is approximated by keeping every 3 mm voxel.","The two runs are averaged per participant and condition, as F(2,18) in Figure 3 needs.","Coordinates moved to MNI, see fig2-target-identified.",S06],assumed=True,seed_sensitive=True)
add("fig3-reward-salience-clusters",R,"5 of 5 under rule a in all eight readings of the map. Peak F within 8 mm is 13.5 (left striatum), 10.9 (left putamen), 12.3 (right thalamus/putamen), 13.6 (left IFG/insula) and 63.8 (right precentral), threshold 6.9. The right precentral cluster has 171 voxels in the inferior frontal gyrus or anterior insula. Under rule b the left striatal cluster is missed in six of eight readings, which would be partially reproduced."+SS+" (5, 5, 5, 5, 5).",
 ["Assumed matching rule a, see table1-condition-clusters.",SAME,S06],assumed=True)
add("fig7ab-putamen-active",R,"All 8 readings are above zero for both conditions and sides. Cluster means over the block are left 0.026 and 0.075%, right 0.022 and 0.076% (2OMI, 4OMI); peaks are 0.138 to 0.277%. Over participants the 2OMI mean (spheres) does not differ from zero (p = 0.43 and 0.44). The 2OMI means (left, right) under the five seeds are 0.026, 0.022; 0.027, 0.021; 0.028, 0.021; 0.028, 0.020; 0.027, 0.022, reproduced in all.",[REG,SAME,S06])
add("fig7ab-putamen-4omi-greater",R,"4OMI exceeds 2OMI on both sides in all 8 readings, by 0.042 to 0.111%. Paired t-tests in the clusters have p of 0.002 to 0.017, which are optimistic, as the clusters were selected by a test of the same conditions. Cluster mean differences (left, right) under the five seeds are 0.049, 0.054; 0.048, 0.053; 0.048, 0.054; 0.048, 0.053; 0.048, 0.054, reproduced in all.",[REG,SAME,S06])
add("fig7cd-insula-4omi-greater",P,"Activity is above zero and 4OMI exceeds 2OMI on both sides in all 16 readings. The difference averaged over sides is 0.054% in the insular clusters and 0.051% in the putamen, so it is not smaller. 12 readings agree, and 4 (spheres, with the right side's frontal and insular part) give a smaller difference and would be reproduced. Insula and putamen under the five seeds are 0.054, 0.051; 0.054, 0.051; 0.054, 0.051; 0.059, 0.051; 0.055, 0.051, partially reproduced in all."+Q+"how was the response of these regions measured when it was called less evident?",
 [CLU,REG,S06],assumed=True)
add("fig7ef-dmn-deactivation",R,"Both regions are below zero in all 8 readings. Block means are -0.117 to -0.186% (right posterior cingulate) and -0.049 to -0.082% (left middle temporal). The 4OMI mean of the middle temporal region does not differ from zero over participants (p = 0.064). The values nearest zero in the two regions under the five seeds are -0.117, -0.049; -0.118, -0.046; -0.121, -0.041; -0.127, -0.041; -0.123, -0.045, reproduced in all.",[REG,"No cluster was found within 8 mm of the middle temporal position, so its region is the sphere in every reading.",S06])
add("fig8-positive-stronger",R,"Positive exceeds negative in 4 of 4 regions in all 16 readings, from 77 positive cues (9 participants) and 242 negative cues (10). The curves differ already before the cue, as valence was chosen from the preceding signal, so this is not evidence of a response to the cue alone."+SS+" (4, 4, 4, 4, 4 of 4).",[REG,"The cues logged at the scan are used (criterion, M6).","sub-06 has no positive cue in a motion-imagery block within its recorded volumes."])
add("fig9-valence-betas",P,"Primary reading (clusters, feedback events only, paired t-test, n = 9), positive higher in 6 of 6 and significant in 3 (right putamen p = 0.029, right insula 0.026, left middle temporal 0.034; left putamen and left insula 0.056, right posterior cingulate 0.185). Significant regions under the five seeds are 3, 3, 5, 4, 5, partially reproduced in all. The fixed-effects test reproduces the claim in 2 of 8 readings with AR(2), and with the clusters and no AR(2). With all cues no reading reproduces it, even in part."+Q+"what do the asterisks of Figure 9 mark, by which test, and do cues in static-imagery blocks enter?",
 [CUE,"Assumed a paired t-test over participants, as the paper describes one positive and one negative beta per participant (Results, Interpreting the Valence of the Feedback, paragraph 2).",CLU,AR,"sub-06 has no positive cue in its recorded volumes, so n = 9."],assumed=True)
add("text-ventral-striatum-valence",R,"The cue response is higher for positive cues in all 8 readings. Betas 0.15 and -0.39%, paired p = 0.045, n = 9 (sphere p = 0.032). With these cues the paired test is significant in all 8 readings with AR(2) and in none of 8 without; with all cues in none. Fixed effects in the cluster give p = 0.094. p under the five seeds is 0.045, 0.026, 0.022, 0.033, 0.021, reproduced in all. The curves differ before the cue, as for fig8-positive-stronger."+Q+"which analysis supports the statement on the ventral striatum?",
 [CUE,"Assumed a paired t-test, see fig9-valence-betas.",AR,REG],assumed=True)
add("text-worse-than-previous-study","blocked","Needs the t-values of Sousa et al. (2016), doi:10.1371/journal.pone.0155961. That article prints none, and its data availability statement says the data cannot be made public. The success rates are 40% here (4 of 10) against the 85% and 75% the paper quotes, and do not settle the claim.")
add("text-debriefing-distracting","blocked","No debriefing report is in the dataset (cell finding-no-masks-thresholds lists its files other than images and events), and the paper links none.")
V=["1.0.0","1.0.1"]
def f(kind,sev,tag,st,**k): return dict(kind=kind,**({"about":"data"}),severity=sev,statement=st,notebook=NB,output=tag,**k)
F=[f("format_error","major","finding-sub06-truncated","All five functional files of sub-06 are cut off. Their gzip streams have no end and hold 192.9 of 200 volumes (localizer) and 190.7, 191.2, 193.1 and 191.8 of 275 (imagery runs). The checksums match the archive's, so the files were deposited this way. About 30% of each imagery run is missing, and readers that need the whole file fail.",versions=V),
 f("data_missing","major","finding-no-masks-thresholds","The target regions drawn by hand, the individual feedback thresholds and any derived data are not in the dataset. The analysis of the target region cannot be repeated exactly, and the region's volume cannot be tested.",versions=V),
 f("metadata_insufficient","major","finding-condition-names","No events.json describes the event labels. two_directions stands for the condition the paper calls four directions (two axes of motion), and vertical for its two directions, so read literally the labels swap the paper's conditions. Feedback runs use other names for the same conditions (CrossMoving, VerticalMoving).",versions=V),
 f("metadata_insufficient","minor","finding-cues-only","The event files of the two feedback runs list only the one-second cues, not the 22 s blocks. Blocks must be rebuilt from the names and times of the cues.",versions=V),
 f("metadata_error","minor","finding-sub01-protocol-name","The sidecars of sub-01's two feedback runs name the protocols MTRun1 and MTRun2, where all other participants have MTRun2 and MTRun3. The auditory response to the cue times shows that both are feedback runs.",versions=V)]
def p(kind,st): F.append(dict(kind=kind,about="paper",statement=st))
p("methods_unavailable","Target region and threshold. What were the box's size and rule, was the region's data smoothed in the offline analysis, and which baseline and which volumes set tau? (text-threshold-tau, fig6-threshold-unrelated-to-success, fig5-peak-4omi-higher)")
p("methods_unavailable","Test of modulation. How did NF1 and NF2 make one verdict per participant, was the test one-sided, which rule defined the spike predictors, and was serial correlation corrected? Assumed here are one GLM, one-sided, framewise displacement above 0.5 mm, and AR(2). (fig2-target-identified, text-four-of-ten-modulate, fig5-peak-4omi-higher, fig6-threshold-unrelated-to-success, table1-condition-clusters)")
p("methods_unavailable","Feedback events. What do the asterisks of Figure 9 mark and by which test, do cues in static-imagery blocks enter, and which analysis supports the statement on the left ventral striatum? (fig9-valence-betas, text-ventral-striatum-valence)")
p("methods_unavailable","Insula and putamen. How was the block response measured when the insular pattern was called less evident? (fig7cd-insula-4omi-greater)")
p("paper_inconsistency","The ANOVA of the target region is described as comparing two conditions, but F(2, 18) needs three. Methods give the imagery contrast as 2OMS + 4OMS > baseline, though imagery runs have no such blocks, and the legend of Figure 6 has \"<\" where the text has \">\". Table 1 calls z-score a column whose values fit the F scale of Figure 3.")
import yaml as y
order=[c["id"] for c in y.safe_load(open("claims/direito-2021.yaml"))["claims"]]; o.sort(key=lambda d:order.index(d["claim"])); assert len(o)==len(order)
from texts import R as T, BLOCKED
for d in o:
    if d["claim"] in T: assert T[d["claim"]][0]==d["outcome"] and ("on an assumption" in T[d["claim"]][1])==bool(d.get("assumed")),d["claim"]
for d in o:
    for k in [d["notes"],*d.get("deviations",[])]: assert "—" not in k and "rather" not in k
A=dict(schema_version=3,id="direito-2021-01",datasets=[dict(archive="openneuro",id="ds004142",version="1.0.1",doi="10.18112/openneuro.ds004142.v1.0.1",relation="primary")],
 paper="doi:10.3389/fnhum.2020.578119",date="2027-01-01",entry="direito-2021",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),
  runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53134473955")),outcomes=o,findings=F)
open("attempts/direito-2021-01.yaml","w").write(yaml.dump(A,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/mkatt.py && head -60 attempts/direito-2021-01.yaml; cat papers/datasets/direito-2021.yaml; ls tools; grep -n "add_parser" tools/*.py | head -30
```

```
Installed kernelspec registry-direito-2021 in executed/direito-2021/.venv/share/jupyter/kernels/registry-direito-2021
0 error(s)
pass  reproduce_direito_2021.ipynb  (1273 s)

real	21m36.179s
user	64m57.082s
sys	1m52.411s
Fri Jan  1 14:24:32 UTC 2027
```

```
schema_version: 3
id: direito-2021-01
datasets:
-
archive: openneuro
id: ds004142
version: 1.0.1
doi: 10.18112/openneuro.ds004142.v1.0.1
relation: primary
paper: doi:10.3389/fnhum.2020.578119
date: '2027-01-01'
entry: direito-2021
provenance:
kind: agent
accountable:
name: CatalystNeuro
agent:
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-21
[... 110 more lines not kept]
```

**Agent**

The clean run passed in 21 minutes. Next I'll compare it with the development run and look at its plots.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/increase_indent(s,flow,True)/increase_indent(s,flow,False)/' $TMPDIR/w/mkatt.py; $TMPDIR/w/v/bin/python $TMPDIR/w/mkatt.py; sed -n 1,40p attempts/direito-2021-01.yaml
cat > $TMPDIR/w/cmp.py <<'E'
import nbformat,base64,os,io,difflib,glob,re
W=os.environ["TMPDIR"]+"/w/"; nb=nbformat.read("executed/direito-2021/reproduce_direito_2021.ipynb",4)
t="";n=0; os.makedirs(W+"ex2",exist_ok=True)
for c in nb.cells:
    if c.cell_type!="code": continue
    t+=f"\n##### {c.metadata.get('tags')}\n"
    for o in c.outputs:
        if o.output_type=="stream": t+=("[STDERR] " if o.name=="stderr" else "")+o.text
        elif o.output_type=="error": print("ERR",o.ename)
        elif "image/png" in o.data: n+=1; open(W+f"ex2/f{n:02d}.png","wb").write(base64.b64decode(o.data["image/png"]))
open(W+"ex2/text.txt","w").write(t); print(n,"figures; stderr:", "STDERR" in t)
cl=lambda s:[l.rstrip() for l in s.splitlines() if l.strip() and not re.match(r"\[\d+s, fig|##### ",l)]
d=[l for l in difflib.unified_diff(cl(open(W+"dev.txt").read()),cl(t),lineterm="",n=0) if not l.startswith("@@")]
print(len(d),"lines differ"); print("\n".join(x[:230] for x in d[:60]))
from PIL import Image
for k in range(0,n,2):
    ims=[Image.open(W+f"ex2/f{i:02d}.png").convert("RGB") for i in range(k+1,min(k+3,n+1))]
    s=Image.new("RGB",(max(i.width for i in ims),sum(i.height+15 for i in ims)),"white"); y=0
    for i in ims: s.paste(i,(0,y)); y+=i.height+15
    s.save(W+f"ex2/s{k//2}.png")
E
$TMPDIR/w/v/bin/python $TMPDIR/w/cmp.py; python3 tools/entry.py check entries/direito-2021; git status --short
```

```
schema_version: 3
id: direito-2021-01
datasets:
  - archive: openneuro
    id: ds004142
    version: 1.0.1
    doi: 10.18112/openneuro.ds004142.v1.0.1
    relation: primary
paper: doi:10.3389/fnhum.2020.578119
date: '2027-01-01'
entry: direito-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 44 more lines not kept]
```

**Agent**

Every printed result matches the development run, so the seeded alignment repeats in a separate process. Now I'll look at the executed plots.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2/s9.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; awk '/^## Author/{f=1} /^## Repeat/{f=0} f' docs/protocol.md | tail -c +28800 | head -c 16000; grep -n "need.*plot\|no plot" $TMPDIR/w/cells.py | cut -c1-200
```

```
n in, as
  the archive names them, including the one the attempt read if it is there
  too. When you looked for it in a later version and it was gone, give
  `fixed_in`, the first such version. The finding stays in the record: the
  dataset's page then shows it as fixed, under the version that had it, and
  it still counts for a paper that used that version. A check that only
  passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 136,196p cells.py | cut -c1-210; ls ~/work/encore-registry/encore-registry/executed/direito-2021; ls ~/work/encore-registry/encore-registry/paper | head
```

```
code(["finding-sub06-truncated"], '''
import hashlib
import matplotlib.pyplot as plt
import nibabel as nib
import nfmt as N
files = N.list_files()
old = N.list_files("1.0.0")
frac = {}
for sub in ("sub-05", "sub-06"):
    for run in N.RUNS:
        f = N.stem(sub, run) + "_bold.nii.gz"
        raw = N.read_bytes(files[f]["url"])
        data, complete = N.gunzip(raw)
        h = nib.Nifti1Header(data[:348]); x, y, z, n = h.get_data_shape()
        vols = (len(data) - int(h["vox_offset"])) / (x * y * z * 2)
        frac[sub, run] = vols, n
        print(f"{f[-38:]} {len(raw)} bytes, checksum as listed: {hashlib.md5(raw).hexdigest() in files[f]['id']}, "
              f"gzip end reached: {complete}, volumes held: {vols:.1f} of {n}, same file in 1.0.0: {old[f]['id'] == files[f]['id']}")
fig, ax = plt.subplots(figsize=(7, 2.9))
for i, ((s, r), (v, n)) in enumerate(frac.items()):
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/pn.py <<'E'
import sys; sys.path.insert(0,"entries/direito-2021")
import nfmt as N
from concurrent.futures import ThreadPoolExecutor as T
f=N.list_files(); o=N.list_files("1.0.0")
with T(8) as p:
    for s,r in zip(N.SUBS,p.map(lambda s:[N.read_sidecar(f,s,q)["ProtocolName"].split("_")[-1] for q in N.RUNS],N.SUBS)): print(s,r)
print("differ:",[k for k in set(f)|set(o) if f.get(k,{}).get("id")!=o.get(k,{}).get("id")])
E
PYTHONDONTWRITEBYTECODE=1 $TMPDIR/w/v/bin/python $TMPDIR/w/pn.py
python3 tools/entry.py handover entries/direito-2021; python3 tools/entry.py check entries/direito-2021; ls -R executed/direito-2021 | head -20; find entries/direito-2021 -type f; git status --short entries attempts claims docs; grep -nE "rather|—" entries/direito-2021/* attempts/direito-2021-01.yaml | head; date -u
```

```
sub-01 ['MTLoc', 'MTRun1', 'MTRun1', 'MTRun2', 'MTRun4']
sub-02 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-03 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-04 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-05 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-06 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-07 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-08 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-09 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
sub-10 ['MTLoc', 'MTRun1', 'MTRun2', 'MTRun3', 'MTRun4']
differ: ['task-loc_bold.json', 'CHANGES', 'task-nf_bold.json', 'dataset_description.json']
wrote executed/direito-2021/handover
0 error(s)
executed/direito-2021:
handover
reproduce_direito_2021.ipynb
result.json

executed/direito-2021/handover:
direito-2021.yaml
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; rm -rf entries/direito-2021/__pycache__; python3 - <<'E'
import json
n=json.load(open("executed/direito-2021/handover/reproduce_direito_2021.ipynb"))
for c in n["cells"]:
    s="".join(c["source"])
    if c["cell_type"]=="markdown" and any(w in s.lower() for w in ("result:","reproduced","assumption")): print(s[-1800:],"\n-----")
E
grep -n "handover" -A45 tools/entry.py | grep -n "def \|Result\|Summary\|strip\|remove" | head -20; grep -n "_handover\|conclusion\|Outcome" tools/entry.py tools/runner/*.py | head -20
```

```
s silent; AR(2) is BrainVoyager's default since QX 2.4 (its [User's Guide](https://www.brainvoyager.com/bv/doc/UsersGuide/StatisticalAnalysis/TheGeneralLinearModel.html)) |
| Side of the modulation test | one-sided | the contrast is written "4OMI + 2OMI > SI" |

Conditions: SS static dot, 2OMS and 4OMS seen motion in two and four directions, SI static imagery, 2OMI and 4OMI imagery of motion in two and four directions. NF1 and NF2 are the two runs with feedback.

| Claim | Tested | Outcome |
|---|---|---|
| fig2-target-identified | yes | Reproduced (assumption) |
| text-target-volume | no | Blocked: the regions drawn by the authors are not in the dataset |
| text-threshold-tau | yes | Not reproduced |
| table1-condition-clusters | yes | Partially reproduced (assumption) |
| fig3-reward-salience-clusters | yes | Reproduced (assumption) |
| text-target-no-condition-difference | yes | Reproduced |
| fig4-success-declines | yes | Partially reproduced |
| text-four-of-ten-modulate | yes | Reproduced (assumption) |
| fig5-response-shape | yes | Partially reproduced |
| fig5-peak-4omi-higher | yes | Reproduced (assumption) |
| fig6-threshold-unrelated-to-success | yes | Not reproduced (assumption) |
| fig7ab-putamen-active | yes | Reproduced |
| fig7ab-putamen-4omi-greater | yes | Reproduced |
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
s=open("texts.py").read()
s=s.replace("| Claim | Tested | Outcome |\n|---|---|---|","| Claim | Tested or blocked |\n|---|---|",1)
a=s.index(" Two outcomes depend on this: fig6-"); b=s.index('\n"""',a); s=s[:a]+" The outcomes recorded are those of the claim seed."+s[b:]
s=s.replace('T["SUMMARY"] = """','''T["SEEDRESULT"] = """
**Result: two outcomes depend on the seed.** fig6-threshold-unrelated-to-success is not reproduced under the claim seed and one other, and reproduced under three: r in NF2 is -0.63 or -0.59, either side of significance. table1-condition-clusters is partially reproduced under the claim seed and two others (11 of 15), and reproduced under two (12 of 15). All other outcomes are the same under all five.
"""
T["SUMMARY"] = """''',1)
s=s.replace("(section before the summary). The thresholds","(last section before the summary). The thresholds"); open("texts.py","w").write(s)
b=open("build.py").read()
b=b.replace("""f"| {c['id']} | {'no' if c['id'] in BLOCKED else 'yes'} | {out(c['id'])} |\"""","""f"| {c['id']} | {out(c['id']) if c['id'] in BLOCKED else 'Tested'} |\"""")
open("build.py","w").write(b)
c=open("cells.py").read()
i=c.index("for cl in OUT[N.SEED]:"); j=c.index("''')",i)
c=c[:i]+'''for cl in OUT[N.SEED]:
    o = [OUT[s][cl][1] for s in N.SEEDS]   # the criterion applied to the primary reading under each seed
    same = [s for s, x in zip(N.SEEDS, o) if x == o[0]]
    print(f"\\\\n{cl}: {'same outcome under all five' if len(same) == 5 else f'OUTCOME DEPENDS ON THE SEED; that of the claim seed also under {same[1:]}'}")
    for s in N.SEEDS: print(f"    {s}{' (claim seed)' if s == N.SEED else ''}: {OUT[s][cl][0]}")
'''+c[j:]
c=c.replace('md("@@SUMMARY@@")','md("@@SEEDRESULT@@")\nmd("@@SUMMARY@@")')
c=c.replace('''for sub in ("sub-01", "sub-02"):
    for run in N.RUNS:
        j = N.read_sidecar(files, sub, run)
        print(sub, N.stem(sub, run)[-15:], j["ProtocolName"], j["AcquisitionTime"])''','''print("protocol names of", [N.RUN_LABEL[q] for q in N.RUNS])
for sub in N.SUBS:
    print(sub, [N.read_sidecar(files, sub, q)["ProtocolName"].split("_")[-1] for q in N.RUNS])
print("sub-01 acquisition times:", [N.read_sidecar(files, "sub-01", q)["AcquisitionTime"][:8] for q in N.RUNS])''')
c=c.replace('''list(N.read_events(files, "sub-01", "nf2").columns))
''','''list(N.read_events(files, "sub-01", "nf2").columns))
old = N.list_files("1.0.0")
print("files that differ from version 1.0.0:", sorted(k for k in {*files, *old} if files.get(k, {}).get("id") != old.get(k, {}).get("id")))
''',1)
open("cells.py","w").write(c)
E
cat > ftest.py <<'E'
import os,sys
E="entries/direito-2021"; sys.path[:0]=[E,os.environ["TMPDIR"]+"/w"]; sys.dont_write_bytecode=True
import nfmt as N
from cells import C
for k,t,s in C:
    if t and t[0] in ("finding-no-masks-thresholds","finding-sub01-protocol-name","finding-condition-names"): print("##",t); exec(s,{})
s=[s for k,t,s in C if t==["seeds"]][0]
import numpy as np
N.reseed=lambda R,x:R; n=[0]
def oc(Q): n[0]+=1; return {"a":("v",["p","p","r","p","r"][n[0]-1]),"b":("w","r")}
N.outcomes=oc; exec(s,{"N":N,"np":np,"time":__import__("time"),"R":[{"near_mni":np.zeros((2,3))}]})
E
v/bin/python ftest.py | cut -c1-220
cd ~/work/encore-registry/encore-registry; sed -i 's/runtime_minutes: 25/runtime_minutes: 22/' entries/direito-2021/entry.yaml; sed -i 's/It takes about 25 minutes: 10 to stream/It takes about 22 minutes: 10 to stream/' entries/direito-2021/README.md
$TMPDIR/w/v/bin/python $TMPDIR/w/build.py >/dev/null && python3 tools/entry.py check entries/direito-2021; git status --short entries; date -u
```

```
## ['finding-no-masks-thresholds']
files that are not a T1w image, a BOLD image, a sidecar, an event file or a scans table:
   CHANGES
   README
   dataset_description.json
   .gitattributes
   participants.json
   participants.tsv
   scans.json
names with mask, roi, voi, deriv, thresh, tau, sourcedata, phenotype or stim: []
columns of a feedback run's event file: ['onset', 'duration', 'trial_type']
files that differ from version 1.0.0: ['CHANGES', 'dataset_description.json', 'task-loc_bold.json', 'task-nf_bold.json']
## ['finding-condition-names']
task-loc_run-01 ['rest_stim', 'two_directions_imagery', 'two_directions_stim', 'vertical_stim']
task-nf_run-01 ['rest', 'two_directions', 'vertical']
task-nf_run-02 ['CrossMovingImageryNegative', 'CrossMovingImageryNeutral', 'StationaryImageryNegative', 'StationaryImageryNeutral', 'VerticalMovingImageryNegative', 'VerticalMovingImageryNeutral', 'VerticalMovingImageryP
event descriptions (events.json) in the dataset: []
The localizer has one imagery condition, two_directions_imagery. The paper's only localizer imagery is of FOUR directions (4OMI).
## ['finding-sub01-protocol-name']
protocol names of ['localizer', 'training', 'NF1', 'NF2', 'transfer']
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; (time python3 tools/entry.py all entries/direito-2021) 2>&1 | tail -8; $TMPDIR/w/v/bin/python $TMPDIR/w/cmp.py; python3 tools/entry.py handover entries/direito-2021; rm -rf entries/direito-2021/__pycache__; python3 tools/entry.py check entries/direito-2021; python3 - <<'E'
import json
n=json.load(open("executed/direito-2021/handover/reproduce_direito_2021.ipynb"))
for c in n["cells"]:
    s="".join(c["source"])
    if c["cell_type"]=="markdown" and any(w in s.lower() for w in ("result:","reproduced","assumption")): print("LEAK",s[:300])
E
git status --short entries attempts claims docs; date -u
```

```
Installed kernelspec registry-direito-2021 in executed/direito-2021/.venv/share/jupyter/kernels/registry-direito-2021
0 error(s)
pass  reproduce_direito_2021.ipynb  (1266 s)

real	21m26.959s
user	64m49.671s
sys	1m51.985s
20 figures; stderr: False
205 lines differ
--- 
+++ 
-ten participants streamed and preprocessed in 0.0 min; seed of the alignment 1997642600
+ten participants streamed and preprocessed in 9.4 min; seed of the alignment 1997642600
-sub-01 [0.99 0.93 0.92]; sub-02 [0.96 0.95 0.92]; sub-03 [0.99 0.96 0.96]; sub-04 [0.94 0.92 0.89]; sub-05 [0.96 0.95 0.91]; sub-06 [0.99 0.95 0.92]; sub-07 [0.98 0.94 0.92]; sub-08 [0.99 0.98 0.93]; sub-09 [1.   0.97 0.96]; sub-
+sub-01 [0.99 0.93 0.92]; sub-02 [0.96 0.95 0.92]; sub-03 [0.99 0.96 0.96]; sub-04 [0.94 0.92 0.89]; sub-05 [0.96 0.95 0.91]; sub-06 [0.99 0.95 0.92]; sub-07 [0.98 0.94 0.92]; sub-08 [0.99 0.98 0.93]; sub-09 [1.   0.97 0.96]; sub-
+files that differ from version 1.0.0: ['CHANGES', 'dataset_description.json', 'task-loc_bold.json', 'task-nf_bold.json']
-sub-01 task-loc_run-01 rtfmri_neurofeedback_MTLoc 17:33:53.125000
-sub-01 _task-nf_run-01 rtfmri_neurofeedback_MTRun1 17:54:10.905000
-sub-01 _task-nf_run-02 rtfmri_neurofeedback_MTRun1 18:05:33.932500
-sub-01 _task-nf_run-03 rtfmri_neurofeedback_MTRun2 18:21:48.937500
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import re,os,difflib
from PIL import Image
cl=lambda s:[re.sub(r" -> (not|reproduced|partially)$","",l.rstrip()) for l in s.splitlines() if l.strip() and not re.match(r"\[\d+s, fig|##### ",l)]
d=[l for l in difflib.unified_diff(cl(open("dev.txt").read()),cl(open("ex2/text.txt").read()),lineterm="",n=0) if l[:2] not in("@@",) and "MT" not in l]
print("\n".join(x[:160] for x in d))
ims=[Image.open(f"ex2/s{i}.png") for i in range(10)]
s=Image.new("RGB",(5*620,2*600),"white")
for i,m in enumerate(ims): m.thumbnail((610,590)); s.paste(m,(i%5*620,i//5*600))
s.save("all.png")
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
--- 
+++ 
-ten participants streamed and preprocessed in 0.0 min; seed of the alignment 1997642600
+ten participants streamed and preprocessed in 9.4 min; seed of the alignment 1997642600
-sub-01 [0.99 0.93 0.92]; sub-02 [0.96 0.95 0.92]; sub-03 [0.99 0.96 0.96]; sub-04 [0.94 0.92 0.89]; sub-05 [0.96 0.95 0.91]; sub-06 [0.99 0.95 0.92]; sub-07 [0
+sub-01 [0.99 0.93 0.92]; sub-02 [0.96 0.95 0.92]; sub-03 [0.99 0.96 0.96]; sub-04 [0.94 0.92 0.89]; sub-05 [0.96 0.95 0.91]; sub-06 [0.99 0.95 0.92]; sub-07 [0
+files that differ from version 1.0.0: ['CHANGES', 'dataset_description.json', 'task-loc_bold.json', 'task-nf_bold.json']
+protocol names of ['localizer', 'training', 'NF1', 'NF2', 'transfer']
+sub-01 acquisition times: ['17:33:53', '17:54:10', '18:05:33', '18:21:48', '18:48:10']
-five alignments judged in 13.8 min
+five alignments judged in 10.2 min
-fig6-threshold-unrelated-to-success: OUTCOME DEPENDS ON THE SEED
+fig6-threshold-unrelated-to-success: OUTCOME DEPENDS ON THE SEED; that of the claim seed also under [1997643600]
-table1-condition-clusters: OUTCOME DEPENDS ON THE SEED
+table1-condition-clusters: OUTCOME DEPENDS ON THE SEED; that of the claim seed also under [1997643600, 1997645600]
Shell cwd was reset to
```

Result: no output.

**Message**

[Image: original 3100x1200, displayed at 2000x774. Multiply coordinates by 1.55 to map to original image.]

**Agent**

The attempt on direito-2021 is recorded and handed over for verification. Of its 20 claims, 10 are reproduced, 5 partially reproduced, 2 not reproduced and 3 blocked. `tools/entry.py check` gives 0 errors, and nothing is committed.

## 1. Outcomes

"A" marks an outcome that rests on an assumption; "S" marks one that changes with the alignment's random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2-target-identified | Reproduced, A | 10 of 10 participants |
| text-target-volume | Blocked, data_missing | authors' masks absent |
| text-threshold-tau | Not reproduced | mean 0.41, range 0.15 to 0.64 (paper 0.52, 0.34 to 0.74) |
| table1-condition-clusters | Partially reproduced, A, S | 11 of 15; 12 needed, which two of five seeds give |
| fig3-reward-salience-clusters | Reproduced, A | 5 of 5 |
| text-target-no-condition-difference | Reproduced | F(2,18) = 0.462, p = 0.637 |
| fig4-success-declines | Partially reproduced | t 1.22, 0.88, -0.18, 0.14 |
| text-four-of-ten-modulate | Reproduced, A | 4 participants |
| fig5-response-shape | Partially reproduced | holds for four directions only |
| fig5-peak-4omi-higher | Reproduced, A | 0.135 against 0.130%, nearly tied |
| fig6-threshold-unrelated-to-success | Not reproduced, A, S | r = -0.32 and -0.63 (p = 0.049); three of five seeds reproduce it |
| fig7ab-putamen-active | Reproduced | both sides, all 8 readings |
| fig7ab-putamen-4omi-greater | Reproduced | +0.049 and +0.054% |
| fig7cd-insula-4omi-greater | Partially reproduced, A | effect not smaller than in the putamen |
| fig7ef-dmn-deactivation | Reproduced | both regions below zero |
| fig8-positive-stronger | Reproduced | 4 of 4 regions |
| fig9-valence-betas | Partially reproduced, A | higher in 6 of 6, significant in 3 |
| text-ventral-striatum-valence | Reproduced, A | p = 0.045, n = 9 |
| text-worse-than-previous-study | Blocked, data_missing | earlier study's t-values not public |
| text-debriefing-distracting | Blocked, data_missing | no reports in the dataset |

The fig6 result is weak evidence against the paper: only 5 of 128 combinations of readings give a significant correlation.

## 2. Dataset, assumptions and questions

**Problems in the dataset (versions 1.0.0 and 1.0.1)**
- **Major:** all five functional files of sub-06 are cut off. Its imagery runs hold about 191 to 193 of 275 volumes.
- **Major:** the target regions, thresholds and derived data are absent.
- **Major:** the condition labels are not described, and `two_directions` is the paper's four-direction condition.
- **Minor:** the feedback runs' event files list cues but not blocks.
- **Minor:** sub-01's two feedback runs carry the wrong protocol names.

**Assumptions**
- AR(2) serial correlation correction, the default in the paper's software.
- A spike predictor for each volume with framewise displacement above 0.5 mm.
- Smoothed data for the target region.
- NF1 and NF2 in one model, with a one-sided test.
- Table 1 clusters matched within 8 mm.
- Network regions taken from the clusters found here.
- Valence tested on cues in motion-imagery blocks, with a paired t-test.

**Questions for the paper's authors**
- How were the target box and the threshold set, and was the region's data smoothed?
- How did two runs make one verdict per participant, and was the test one-sided?
- What was the spike rule, and was serial correlation corrected?
- What do Figure 9's asterisks mark, and which cues enter?
- Which analysis supports the ventral striatum statement?
- How was the insula response judged "less evident"?

The record also lists inconsistencies within the paper, such as an F(2,18) test described with two conditions. I asked a reader nothing.

## 3. Points where the protocol was unclear

1. **Shared random step.** The seed rule is per claim, but one alignment serves all claims. I used the first claim's seed for all of them.
2. **Seed size.** The CRC32 seed can exceed the 31 bits ANTs takes, so I reduced it modulo 2^31.
3. **Hidden nondeterminism.** The protocol does not warn that a library can ignore its seed argument. ANTs did, until I set `ANTS_RANDOM_SEED`.
4. **Runtime.** Five seeds on a slow step conflict with "under ten minutes". I kept all five.
5. **Conclusions left in the handover.** The tool removes only `**Result:` cells and the summary. My header table and seed section also showed outcomes, so I removed them and re-ran. The insula, Figure 9 and ventral striatum cells still print the criterion's verdict for each reading, which the verifier will see.
6. **When to mark an assumption.** It is unclear whether this applies when only a minor reading differs. I marked every such case, including fig2.
7. **Severity of swapped-looking labels.** This could be critical or major. I chose major, because the label is ambiguous and not false.
8. **Unmodellable software.** There is no rule for replacing a closed program that cannot be installed. I rebuilt its steps and recorded that as a deviation, instead of blocking with `not_runnable`.

## 4. Runtime and failures

- The final clean run passed in 21 minutes. Its results match the earlier clean run and the development run.
- I looked at all 20 plots at full size in the first clean run, and in a reduced overview of the final one.
- Early alignments of sub-02 and sub-06 fitted the skull, which masking fixed.
- I did not read `docs/design.md` in full, only part of it.

The record is `attempts/direito-2021-01.yaml`, the entry is `entries/direito-2021/`, and the handover is `executed/direito-2021/handover/`.

## End of run

113 turns, 160 minutes, $9.61 at API prices, result: success.
