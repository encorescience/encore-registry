# cowley-2024 · author-revise-2 · run 48962073099

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/cowley-2024 transcripts/cowley-2024; cat transcripts/cowley-2024/verifier-2-report.md
```

```
Sat Dec 12 10:23:35 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md | sed -n '1,400p' | grep -n "" | sed -n '1,40p'; grep -n "^#" docs/protocol.md
```

```
1:# Protocol for an attempt
2:
3:Version: `pilot-20`. Record this version in the attempt's provenance.
4:
5:This is what agents, or people, do to attempt a target and deposit the
6:result. A target is a dataset in a public archive and a paper it names. How
7:each archive's datasets are named, versioned and read is in
8:[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10:
11:An attempt has three roles, each a separate run with a separate context:
12:
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
16:- The **author** tests the claims on the dataset. It reads the paper to
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
19:  lacks it takes from the paper, citing the passage, and it asks a reader
20:  only when it believes the file misreads the paper.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,215p docs/protocol.md; sed -n 483,680p docs/protocol.md; sed -n 795,830p docs/protocol.md
```

````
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
### 4. Lock, check and run

```bash
[... 220 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts | grep cowley; wc -l attempts/cowley-2024-02.yaml; cat entries/cowley-2024/README.md; cat questions/cowley-2024.yaml
```

```
cowley-2024-02.yaml
693 attempts/cowley-2024-02.yaml
# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) that can
be tested on [DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218), version
0.240418.2218, with the trained networks the paper released
([murthylab/one2one-mapping](https://github.com/murthylab/one2one-mapping) at commit
211e49886f74bd954866ded2474cace72187f4a6). The dandiset holds the courtship tracking, song and
reconstructed visual input of 459 pairs and 36 two-photon imaging sessions. The imaging files name
no LC type, and their stimulus image series all start at time 0 with no presentation onsets, so
the neural claims are blocked.

| Claim | Outcome |
|---|---|
| 459 courtship sessions, 75 control, counts per LC type | Reproduced |
| About 70% courtship frames in controls, 42% for LC9 | Not reproduced |
| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced |
| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Not reproduced |
| Blinding raises distance by 4.80 mm | Blocked: sessions not in the dandiset |
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cowley-2024-02.yaml
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b5ee0e4f-1423-495e-aae1-4fcef77b8419/tool-results/bi645lrcp.txt

Preview (first 2KB):
schema_version: 3
id: cowley-2024-02
datasets:
- archive: dandi
  id: 000951
  version: 0.240418.2218
  doi: 10.48324/dandi.000951/0.240418.2218
  relation: primary
paper: doi:10.1038/s41586-024-07451-8
date: 2026-12-11
entry: cowley-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/cowley-2024-02.yaml"
}
```

```
1	schema_version: 3
2	id: cowley-2024-02
3	datasets:
4	- archive: dandi
5	  id: 000951
6	  version: 0.240418.2218
7	  doi: 10.48324/dandi.000951/0.240418.2218
8	  relation: primary
9	paper: doi:10.1038/s41586-024-07451-8
10	date: 2026-12-11
11	entry: cowley-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 674 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -n "verifications" -A80 schemas/attempt*.json | grep -n "findings\|proposed\|response\|severity" | head -30; ls executed/cowley-2024
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
47:446-                "response": {
67:466-          "findings": {
79:478-                  "description": "The finding's number in this record's `findings`, from 1.",
01_behaviour_and_data.ipynb
02_networks_on_courtship.ipynb
03_networks_on_simple_stimuli.ipynb
04_knockout_simulations.ipynb
result.json
```

**Agent calls Bash**

```bash
sed -n 400,520p schemas/attempt.schema.json; grep -n '"proposed"' -A30 schemas/attempt.schema.json | head -40
```

```
"verifications": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "by",
          "results"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person",
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'EOF'
import json
for nb,cells in [("01_behaviour_and_data.ipynb",[4,17]),("02_networks_on_courtship.ipynb",[0,29]),("03_networks_on_simple_stimuli.ipynb",[22])]:
    c=json.load(open(nb))["cells"]
    for i in cells:
        print("=====",nb,i,c[i]["cell_type"]); print("".join(c[i]["source"]))
EOF
```

```
===== 01_behaviour_and_data.ipynb 4 markdown
Checks of the description against the values:

- Units of positions: the series say "meters", but the values run from about 4.7 to 42.8 and the male's head-to-thorax distance is about 0.6; these are millimetres (finding `finding-position-units`).
- Rates: positions, velocities, song bits and reconstructed images are at 30 Hz, as the paper and the files say; the song-label series is not (finding `finding-song-label-rate`).
- Velocities: the descriptions give mm/bin and degrees/bin; times 30 they give mm/s and deg/s with mean forward velocity of about 1.6 mm/s. Angular velocity has rare jumps near 180 degrees per bin (finding `finding-angular-jumps`).
- Song: sine, Pfast and Pslow bits never overlap in a frame.
- Counts: 459 courtship sessions, as the paper says (claim methods-courtship-sessions).

The clock check below compares the reconstructed images with the tracks. The female's horizontal position in each image is compared with her angle from the male's heading computed from the tracks, at lags of a few frames, in three sessions (2016, 2017 and 2021). The two are measured separately (the image is the stored reconstruction; the angle is computed here), so a peak at lag 0 shows that the images follow the positions frame by frame.
===== 01_behaviour_and_data.ipynb 17 markdown
**Result: not reproduced.** Under no reading are the three shares within tolerance; LC9 is the lowest of the 23 LC types under angle reading a but not under reading b (LC10a lowest), and every reading puts the shares above the paper's (first table). Pooled over all sessions of a type (second table), the distance criterion alone admits 53.2% of control frames and 36.5% of LC9 frames, the song criterion 61.4% and 28.8%, and the angle criterion 63.7% and 51.7% under reading a or 83.5% and 83.1% under reading b; the speed criterion admits 5 to 14% for any type. The angle criterion is the one that admits frames no other criterion does (5.4% of control and
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/cowley-2024; python - <<'EOF'
import json
def out(nb,i):
    c=json.load(open(nb))["cells"][i]
    print("=====",nb,i); print("".join(c["source"])[:1500])
    for o in c.get("outputs",[]):
        t=o.get("text") or o.get("data",{}).get("text/plain","")
        print("--out--"); print("".join(t)[:3000])
for i in [3,8,9,10,11]: out("01_behaviour_and_data.ipynb",i)
for i in [3,4]: out("02_networks_on_courtship.ipynb",i)
EOF
```

```
===== 01_behaviour_and_data.ipynb 3
assets = c.list_assets()
def kind(p):
    if p.endswith("_behavior+image.nwb"): return "courtship NWB"
    if p.endswith(".mp4"): return "courtship video (mp4)"
    if p.endswith("image+ophys.nwb"): return "imaging NWB"
    return "other NWB"
assets["kind"] = assets.path.map(kind)
print(f"dandiset {c.DANDISET} version {c.VERSION}: {len(assets)} assets")
print(assets.groupby("kind")["size"].agg(["count", "min", "median", "max", "sum"]))

sessions = c.courtship_sessions(assets)
print("\ncourtship sessions by genotype and year of the session date")
print(pd.crosstab(sessions.genotype, sessions.year, margins=True))

M = c.all_session_measures(sessions, workers=8)
print("\nper-session values (positions in the files' units, velocities converted to per second at 30 Hz)")
print(M[["n_frames", "n_pos", "n_img", "n_labels", "nan_pos", "pos_min", "pos_max", "male_len",
         "dist", "fwd", "abs_lat", "abs_ang", "max_abs_ang", "p_sine", "p_pfast", "p_pslow",
         "overlap_song", "court_a", "court_b"]].describe().T.round(3))
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "id: fig1e-distance-changes" -A40 claims/cowley-2024.yaml | head -60; grep -n "reading T\|T a\b\|T b\b" claims/cowley-2024.yaml | head
```

```
138:- id: fig1e-distance-changes
139-  statement: >-
140-    Silencing LC10a or LC9 increases the session-averaged male-to-female distance (failures to
141-    initiate chasing), while silencing LC6 or LC26 decreases it (stronger, more persistent
142-    chasing).
143-  source: Results, A deep network model of vision to behaviour, paragraph 3; Figure 1e (top) and
144-    Extended Data Figure 1c
145-  quote: >-
146-    we found that silencing LC10a neurons resulted in failures to initiate chasing, as
147-    male-to-female distances remained large over time ... we found similar results with silencing
148-    LC9 ... silencing LC6 and LC26 neurons resulted in stronger and more persistent chasing, as
149-    male-to-female distances remained small over time
150-  statistics:
151-  - test: permutation test, two-sided, against control sessions
152-    p: 0.05
153-    p_relation: "<"
154-    corrected: Benjamini-Hochberg false discovery rate
155-    n: more than 12 sessions per LC type
156-  criterion: >-
157-    Per session, the mean over all frames of the thorax-to-thorax distance (Extended Data Figure 1c,
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Shared detail T\|^  T\b\|- id: T\|T:" -n claims/cowley-2024.yaml | head; grep -n "permutation statistic\|difference of medians" -B3 -A10 claims/cowley-2024.yaml | head -50
```

```
65-# and non-paired unless stated, P < 0.001 the floor (Methods, Statistical analysis). Shared open
66-# details, cited by letter in the criteria:
67-#   T. The test statistic of the permutation tests is not named. Readings: (a) difference of means
68:#      (the legends show means); (b) difference of medians. Same for paired tests (mean of paired
69-#      differences).
70-#   S. The released networks were trained on all courtship frames outside a random test set (3-s
71-#      windows, 15 min per LC type and control) and a control validation set; the split is not
72-#      published. Readings for any "held-out" evaluation: (a) the released KO_model0 (and DO/noKO
73-#      models) on 3-s windows drawn from courtship frames as the Methods describe, knowing most were
74-#      training frames for these weights; (b) networks retrained as the Methods describe on a new
75-#      split, evaluated on that split's test set. The notes say which was run.
76-#   C. Courtship frames (Methods, Courtship experiments). A frame counts when, in the 20-s window
77-#      centred on it, any one holds: mean thorax-to-thorax distance below 5 mm; song (any of sine,
78-#      Pfast, Pslow) in more than 0.1 of frames; mean angle of the female from the male's heading,
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'EOF'
import json
c=json.load(open("01_behaviour_and_data.ipynb"))["cells"]
for i in [11,19,21,23,25,29,31,32,33]:
    if i<len(c): print("=====",i,c[i]["cell_type"]); print("".join(c[i]["source"])[:3000])
print(len(c))
EOF
```

```
===== 11 code
img = assets[assets.kind == "imaging NWB"].sort_values("path")
print(len(img), "imaging files;", img.path.str.extract(r"^sub-(\d+)/")[0].nunique(), "subject ids (dates)")

def imaging_meta(a):
    with c.open_h5(a.asset_id) as f:
        g = f["general"]
        txt = lambda k: g[k][()].decode() if k in g else None
        sp = f["stimulus/presentation"]
        starts = {float(sp[k]["starting_time"][()]) for k in sp if "starting_time" in sp[k]}
        has_ts = sum("timestamps" in sp[k] for k in sp)
        ts = f["processing/ophys/DfOverF/RoiResponseSeries/timestamps"][:]
        gaps = np.diff(ts) > 0.1
        mask = f["processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask"][0]
        return dict(path=a.path.split("/")[1][:44], subject=txt("subject/subject_id"),
                    genotype=txt("subject/genotype"), experiment=txt("experiment_description"),
                    plane_location=txt("optophysiology/ImagingPlane/location"),
                    plane_description=(txt("optophysiology/ImagingPlane/description") or "")[:60],
                    subject_description_chars=len(txt("subject/description") or ""),
                    has_intervals="intervals" in f, n_stimuli=len(sp), stim_starting_times=sorted(starts),
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'EOF'
import json
c=json.load(open("01_behaviour_and_data.ipynb"))["cells"]
for i in [20,24,30]:
    print("=====",i,c[i]["cell_type"]); print("".join(c[i]["source"])[:3000])
c=json.load(open("02_networks_on_courtship.ipynb"))["cells"]
print("=====NB02 27");print("".join(c[27]["source"])[:3000])
EOF
```

```
===== 20 markdown
**Result: partially reproduced.** With the difference of medians (reading T b), LC10a, LC6 and LC26 differ significantly after correction in the stated directions and LC9 is above control without significance, which is the criterion's partial case. With the difference of means (reading T a), no type survives the correction, although all four named types have the stated sign.

## extfig1c-distance-values

> Relative to control, the mean male-to-female distance rises by 1.03 mm when LC10a is silenced and falls by 2.15 mm when LC6 is silenced, the largest changes among LC types.
===== 24 markdown
**Result: partially reproduced.** With the difference of means, five of the six named types (LC4, LC6, LC11, LPLC2, LC10bc) are significantly above control after correction; LPLC1 is above control but not significant after correction. LC20 is also significant. With the difference of medians none is.

## extfig1f-lc10a-lc9-less-song

> Silencing LC10a or LC9 tends to reduce production of all three song types.
===== 30 markdown
**Result: reproduced, resting on the difference of means as the test statistic.** With the difference of means, Pfast song probability differs between 2017 (11 sessions) and 2021 (64 sessions) controls (p = 0.032) and none of the six other measures does, nor the sine proportion, under all five seeds. With the difference of medians no measure differs, Pfast included (p = 0.082).

## methods-imaging-flies

The imaging files are listed in the data check (finding `finding-imaging-unlabelled`): 36 files from 27 subject ids, which are recording dates. No file names the LC type imaged, so the count by LC type cannot be made, and the files hold no table of stimulus presentation times, so no response can be assigned to a stimulus.
=====NB02 27
**Result: reproduced.** All 138 unit-output normalized changes from inactivating a single unit are below 0.30 (largest 0.212, LC6 on Pslow), and inactivating all units lowers performance for every output.
```

**Agent calls Bash**

```bash
cd executed/cowley-2024; python - <<'EOF'
import json
c=json.load(open("02_networks_on_courtship.ipynb"))["cells"][28]
for o in c.get("outputs",[]):
    print("".join(o.get("text") or o.get("data",{}).get("text/plain","")))
EOF
```

```
CLIP order (weakest first):
  forward_vel ['LPLC1', 'LC11', 'LC10bc', 'LC20', 'LC15', 'LC13', 'LC26', 'LC12', 'LC10ad', 'LC9', 'LC22', 'LC24', 'LC25', 'LC10a', 'LC17', 'LC16', 'LC18', 'LPLC2', 'LC10d', 'LC31', 'LC6', 'LC4', 'LC21']
  lateral_vel ['LC10d', 'LC15', 'LC20', 'LC4', 'LC26', 'LC12', 'LC11', 'LC9', 'LC31', 'LC13', 'LPLC1', 'LPLC2', 'LC18', 'LC16', 'LC25', 'LC10a', 'LC22', 'LC24', 'LC10bc', 'LC17', 'LC6', 'LC10ad', 'LC21']
  angular_vel ['LC10d', 'LPLC2', 'LC12', 'LC31', 'LC18', 'LC26', 'LC22', 'LC11', 'LC4', 'LPLC1', 'LC13', 'LC10ad', 'LC15', 'LC20', 'LC17', 'LC21', 'LC6', 'LC10bc', 'LC24', 'LC9', 'LC16', 'LC10a', 'LC25']
  prob_pfast ['LC4', 'LC16', 'LPLC1', 'LC15', 'LC10d', 'LPLC2', 'LC20', 'LC18', 'LC11', 'LC21', 'LC13', 'LC25', 'LC10ad', 'LC31', 'LC17', 'LC24', 'LC9', 'LC26', 'LC22', 'LC10bc', 'LC6', 'LC10a', 'LC12']
  prob_pslow ['LC10a', 'LC15', 'LPLC2', 'LC31', 'LC16', 'LC24', 'LC18', 'LC11', 'LC20', 'LPLC1', 'LC10ad', 'LC22', 'LC21', 'LC10d', 'LC25', 'LC4', 'LC10bc', 'LC13', 'LC9', 'LC26', 'LC12', 'LC17', 'LC6']
  prob_sine ['LC16', 'LC15', 'LC10ad', 'LPLC1', 'LC10d', 'LC11', 'LPLC2', 'LC18', 'LC31', 'LC22', 'LC24', 'LC10bc', 'LC20', 'LC13', 'LC4', 'LC25', 'LC12', 'LC26', 'LC9', 'LC17', 'LC21', 'LC10a', 'LC6']

normalized change at each unit's step (raw):
              LC4   LC6   LC9  LC10a  LC10ad  LC10bc  LC10d  LC11  LC12  LC13  LC15  LC16  LC17  LC18  LC20  LC21  LC22  LC24  LC25  LC26  LC31  LPLC1  LPLC2
forward_vel  0.62  0.48  0.07   0.13    0.06    0.01   0.31 -0.00  0.05  0.03  0.03  0.18  0.15  0.20  0.02  1.00  0.09  0.11  0.12  0.04  0.38  -0.00   0.25
lateral_vel  0.02  0.62  0.09   0.34    0.86    0.48  -0.01  0.06  0.04  0.15 -0.01  0.27  0.54  0.24  0.00  1.00  0.41  0.47  0.31  0.03  0.11   0.17   0.21
angular_vel  0.02  0.18  0.39   0.76    0.05    0.21  -0.01  0.01 -0.02  0.04  0.06  0.52  0.12 -0.00  0.09  0.15 -0.00  0.26  1.00  0.00 -0.01   0.03  -0.01
prob_pfast  -0.06  0.56  0.34   0.60    0.08    0.47  -0.06 -0.02  1.00  0
[... 22 more lines not kept]
```

**Agent**

Now editing the notebooks: text corrections and two small output additions (distinct subject descriptions, per-type test minutes).

**Agent calls Bash**

```bash
cd entries/cowley-2024; python - <<'EOF'
import json
def edit(nb, i, old, new):
    d=json.load(open(nb)); c=d["cells"][i]
    s="".join(c["source"]); assert s.count(old)==1,(nb,i,old); s=s.replace(old,new)
    c["source"]=s.splitlines(keepends=True)
    json.dump(d,open(nb,"w"),indent=1,ensure_ascii=False); open(nb,"a").write("\n")
N1="01_behaviour_and_data.ipynb"; N2="02_networks_on_courtship.ipynb"; N3="03_networks_on_simple_stimuli.ipynb"
edit(N1,4,"the values run from about 4.7 to 42.8 and the male's head-to-thorax distance is about 0.6","the values run from 2.1 to 42.8 and the male's head-to-thorax distance is about 0.65")
edit(N1,17,"the speed criterion admits 5 to 14% for any type","the speed criterion admits 2.0% (LC21) to 13.8% (LPLC2) of a type's frames")
edit(N1,11,"                    subject_description_chars=len(txt(\"subject/description\") or \"\"),\n",
     "                    subject_description_chars=len(txt(\"subject/description\") or \"\"),\n                    subject_description=txt(\"subject/description\"),\n")
edit(N1,11,"print(\"stimulus starting times over all files:\"",
     "print(\"distinct subject description texts over all files:\", IM.subject_description.nunique())\nprint(\"stimulus starting times over all files:\"")
edit(N1,20,"although all four named types have the stated sign.",
     "although all four named types have the stated sign, which is not reproduced. The outcome therefore rests on the difference of medians as the test statistic. The paper used one statistic for all its permutation tests, and no single statistic makes this claim, fig1e-sine-proportion and extfig1g-control-years all hold: with means this claim is not reproduced, with medians the other two are not.")
edit(N1,32,"| fig1e-distance-changes | partially reproduced |","| fig1e-distance-changes | partially reproduced (difference of medians) |")
edit(N1,32,"| fig1e-sine-proportion | partially reproduced |","| fig1e-sine-proportion | partially reproduced (difference of means) |")
edit(N1,32,"so means and medians are both run;","so means and medians are both run; fig1e-distance-changes holds in part only with medians, and fig1e-sine-proportion and extfig1g-control-years only with means, so the three outcomes do not all hold under one statistic;")
edit(N2,0,"about 6 min of test frames per type where the paper used 15 min","2.6 to 4.8 min of test frames per LC type and 14.8 min for control (cell below), where the paper used 15 min per type")
edit(N2,3,"print(\"real outputs per bin","print(\"minutes per type:\", (pd.Series(geno).value_counts() / 30 / 60).round(1).to_dict())\nprint(\"real outputs per bin")
edit(N2,29,"and LC13 contributes to neither angular velocity nor sine song.","and LC13 does not contribute to angular velocity (0.04); its sine change is negative (-0.14), so it contributes to sine song under reading a (negative changes set to 1) and not under reading b.")
edit(N2,29,"(2.6 min per LC type, 14.8 min for control)","(2.6 to 4.8 min per LC type, 14.8 min for control)")
edit(N3,22,"(all six song and forward-velocity pairs; none of the lateral or angular ones)","(the forward-velocity and three song outputs on all three sequences, 12 pairs; none of the six lateral or angular ones)")
EOF
git -C  status --short 2>&1 | head
```

```
fatal: not a git repository (or any of the parent directories): .git
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py --help; python tools/entry.py run --help
```

```
Sat Dec 12 10:24:33 UTC 2026
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def run\|reuse\|max_minutes\|nbconvert\|nbclient\|def cmd_run\|for nb in\|notebooks" tools/entry.py | head -60; cat entries/cowley-2024/entry.yaml
```

```
18:- notebooks are committed without outputs;
32:copy. `run` asked again with nothing changed since reuses those copies and says
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
191:    listed = [n["path"] for n in entry.get("notebooks", [])]
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
387:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
461:            # attempt's notebooks and cells are checked only when it was made, not against the entry as it is now
562:                   max_minutes: float) -> int:
564:    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
576:    for nb in entry["notebooks"]:
602:    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603:    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
639:            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; (setsid nohup bash -c 'sleep 20; echo done > bgtest.txt' >/dev/null 2>&1 &); echo started; nproc; free -g | head -2
```

```
started
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Shell cwd was reset to
```

**Agent**

Meanwhile, updating the runtimes in entry.yaml before the run (it is part of the run's hash).

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json,glob
for nb in sorted(glob.glob("executed/cowley-2024/*.ipynb")):
    c=json.load(open(nb))["cells"]
    ts=[]
    for x in c:
        e=x.get("metadata",{}).get("execution",{})
        for k in ("iopub.execute_input","shell.execute_reply"):
            if k in e: ts.append(e[k])
    print(nb, min(ts) if ts else None, max(ts) if ts else None)
EOF
cat executed/cowley-2024/.clean-run.json 2>/dev/null | head -30; sleep 5; cat $TMPDIR/bgtest.txt
```

```
Exit code 1
executed/cowley-2024/01_behaviour_and_data.ipynb 2026-12-12T08:02:17.274984Z 2026-12-12T08:06:29.217426Z
executed/cowley-2024/02_networks_on_courtship.ipynb 2026-12-12T08:06:30.830614Z 2026-12-12T09:01:31.539919Z
executed/cowley-2024/03_networks_on_simple_stimuli.ipynb 2026-12-12T09:01:34.332179Z 2026-12-12T09:48:08.104576Z
executed/cowley-2024/04_knockout_simulations.ipynb 2026-12-12T09:48:10.709828Z 2026-12-12T10:05:30.991565Z
{
 "entry": "cowley-2024",
 "hash": "13befc465fd1d08cea6ee3450f6e56061f7386081ffdd0c1081037ee0bab85df",
 "finished": 1797069934,
 "results": [
  {
   "notebook": "01_behaviour_and_data.ipynb",
   "ok": true,
   "seconds": 256,
   "sha256": "04dea44bb767d4101fad6ffc49a3f0b73ee8a8b4a82d1612d5483752314e23f8"
  },
  {
   "notebook": "02_networks_on_courtship.ipynb",
   "ok": true,
   "seconds": 3304,
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 633,700p tools/entry.py
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "max.minutes\|max_minutes\", \|default=" tools/entry.py | head; python - <<'EOF'
p="entries/cowley-2024/entry.yaml"; s=open(p).read()
for a,b in [("runtime_minutes: 45","runtime_minutes: 55"),("runtime_minutes: 30","runtime_minutes: 47"),("runtime_minutes: 10","runtime_minutes: 17"),("runtime_minutes: 7","runtime_minutes: 5")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,"w").write(s)
p="entries/cowley-2024/README.md"; s=open(p).read()
for a,b in [
("| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced |",
 "| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced (assumes the median as test statistic) |"),
("| Six LC types raise the proportion of sine song | Partially reproduced |",
 "| Six LC types raise the proportion of sine song | Partially reproduced (with the mean as test statistic, seed sensitive) |"),
("A failure to reproduce here may be",
 "The paper does not name the statistic of its permutation tests. No single statistic makes all three\nbehavioural outcomes above hold: with the difference of means the distance claim is not reproduced, and\nwith the difference of medians the sine claim and the 2017 against 2021 claim are not.\n\nA failure to reproduce here may be"),
("claims. About seven minutes.","claims. About five minutes."),
("input. About 45 minutes,","input. About 55 minutes,"),
("simple sequences and a\n  bank of 125,000 static images drawn by the repository's procedure. About 30 minutes, most of it\n  drawing the images.",
 "simple sequences and a\n  bank of 125,000 static images drawn by the repository's procedure, at two size scales. About 47\n  minutes, most of it drawing the images and running the networks on them."),
("under ten seeds.\n  About ten minutes.","under ten seeds.\n  About 17 minutes."),
]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
EOF
grep -n "seed" entries/cowley-2024/README.md
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
261:                                                  default="")
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
19:| Six LC types raise the proportion of sine song | Partially reproduced (with the mean as test statistic, seed sensitive) |
37:| KO runs agree more in their unit responses | Reproduced (seed sensitive) |
43:| Knockout training recovers silenced units in linear-network simulations | Not reproduced (seed sensitive) |
62:- `04_knockout_simulations.ipynb`: the paper's linear-network simulation scripts under ten seeds.
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py check entries/cowley-2024 2>&1 | tail -5
```

```
Sat Dec 12 10:25:22 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/cowley-2024 2>&1 | tail -30; date -u
```

```
Sat Dec 12 10:25:29 UTC 2026
Installed kernelspec registry-cowley-2024 in executed/cowley-2024/.venv/share/jupyter/kernels/registry-cowley-2024
0 error(s)
pass  01_behaviour_and_data.ipynb  (341 s)
pass  02_networks_on_courtship.ipynb  (3107 s)
pass  03_networks_on_simple_stimuli.ipynb  (1937 s)
pass  04_knockout_simulations.ipynb  (719 s)
Sat Dec 12 12:07:42 UTC 2026
```

**Agent**

The run passed (102 min). Checking the new outputs against the text.

**Agent calls Bash**

```bash
cd executed/cowley-2024; python - <<'EOF'
import json
def outs(nb,i):
    c=json.load(open(nb))["cells"][i]
    return "".join("".join(o.get("text") or o.get("data",{}).get("text/plain","")) for o in c.get("outputs",[]))
o=outs("01_behaviour_and_data.ipynb",11); print([l for l in o.splitlines() if "distinct" in l or "subject_description" in l])
print(outs("02_networks_on_courtship.ipynb",3)[-1500:])
print(outs("01_behaviour_and_data.ipynb",8)); print(outs("01_behaviour_and_data.ipynb",10))
EOF
```

```
["subject_description_chars: {'915': 36}", 'distinct subject description texts over all files: 1']
entries/cowley-2024/cowley.py:162: RuntimeWarning: invalid value encountered in divide
  u = u / np.linalg.norm(u, axis=1, keepdims=True)
sessions: 459 | with 4 courtship windows in one chunk: 458 | dropped: ['PDB-control-fly54-210929-1257']
target frames: 164880 | per type (min, max): {'min': 4680, 'max': 26640} = 2.6 to 14.8 min
minutes per type: {'PDB-control': 14.8, 'LC31': 4.8, 'LC22': 4.4, 'LC16': 3.8, 'LC6': 3.8, 'LC24': 3.6, 'LC26': 3.6, 'LC9': 3.6, 'LC13': 3.4, 'LC4': 3.4, 'LPLC2': 3.4, 'LC10bc': 3.2, 'LC10d': 3.2, 'LC15': 3.2, 'LC20': 3.2, 'LC25': 3.2, 'LPLC1': 3.2, 'LC10ad': 3.0, 'LC21': 3.0, 'LC11': 2.8, 'LC12': 2.8, 'LC17': 2.8, 'LC18': 2.8, 'LC10a': 2.6}
real outputs per bin (fwd mm, lat mm, ang deg, Pfast, Pslow, sine): mean [ 5.530e-02  1.000e-04 -7.000e-04  4.360e-02  9.050e-02  1.295e-01] | sd [0.1229 0.0602 5.9746 0.2042 0.287  0.3357]
visual parameters: size [0.049 0.389 0.997] | position [-1.  0.  1.] | rotation [-180.    -0.7  180. ]
frame memory 2.65 GB, read in 264 s

unit attribute: meters | conversion: 1.0
body positions over all sessions span 2.13 to 42.77 | median male head-to-thorax distance 0.652 (a fly is about 2.5 mm long)

frames with |angular velocity| > 90 deg/bin: median fraction per session 4.26e-04 | sessions with any: 449 of 459
largest |angular velocity|, deg/s: 5389.9 = 179.7 deg/bin
mean |angular velocity| over sessions, deg/s: 91.3
```

**Agent calls Bash**

```bash
cd executed/cowley-2024; python - <<'EOF'
import json
txt={}
for nb in ["01_behaviour_and_data.ipynb","02_networks_on_courtship.ipynb","03_networks_on_simple_stimuli.ipynb","04_knockout_simulations.ipynb"]:
    cs=json.load(open(nb))["cells"]
    txt[nb[:2]]="\n".join("".join("".join(o.get("text") or o.get("data",{}).get("text/plain","")) for o in c.get("outputs",[])) for c in cs)
checks={"01":["78.2","59.4","81.7","0.032","0.082","1.051","-1.819","0.0228","0.023","0.055","13.8","2.0"],
"02":["0.431","0.159","0.094","0.4053","0.121","0.422","0.328","0.912","0.803","0.212","parts holding: 2 of 6","8","0.937","0.867","0.529"],
"03":["32.3","44.5","0.048","0.829","0.096","0.045","0.931","0.007","0.138"],
"04":["5000"]}
for k,l in checks.items():
    print(k,[(s, s in txt[k]) for s in l])
EOF
```

```
01 [('78.2', True), ('59.4', True), ('81.7', True), ('0.032', True), ('0.082', False), ('1.051', True), ('-1.819', True), ('0.0228', False), ('0.023', True), ('0.055', False), ('13.8', True), ('2.0', True)]
02 [('0.431', True), ('0.159', True), ('0.094', True), ('0.4053', False), ('0.121', True), ('0.422', True), ('0.328', True), ('0.912', True), ('0.803', True), ('0.212', True), ('parts holding: 2 of 6', True), ('8', True), ('0.937', True), ('0.867', True), ('0.529', True)]
03 [('32.3', True), ('44.5', True), ('0.048', True), ('0.829', True), ('0.096', True), ('0.045', True), ('0.931', True), ('0.007', True), ('0.138', True)]
04 [('5000', False)]
```

**Agent calls Bash**

```bash
cd executed/cowley-2024; python - <<'EOF'
import json
def outs(nb,i):
    c=json.load(open(nb))["cells"][i]
    return "".join("".join(o.get("text") or o.get("data",{}).get("text/plain","")) for o in c.get("outputs",[]))
nb="01_behaviour_and_data.ipynb"
for i in [19,29]: print(i, outs(nb,i)[:2500])
nb="04_knockout_simulations.ipynb"
cs=json.load(open(nb))["cells"]
for i,c in enumerate(cs):
    o=outs(nb,i)
    if o: print("NB04",i,o[-1500:])
EOF
```

```
19 dist mean: named types significant in the stated direction []; stated sign ['LC10a', 'LC9', 'LC6', 'LC26']
    {'LC10a': {'n': 13, 'diff': 1.0511, 'p': 0.1459, 'bh': False}, 'LC9': {'n': 18, 'diff': 0.7711, 'p': 0.2398, 'bh': False}, 'LC6': {'n': 19, 'diff': -1.8192, 'p': 0.006, 'bh': False}, 'LC26': {'n': 18, 'diff': -2.0772, 'p': 0.004, 'bh': False}}
    all significant types: []
dist median: named types significant in the stated direction ['LC10a', 'LC6', 'LC26']; stated sign ['LC10a', 'LC9', 'LC6', 'LC26']
    {'LC10a': {'n': 13, 'diff': 1.8988, 'p': 0.01, 'bh': True}, 'LC9': {'n': 18, 'diff': 0.9566, 'p': 0.0549, 'bh': False}, 'LC6': {'n': 19, 'diff': -1.8009, 'p': 0.004, 'bh': True}, 'LC26': {'n': 18, 'diff': -1.9965, 'p': 0.001, 'bh': True}}
    all significant types: [('LC4', np.float64(-1.66)), ('LC6', np.float64(-1.8)), ('LC10a', np.float64(1.9)), ('LC15', np.float64(-1.63)), ('LC18', np.float64(-1.68)), ('LC20', np.float64(-1.5)), ('LC24', np.float64(-1.85)), ('LC25', np.float64(-2.08)), ('LC26', np.float64(-2.0)), ('LPLC1', np.float64(-1.28)), ('LPLC2', np.float64(-1.99))]
dist_head mean: named types significant in the stated direction ['LC26']; stated sign ['LC10a', 'LC9', 'LC6', 'LC26']
    {'LC10a': {'n': 13, 'diff': 1.0289, 'p': 0.1708, 'bh': False}, 'LC9': {'n': 18, 'diff': 0.7683, 'p': 0.2527, 'bh': False}, 'LC6': {'n': 19, 'diff': -1.8259, 'p': 0.006, 'bh': False}, 'LC26': {'n': 18, 'diff': -2.2178, 'p': 0.002, 'bh': True}}
    all significant types: [('LC26', np.float64(-2.22))]
dist_head median: named types significant in the stated direction ['LC10a', 'LC6', 'LC26']; stated sign ['LC10a', 'LC9', 'LC6', 'LC26']
    {'LC10a': {'n': 13, 'diff': 1.8254, 'p': 0.01, 'bh': True}, 'LC9': {'n': 18, 'diff': 0.9486, 'p': 0.1159, 'bh': False}, 'LC6': {'n': 19, 'diff': -1.8773, 'p': 0.004, 'bh': True}, 'LC26': {'n': 18, 'diff': -2.18, 'p': 0.001, 'bh': True}}
    all significant types: [('LC4', np.float64(-1.61)), ('LC6', np.float64(-1.88)), ('LC10a', np
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/cowley-2024; grep -n -i "extfig8a\|not attempted in any" verifier-1-report.md | head; grep -n -i "64 min\|time limit\|notebook 04" author-revise-1-report.md | head
```

```
19:| extfig8a-reliable-combinations | blocked (metadata_insufficient) | Needs the LC type per file (absent, as above). Not attempted in any notebook. |
58:- Imaging: the names, sizes and timestamps of the 32 `stimulus/presentation` series, and `general/subject/genotype`, `general/experiment_description` and the imaging-plane description or location for each of the 36 files. These would settle whether any imaging claim, or the per-file part of extfig8a, could be tested.
1:I responded to all 11 points and the "could not check" list in the verifier's report. The re-run was cut short, though. `python tools/entry.py all entries/cowley-2024` hit the 2-hour command limit while it was in notebook 04, so it left no stamp. Notebook 02 took 64 min in that run, over the 60-min limit, and notebook 03 took 45. I then ran notebook 04 by itself in the entry's environment and its numbers are unchanged. All four executed copies now match the entry and `check` gives 0 errors, but the workflow will need a full run, and notebook 02 is too slow for that run to pass as it stands.
```

**Agent**

Numbers match the record. Now editing the attempt record.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "- claim: fig1e-distance-changes\n  outcome: partially_reproduced\n  notebook: 01_behaviour_and_data.ipynb",
 "new_string": "- claim: fig1e-distance-changes\n  outcome: partially_reproduced\n  assumed: true\n  notebook: 01_behaviour_and_data.ipynb"
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "  - The paper does not name the permutation test statistic; both readings of the claims file (difference\n    of means, of medians) are run, and the outcome is the better of the two, as the claims file allows.",
 "new_string": "  - Assumed the difference of medians as the test statistic. The paper does not name it; both readings\n    of the claims file (difference of means, of medians) are run, and the outcome rests on medians. With\n    means the claim is not reproduced. The paper used one statistic for all its permutation tests, and\n    no single statistic makes this claim, fig1e-sine-proportion and extfig1g-control-years all hold; with\n    means this claim fails, with medians the other two fail."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "  - The permutation statistic is not named in the paper; both readings are run.",
 "new_string": "  - The permutation statistic is not named in the paper; both readings are run, and the criterion takes\n    the outcome under one reading. The outcome holds only with the difference of means, while fig1e-distance-changes\n    holds in part only with medians (see its deviation)."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "    chunk (164,880 target frames, 2.6 min per LC type and 14.8 min for control), where the paper drew",
 "new_string": "    chunk (164,880 target frames, 2.6 to 4.8 min per LC type and 14.8 min for control), where the paper drew"
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "were written by Keras 2 and do not load; the two evaluations agree to 3e-6.",
 "new_string": "were written by Keras 2 and do not load; the two evaluations differ by at most 4.1e-6."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "No file names the LC type imaged; the subject description is the same generic\n    text in every file.",
 "new_string": "No file names the LC type imaged; the subject description is one text, of\n    915 characters, in all 36 files."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "    not contribute to all three song outputs, LC22 not to forward velocity and Pfast, LC13 not to angular\n    velocity or sine song.",
 "new_string": "    not contribute to all three song outputs, and LC22 not to forward velocity and Pfast. LC13 does not\n    contribute to angular velocity (0.04); its sine change is negative (-0.14), so it contributes to sine\n    song under reading a and not under reading b, and the LC13 part fails under both."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "  statement: The 36 two-photon imaging files do not say which LC type was imaged (no genotype; the subject\n    description is the same text in every file), and hold",
 "new_string": "  statement: The 36 two-photon imaging files do not say which LC type was imaged (no genotype; the subject\n    description is one text, the same in all 36 files), and hold"
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "  statement: The song-label series states a rate of 30 Hz but holds about two labels per behaviour frame\n    (60 Hz, every second label agreeing with the 30 Hz song bits at 0.98 to 0.998), and in 108 sessions\n    it runs on past the end of the tracks, to 23.6 times their length. Its description says NaN marks\n    copulation, but the series is int64.",
 "new_string": "  statement: The song-label series states a rate of 30 Hz but holds two labels per behaviour frame in\n    most sessions (median 2.001; 60 Hz). In the one session compared, every second label agrees with the\n    30 Hz song bits at 0.98 to 0.998. In 108 sessions the series holds more than 2.1 labels per behaviour\n    frame, up to 23.6, so at 60 Hz it runs on past the end of the tracks, to about 11.8 times their duration.\n    Its description says NaN marks copulation, but the series is int64."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "  statement: The male angular velocity series reaches about 180 degrees per bin (5,390 deg/s) in 449 of\n    459 sessions, a median of 0.04% of frames per session, consistent with head and tail swaps in the\n    tracking.",
 "new_string": "  statement: The male angular velocity series exceeds 90 degrees per bin in 449 of 459 sessions, in a\n    median of 0.04% of frames per session, and reaches 179.7 degrees per bin (5,390 deg/s); the median\n    per-session maximum is 5,378 deg/s and the smallest 832 deg/s. This is consistent with head and tail\n    swaps in the tracking."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "03 cells 26 and 29 and a fig5bc section). The re-run of this revision ran notebooks 01 to 03 and was\n    stopped by the time limit during notebook 04, whose code did not change; notebook 02 took 64 min in\n    that run.",
 "new_string": "03 cells 26 and 29 and a fig5bc section). The author's own re-run in that revision ran notebooks 01\n    to 03 and was stopped by the command time limit during notebook 04, whose code did not change (notebook\n    02 took 64 min in that run); the executed copies given to round 2 come from a later complete run, in\n    which notebook 02 took 55 min and notebook 04 ran to completion in 17 min."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "    reason: Needs the LC type per file (absent).",
 "new_string": "    reason: Needs the LC type per file (absent). Not attempted in any notebook."
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
rec=yaml.safe_load(open("attempts/cowley-2024-02.yaml"))
outs={o["claim"]:o["outcome"] for o in rec["outcomes"]}
print(len(outs)); print(list(outs))
EOF
```

```
36
['methods-courtship-sessions', 'methods-courtship-frames', 'fig1e-distance-changes', 'extfig1c-distance-values', 'extfig1c-blind-larger', 'fig1e-sine-proportion', 'extfig1f-lc10a-lc9-less-song', 'extfig1b-female-in-front', 'extfig1g-control-years', 'fig1f-behaviour-prediction', 'fig1gh-mean-change-prediction', 'extfig4d-ko-beats-do-nok-means', 'extfig3d-ko-vs-do-nok-runs', 'methods-imaging-flies', 'extfig8a-reliable-combinations', 'fig2-artificial-responses', 'fig2e-noise-corrected-r2', 'fig2e-ko-beats-other-networks', 'extfig8b-all-runs', 'extfig8d-linear-mapping', 'extfig6d-neural-consistency', 'extfig5c-behaviour-consistency', 'fig3a-units-respond', 'fig3b-no-single-unit-code', 'extfig11-one-hot', 'fig4-single-inactivation-small', 'fig4bc-clip-contributors', 'fig3g-size-encoders', 'fig3g-distributed-code', 'fig4d-size-forward-sufficient-necessary', 'fig4e-pslow-all-but-two', 'fig4f-simple-stimuli-contributors', 'fig3e-variance-decomposition', 'fig3d-tuning-examples', 'fig5bc-connectome-sharing', 'extfig2-simulation-recovery']
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
rec=yaml.safe_load(open("attempts/cowley-2024-02.yaml"))
outs={o["claim"]:o["outcome"] for o in rec["outcomes"]}
gen="Agrees; the outcome matches its criterion and the printed numbers."
R={
"extfig1c-distance-values":"Now not reproduced, which is right: the criterion has no partial case.",
"fig3e-variance-decomposition":"Now not reproduced, which is right: the criterion has no partial case. Both size scales are run (NB03 cells 26 and 29) and both fail; the 2x scale gives an interaction share of 44.5%.",
"extfig2-simulation-recovery":"Now not reproduced, which is right: the criterion has no partial case.",
"extfig1c-blind-larger":"Blocked by other, not data missing, is accepted: ref. 9 names a Princeton DataSpace deposit that the attempt did not check.",
"fig1e-distance-changes":"Agrees with the outcome, but it rests on the difference of medians without being marked as assumed. Under means none of the four named types is significant (NB01 cell 19), which is not reproduced. The criterion does not say \"under one reading\"; only the sine criterion does. The paper used one statistic for all these tests; under means alone fig1e becomes not reproduced, under medians alone the sine claim and extfig1g do. fig1e should be marked assumed, and the record and README should say the three behavioural outcomes cannot all hold under one statistic.",
"fig1e-sine-proportion":"Agrees; the outcome rests on means, and under medians it is 0 of 6 (NB01 cell 23).",
"extfig1g-control-years":"Agrees; the assumption (difference of means) is stated in the deviations and in NB01 cell 30 and is reasonable on its own. Under medians it would not be reproduced (NB01 cell 29, Pfast p = 0.082).",
"fig1f-behaviour-prediction":"Agrees. B1 and B2 are resolved (NB02 cell 8): without the 75 wrap frames angular R2 is 0.121, still below 0.135, and no fresh draw reaches 0.45 forward. Retraining on a new split (reading S b) was not run; since the test frames were mostly training frames this would be expected to raise R2 if anything, so the outcome looks sound, but it is still untested.",
"fig3a-units-respond":"Agrees with the outcome as tested. B9 stays open: reading b (nonzero variance) cannot fail, and under reading a position (10) and rotation (11) fall short; the attempt deferred this to its questions file.",
"extfig6d-neural-consistency":"Agrees; reproduced but fragile. Vary position against noKO gives p = 0.048, and seed +2000 gives 2 of 3; the record marks it seed_sensitive.",
"fig5bc-connectome-sharing":"Agrees; NB03 cell 31 now has a section saying it was not attempted and why (B4 resolved).",
"methods-imaging-flies":"Agrees. B3 resolved: NB01 cell 11 prints all 32 stimulus series, all start at 0 with no timestamps or intervals, and genotype is empty in all 36 files.",
"methods-courtship-frames":"Agrees; the per-criterion courtship shares asked for are in NB01 cell 16.",
"fig3d-tuning-examples":"Agrees; under the other size scale (NB03 cell 29) none of the three examples holds either.",
}
resp={
"fig1e-distance-changes":"Marked assumed (difference of medians). The deviation, the conclusion in notebook 01 (cell 20), the notebook's Summary and the README now say that with means this claim is not reproduced and that no single statistic makes this claim, fig1e-sine-proportion and extfig1g-control-years all hold. Outcome unchanged. Question (1) to the paper's authors in the findings already asks which statistic was used; the same point is asked of a reader in questions/cowley-2024.yaml.",
"fig1e-sine-proportion":"The deviation, the Summary of notebook 01 and the README now say the outcome holds only with means, against medians for fig1e-distance-changes. Not marked assumed, since its criterion takes the outcome under one reading. Outcome unchanged.",
"fig1f-behaviour-prediction":"Corrected the deviation: 2.6 to 4.8 min per LC type (notebook 02 cell 3 now prints the minutes of every type), and the numpy and Keras evaluations differ by at most 4.1e-6. Retraining on a new split was not run: it means training the 1-to-1 network with knockout as the Methods describe, beyond what this revision could run. Outcome unchanged.",
"fig4bc-clip-contributors":"Corrected the notes and the notebook 02 conclusion: LC13 does not contribute to angular velocity (0.04) under either reading; its sine change is -0.14, so it contributes to sine under reading a and not under reading b. The LC13 part fails either way. Outcome unchanged.",
"methods-imaging-flies":"Notebook 01 cell 11 now also prints the number of distinct subject description texts (1 over 36 files), which supports the sentence in the notes and in the imaging finding.",
"extfig5c-behaviour-consistency":"Corrected the notebook 03 conclusion (cell 22) to 12 pairs: the forward-velocity and three song outputs on all three sequences.",
"methods-courtship-frames":"Corrected the notebook 01 conclusion (cell 17): the speed criterion admits 2.0% (LC21) to 13.8% (LPLC2) of a type's frames.",
"methods-courtship-sessions":"Corrected the data check (notebook 01 cell 4): positions run from 2.1 to 42.8.",
"fig3a-units-respond":"No change; the question to a reader stays in questions/cowley-2024.yaml.",
}
res=[]
for cl,o in outs.items():
    d={"claim":cl,"agrees":True,"outcome":o,"reason":R.get(cl,gen)}
    if cl in resp: d["response"]=resp[cl]
    res.append(d)
v={"date":"2026-12-12","kind":"agent","by":"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
"reviewed":("Round 2. The full executed notebooks of the complete run of 2026-12-12, 08:02 to 10:05, the helper module, the claims file "
"and the attempt record, with the paper. Report in transcripts/cowley-2024/verifier-2-report.md. Points without a claim of their own, with the response. "
"Sentences the numbers do not support: notebook 01 cell 4 (position range, now 2.1 to 42.8) and cell 17 (speed criterion, now 2.0 to 13.8%); "
"notebook 02 cell 0 and the Summary (test minutes, now 2.6 to 4.8 min per LC type, with every type printed in cell 3) and cell 29 (LC13); "
"notebook 03 cell 22 (12 pairs); the record's fig1f deviation (4.1e-6); finding-song-label-rate (two labels per frame, about 11.8 times the track duration at 60 Hz, "
"agreement shown in one session); finding-angular-jumps (449 sessions have a frame above 90 degrees per bin; smallest per-session maximum 832 deg/s); "
"the subject description (notebook 01 cell 11 now prints one distinct text over 36 files); the round-1 note on the run (corrected: the author's own run was "
"stopped in notebook 04, the copies reviewed come from a later complete run); and the README run times, now given from both complete runs. "
"The extfig8a round-1 reason now includes the omitted \"Not attempted in any notebook\". The re-run of this revision (python tools/entry.py all) "
"passed: notebook 01 341 s, 02 3,107 s, 03 1,937 s, 04 719 s, with every number the conclusions use unchanged. No finding is rated critical; "
"the verifier would keep every current rating."),
"results":res,"findings":[]}
txt=yaml.safe_dump([v],sort_keys=False,width=105,allow_unicode=True)
open("attempts/cowley-2024-02.yaml","a").write(txt)
EOF
tail -5 attempts/cowley-2024-02.yaml; grep -c "^- date" attempts/cowley-2024-02.yaml
```

```
- claim: extfig2-simulation-recovery
    agrees: true
    outcome: not_reproduced
    reason: 'Now not reproduced, which is right: the criterion has no partial case.'
  findings: []
2
```

**Agent calls Bash**

```bash
cd  cat >> questions/cowley-2024.yaml <<'EOF'
- claim: fig1e-distance-changes
  asked: 2026-12-12
  question: >-
    Shared detail T leaves the permutation test statistic open (difference of means or of medians),
    and each claim is judged under its readings separately. The paper names one set of statistical
    methods for all its permutation tests, so it presumably used one statistic throughout. Should the
    claims that cite T (fig1e-distance-changes, fig1e-sine-proportion, extfig1g-control-years and the
    others) be judged under one reading together, and if so, which one? The fig1e-sine-proportion
    criterion says "under one reading" while fig1e-distance-changes does not.
  passage: >-
    Methods, Statistical analysis (permutation tests, two-sided and non-paired unless stated), as
    summarised in the claims file's shared detail T.
  why: >-
    With the difference of means fig1e-distance-changes is not reproduced (no type survives correction)
    while fig1e-sine-proportion is partially reproduced and extfig1g-control-years reproduced; with the
    difference of medians fig1e-distance-changes is partially reproduced while the other two are not.
    No single statistic makes all three hold.
EOF
grep -n "Statistical analysis" -A6 claims/cowley-2024.yaml | head -12
```

```
65:# and non-paired unless stated, P < 0.001 the floor (Methods, Statistical analysis). Shared open
66-# details, cited by letter in the criteria:
67-#   T. The test statistic of the permutation tests is not named. Readings: (a) difference of means
68-#      (the legends show means); (b) difference of medians. Same for paired tests (mean of paired
69-#      differences).
70-#   S. The released networks were trained on all courtship frames outside a random test set (3-s
71-#      windows, 15 min per LC type and control) and a control validation set; the split is not
```

**Agent calls Bash**

```bash
cd  ls paper; grep -rn -i "permutation test" paper/* | head -8
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o -i ".\{200\}statistical analysis.\{400\}" paper/*.txt | head -3; grep -n -o -i ".\{100\}permutation test.\{150\}" paper/*.txt | sed -n 2,8p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p="questions/cowley-2024.yaml"; s=open(p).read()
a="""    and each claim is judged under its readings separately. The paper names one set of statistical
    methods for all its permutation tests, so it presumably used one statistic throughout. Should the"""
b="""    and each claim is judged under its readings separately. The paper describes every one of these
    tests in the same words ("permutation test") without naming a statistic, so it presumably used one
    statistic throughout. Should the"""
c="""    Methods, Statistical analysis (permutation tests, two-sided and non-paired unless stated), as
    summarised in the claims file's shared detail T."""
d="""    Short lines denote means; horizontal dashed line denotes mean of control sessions. Asterisks
    denote significant deviation from control. P < 0.05, permutation test, false discovery
    rate-corrected for multiple comparisons; n > 12 (Figure 1e legend). The Extended Data Figure 1
    legend gives the 2017 against 2021 comparison as "n.s. denotes p > 0.05, permutation test".
    The claims file's shared detail T."""
for x,y in [(a,b),(c,d)]:
    assert s.count(x)==1; s=s.replace(x,y)
open(p,"w").write(s)
import yaml; yaml.safe_load(open(p))
EOF
date -u
```

```
Sat Dec 12 12:09:28 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p="entries/cowley-2024/README.md"; s=open(p).read()
for a,b in [("About 55 minutes,","50 to 55 minutes in the two complete runs,"),
            ("About 47\n  minutes,","30 to 47\n  minutes,"),
            ("About 17 minutes.","12 to 17 minutes."),
            ("claims. About five minutes.","claims. Four to six minutes.")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
p="entries/cowley-2024/entry.yaml"; s=open(p).read()
s=s.replace("runtime_minutes: 5\n","runtime_minutes: 6\n"); open(p,"w").write(s)
EOF
sed -n 50,75p entries/cowley-2024/README.md; grep -n "rather\|—" entries/cowley-2024/README.md attempts/cowley-2024-02.yaml questions/cowley-2024.yaml | head
```

```
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/cowley-2024-02.yaml`](../../attempts/cowley-2024-02.yaml).

- `01_behaviour_and_data.ipynb`: the data check, the findings about the files and the behavioural
  claims. Four to six minutes.
- `02_networks_on_courtship.ipynb`: the released networks on the dataset's reconstructed visual
  input. 50 to 55 minutes in the two complete runs, most of it running 30 networks and drawing two further sets of test windows.
- `03_networks_on_simple_stimuli.ipynb`: the networks on the repository's simple sequences and a
  bank of 125,000 static images drawn by the repository's procedure, at two size scales. 30 to 47
  minutes, most of it drawing the images and running the networks on them.
- `04_knockout_simulations.ipynb`: the paper's linear-network simulation scripts under ten seeds.
  12 to 17 minutes.
- `cowley.py`: loading, the courtship-frame criteria, the permutation tests, and the network
  evaluated from its weights file (the `.keras` files were written by Keras 2 and do not load in
  Keras 3).

Checks made: the counts of sessions by genotype and year, units and ranges of every variable
used, the alignment of the reconstructed images with the tracks (the female's position in the
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p="entries/cowley-2024/README.md"; s=open(p).read()
a="input. 50 to 55 minutes in the two complete runs, most of it running 30 networks and drawing two further sets of test windows."
b="input. 50 to 55 minutes in the two complete runs, most of it running 30 networks and drawing two\n  further sets of test windows."
assert s.count(a)==1; open(p,"w").write(s.replace(a,b))
EOF
sed -n 14,22p entries/cowley-2024/README.md; sed -n 44,50p entries/cowley-2024/README.md; python tools/entry.py check entries/cowley-2024 2>&1 | tail -5
```

```
| 459 courtship sessions, 75 control, counts per LC type | Reproduced |
| About 70% courtship frames in controls, 42% for LC9 | Not reproduced |
| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced (assumes the median as test statistic) |
| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Not reproduced |
| Blinding raises distance by 4.80 mm | Blocked: sessions not in the dandiset |
| Six LC types raise the proportion of sine song | Partially reproduced (with the mean as test statistic, seed sensitive) |
| LC10a and LC9 sing less of all three song types | Reproduced |
| LC9, LC10a, LC10ad and LC21 have the female in front less | Reproduced |
| 2017 and 2021 controls differ only in Pfast song | Reproduced (assumes the mean as test statistic) |

The paper does not name the statistic of its permutation tests. No single statistic makes all three
behavioural outcomes above hold: with the difference of means the distance claim is not reproduced, and
with the difference of medians the sine claim and the 2017 against 2021 claim are not.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
0 error(s)
```

**Agent**

Entry checks pass. Running the full entry again so the stamp matches the edited README and entry.yaml (about 100 minutes).

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/cowley-2024 2>&1 | tail -8; date -u
```

```
Sat Dec 12 12:09:45 UTC 2026
Installed kernelspec registry-cowley-2024 in executed/cowley-2024/.venv/share/jupyter/kernels/registry-cowley-2024
0 error(s)
pass  01_behaviour_and_data.ipynb  (341 s)
pass  02_networks_on_courtship.ipynb  (3100 s)
pass  03_networks_on_simple_stimuli.ipynb  (1933 s)
pass  04_knockout_simulations.ipynb  (716 s)
Sat Dec 12 13:51:38 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/cowley-2024; ls -a | grep clean; python - <<'EOF'
import json
txt={}
for nb in ["01_behaviour_and_data.ipynb","02_networks_on_courtship.ipynb","03_networks_on_simple_stimuli.ipynb","04_knockout_simulations.ipynb"]:
    cs=json.load(open(nb))["cells"]
    txt[nb[:2]]="\n".join("".join("".join(o.get("text") or o.get("data",{}).get("text/plain","")) for o in c.get("outputs",[])) for c in cs)
checks={"01":["78.2","59.4","81.7","0.032","0.0819","1.051","-1.819","0.0549","distinct subject description texts over all files: 1"],
"02":["0.431","0.159","0.094","4.0531","0.121","0.422","0.328","0.912","0.803","0.212","parts holding: 2 of 6","'LC31': 4.8","0.937"],
"03":["32.3","44.5","0.048","0.829","0.096","0.045","0.931","0.007","0.138"],
"04":["criterion holds under 1 of 10 claim seeds","[6, 6, 5, 5, 2, 8, 7, 5, 6, 4]"]}
for k,l in checks.items(): print(k,all(s in txt[k] for s in l),[s for s in l if s not in txt[k]])
EOF
```

```
.clean-run.json
01 True []
02 True []
03 True []
04 True []
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p="attempts/cowley-2024-02.yaml"; s=open(p).read()
import re
i=s.index("The re-run of this revision (python tools/entry.py all)")
print(s[i:i+400])
EOF
```

```
The re-run of this revision (python tools/entry.py all) passed:
    notebook 01 341 s, 02 3,107 s, 03 1,937 s, 04 719 s, with every number the conclusions use unchanged. No
    finding is rated critical; the verifier would keep every current rating.'
  results:
  - claim: methods-courtship-sessions
    agrees: true
    outcome: reproduced
    reason: Agrees; the outcome matches its criterion and t
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p="attempts/cowley-2024-02.yaml"; s=open(p).read()
a="""The re-run of this revision (python tools/entry.py all) passed:
    notebook 01 341 s, 02 3,107 s, 03 1,937 s, 04 719 s, with every number the conclusions use unchanged."""
b="""The final re-run of this revision (python tools/entry.py all) passed:
    notebook 01 341 s, 02 3,100 s, 03 1,933 s, 04 716 s, with every number the conclusions use unchanged."""
assert s.count(a)==1; open(p,"w").write(s.replace(a,b))
EOF
python tools/entry.py check entries/cowley-2024 2>&1 | tail -3; python tools/entry.py run entries/cowley-2024 2>&1 | tail -2; grep -n "rather\|—" attempts/cowley-2024-02.yaml questions/cowley-2024.yaml entries/cowley-2024/README.md; date -u
```

```
0 error(s)
pass  04_knockout_simulations.ipynb  (716 s, reused)
reused the executed copies of 2026-12-12 13:51 UTC: nothing the run reads has changed since (hash 454dc4e619bd). Nothing was executed and no environment was built; --fresh runs it again.
Sat Dec 12 13:51:55 UTC 2026
```

**Agent**

I've worked through every point in the round-2 report. No outcome changed, I proposed no change, and so no third round is needed.

**Outcomes.** The verifier agreed with all 36. Two outcomes are newly tied to a choice of test statistic:
- **fig1e-distance-changes** is now marked `assumed: true`, since it rests on the difference of medians. With means it would be not reproduced.
- **fig1e-sine-proportion** holds only with means, which its criterion allows ("under one reading"), so I did not mark it assumed.

The deviations, the notebook 01 conclusion and Summary, and the README now say that no single statistic makes fig1e-distance-changes, fig1e-sine-proportion and extfig1g-control-years all hold.

**Corrections, all checked against the new outputs:**
- **Notebook 01:** the position range is now 2.1 to 42.8, and the speed criterion admits 2.0% (LC21) to 13.8% (LPLC2) of a type's frames.
- **Notebook 02:** test frames are now given as 2.6 to 4.8 min per LC type, in the header, the Summary and the fig1f deviation. The LC13 sentence now says it contributes to sine song under reading a only, and the LC13 part fails either way.
- **Notebook 03:** the conclusion now counts 12 pairs, not six.
- **Attempt record:**
  - The numpy and Keras evaluations differ by at most 4.1e-6.
  - The song-label finding now gives about 2 labels per frame, about 11.8 times the track duration, and notes the 0.98 to 0.998 agreement comes from one session.
  - The angular-jump finding now gives sessions with a frame above 90°/bin, and the smallest per-session maximum, 832 deg/s.
  - The round-1 note now says my own re-run was cut off in notebook 04, and the copies the verifier saw came from a later complete run.
  - The verifier's "Not attempted in any notebook" is restored to its round-1 extfig8a reason.
- **README and entry.yaml:** run times now come from the two complete runs.

**Outputs added:** notebook 01 cell 11 prints the number of distinct subject description texts (1 over 36 files), which backs the "same text in every file" statement. Notebook 02 cell 3 prints the test minutes for every type.

**Record and questions:** round 2 is recorded under `verifications`, with each claim's reason and my response. `findings` is empty because no finding is rated critical, and the verifier would keep all current ratings. I added a question to `questions/cowley-2024.yaml` asking whether the claims that use the open test statistic (shared detail T) should be judged under one reading together. The fig3a reading-b question stays open.

**Re-run:** `python tools/entry.py all entries/cowley-2024` ran twice, the second time because I edited the README after the first. The final run passed: notebook 01 341 s, 02 3,100 s, 03 1,933 s, 04 716 s. Every number the conclusions use is unchanged. `check` reports 0 errors, and `run` now reuses the stamped copies.

**Not done:** retraining the networks on a new split for fig1f (reading S b). It means training the 1-to-1 network with knockout, which this revision could not fit in its time. The verifier also judged the not-reproduced outcome sound without it. Nothing is committed.

## End of run

53 turns, 209 minutes, $3.42 at API prices, result: success.
