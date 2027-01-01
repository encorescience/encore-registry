# bezmaternykh-2021 · author · run 52949423073

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/bc6uzl6tg.txt

Preview (first 2KB):
Thu Dec 31 11:11:21 UTC 2026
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; ls paper entries claims attempts tools
```

```
<persisted-output>
Output too large (70.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/by39o6k8z.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/bezmaternykh-2021.yaml
```

```
<persisted-output>
Output too large (78.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/bozdzrbev.txt

Preview (first 2KB):
# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
# number used here is printed in the text or a table. Table numbers below follow the order of the
# tables in the text file, which agrees with the citations in the Results.
#
# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
# default values (visited 2026-12-31).
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 28,
 "allow_large": true
}
```

```
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
[... 773 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/bezmaternykh-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
2	# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
3	# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
8	# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
9	# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
10	# number used here is printed in the text or a table. Table numbers below follow the order of the
11	# tables in the text file, which agrees with the citations in the Results.
12	#
13	# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
14	# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
15	# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
16	# default values (visited 2026-12-31).
17	#
18	# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
19	# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
20	# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
[... 1631 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls paper entries claims attempts tools questions; wc paper/*; nproc; free -g; df -h .
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/archives/openneuro.md | cut -c1-600 | tail -n +38 | head -150; ls paper entries/fouke-2025 tools questions papers/datasets/*bezm* papers/author-notes 2>&1| head -80; wc paper/*; nproc; free -g; df -h .
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1155-2021-8846097.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat papers/datasets/bezmaternykh-2021.yaml; python3 - <<'E'
s=open('attempts/fouke-2025-01.yaml').read()
print(len(s)); print(s[:7000]); print('.....'); i=s.find('findings:'); print(s[i:i+3500]); i=s.find('provenance'); print(s[i:i+1500])
E
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls tools schemas tests | head -80; wc -l tools/entry.py; grep -n "def \|sys.version\|timeout\|kernel" tools/entry.py | head -90; which uv python; python --version; mkdir -p $TMPDIR/w; echo $TMPDIR; git status --short | head
```

```
Thu Dec 31 11:11:35 UTC 2026
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_entry.py
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,sys,collections
for d,t in [("ds003007","1.0.1"),("ds002748","1.0.5")]:
    q='query { snapshot(datasetId: "%s", tag: "%s") { created hexsha files(recursive: true) { filename size annexed id urls } } }'%(d,t)
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r)); s=j["data"]["snapshot"]
    json.dump(s,open(f"{sys.argv[1]}/{d}.json","w"))
    f=s["files"]; print(d,s["created"],s["hexsha"],len(f),sum(x["size"] or 0 for x in f)/1e9)
    for x in f[:12]+f[-4:]: print(x["filename"],x["size"],x["urls"][0][:110])
    print(collections.Counter(x["filename"].split("_")[-1] for x in f))
    for x in f:
        if "/" not in x["filename"]:
            c=urllib.request.urlopen(x["urls"][0]).read().decode(); print("=====",x["filename"]); print(c[:6000])
E
python3 $TMPDIR/ls.py $TMPDIR
```

```
ds003007 2021-08-03T05:38:38.000Z 06e11fafc6ba8f7012ad3ef3ecc790ee9ed6ee17 110 1.92595002
CHANGES 121 https://openneuro.org/crn/datasets/ds003007/objects/94be91371012a30671c167195a76e18ddc0f3d49?filename=CHANGES
README 282 https://openneuro.org/crn/datasets/ds003007/objects/609008c43f2473807258a3c9a8ab931be7a69bf2?filename=README
dataset_description.json 943 https://openneuro.org/crn/datasets/ds003007/objects/80cf630af5e35efead6eb26acac5d656aaaccab6?filename=dataset_
.gitattributes 284 https://openneuro.org/crn/datasets/ds003007/objects/cbe8be6ae0096250c16bdc3640e50742989569e1?filename=.gitattr
participants.json 4275 https://openneuro.org/crn/datasets/ds003007/objects/128dec2ae64b7dd592acdb1761ee442d16f8348c?filename=particip
participants.tsv 3768 https://openneuro.org/crn/datasets/ds003007/objects/b08c46fc068ccb5766db522ab1e8177aa307900d?filename=particip
task-rest_bold.json 261 https://openneuro.org/crn/datasets/ds003007/objects/182fd956ddf8e5cf7b94f2c46a48b00ecc79233f?filename=task-res
sub-29/ses-pre/func/sub-29_ses-pre_task-rest_bold.nii.gz 28160996 https://s3.amazonaws.com/openneuro.org/ds003007/sub-29/ses-pre/func/sub-29_ses-pre_task-rest_bold.nii.gz?versi
sub-29/ses-pre/anat/sub-29_ses-pre_T1w.nii.gz 3273748 https://s3.amazonaws.com/openneuro.org/ds003007/sub-29/ses-pre/anat/sub-29_ses-pre_T1w.nii.gz?versionId=cR1I93
sub-29/ses-post/func/sub-29_ses-post_task-rest_bold.nii.gz 29733435 https://s3.amazonaws.com/openneuro.org/ds003007/sub-29/ses-post/func/sub-29_ses-post_task-rest_bold.nii.gz?ver
sub-29/ses-post/anat/sub-29_ses-post_T1w.nii.gz 3088374 https://s3.amazonaws.com/openneuro.org/ds003007/sub-29/ses-post/anat/sub-29_ses-post_T1w.nii.gz?versionId=AuH3
sub-28/ses-pre/func/sub-28_ses-pre_task-rest_bold.nii.gz 29762792 https://s3.amazonaws.com/openneuro.org/ds003007/sub-28/ses-pre/func/sub-28_ses-pre_task-rest_bold.nii.gz?versi
sub-01/ses-pre/anat/sub-01_ses-pre_T1w.nii.gz 2923893 https://s3.amazonaws.com/openneuro.org/ds003007/sub-01/ses-pre/anat/sub-01_se
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p tools/entry.py; sed -n 182,535p tools/entry.py
```

```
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
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in https://api.github.com/repos/trendscenter/gift "https://api.github.com/search/repositories?q=fnc+toolbox+trendscenter" https://api.github.com/repos/spm/spm12 https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/PNAS_Smith09_rsn10.nii.gz https://findlab.stanford.edu/functional_ROIs.html http://mialab.mrn.org/software/fnc https://trendscenter.org/software/fnc/ https://trendscenter.org/trends/software/fnc/; do echo "== $u"; curl -sL -o o.txt -w "%{http_code} %{size_download} %{url_effective}\n" --max-time 40 "$u"; head -c 300 o.txt | strings | head -5; done
(uv venv -q --python 3.13 $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python antspyx nibabel nilearn numpy scipy pandas matplotlib fsspec aiohttp scikit-learn 2>&1 | tail -5); $TMPDIR/v/bin/python -c "import ants,nilearn,scipy;print(nilearn.__version__,scipy.__version__)"
```

```
== https://api.github.com/repos/trendscenter/gift
200 6926 https://api.github.com/repos/trendscenter/gift
  "id": 199913317,
  "node_id": "MDEwOlJlcG9zaXRvcnkxOTk5MTMzMTc=",
  "name": "gift",
  "full_name": "trendscenter/gift",
  "private": false,
== https://api.github.com/search/repositories?q=fnc+toolbox+trendscenter
200 73 https://api.github.com/search/repositories?q=fnc+toolbox+trendscenter
  "total_count": 0,
  "incomplete_results": false,
  "items": [
== https://api.github.com/repos/spm/spm12
200 6449 https://api.github.com/repos/spm/spm12
  "id": 103138273,
  "node_id": "MDEwOlJlcG9zaXRvcnkxMDMxMzgyNzM=",
  "name": "spm12",
  "full_name": "spm/spm12",
  "private": false,
== https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/PNAS_Smith09_rsn10.nii.gz
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p gift; curl -s "https://api.github.com/repos/trendscenter/gift/tags" | grep '"name"' | head -20
curl -s "https://api.github.com/repos/trendscenter/gift/commits?per_page=1" | grep '"sha"' | head -1
curl -s "https://api.github.com/repos/trendscenter/gift/git/trees/HEAD?recursive=1" > gift/tree.json
python3 - <<'E'
import json,re
t=json.load(open('gift/tree.json'));print(t.get('truncated'),len(t['tree']))
for x in t['tree']:
    p=x['path']
    if re.search(r'(?i)fnc|lag|estimate_dim|preproc_data|defaults\.m|icasso|backrec|back_rec|grey|white|csf|rsn|stanford|findlab|template|dewarp|infomax|runica|percent|calculate_pca|setup_analysis',p) and not p.endswith(('.jpg','.html','.png')): print(p,x.get('size'))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://trendscenter.org/software/fnc/ | python3 -c "
import re,sys;s=sys.stdin.read();print(sorted(set(re.findall(r'href=\"([^\"]*(?:fnc|zip|FNC|pdf)[^\"]*)\"',s))))"
for u in "https://trendscenter.org/trends/software/fnc/software/FncVer2.3.zip" "http://mialab.mrn.org/software/fnc/software/FncVer2.3.zip" "https://web.archive.org/web/2016/http://mialab.mrn.org/software/fnc/index.html" "https://web.archive.org/web/2018/http://findlab.stanford.edu/functional_ROIs.html" "https://web.archive.org/cdx/search/cdx?url=mialab.mrn.org/software/fnc*&output=text&collapse=urlkey&limit=60" "https://web.archive.org/cdx/search/cdx?url=findlab.stanford.edu/*zip*&output=text&collapse=urlkey&limit=40" "https://api.github.com/search/repositories?q=stanford+functional+rois+findlab" "https://api.github.com/search/repositories?q=functional+network+connectivity+toolbox+calhoun"; do echo "== $u"; curl -sL -o o.txt -w "%{http_code} %{size_download} %{url_effective}\n" --max-time 60 "$u"; grep -v "^\s*<" o.txt | head -c 1500; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > hdr.py <<'E'
import json,sys,time,gzip,io,urllib.request,nibabel as nib,numpy as np
from concurrent.futures import ThreadPoolExecutor
import fsspec,zlib
def hdr(x):
    with fsspec.open(x["urls"][0],"rb",block_size=2**17) as f:
        raw=f.read(100000)
    d=zlib.decompressobj(31).decompress(raw)
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(d[:348])) if 0 else nib.Nifti1Header(d[:348],check=False)
    return x["filename"],h.get_data_shape(),tuple(np.round(h.get_zooms(),2)),float(h['scl_slope']),h.get_data_dtype(),np.round(h.get_best_affine()[:3],1).tolist(),int(h['qform_code']),int(h['sform_code'])
for d in ["ds002748","ds003007"]:
    fs=[x for x in json.load(open(f"{sys.argv[1]}/{d}.json"))["files"] if x["filename"].endswith("nii.gz")]
    fs.sort(key=lambda x:x["filename"])
    with ThreadPoolExecutor(12) as e: r=list(e.map(hdr,fs))
    from collections import Counter
    for k in ("bold","T1w"):
        print(d,k,Counter((a[1],a[2],a[3],str(a[4]),a[6],a[7]) for a in r if k in a[0]).most_common(12))
        print([a[5] for a in r if k in a[0]][:2])
ids={}
for d in ["ds002748","ds003007"]:
    for x in json.load(open(f"{sys.argv[1]}/{d}.json"))["files"]:
        if x["filename"].endswith("nii.gz"): ids.setdefault(x["id"],[]).append(d+":"+x["filename"]) 
dup=[v for v in ids.values() if len(v)>1]; print(len(dup)); print(*dup,sep="\n")
E
time v/bin/python hdr.py $TMPDIR
```

```
ds002748 bold [(((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.7846153974533081, 'int16', 1, 1), 3), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.7765567898750305, 'int16', 2, 2), 3), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.8065934181213379, 'int16', 1, 1), 2), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.771672785282135, 'int16', 2, 2), 2), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.7863247990608215, 'int16', 1, 1), 2), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.8024420142173767, 'int16', 1, 1), 1), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.8297924399375916, 'int16', 1, 1), 1), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.8261294364929199, 'int16', 1, 1), 1), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.7973138093948364, 'int16', 1, 1), 1), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.8083028197288513, 'int16', 1, 1), 1), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.7921856045722961, 'int16', 1, 1), 1), (((112, 112, 25, 100), (np.float32(1.96), np.float32(1.96), np.float32(5.0), np.float32(2.5)), 0.7655677795410156, 'int16', 1, 1), 1)]
[[[-2.0, 0.0, -0.0, 111.4], [-0.0, 1.8, -2.1, -47.0], [0.0, 0.8, 4.5, -63.2]], [[-2.0, 0.0, -0.0, 114.4], [-0.0, 1.7, -2.5, -48.2], [0.0, 1.0, 4.3, -63.6]]]
ds002748 T1w [(((288, 288, 181), (np.float32(0.87), np.float32(0.87), np.float32(1.0)), 1.0, 'float32', 1, 1), 66), (((288, 288, 181), (np.float32(0.87), np.float32(0.87), np.float32(1.0)), 1.0, 'float32', 1, 
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gift; R=https://raw.githubusercontent.com/trendscenter/gift/aee302788f77baec6e4018af18981377e7476f19/GroupICAT/icatb
for p in icatb_analysis_functions/icatb_preproc_data.m icatb_estimate_dimension.m icatb_helper_functions/icatb_compute_fnc_corr.m icatb_helper_functions/icatb_get_icasso_opts.m icatb_defaults.m icatb_analysis_functions/icatb_backReconstruct.m icatb_analysis_functions/icatb_algorithms/icatb_runica.m icatb_helper_functions/icatb_icassoEst.m toolbox/icasso122/icassoCluster.m toolbox/icasso122/centrotype.m icatb_helper_functions/icatb_icasso.m; do curl -s -O $R/$p & done; wait
curl -s "https://api.github.com/repos/trendscenter/gift/git/trees/HEAD?recursive=1" | grep -io '"path": "[^"]*\(createmask\|update_mask\|reduction\|paramet\|spatialsort\|grey\|lagged\|xcorr\)[^"]*"' | head -30
cat icatb_preproc_data.m | sed -n 20,100p; grep -v "^\s*%" icatb_estimate_dimension.m | sed -n 1,420p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/gift; sleep 3; cat icatb_get_icasso_opts.m | head -60; grep -n -i "pc1\|numOfPC\|preproc\|backrecon\|mask\|detrend\|icasso\|lag" icatb_defaults.m | head -60; sed -n 1,80p icatb_compute_fnc_corr.m; grep -n -i "lrate\|blocksize\|block \|anneal\|nochange\|maxsteps\|MAX_WEIGHT" icatb_runica.m | head -60
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://web.archive.org/web/2017id_/http://mialab.mrn.org/software/fnc/index.html" "http://findlab.stanford.edu/functional_ROIs.html" "https://raw.githubusercontent.com/spm/spm12/main/README.md" "https://api.github.com/repos/spm/spm12/commits?per_page=1"; do echo "== $u"; curl -sL -o o.txt -w "%{http_code} %{size_download} %{url_effective}\n" --max-time 60 "$u"; grep -v "^\s*<" o.txt | head -c 500; done
curl -s "https://api.github.com/repos/spm/spm12/git/trees/HEAD?recursive=1" | python3 -c "
import json,sys
for x in json.load(sys.stdin)['tree']:
    if x['path'].endswith(('.nii','.xml')) : print(x['path'],x.get('size'))"
v/bin/python - <<'E'
import json,re,urllib.request
s=urllib.request.urlopen("https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02").read().decode()
print(re.findall(r"<Key>([^<]*)</Key>",s)[:60])
E
```

```
function icasso_opts = icatb_get_icasso_opts(icasso_opts)
%% Get ICASSO Options
%

icatb_defaults;
global NUM_RUNS_GICA;

modes = {'RandInit', 'Bootstrap', 'Both'}; % All modes

val = 1;

if (exist('icasso_opts', 'var'))

    tempRuns = icasso_opts.num_ica_runs;
    selMode = icasso_opts.sel_mode;

    try
        min_cluster_size = icasso_opts.min_cluster_size;
    catch
    end
[... 219 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/gift; sed -n 195,206p icatb_defaults.m; sed -n 485,500p icatb_defaults.m; sed -n 636,672p icatb_defaults.m; sed -n 684,712p icatb_defaults.m; grep -n "NUM_RUNS_GICA\|TIMECOURSE_POSTPROCESS" icatb_defaults.m; sed -n 80,230p icatb_compute_fnc_corr.m; R=https://raw.githubusercontent.com/trendscenter/gift/aee302788f77baec6e4018af18981377e7476f19/GroupICAT/icatb
curl -s -O $R/icatb_helper_functions/icatb_createMask.m; curl -s -O $R/icatb_analysis_functions/icatb_calculate_pca.m; curl -s -O $R/icatb_setup_analysis.m; curl -s "https://api.github.com/repos/trendscenter/gift/git/trees/HEAD?recursive=1" | grep -io '"path": "[^"]*\(lag\|corr\|maxcorr\|filt\)[^"/]*\.m"'
```

**Agent calls Bash**

```bash
cd $TMPDIR/gift; grep -v "^\s*%" icatb_estimate_dimension.m | sed -n 420,640p; sed -n 440,640p icatb_runica.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/gift; sleep 2; grep -v "^\s*%" icatb_backReconstruct.m | sed -n 1,330p; grep -n "1.5\|numOfPC1\|numReductionSteps" icatb_setup_analysis.m | head -40
```

```
parzen_window_2D = parzen_w_1*parzen_w_2';
    for m3 = 0:n(3)-1
        parzen_window_3D(:,:,n(3)-m3) = parzen_window_2D*parzen_w_3(n(3)-m3);
        parzen_window_3D(:,:,n(3)+m3) = parzen_window_2D*parzen_w_3(n(3)+m3);
    end
    xc = xc.*parzen_window_3D;
    
    xf = fftshift(fftn(xc));
    
else
    error('Unrecognized matrix dimension.');
    
end

xf = abs(xf);
xf(xf<1e-4) = 1e-4;
out = 0.5*log(2*pi*exp(1)) + sumN(log(abs((xf))))/2/sumN(abs(xf));


function w = parzen_win(n)
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gift; grep -v "^\s*%" icatb_icassoEst.m | tail -120; grep -v "^\s*%" centrotype.m; grep -v "^\s*%" icassoCluster.m | tail -90; sed -n 1,90p icatb_icasso.m; sleep 1; grep -n "mean" icatb_createMask.m | head
```

```
function varargout = icatb_backReconstruct(sesInfo, statusHandle)

if(~exist('sesInfo','var'))
    P = icatb_selectEntry('typeEntity', 'file', 'title', 'Select Parameter File', 'filter', '*param*.mat');
    if isempty(P)
        error('Parameter file is not selected for analysis');
    end
    [pathstr, fileName]=fileparts(P);
    outputDir = pathstr;
    sesInfo.outputDir = outputDir;
    load(P);
    if ~exist('sesInfo', 'var')
        error(['The selected file ', P, ' does not contain the sesInfo variable']);
    end
else
    outputDir = sesInfo.outputDir;
end

if ~exist('statusHandle', 'var')
    statusHandle = [];
[... 351 more lines not kept]
```

```
function [sR] = icatb_icassoEst(mode, X, M, varargin)






if (isa(X, 'single'))
    X = double(X);
end

sR = icassoStruct(X);


sR.mode = mode;

for ii = 1:2:length(varargin)
    if strcmpi(varargin{ii}, 'whitem')
        White = varargin{ii + 1};
    elseif strcmpi(varargin{ii}, 'dewhitem')
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/bezmaternykh-2021; cat > entries/bezmaternykh-2021/rsn.py <<'E'
"""Loading, preprocessing, group ICA and connectivity for Bezmaternykh et al. 2021.

Data. OpenNeuro ds002748 snapshot 1.0.5 (study 1) and ds003007 snapshot 1.0.1 (study 2), read as
streams from the addresses pinned to each snapshot. Nothing is written to disk by this module; the
registration library (ANTs) passes its small transform files through its own temporary folder.

Where each parameter comes from. "M" and "O" numbers are those of claims/bezmaternykh-2021.yaml.
- First 5 volumes dropped, order of steps, 2 mm grid, 8 mm smoothing. Methods 2.3 (M2).
- SPM12 needs MATLAB, so its steps are re-implemented (deviation). Realignment follows the defaults of
  spm_realign (first image, then mean; 5 mm smoothing, 4 mm sampling). Slice timing uses
  the dataset's SliceTiming (O2 a) and a Fourier shift as spm_slice_timing does. The reference slice,
  the middle one, is a standard choice; it shifts every component alike.
- Normalisation (O2). "t1", the mean functional image to the anatomical one (rigid), and that to the MNI
  template (affine and SyN); "epi", the mean functional image to SPM12's EPI template directly.
- ICA (O3). GIFT is read, not run. Source of its defaults, trendscenter/gift at commit aee3027:
  default mask (voxels at or above the image mean in the first image of every session), two reduction
  steps with round(1.5 x components) first, GICA back-reconstruction, ICASSO with 5 RandInit runs, Infomax
  constants of icatb_runica, intensity normalization as in icatb_preproc_data, minimal description length as in
  icatb_estimate_dimension.
- Lag (O6 a). The FNC toolbox is no longer served. GIFT carries its lag code and defaults ("Same as in the
  FNC toolbox", icatb_defaults.m), 3 s in 25 steps.
"""
from __future__ import annotations

import gzip
import io
import json
import os
import time
import urllib.request
import warnings
import zlib

for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("ANTS_RANDOM_SEED", "1")

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage as ndi

STUDY1, STUDY2 = ("ds002748", "1.0.5"), ("ds003007", "1.0.1")
KEY = "bezmaternykh-2021"
DROP, TR = 5, 2.5
KEEP = 45            # principal components of each session carried from the workers (the ICA uses 30 or 26)
SPM = "https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/"
FMRIB = "https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/PNAS_Smith09_rsn10.nii.gz"
TFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
# order of the ten maps of Smith et al. 2009, as the FMRIB page lists them
RSN = ["medial visual", "occipital pole", "lateral visual", "DMN", "cerebellum", "sensorimotor", "audial",
       "executive control", "right frontoparietal", "left frontoparietal"]


def seed_of(claim: str) -> int:
    """The protocol's seed for a claim."""
    return zlib.crc32(f"{KEY}/{claim}".encode())


# ------------------------------------------------------------------ reading

def fetch(url: str, tries: int = 5) -> bytes:
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def snapshot(dataset: str, tag: str) -> dict:
    """{path: {size, id, url}} of a pinned snapshot, from OpenNeuro's GraphQL API."""
    q = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (dataset, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0]) for f in files if f["urls"]}


def nifti(url: str) -> nib.Nifti1Image:
    """A NIfTI file read into memory."""
    raw = fetch(url)
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return nib.Nifti1Image.from_bytes(raw)


# ------------------------------------------------------------------ templates on one 2 mm MNI grid

def _on_grid(img, shape, affine, order=1, vol=None):
    d = np.asarray(img.dataobj, np.float32)
    if vol is not None:
        d = d[..., vol]
    m = np.linalg.inv(img.affine) @ affine
    return ndi.affine_transform(np.squeeze(d), m[:3, :3], m[:3, 3], output_shape=shape, order=order)


def templates() -> dict:
    """MNI template, tissue maps, SPM labels and FMRIB maps on the 91 x 109 x 91 grid at 2 mm."""
    t1 = nifti(TFLOW + "T1w.nii.gz")
    shape, aff = t1.shape[:3], t1.affine
    out = dict(shape=shape, affine=aff, t1=np.asarray(t1.dataobj, np.float32),
               brain=np.asarray(nifti(TFLOW + "desc-brain_mask.nii.gz").dataobj) > 0,
               epi=_on_grid(nifti(SPM + "toolbox/OldNorm/EPI.nii"), shape, aff))
    for k in ("grey", "white", "csf"):
        out[k] = _on_grid(nifti(SPM + f"toolbox/OldSeg/{k}.nii"), shape, aff)
    rsn = nifti(FMRIB)
    out["rsn"] = np.stack([_on_grid(rsn, shape, aff, vol=v) for v in range(10)])
    out["labels"] = _on_grid(nifti(SPM + "tpm/labels_Neuromorphometrics.nii"), shape, aff, order=0).astype(int)
    xml = fetch(SPM + "tpm/labels_Neuromorphometrics.xml").decode()
    import re
    out["label_names"] = {n.strip(): int(i) for i, n in
                          re.findall(r"<index>\s*(\d+)\s*</index>\s*<name>([^<]*)</name>", xml)}
    return out


# ------------------------------------------------------------------ preprocessing of one session

def _rigid(p):
    """World rigid transform of three shifts (mm) and three angles (rad), in the order of spm_matrix."""
    x, y, z, a, b, c = p
    rx = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    rz = np.array([[np.cos(c), np.sin(c), 0], [-np.sin(c), np.cos(c), 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = rx @ ry @ rz
    m[:3, 3] = x, y, z
    return m


def _angles(m):
    """The six parameters of a rigid matrix (inverse of _rigid)."""
    r = m[:3, :3]
    b = np.arcsin(np.clip(r[0, 2], -1, 1))
    return np.array([*m[:3, 3], np.arctan2(r[1, 2], r[2, 2]), b, np.arctan2(r[0, 1], r[0, 0])])


def realign(vols, aff):
    """Rigid realignment as spm_realign estimates it: to the first image, then to the mean.

    Returns the world matrices T with image_i(T_i x) matching the reference at x."""
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    sig = 5 / 2.3548 / vox
    sm = np.stack([ndi.gaussian_filter(v, sig) for v in vols])
    step = np.maximum(np.round(4 / vox).astype(int), 1)
    ijk = np.stack(np.meshgrid(*[np.arange(1, n - 1, s) for n, s in zip(vols.shape[1:], step)], indexing="ij"),
                   -1).reshape(-1, 3).astype(float)
    xyz = ijk @ aff[:3, :3].T + aff[:3, 3]
    centre = xyz.mean(0)
    inv = np.linalg.inv(aff)
    C, Ci = np.eye(4), np.eye(4)
    C[:3, 3], Ci[:3, 3] = centre, -centre

    def fit(ref, T0, iters):
        g = np.stack([ndi.map_coordinates(gr, ijk.T, order=1) for gr in np.gradient(ref)], 1) @ inv[:3, :3]
        r0 = ndi.map_coordinates(ref, ijk.T, order=1)
        keep = r0 > 0.3 * r0.max() * 0.5
        q = xyz - centre
        J = np.column_stack([g, *[(g * (q @ (np.asarray(d).T))).sum(1) for d in (
            [[0, 0, 0], [0, 0, 1], [0, -1, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
            [[0, 1, 0], [-1, 0, 0], [0, 0, 0]])]])
        out = []
        for i in range(len(sm)):
            T = T0[i].copy() if i < len(T0) else out[-1].copy()
            for _ in range(iters):
                y = (T @ np.c_[xyz, np.ones(len(xyz))].T)[:3].T
                c = (y @ inv[:3, :3].T + inv[:3, 3]).T
                v = ndi.map_coordinates(sm[i], c, order=1, cval=np.nan)
                ok = keep & np.isfinite(v)
                A = np.column_stack([J[ok], r0[ok]])
                sol = np.linalg.lstsq(A.T @ A, A.T @ v[ok], rcond=None)[0]
                d = -sol[:6] / sol[6]
                T = T @ C @ _rigid(d) @ Ci
                if np.abs(d[:3]).max() < 1e-3 and np.abs(d[3:]).max() < 1e-5:
                    break
            out.append(T)
        return out

    T = fit(sm[0], [np.eye(4)], 12)
    grid = _grid(vols.shape[1:])
    mean = np.mean([_resample(sm[i], inv @ T[i] @ aff, grid, 1) for i in range(len(sm))], 0)
    T = fit(mean, T, 8)
    first = np.linalg.inv(T[0])
    return [t @ first for t in T], T


def _grid(shape):
    return np.indices(shape, dtype=np.float32).reshape(3, -1)


def _resample(vol, m, grid, order):
    c = m[:3, :3] @ grid + m[:3, 3:4]
    return ndi.map_coordinates(vol, c, order=order, mode="nearest").reshape(vol.shape)


def slice_timing(vols, times, tr=TR):
    """Shift each slice's time course to the middle slice's time, by Fourier phase as spm_slice_timing."""
    ref = np.sort(times)[len(times) // 2]
    n = vols.shape[0]
    pad = 2 ** int(np.ceil(np.log2(n + 8)))
    out = np.empty_like(vols)
    f = np.fft.rfftfreq(pad)
    for k, t in enumerate(times):
        x = vols[..., k]
        ramp = np.linspace(0, 1, pad - n, dtype=np.float32)[:, None, None]
        y = np.concatenate([x, x[-1:] * (1 - ramp) + x[:1] * ramp])
        shift = (ref - t) / tr
        out[..., k] = np.fft.irfft(np.fft.rfft(y, axis=0) * np.exp(2j * np.pi * f * shift)[:, None, None],
                                   pad, axis=0)[:n]
    return out


def _ants(arr, aff):
    import ants
    a = np.diag([-1, -1, 1, 1.0]) @ aff
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    u, _, vt = np.linalg.svd(a[:3, :3] / sp)
    return ants.from_numpy(np.asarray(arr, np.float32), origin=list(a[:3, 3]), spacing=list(sp), direction=u @ vt)


def _coords(chain, fixed):
    """World (RAS) coordinates in the moving image of every voxel of the fixed grid."""
    import ants
    n = 41
    aff = np.array([[20, 0, 0, -400], [0, 20, 0, -400], [0, 0, 20, -400], [0, 0, 0, 1.0]])
    g = np.indices((n, n, n)) * 20.0 - 400
    return np.stack([ants.apply_transforms(fixed, _ants(g[c], aff), transformlist=chain,
                                           interpolator="linear").numpy().ravel() for c in range(3)])


def normalise(mean_epi, aff, t1_url, tpl):
    """For each reading of O2, world coordinates in the functional image of each MNI voxel."""
    import ants
    epi = _ants(mean_epi, aff)
    out, qc = {}, {}
    if t1_url:
        img = nifti(t1_url)
        d = np.nan_to_num(np.squeeze(np.asarray(img.dataobj, np.float32)))
        vox = np.sqrt((img.affine[:3, :3] ** 2).sum(0))
        t1 = ants.resample_image(_ants(ndi.gaussian_filter(d, 0.7 / vox), img.affine), (2, 2, 2), False, 0)
        fixed = _ants(tpl["t1"], tpl["affine"])
        rig = ants.registration(t1, epi, type_of_transform="Rigid", aff_metric="mattes", random_seed=1)
        syn = ants.registration(fixed, t1, type_of_transform="SyN", syn_metric="mattes",
                                reg_iterations=(40, 20, 5), random_seed=1)
        out["t1"] = _coords(syn["fwdtransforms"] + rig["fwdtransforms"], fixed)
        b = tpl["brain"]
        qc["t1_template_r"] = float(np.corrcoef(syn["warpedmovout"].numpy()[b], tpl["t1"][b])[0, 1])
    fixed = _ants(tpl["epi"], tpl["affine"])
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    sm = _ants(ndi.gaussian_filter(mean_epi, 8 / 2.3548 / vox), aff)
    reg = ants.registration(fixed, sm, type_of_transform="SyN", syn_metric="mattes", reg_iterations=(40, 20, 0),
                            random_seed=1)
    out["epi"] = _coords(reg["fwdtransforms"], fixed)
    return out, qc


def session(job):
    """One functional run, preprocessed and reduced. job = (key, bold url, anatomical url, templates, times, mdl)."""
    key, url, t1_url, tpl, times, want_mdl = job
    warnings.filterwarnings("ignore")
    clock = time.time()
    img = nifti(url)
    vols = np.moveaxis(np.asarray(img.dataobj, np.float32), 3, 0)[DROP:]
    aff = img.affine
    raw_mean = vols.mean((1, 2, 3))
    T, Tm = realign(vols, aff)
    motion = np.array([_angles(t) for t in T])
    inv, grid = np.linalg.inv(aff), _grid(vols.shape[1:])
    vols = np.stack([_resample(v, inv @ t @ aff, grid, 3) for v, t in zip(vols, Tm)])
    vols = slice_timing(vols, times)
    mean = vols.mean(0)
    t_native = time.time() - clock
    maps, qc = normalise(mean, aff, t1_url, tpl)
    t_reg = time.time() - clock
    out = dict(key=key, motion=motion, raw_mean=raw_mean, qc=qc, n=len(vols), data={})
    brain = tpl["brain"]
    for name, xyz in maps.items():
        c = (inv[:3, :3] @ xyz + inv[:3, 3:4]).astype(np.float32)
        inside = np.all((c > -0.5) & (c < np.array(vols.shape[1:])[:, None] - 0.5), 0)
        idx = np.flatnonzero(inside)
        Y = np.zeros((len(vols), brain.sum()), np.float32)
        first = None
        for i, v in enumerate(vols):
            w = np.zeros(brain.size, np.float32)
            w[idx] = ndi.map_coordinates(v, c[:, idx], order=1, mode="nearest")
            w = ndi.gaussian_filter(w.reshape(brain.shape), 8 / 2.3548 / 2, truncate=3)
            if i == 0:
                first = w >= w.mean()
            Y[i] = w[brain]
        m = Y.mean(0)
        qc[f"{name}_epi_template_r"] = float(np.corrcoef(m, tpl["epi"][brain])[0, 1])
        ok = first[brain] & (m > 0)
        Y *= 100 / np.where(m > 0, m, np.inf)                      # intensity normalization (icatb_preproc_data)
        if want_mdl and name == "t1":
            full = np.zeros(brain.shape, bool)
            full[brain] = ok
            out["mdl"] = mdl(Y[:, ok].T.astype(float), full)
        Y -= Y[:, ok].mean(1, keepdims=True)
        lam, V = np.linalg.eigh((Y[:, ok] @ Y[:, ok].T).astype(float))
        V = V[:, ::-1][:, :KEEP]
        out["data"][name] = dict(mask=ok, V=V, U=(V.T.astype(np.float32) @ np.where(ok, Y, 0)).astype(np.float16),
                                 kept=float(lam[::-1][:KEEP].sum() / lam.sum()))
    out["seconds"] = (t_native, t_reg, time.time() - clock)
    return out


# ------------------------------------------------------------------ minimal description length

def _parzen(n):
    k = np.arange(n) - (n - 1) / 2
    a = np.abs(k) / (n / 2)
    return np.where(np.abs(k) <= (n - 1) / 4, 1 - 6 * a ** 2 + 6 * a ** 3, 2 * (1 - a) ** 3)


def _entropy_rate(x):
    """Entropy rate of a volume, as entrate_sp in icatb_estimate_dimension.m, with the correlation by FFT."""
    n = np.array(x.shape)
    x = x / max(x.std(ddof=1), 1e-10)
    full = 2 * n - 1
    size = [int(s) for s in full]
    f = np.fft.rfftn(x, size)
    xc = np.fft.fftshift(np.fft.irfftn(np.abs(f) ** 2, size))
    for ax, k in enumerate(n):
        lag = np.abs(np.arange(-(k - 1), k))
        M = int(np.ceil(k / 10))
        w = np.zeros(2 * k - 1)
        w[k - 1 - M:k + M] = _parzen(2 * M + 1)
        xc = xc * (w / (k - lag)).reshape([-1 if a == ax else 1 for a in range(3)])
    s = np.maximum(np.abs(np.fft.fftn(xc)), 1e-4)
    return 0.5 * np.log(2 * np.pi * np.e) + np.log(s).sum() / 2 / s.sum()


def mdl(data, mask):
    """Components by minimal description length, as icatb_estimate_dimension.m (Li et al. 2007). data is voxels x time."""
    p = data.shape[1]
    z = lambda d: (d - d.mean(0)) / d.std(0, ddof=1)
    data = z(data)
    lam, V = np.linalg.eigh(np.cov(data.T))
    lam, V = lam[::-1], V[:, ::-1]
    s = z(data @ V)
    kurt = (s ** 4).mean(0) - 3
    kurt[lam > lam.mean()] = 1000
    idx = np.flatnonzero((kurt < 0.3) & (lam > 1e-12))
    if len(idx) >= 12:
        mid = int(np.floor(len(idx) / 2 + 0.5)) + 1
        idx = np.concatenate([idx[:4], idx[mid - 2:mid + 2], idx[-4:]])
    elif len(idx) == 0:
        idx = np.arange(p - 12, p)
    depth = []
    for i in np.unique(idx):
        vol = np.zeros(mask.shape)
        vol[mask] = data @ V[:, i]
        depth.append(next((j for j in range(1, min(mask.shape))
                           if _entropy_rate(vol[::j, ::j, ::j]) > 1.41), min(mask.shape) - 1))
    s1 = min(int(np.floor(np.median(depth) + 0.5)), int((mask.sum() / p) ** (1 / 3)))
    N = round(mask.sum() / s1 ** 3)
    if s1 > 1:
        sub = np.zeros(mask.shape, bool)
        sub[::s1, ::s1, ::s1] = True
        lam = np.linalg.eigvalsh(np.cov(z(data[sub[mask]]).T))[::-1]
    r = p / N
    bp, bm = (1 + np.sqrt(r)) ** 2, (1 - np.sqrt(r)) ** 2
    vv = np.linspace(bm, bp, 5 * p)
    g = np.cumsum(np.sqrt(np.maximum((vv - bm) * (bp - vv), 0)) / (2 * np.pi * r * vv))
    g /= g[-1]
    emp = np.array([vv[np.argmin(np.abs(i / p - g))] for i in range(1, p + 1)])[::-1]
    lam = lam / emp
    lam = np.where(lam <= 1e-12, lam[lam > 1e-12].min(), lam)
    k = np.arange(1, p)
    crit = np.array([-0.5 * N * (p - j) * (np.log(lam[j:]).mean() - np.log(lam[j:].mean()))
                     + 0.5 * (1 + 0.5 * j * (2 * p - j + 1)) * np.log(N) for j in k])
    up = np.flatnonzero(np.diff(crit) > 0)
    return int(up[0] + 1) if len(up) else p - 1
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,resource,pickle
sys.path.insert(0,'entries/bezmaternykh-2021')
import rsn,numpy as np
s1=rsn.snapshot(*rsn.STUDY1)
t=time.time(); tpl=rsn.templates(); print('templates',time.time()-t, tpl['shape'],tpl['brain'].sum(),len(tpl['label_names']))
sub='sub-'+sys.argv[1]
o=rsn.session((sub,s1[f'{sub}/func/{sub}_task-rest_bold.nii.gz']['url'],s1[f'{sub}/anat/{sub}_T1w.nii.gz']['url'],tpl,np.arange(25)/10,True))
print(o['seconds'],o['qc'],'mdl',o.get('mdl'),{k:(v['mask'].sum(),v['kept']) for k,v in o['data'].items()})
print('motion range',np.ptp(o['motion'],0).round(4)); print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump((o,tpl),open(f'{sys.argv[2]}/o{sys.argv[1]}.pkl','wb'))
E
(for s in 01 52; do $TMPDIR/v/bin/python $TMPDIR/t1.py $s $TMPDIR 2>&1 & done; wait)
```

```
Thu Dec 31 11:15:50 UTC 2026
templates 4.504884481430054 (91, 109, 91) 228483 136
(10.202278852462769, 39.50644087791443, 52.206429958343506) {'t1_template_r': 0.3061039216323857, 't1_epi_template_r': 0.2624321522559359, 'epi_epi_template_r': 0.8164968454612831} mdl 9 {'t1': (np.int64(223887), 0.8575701839976395), 'epi': (np.int64(227498), 0.8940482256997575)}
motion range [0.0605 0.1832 0.245  0.0026 0.0016 0.0044]
1.392476 GB
templates 4.5458457469940186 (91, 109, 91) 228483 136
(10.325714588165283, 38.81286358833313, 52.78145122528076) {'t1_template_r': 0.4093617354246188, 't1_epi_template_r': 0.3132476382219253, 'epi_epi_template_r': 0.75939085616706} mdl 14 {'t1': (np.int64(226237), 0.8847212144231429), 'epi': (np.int64(227586), 0.9272709548850608)}
motion range [0.0927 0.2601 0.413  0.0107 0.0035 0.0017]
1.39692 GB
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r1.py <<'E'
import sys,time,pickle
sys.path.insert(0,'entries/bezmaternykh-2021')
import rsn,numpy as np,ants
from scipy import ndimage as ndi
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
o,tpl=pickle.load(open(sys.argv[1]+'/o01.pkl','rb'))
s1=rsn.snapshot(*rsn.STUDY1)
img=rsn.nifti(s1['sub-01/anat/sub-01_T1w.nii.gz']['url'])
d=np.nan_to_num(np.squeeze(np.asarray(img.dataobj,np.float32))); print(d.min(),d.max(),np.percentile(d,[1,50,99]),np.round(img.affine,2))
t1=ants.resample_image(rsn._ants(ndi.gaussian_filter(d,.7),img.affine),(2,2,2),False,0)
fx=rsn._ants(tpl['t1'],tpl['affine'])
print(np.percentile(tpl['t1'],[1,50,99]))
fig,ax=plt.subplots(4,3,figsize=(9,11)); b=tpl['brain']
def show(r,a):
    for j,s in enumerate([a[45],a[:,54],a[:,:,45]]): ax[r,j].imshow(np.rot90(s),cmap='gray')
show(0,tpl['t1'])
a=t1.numpy(); sh=a.shape
for j,s in enumerate([a[sh[0]//2],a[:,sh[1]//2],a[:,:,sh[2]//2]]): ax[1,j].imshow(np.rot90(s),cmap='gray',vmax=np.percentile(a,99.5))
for r,(tt,kw) in enumerate([("Affine",{}),("SyN",dict(syn_metric='mattes',reg_iterations=(40,20,5)))]):
    t=time.time(); q=ants.registration(fx,t1,type_of_transform=tt,random_seed=1,**kw); w=q['warpedmovout'].numpy()
    print(tt,time.time()-t,np.corrcoef(w[b],tpl['t1'][b])[0,1]); show(2+r,np.minimum(w,np.percentile(w,99.5)))
plt.savefig(sys.argv[1]+'/r1.png',dpi=60)
E
$TMPDIR/v/bin/python $TMPDIR/r1.py $TMPDIR
```

```
0.0 4919.1787 [   0.            0.         1704.06530762] [[ -0.87   0.    -0.   126.97]
 [ -0.     0.87  -0.   -88.49]
 [  0.     0.     1.   -68.96]
 [  0.     0.     0.     1.  ]]
[   0. 1226. 7993.]
Affine 3.401865243911743 0.22348194884709227
SyN 15.786032676696777 0.30492006462712257
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -i 's|        fixed = _ants(tpl\["t1"\], tpl\["affine"\])|        # the deposited anatomical images are already skull-stripped, so the template is too\n        fixed = _ants(tpl["t1"] * tpl["brain"], tpl["affine"])|' entries/bezmaternykh-2021/rsn.py
python - <<'E'
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
s=s.replace('''        qc["t1_template_r"] = float(''','''        qc["t1_stripped"] = float((d <= 0).mean())
        qc["t1_template_r"] = float(''')
s=s.replace('''kept=float(lam[::-1][:KEEP].sum() / lam.sum()))''','''kept=float(lam[::-1][:KEEP].sum() / lam.sum()),
                                 mean=m.astype(np.float16) if keep_mean else None)''')
s=s.replace("key, url, t1_url, tpl, times, want_mdl = job","key, url, t1_url, tpl, times, want_mdl = job[:6]\n    keep_mean = len(job) > 6")
open(p,'w').write(s)
E
sed -i "s/np.arange(25)\/10,True)/np.arange(25)\/10,False,1)/" $TMPDIR/t1.py
cat >> $TMPDIR/t1.py <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
b=tpl['brain']; fig,ax=plt.subplots(3,3,figsize=(9,8))
for r,k in enumerate(['epi','t1','epi']):
    a=tpl['epi'] if r==0 else np.zeros(b.shape)
    if r: a[b]=o['data'][k]['mean']
    for j,(s,m) in enumerate([(a[45],b[45]),(a[:,40],b[:,40]),(a[:,:,45],b[:,:,45])]):
        ax[r,j].imshow(np.rot90(s),cmap='gray'); ax[r,j].contour(np.rot90(tpl['grey'][45] if j==0 else tpl['grey'][:,40] if j==1 else tpl['grey'][:,:,45]),[.5],colors='r',linewidths=.4)
plt.savefig(f'{sys.argv[2]}/q{sys.argv[1]}.png',dpi=60)
# realignment check on known motion
from scipy import ndimage as ndi
img=rsn.nifti(s1[f'{sub}/func/{sub}_task-rest_bold.nii.gz']['url']); v=np.asarray(img.dataobj[...,10],np.float32); A=img.affine
p=[np.zeros(6),np.array([.8,-.5,.6,.01,-.008,.012]),np.array([-1,.3,1.2,-.015,.01,.005])]
g=rsn._grid(v.shape); im=np.stack([rsn._resample(v,np.linalg.inv(A)@np.linalg.inv(rsn._rigid(q))@A,g,3) for q in p])
T,_=rsn.realign(im,A); print('known vs recovered'); [print(np.round(q,3),np.round(rsn._angles(t),3)) for q,t in zip(p,T)]
E
(for s in 01 52 30 60; do $TMPDIR/v/bin/python $TMPDIR/t1.py $s $TMPDIR 2>&1 & done; wait)
```

```
templates 4.200228691101074 (91, 109, 91) 228483 136
(16.499196767807007, 53.58913826942444, 67.1982114315033) {'t1_stripped': 0.8643964269575746, 't1_template_r': 0.6778846309807584, 't1_epi_template_r': 0.6210074806925111, 'epi_epi_template_r': 0.8164968454612831} mdl None {'t1': (np.int64(218219), 0.9042571803055754), 'epi': (np.int64(227498), 0.8940482256997575)}
motion range [0.0605 0.1832 0.245  0.0026 0.0016 0.0044]
0.99878 GB
known vs recovered
[0. 0. 0. 0. 0. 0.] [0. 0. 0. 0. 0. 0.]
[ 0.8   -0.5    0.6    0.01  -0.008  0.012] [ 0.795 -0.531  0.657  0.011 -0.008  0.012]
[-1.     0.3    1.2   -0.015  0.01   0.005] [-0.995  0.255  1.226 -0.015  0.01   0.005]
templates 3.9276702404022217 (91, 109, 91) 228483 136
(16.400489568710327, 53.96508169174194, 68.2196717262268) {'t1_stripped': 0.8850918785382988, 't1_template_r': 0.7371934103108665, 't1_epi_template_r': 0.6108355420821814, 'epi_epi_template_r': 0.8294362955304119} mdl None {'t1': (np.int64(217745), 0.9234845041241629), 'epi': (np.int64(227834), 0.9193713691592826)}
motion range [0.0915 0.1915 0.9387 0.0056 0.0045 0.0032]
1.00596 GB
known vs recovered
[0. 0. 0. 0. 0. 0.] [ 0.  0.  0. -0. -0.  0.]
[ 0.8   -0.5    0.6    0.01  -0.008  0.012] [ 0.794 -0.524  0.644  0.011 -0.008  0.012]
[-1.     0.3    1.2   -0.015  0.01   0.005] [-0.989  0.269  1.214 -0.015  0.01   0.005]
templates 3.8013317584991455 (91, 109, 91) 228483 136
(16.708398580551147, 54.5869779586792, 68.41345191001892) {'t1_stripped': 0.8638816018049588, 't1_template_r': 0.6500284421004813, 't1_epi_template_r': 0.6188046832810506, 'epi_epi_template_r': 0.8060061257405319} mdl None {'t1': (np.int64(219658), 0.9494933038896436), 'epi': (np.int64(228041), 0.9453610354990314)}
motion range [0.185  0.2981 0.8443 0.0043 0.0038 0.005 ]
0.999116 GB
[... 12 more lines not kept]
```

**Agent**

Realignment recovers known motion to within about 0.05 mm, and the T1 fit is now good (0.65 to 0.74).

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q60.png"
}
```

Result: no output.

**Agent**

The two QC images look identical, which shouldn't happen for different people. I'm checking that before moving on.

**Agent calls Bash**

```bash
cd $TMPDIR; md5sum q*.png o*.pkl; v/bin/python - $TMPDIR <<'E'
import pickle,sys,numpy as np
O={k:pickle.load(open(f'{sys.argv[1]}/o{k}.pkl','rb'))[0] for k in ('01','52','30','60')}
for a in O:
    print(a,O[a]['key'],O[a]['raw_mean'][:3],[round(float(np.corrcoef(np.nan_to_num(O[a]['data']['t1']['mean'].astype(float),posinf=0),np.nan_to_num(O[b]['data']['t1']['mean'].astype(float),posinf=0))[0,1]),3) for b in O], np.isinf(O[a]['data']['t1']['mean']).sum(), O[a]['data']['t1']['mean'].max())
E
```

```
c0ce29dcc7382324d7902a6bca2ce2f2  q01.png
2f4b040668c01e517a114ec586bb887a  q30.png
70b3115063307af620edfbd76128b62b  q52.png
c1bae9ff7f8c8b7badab7be095da6435  q60.png
075545dc43f6e47e0cf3b739baeec32b  o01.pkl
0d5197a54f4b5734b81ef4027d605768  o30.pkl
758c54ed91d9b7e06b6034b6f8591e5e  o52.pkl
18bea328368a9a2b70a7355c245165b7  o60.pkl
01 sub-01 [265.8348 266.1104 265.8308] [1.0, 0.874, 0.873, 0.926] 0 1.646e+03
52 sub-52 [238.82645 238.93188 238.94786] [0.874, 1.0, 0.884, 0.894] 0 1.694e+03
30 sub-30 [267.20825 267.1234  267.3927 ] [0.873, 0.884, 1.0, 0.879] 0 1.538e+03
60 sub-60 [247.64714 247.61905 248.22168] [0.926, 0.894, 0.879, 1.0] 0 1.814e+03
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
s=s.replace('''brain=np.asarray(nifti(TFLOW + "desc-brain_mask.nii.gz").dataobj) > 0,''','''brain=ndi.binary_fill_holes(np.asarray(nifti(TFLOW + "desc-brain_mask.nii.gz").dataobj) > 0),''')
s=s.replace('''        Y *= 100 / np.where(m > 0, m, np.inf)                      # intensity normalization (icatb_preproc_data)
        if want_mdl and name == "t1":
            full = np.zeros(brain.shape, bool)
            full[brain] = ok
            out["mdl"] = mdl(Y[:, ok].T.astype(float), full)
''','''        full = np.zeros(brain.shape, bool)
        full[brain] = ok
        if want_mdl:                                               # GIFT estimates from the images as they are
            out[f"mdl_raw_{name}"] = mdl(Y[:, ok].T.astype(float), full)
        Y *= 100 / np.where(m > 0, m, np.inf)                      # intensity normalization (icatb_preproc_data)
        if want_mdl:
            out[f"mdl_scaled_{name}"] = mdl(Y[:, ok].T.astype(float), full)
''')
s=s.replace('''# ------------------------------------------------------------------ minimal description length
''','''def runs(files1, files2):
    """The functional runs of both studies and the unique files among them.

    Returns {study: [(subject, session, path)]}, {path: file id} and the anatomical image each run uses. A
    run deposited in both datasets (same file id) is preprocessed once."""
    out = {1: [], 2: []}
    ids, anat = {}, {}
    for study, files in ((1, files1), (2, files2)):
        for path in sorted(p for p in files if p.endswith("_bold.nii.gz")):
            part = path.split("/")
            sub, ses = part[0], part[1] if study == 2 else ""
            out[study].append((sub, ses, path))
            ids[path] = files[path]["id"]
            t1 = path.replace("/func/", "/anat/").replace("_task-rest_bold", "_T1w")
            anat[path] = t1 if t1 in files else t1.replace("ses-post", "ses-pre")
    return out, ids, anat


def preprocess(files1, files2, tpl, times, workers=4, want_mdl=True, only=None, progress=print):
    """session() over the unique runs of both studies, in parallel. {file id: result}"""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    import multiprocessing as mp
    allruns, ids, anat = runs(files1, files2)
    jobs = {}
    small = {k: tpl[k] for k in ("t1", "brain", "epi", "affine", "shape")}
    for study, files in ((1, files1), (2, files2)):
        for _, _, path in allruns[study]:
            jobs.setdefault(ids[path], (path, files[path]["url"], files[anat[path]]["url"], small, times, want_mdl))
    if only is not None:
        jobs = {k: v for k, v in jobs.items() if only(v[0])}
    done, clock = {}, time.time()
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        futures = {pool.submit(session, j): k for k, j in jobs.items()}
        for f in as_completed(futures):
            done[futures[f]] = f.result()
            if progress and len(done) % 20 == 0:
                progress(f"{len(done)} of {len(jobs)} runs, {(time.time() - clock) / 60:.1f} min")
    return done


# ------------------------------------------------------------------ minimal description length
''')
open(p,'w').write(s)
E
cat > $TMPDIR/pre.py <<'E'
import sys,time,pickle,json
sys.path.insert(0,'entries/bezmaternykh-2021')
import rsn,numpy as np
if __name__=='__main__':
    f1,f2=rsn.snapshot(*rsn.STUDY1),rsn.snapshot(*rsn.STUDY2)
    tpl=rsn.templates(); times=np.array(json.loads(rsn.fetch(f1['task-rest_bold.json']['url']))['SliceTiming'])
    t=time.time(); only=(lambda p: p in sys.argv[2:]) if len(sys.argv)>2 else None
    d=rsn.preprocess(f1,f2,tpl,times,only=only,progress=lambda m:print(m,flush=True))
    print((time.time()-t)/60,'min',len(d)); r=next(iter(d.values())); print({k:v for k,v in r.items() if k.startswith('mdl')},r['seconds'])
    if only is None: pickle.dump((d,tpl,f1,f2),open(sys.argv[1]+'/pre.pkl','wb'))
E
time $TMPDIR/v/bin/python $TMPDIR/pre.py $TMPDIR sub-02/func/sub-02_task-rest_bold.nii.gz sub-05/ses-post/func/sub-05_ses-post_task-rest_bold.nii.gz; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import sys,json,numpy as np
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn
f1,f2=rsn.snapshot(*rsn.STUDY1),rsn.snapshot(*rsn.STUDY2)
runs,ids,anat=rsn.runs(f1,f2)
s1ids={ids[p]:p for _,_,p in runs[1]}
print('pre not shared:',[p for s,e,p in runs[2] if e=='ses-pre' and ids[p] not in s1ids]); print('no T1:',[s for s,e,p in runs[2] if anat[p].count('ses-pre') and e=='ses-post'])
print('T1 for pre 28 shared?',[p for p in f1 if f1[p]['id']==f2['sub-28/ses-pre/anat/sub-28_ses-pre_T1w.nii.gz']['id']] if 'sub-28/ses-pre/anat/sub-28_ses-pre_T1w.nii.gz' in f2 else 'none')
load=lambda u: rsn.nifti(u)
for a,b in [('sub-41','sub-24'),('sub-40','sub-25'),('sub-51','sub-28')]:
    x=load(f1[f'{a}/func/{a}_task-rest_bold.nii.gz']['url'])
    X=np.asarray(x.dataobj,np.float32)
    for ses in ('ses-pre','ses-post'):
        y=load(f2[f'{b}/{ses}/func/{b}_{ses}_task-rest_bold.nii.gz']['url']); Y=np.asarray(y.dataobj,np.float32)
        gx,gy=X.mean((0,1,2)),Y.mean((0,1,2))
        k=X[...,50]>X[...,50].mean()
        vx=(X[k]-X[k].mean(1,keepdims=True))[::50]; vy=(Y[k]-Y[k].mean(1,keepdims=True))[::50]
        r=np.nanmean((vx*vy).sum(1)/np.sqrt((vx**2).sum(1)*(vy**2).sum(1)))
        print(a,b,ses,'max abs diff',np.abs(X-Y).max(),'vol50 r',np.corrcoef(X[...,50].ravel(),Y[...,50].ravel())[0,1].round(3),'global r',np.corrcoef(gx,gy)[0,1].round(3),'voxel time r',round(float(r),3),'aff equal',np.allclose(x.affine,y.affine,atol=1e-2),x.header['scl_slope'],y.header['scl_slope'],gx.mean(),gy.mean())
E
$TMPDIR/v/bin/python $TMPDIR/cmp.py
```

```
1.0393816431363423 min 2
{'mdl_raw_t1': 11, 'mdl_scaled_t1': 94, 'mdl_raw_epi': 17, 'mdl_scaled_epi': 94} (10.245414972305298, 37.422733545303345, 60.74642062187195)

real	1m6.977s
user	1m57.654s
sys	0m4.991s
Thu Dec 31 11:20:36 UTC 2026
```

```
pre not shared: ['sub-24/ses-pre/func/sub-24_ses-pre_task-rest_bold.nii.gz', 'sub-25/ses-pre/func/sub-25_ses-pre_task-rest_bold.nii.gz', 'sub-28/ses-pre/func/sub-28_ses-pre_task-rest_bold.nii.gz']
no T1: ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15']
T1 for pre 28 shared? []
sub-41 sub-24 ses-pre max abs diff 0.0 vol50 r 1.0 global r 1.0 voxel time r 1.0 aff equal False nan nan 220.35706 220.35706
sub-41 sub-24 ses-post max abs diff 2796.868 vol50 r 0.864 global r 0.011 voxel time r 0.02 aff equal False nan nan 220.35706 217.72777
sub-40 sub-25 ses-pre max abs diff 0.0 vol50 r 1.0 global r 1.0 voxel time r 1.0 aff equal False nan nan 267.9916 267.9916
sub-40 sub-25 ses-post max abs diff 2886.6345 vol50 r 0.836 global r 0.124 voxel time r 0.022 aff equal False nan nan 267.9916 255.19643
sub-51 sub-28 ses-pre max abs diff 2493.35 vol50 r 0.841 global r -0.067 voxel time r -0.001 aff equal False nan nan 237.78418 210.88423
sub-51 sub-28 ses-post max abs diff 2399.357 vol50 r 0.873 global r 0.084 voxel time r -0.008 aff equal False nan nan 237.78418 227.93289
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
s=s.replace('''            out[f"mdl_raw_{name}"] = mdl(Y[:, ok].T.astype(float), full)
''','''            out[f"mdl_{name}"] = mdl(Y[:, ok].T.astype(float), full)
''').replace('''        if want_mdl:
            out[f"mdl_scaled_{name}"] = mdl(Y[:, ok].T.astype(float), full)
''','')
open(p,'w').write(s)
E
time $TMPDIR/v/bin/python $TMPDIR/pre.py $TMPDIR; date -u; ls -la $TMPDIR/*.pkl
```

**Agent calls Bash**

```bash
cd $TMPDIR/gift; R=https://raw.githubusercontent.com/trendscenter/gift/aee302788f77baec6e4018af18981377e7476f19/GroupICAT/icatb
curl -s $R/icatb_helper_functions/icatb_groupBackReconInfo.m | grep -v "^\s*%"; curl -s $R/toolbox/icasso122/sim2dis.m | tail -8; curl -s $R/icatb_helper_functions/icatb_filt_data.m | tail -50; curl -s $R/icatb_helper_functions/icatb_interp_data.m | tail -25; sed -n 660,860p icatb_runica.m; grep -n "icassoEst\|icassoExp\|cluster\|minC\|weights" icatb_icasso.m; for f in icatb_analysis_functions/icatb_calculateICA.m; do curl -s $R/$f | grep -n -i "skew\|flip\|icasso\|sign\|min_cluster\|stability\|metaicasso\|getStable" | head -50; done
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1id.py <<'E'
# is ds002748 sub-51 the same head as ds003007 sub-28? rigid registration of the skull-stripped T1s
import sys,numpy as np
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn,ants
from scipy import ndimage as ndi
f1,f2=rsn.snapshot(*rsn.STUDY1),rsn.snapshot(*rsn.STUDY2)
def g(f,p):
    i=rsn.nifti(f[p]['url']); d=np.nan_to_num(np.squeeze(np.asarray(i.dataobj,np.float32)))
    return ants.resample_image(rsn._ants(ndi.gaussian_filter(d,.8),i.affine),(2,2,2),False,0)
def r(a,b):
    q=ants.registration(a,b,type_of_transform='Rigid',random_seed=1); w=q['warpedmovout'].numpy(); a=a.numpy(); m=(a>0)|(w>0)
    return round(float(np.corrcoef(a[m],w[m])[0,1]),3), round(float(2*((a>0)&(w>0)).sum()/((a>0).sum()+(w>0).sum())),3)
A={'s1-51':g(f1,'sub-51/anat/sub-51_T1w.nii.gz')}
for s in ('28','21'):
    for e in ('pre','post'): A[f's2-{s}-{e}']=g(f2,f'sub-{s}/ses-{e}/anat/sub-{s}_ses-{e}_T1w.nii.gz')
for a,b in [('s2-28-pre','s2-28-post'),('s2-21-pre','s2-21-post'),('s1-51','s2-28-pre'),('s1-51','s2-28-post'),('s1-51','s2-21-pre'),('s2-28-pre','s2-21-pre')]: print(a,b,r(A[a],A[b]))
p1=rsn.pd.read_csv(f1['participants.tsv']['url'],sep='\t'); p2=rsn.pd.read_csv(f2['participants.tsv']['url'],sep='\t')
runs,ids,_=rsn.runs(f1,f2); m={ids[p]:s for s,_,p in runs[1]}
pairs=[(s,m[ids[p]]) for s,e,p in runs[2] if e=='ses-pre' and ids[p] in m]+[('sub-24','sub-41'),('sub-25','sub-40'),('sub-28','sub-51')]
P1,P2=p1.set_index('participant_id'),p2.set_index('participant_id')
for a,b in sorted(pairs):
    x,y=P2.loc[a],P1.loc[b]; diff=[]
    for c,d in [('age','age'),('gender','gender'),('IQ_Raven','IQ_Raven'),('ICD-10_ses-pre','ICD-10'),('MADRS_ses-pre','MADRS'),('Zung_SDS_ses-pre','Zung_SDS'),('BDI_ses-pre','BDI')]:
        if not (x[c]==y[d] or (rsn.pd.isna(x[c]) and rsn.pd.isna(y[d]))): diff.append((c,x[c],y[d]))
    print(a,b,x['group'],diff)
E
$TMPDIR/v/bin/python $TMPDIR/t1id.py
```

```
20 of 104 runs, 7.3 min
40 of 104 runs, 15.2 min
60 of 104 runs, 23.3 min
80 of 104 runs, 29.9 min
100 of 104 runs, 37.2 min
38.46571430762609 min 104
{'mdl_t1': 11, 'mdl_epi': 17} (15.83025312423706, 51.66270303726196, 82.47467756271362)

real	38m49.550s
user	144m57.089s
sys	4m4.480s
Thu Dec 31 11:59:55 UTC 2026
-rw-r--r-- 1 runner runner  104858548 Dec 31 11:18 /tmp/claude-1001/o01.pkl
-rw-r--r-- 1 runner runner  104858548 Dec 31 11:18 /tmp/claude-1001/o30.pkl
-rw-r--r-- 1 runner runner  104858548 Dec 31 11:18 /tmp/claude-1001/o52.pkl
-rw-r--r-- 1 runner runner  104858548 Dec 31 11:18 /tmp/claude-1001/o60.pkl
-rw-r--r-- 1 runner runner 4418283972 Dec 31 11:59 /tmp/claude-1001/pre.pkl
```

```
function [tcInfo, icInfo] = icatb_groupBackReconInfo(sesInfo, W)

j = sesInfo.numReductionSteps;

icInfo = {eye(size(W, 2), size(W, 2))};
tcInfo = icInfo;

while (j > 1)
    
    numGroupsAfterCAT = sesInfo.reduction(j).numOfGroupsAfterCAT;
    numOfPCBeforeCAT = sesInfo.reduction(j).numOfPCBeforeCAT;
    numOfPrevGroupsInEachNewGroupAfterCAT = sesInfo.reduction(j).numOfPrevGroupsInEachNewGroupAfterCAT;
    
    tmpICInfo = cell(1, sum(numOfPrevGroupsInEachNewGroupAfterCAT));
    tmpTCInfo = tmpICInfo;
    
    countN = 0;
    for groupIndex = 1:numGroupsAfterCAT
        
        pcain = [sesInfo.data_reduction_mat_file, num2str(j), '-', num2str(groupIndex), '.mat'];
[... 383 more lines not kept]
```

```
s2-28-pre s2-28-post (0.935, 0.957)
s2-21-pre s2-21-post (0.865, 0.931)
s1-51 s2-28-pre (0.824, 0.934)
s1-51 s2-28-post (0.797, 0.93)
s1-51 s2-21-pre (0.774, 0.938)
s2-28-pre s2-21-pre (0.784, 0.933)
sub-01 sub-18 depr_no_treatment []
sub-02 sub-08 depr_no_treatment []
sub-03 sub-19 depr_no_treatment []
sub-04 sub-12 depr_no_treatment []
sub-05 sub-01 depr_no_treatment []
sub-06 sub-06 depr_no_treatment []
sub-07 sub-17 depr_no_treatment []
sub-08 sub-13 depr_no_treatment []
sub-09 sub-04 depr_no_treatment []
sub-10 sub-15 depr_no_treatment []
sub-11 sub-02 depr_no_treatment []
sub-12 sub-09 depr_no_treatment []
sub-13 sub-20 depr_no_treatment []
sub-14 sub-11 depr_no_treatment []
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gift; R=https://raw.githubusercontent.com/trendscenter/gift/aee302788f77baec6e4018af18981377e7476f19/GroupICAT/icatb
curl -s $R/icatb_analysis_functions/icatb_calculateICA.m | sed -n '360,384p;695,748p'; curl -s $R/icatb_analysis_functions/icatb_calculateICA.m | grep -n -A25 "function.*changeSignOfComponents"; curl -s $R/toolbox/icasso122/icassoStability.m | grep -v "^%" | tail -40
```

```
end
        
        try
            minClusterSize = icasso_opts.min_cluster_size;
        catch
            minClusterSize = 2;
        end
        
        try
            maxClusterSize = icasso_opts.max_cluster_size;
        catch
            maxClusterSize = icasso_opts.num_ica_runs;
        end
        
        if (minClusterSize <= 1)
            minClusterSize = 2;
        end
        
        if (minClusterSize > icasso_opts.num_ica_runs)
            minClusterSize = icasso_opts.num_ica_runs;
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/id2.py <<'E'
import sys,numpy as np
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn,ants
from scipy import ndimage as ndi
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
def g(u):
    i=rsn.nifti(u); d=np.nan_to_num(np.squeeze(np.asarray(i.dataobj,np.float32))); return ndi.zoom(ndi.gaussian_filter(d,1.),(.4335,.4335,.5),order=1),np.diag([-2,2,2,1.])
def r(j):
    na,nb,(a,A),(b,B)=j
    q=ants.registration(rsn._ants(a,A),rsn._ants(b,B),type_of_transform='Rigid',random_seed=1); w=q['warpedmovout'].numpy()
    m=ndi.binary_erosion((a>0)&(w>0),iterations=2); hp=lambda x:(x-ndi.gaussian_filter(x,4))[m]
    return na,nb,round(float(np.corrcoef(a[m],w[m])[0,1]),3),round(float(np.corrcoef(hp(a),hp(w))[0,1]),3)
if __name__=='__main__':
    f1,f2=rsn.snapshot(*rsn.STUDY1),rsn.snapshot(*rsn.STUDY2)
    U={}
    for s in range(16,30):
        for e in ('pre','post'): U[f'2:{s}{e}']=f2[f'sub-{s}/ses-{e}/anat/sub-{s}_ses-{e}_T1w.nii.gz']['url']
    for s in range(1,73): U[f'1:{s:02d}']=f1[f'sub-{s:02d}/anat/sub-{s:02d}_T1w.nii.gz']['url']
    with ThreadPoolExecutor(6) as e: I=dict(zip(U,e.map(g,U.values())))
    J=[(f'2:{s}pre',f'2:{s}post') for s in range(16,30)]+[('1:51','2:28pre'),('1:51','2:28post')]+[('2:28pre',f'1:{s:02d}') for s in range(21,73) if s!=51]+[('1:51',f'2:{s}post') for s in range(16,28)]+[('1:51',f'1:{s:02d}') for s in (46,50,34,32,37,31,24)]
    with ProcessPoolExecutor(4) as p: R=list(p.map(r,[(a,b,I[a],I[b]) for a,b in J]))
    print('within',R[:14]); print('51 v 28',R[14:16])
    print('28pre v s1, top',sorted(R[16:67],key=lambda x:-x[3])[:5],'median',np.median([x[3] for x in R[16:67]]))
    print('51 v others, top',sorted(R[67:],key=lambda x:-x[3])[:5])
E
time $TMPDIR/v/bin/python $TMPDIR/id2.py
```

```
within [('2:16pre', '2:16post', 0.977, 0.948), ('2:17pre', '2:17post', 0.974, 0.941), ('2:18pre', '2:18post', 0.979, 0.946), ('2:19pre', '2:19post', 0.981, 0.953), ('2:20pre', '2:20post', 0.975, 0.959), ('2:21pre', '2:21post', 0.814, 0.859), ('2:22pre', '2:22post', 0.926, 0.912), ('2:23pre', '2:23post', 0.926, 0.919), ('2:24pre', '2:24post', 0.774, 0.722), ('2:25pre', '2:25post', 0.818, 0.887), ('2:26pre', '2:26post', 0.76, 0.868), ('2:27pre', '2:27post', 0.952, 0.933), ('2:28pre', '2:28post', 0.907, 0.883), ('2:29pre', '2:29post', 0.803, 0.762)]
51 v 28 [('1:51', '2:28pre', 0.749, 0.413), ('1:51', '2:28post', 0.698, 0.355)]
28pre v s1, top [('2:28pre', '1:61', 0.762, 0.501), ('2:28pre', '1:67', 0.779, 0.496), ('2:28pre', '1:72', 0.779, 0.492), ('2:28pre', '1:52', 0.762, 0.483), ('2:28pre', '1:42', 0.772, 0.476)] median 0.398
51 v others, top [('1:51', '2:21post', 0.775, 0.461), ('1:51', '2:22post', 0.768, 0.449), ('1:51', '1:24', 0.751, 0.442), ('1:51', '1:46', 0.766, 0.432), ('1:51', '2:26post', 0.759, 0.419)]

real	2m44.167s
user	9m51.556s
sys	0m10.654s
```

**Agent calls Bash**

```bash
cat >> entries/bezmaternykh-2021/rsn.py <<'E'


# ------------------------------------------------------------------ group ICA, as GIFT does it

def infomax(X, seed, block, max_steps=512):
    """Infomax with bias, as icatb_runica with its defaults. X is components x voxels, white. Returns W."""
    rng = np.random.default_rng(seed)
    n, frames = X.shape
    sphere = 2 * np.linalg.inv(np.linalg.cholesky(np.cov(X)))    # X is white, so any square root is 2 I
    data = (sphere @ X).astype(np.float32).T.copy()
    lrate, W = 0.015 / np.log(n), np.eye(n)
    eye, old, old_delta, old_change = block * np.eye(n), W.copy(), None, None
    bias = np.zeros((n, 1))
    step = 0
    while step < max_steps:
        shuffled = data[rng.permutation(frames)]
        bad = False
        for t in range(0, (frames // block) * block, block):
            u = W @ shuffled[t:t + block].T + bias
            g = 1 - 2 / (1 + np.exp(-u))
            W = W + lrate * (eye + g @ u.T) @ W
            bias = bias + lrate * g.sum(1, keepdims=True)
            if not np.abs(W).max() < 1e8:
                bad = True
                break
        if bad:
            step, lrate, W, bias, old, old_delta = 0, lrate * 0.9, np.eye(n), np.zeros((n, 1)), np.eye(n), None
            continue
        step += 1
        delta = (W - old).ravel()
        change = float(delta @ delta)
        old = W.copy()
        if step > 2:
            angle = np.degrees(np.arccos(np.clip(delta @ old_delta / np.sqrt(change * old_change), -1, 1)))
            if angle > 60:
                lrate *= 0.9
                old_delta, old_change = delta, change
        else:
            old_delta, old_change = delta, change
        if step > 2 and change < 1e-6:
            break
        if change > 1e9:
            lrate *= 0.8
    return W @ sphere, step


def icasso(X, seed, n_runs=5, mapper=map):
    """ICASSO with RandInit runs. Clusters the runs' estimates (average linkage on 1 - |r|) and keeps the most
    stable run, as getStableRunEstimates in icatb_calculateICA.m. Returns W and each cluster's stability index."""
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform
    n = len(X)
    block = int(np.sqrt(X.shape[1] / 3))
    res = list(mapper(_infomax_job, [(seed + 10007 * r, block) for r in range(n_runs)]))
    Ws = [w / np.sqrt((w ** 2).sum(1, keepdims=True)) for w, _ in res]            # X is white, so W W' correlates
    A = np.concatenate(Ws)
    S = np.clip(np.abs(A @ A.T), 0, 1)
    D = 1 - S
    np.fill_diagonal(D, 0)
    lab = fcluster(linkage(squareform(D, checks=False), "average"), n, "maxclust")
    iq, score = np.zeros(n), np.zeros((n_runs, n))
    run = np.repeat(np.arange(n_runs), n)
    good = 0
    for c in range(1, lab.max() + 1):
        k = lab == c
        iq[c - 1] = S[np.ix_(k, k)].mean() - S[np.ix_(k, ~k)].mean()
        if np.ceil(0.8 * n_runs) <= k.sum() <= n_runs and iq[c - 1] >= 0.7:
            good += 1
            centre = np.flatnonzero(k)[S[np.ix_(k, k)].sum(0).argmax()]
            for r in range(n_runs):
                if (k & (run == r)).any():
                    score[r, c - 1] = S[centre, k & (run == r)].max()
    best = int(score.sum(1).argmax())
    order = np.argsort(lab[run == best], kind="stable")
    return Ws[best][order], iq[lab[run == best][order] - 1], [s for _, s in res]


_X = None


def _share(x):
    global _X
    _X = x


def _infomax_job(a):
    seed, block = a
    return infomax(_X, seed, block)


class GroupPCA:
    """The two data-reduction steps of GIFT over a list of sessions, for one normalisation."""

    def __init__(self, sessions, norm, n_ic):
        self.n_ic, n1 = n_ic, round(1.5 * n_ic)
        self.mask = np.logical_and.reduce([s["data"][norm]["mask"] for s in sessions])
        self.dewhite, Z = [], []
        for s in sessions:
            d = s["data"][norm]
            U = d["U"][:, self.mask].astype(np.float32)
            U -= U.mean(1, keepdims=True)
            lam, E = np.linalg.eigh((U @ U.T).astype(float) / (U.shape[1] - 1))
            lam, E = lam[::-1][:n1], E[:, ::-1][:, :n1]
            self.dewhite.append(d["V"] @ E * np.sqrt(lam))
            Z.append((E / np.sqrt(lam)).T.astype(np.float32) @ U)
        self.Z = np.concatenate(Z)
        lam, B = np.linalg.eigh((self.Z @ self.Z.T).astype(float) / (self.Z.shape[1] - 1))
        lam, B = lam[::-1][:n_ic], B[:, ::-1][:, :n_ic]
        self.G = [g for g in (B * np.sqrt(lam)).reshape(len(sessions), n1, n_ic)]
        self.X = ((B / np.sqrt(lam)).T.astype(np.float32) @ self.Z).astype(np.float64)
        self.n1 = n1

    def reconstruct(self, W):
        """GICA back-reconstruction. Time courses (sessions x time x components), the mean and t of the
        z-scored session maps; signs set so that each group map is positively skewed, as GIFT sets them."""
        S = W @ self.X
        z = (S - S.mean(1, keepdims=True)) / S.std(1, keepdims=True)
        W = W * np.sign((z ** 3).mean(1))[:, None]
        A = np.linalg.pinv(W)
        tc = np.stack([d @ g @ A for d, g in zip(self.dewhite, self.G)])
        tot = np.zeros((self.n_ic, self.X.shape[1]))
        sq = np.zeros_like(tot)
        for i, g in enumerate(self.G):
            m = (W @ np.linalg.pinv(g)).astype(np.float32) @ self.Z[i * self.n1:(i + 1) * self.n1]
            m = (m - m.mean(1, keepdims=True)) / m.std(1, keepdims=True)
            tot += m
            sq += m ** 2
        n = len(self.G)
        mean = tot / n
        t = mean / np.sqrt(np.maximum(sq / n - mean ** 2, 1e-12) / (n - 1))
        return tc, mean, t


def group_ica(sessions, norm, n_ic, seeds, workers=4, progress=print):
    """GroupPCA and one ICASSO per seed. {seed: dict(tc, map, t, iq)}, mask"""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    clock = time.time()
    g = GroupPCA(sessions, norm, n_ic)
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_share,
                             initargs=(g.X,)) as pool:
        for s in seeds:
            W, iq, steps = icasso(g.X, s, mapper=pool.map)
            tc, m, t = g.reconstruct(W)
            out[s] = dict(tc=tc, map=m.astype(np.float32), t=t.astype(np.float32), iq=iq, steps=steps)
    if progress:
        progress(f"{norm}, {len(sessions)} sessions, {n_ic} components, {g.mask.sum()} voxels in the mask, "
                 f"{(time.time() - clock) / 60:.1f} min")
    return out, g.mask
E
cat > $TMPDIR/ica.py <<'E'
import sys,time,pickle,resource,numpy as np
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn
if __name__=='__main__':
    t=time.time(); d,tpl,f1,f2=pickle.load(open(sys.argv[1]+'/pre.pkl','rb')); print('load',time.time()-t,flush=True)
    runs,ids,_=rsn.runs(f1,f2)
    S1=[d[ids[p]] for _,_,p in runs[1]]; S2=[d[ids[p]] for _,_,p in runs[2]]
    for n in ('t1','epi'):
        print(n,'masks kept',[int(np.logical_and.reduce([s['data'][n]['mask'] for s in S]).sum()) for S in (S1,S2)],'mdl',[np.mean([s[f'mdl_{n}'] for s in S]).round(2) for S in (S1,S2)],[np.median([s[f'mdl_{n}'] for s in S]) for S in (S1,S2)],[ (min(s[f'mdl_{n}'] for s in S),max(s[f'mdl_{n}'] for s in S)) for S in (S1,S2)])
        for S in (S1,S2): print('  low mask',sorted((int(s['data'][n]['mask'].sum()),s['key'][:22]) for s in S)[:4],'r',np.percentile([s['qc'][f'{n}_epi_template_r'] for s in S],[0,10,50]).round(2))
    print('t1 r',sorted((round(s['qc']['t1_template_r'],2),s['key'][:20]) for s in S1+S2)[:6])
    seed=rsn.seed_of('s1-components')
    o,m=rsn.group_ica(S1,'t1',20,[seed]); r=o[seed]; print(r['iq'].round(2),r['steps'],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    pickle.dump((o,m),open(sys.argv[1]+'/ica1.pkl','wb'))
    b=tpl['brain']; T=np.stack([x[b][m] for x in tpl['rsn']]); C=np.corrcoef(np.r_[r['map'],T,[tpl[k][b][m] for k in ('grey','white','csf')]])[:20,20:]
    for i in range(20): print(i+1,'GM/WM/CSF',C[i,10:].round(2),'|',', '.join(f'{rsn.RSN[j]} {C[i,j]:.2f}' for j in np.argsort(-C[i,:10])[:3]))
E
time $TMPDIR/v/bin/python $TMPDIR/ica.py $TMPDIR
```

```
load 3.5102577209472656
t1 masks kept [198971, 190296] mdl [np.float64(19.01), np.float64(17.71)] [np.float64(19.0), np.float64(18.0)] [(6, 30), (8, 26)]
  low mask [(214079, 'sub-47/func/sub-47_tas'), (216930, 'sub-54/func/sub-54_tas'), (217034, 'sub-40/func/sub-40_tas'), (217487, 'sub-49/func/sub-49_tas')] r [0.53 0.57 0.63]
  low mask [(211925, 'sub-28/ses-pre/func/su'), (214079, 'sub-47/func/sub-47_tas'), (216651, 'sub-25/ses-pre/func/su'), (216804, 'sub-25/ses-post/func/s')] r [0.5  0.56 0.63]
epi masks kept [221477, 220999] mdl [np.float64(18.31), np.float64(17.71)] [np.float64(18.0), np.float64(18.0)] [(13, 27), (9, 27)]
  low mask [(227094, 'sub-36/func/sub-36_tas'), (227368, 'sub-64/func/sub-64_tas'), (227510, 'sub-70/func/sub-70_tas'), (227646, 'sub-56/func/sub-56_tas')] r [0.59 0.74 0.8 ]
  low mask [(223784, 'sub-14/ses-post/func/s'), (227805, 'sub-26/func/sub-26_tas'), (228136, 'sub-06/func/sub-06_tas'), (228385, 'sub-44/func/sub-44_tas')] r [0.57 0.7  0.78]
t1 r [(0.43, 'sub-45/func/sub-45_t'), (0.5, 'sub-29/ses-post/func'), (0.58, 'sub-25/ses-post/func'), (0.65, 'sub-24/ses-post/func'), (0.65, 'sub-30/func/sub-30_t'), (0.65, 'sub-64/func/sub-64_t')]
entries/bezmaternykh-2021/rsn.py:441: RuntimeWarning: overflow encountered in exp
  g = 1 - 2 / (1 + np.exp(-u))
entries/bezmaternykh-2021/rsn.py:441: RuntimeWarning: overflow encountered in exp
  g = 1 - 2 / (1 + np.exp(-u))
entries/bezmaternykh-2021/rsn.py:441: RuntimeWarning: overflow encountered in exp
  g = 1 - 2 / (1 + np.exp(-u))
entries/bezmaternykh-2021/rsn.py:441: RuntimeWarning: overflow encountered in exp
  g = 1 - 2 / (1 + np.exp(-u))
t1, 72 sessions, 20 components, 198971 voxels in the mask, 0.3 min
[0.98 0.99 0.98 0.99 0.98 0.97 0.97 0.96 0.96 0.97 0.98 0.98 0.98 0.98
 0.98 0.98 0.97 0.98 0.97 0.98] [80, 78, 79, 77, 78] 8.03044
1 GM/WM/CSF [ 0.13 -0.18  0.11] | right frontoparietal 0.57, occipital pole 0.04, DMN 0.02
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ana.py <<'E'
import sys,time,pickle,numpy as np
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn
if __name__=='__main__':
    import warnings; warnings.filterwarnings('ignore')
    d,tpl,f1,f2=pickle.load(open(sys.argv[1]+'/pre.pkl','rb')); runs,ids,_=rsn.runs(f1,f2)
    b=tpl['brain']; names={v:k for k,v in tpl['label_names'].items()}; res={}
    for st,nic,c in ((1,20,'s1-components'),(2,17,'s2-components')):
        S=[d[ids[p]] for _,_,p in runs[st]]; seed=rsn.seed_of(c)
        for n in ('t1','epi'):
            seeds=[seed+1000*k for k in range(5)]
            o,m=rsn.group_ica(S,n,nic,seeds); res[st,n]=(o,m); r=o[seed]
            lab=tpl['labels'][b][m]; T=np.stack([x[b][m] for x in tpl['rsn']])
            C=np.corrcoef(np.r_[r['map'],T,[tpl[k][b][m] for k in ('grey','white','csf')]])[:nic,nic:]
            print('seed agreement (min over comps of best |r| of maps)',[np.abs(np.corrcoef(r['map'],o[s]['map'])[:nic,nic:]).max(1).min().round(2) for s in seeds],[o[s]['iq'].min().round(2) for s in seeds])
            for i in range(nic):
                mm={k:r['map'][i][lab==k].mean() for k in np.unique(lab) if (lab==k).sum()>100}; top=sorted(mm,key=lambda k:-mm[k])[:7]
                print(f'S{st}{n} {i+1:2d}',C[i,10:].round(2),'|',', '.join(f'{rsn.RSN[j]} {C[i,j]:.2f}' for j in np.argsort(-C[i,:10])[:2]),'|',', '.join(f"{names.get(k,k).replace('Right','R').replace('Left','L')} {mm[k]:.1f}" for k in top))
    pickle.dump(res,open(sys.argv[1]+'/ica.pkl','wb'))
E
sed -i 's/import warnings$/import warnings/; s/            g = 1 - 2 \/ (1 + np.exp(-u))/            g = -np.tanh(u \/ 2)/' entries/bezmaternykh-2021/rsn.py; time $TMPDIR/v/bin/python $TMPDIR/ana.py $TMPDIR; ls -la $TMPDIR/ica.pkl
```

```
Exit code 2
t1, 72 sessions, 20 components, 198971 voxels in the mask, 0.8 min
seed agreement (min over comps of best |r| of maps) [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)] [np.float64(0.96), np.float64(0.96), np.float64(0.96), np.float64(0.96), np.float64(0.96)]
S1t1  1 [ 0.13 -0.18  0.11] | right frontoparietal 0.57, occipital pole 0.04 | R AnG angular gyrus 1.7, R LOrG lateral orbital gyrus 1.5, R MFG middle frontal gyrus 1.5, R AOrG anterior orbital gyrus 1.1, R FRP frontal pole 1.1, R TrIFG triangular part of the inferior frontal gyrus 1.0, R SFG superior frontal gyrus 1.0
S1t1  2 [ 0.1  -0.17  0.15] | DMN 0.27, left frontoparietal 0.15 | L OrIFG orbital part of the inferior frontal gyrus 1.4, L AnG angular gyrus 1.3, L FRP frontal pole 1.2, L SFG superior frontal gyrus 1.2, L TrIFG triangular part of the inferior frontal gyrus 1.2, L MSFG superior frontal gyrus medial segment 1.1, L LOrG lateral orbital gyrus 0.9
S1t1  3 [ 0.11 -0.17  0.13] | left frontoparietal 0.63, right frontoparietal 0.06 | L TrIFG triangular part of the inferior frontal gyrus 1.9, L OpIFG opercular part of the inferior frontal gyrus 1.4, L AnG angular gyrus 1.3, L SMG supramarginal gyrus 1.2, L ITG inferior temporal gyrus 1.1, L MFG middle frontal gyrus 0.9, L LOrG lateral orbital gyrus 0.9
S1t1  4 [ 0.3  -0.28  0.07] | executive control 0.44, audial 0.18 | R MCgG middle cingulate gyrus 1.5, L MCgG middle cingulate gyrus 1.4, L ACgG anterior cingulate gyrus 1.4, R ACgG anterior cingulate gyrus 1.4, R SMC supplementary motor cortex 1.2, L SMC supplementary motor cortex 1.2, L FO frontal operculum 0.9
S1t1  5 [-0.   -0.04  0.08] | cerebellum 0.28, medial visual 0.01 | 4th Ventricle 3.7, Cerebellar Vermal Lobules VIII-X 1.5, Brain Stem 1.2, L Cerebellum White Matter 1.1, R Cerebellum White Matter 0.9, R TTG transverse temporal gyrus 0.6, L Ent entorhinal area 0.5
S1t1  6 [ 0.14 -0.2   0.17] | cerebellum -0.00, DMN -0.01 | L TMP temporal pole 1.8, 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/names.get(k,k).replace/str(names.get(k,k)).replace/; s/)\[:7\]$/)[:5]/" $TMPDIR/ana.py
python - <<'E'
import os
p=os.environ['TMPDIR']+'/ana.py'; s=open(p).read()
s=s.replace("print(f'S{st}{n} {i+1:2d}'","(print if (st,n)!=(1,'t1') else (lambda *a:0))(f'S{st}{n} {i+1:2d}'").replace("range(5)]","range(5)]").replace("' gyrus'","' gyrus'")
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/ana.py $TMPDIR | cut -c1-330; ls -la $TMPDIR/ica.pkl; date -u
```

```
t1, 72 sessions, 20 components, 198971 voxels in the mask, 0.8 min
seed agreement (min over comps of best |r| of maps) [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)] [np.float64(0.96), np.float64(0.96), np.float64(0.96), np.float64(0.96), np.float64(0.96)]
epi, 72 sessions, 20 components, 221477 voxels in the mask, 0.9 min
seed agreement (min over comps of best |r| of maps) [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)] [np.float64(0.95), np.float64(0.8), np.float64(0.85), np.float64(0.95), np.float64(0.95)]
S1epi  1 [ 0.11 -0.11  0.05] | executive control 0.38, audial 0.24 | R ACgG anterior cingulate gyrus 1.4, R SMC supplementary motor cortex 1.4, R MCgG middle cingulate gyrus 1.2, L ACgG anterior cingulate gyrus 1.2, R OrIFG orbital part of the inferior frontal gyrus 1.1
S1epi  2 [ 0.08 -0.13  0.08] | right frontoparietal 0.55, executive control 0.04 | R AnG angular gyrus 1.7, R LOrG lateral orbital gyrus 1.6, R MFG middle frontal gyrus 1.5, R AOrG anterior orbital gyrus 1.1, R FRP frontal pole 1.1
S1epi  3 [ 0.11 -0.17  0.12] | left frontoparietal 0.30, right frontoparietal 0.23 | L SMG supramarginal gyrus 1.9, R SMG supramarginal gyrus 1.2, L SPL superior parietal lobule 0.7, L PO parietal operculum 0.7, L PT planum temporale 0.7
S1epi  4 [ 0.17 -0.16  0.04] | medial visual 0.67, occipital pole 0.43 | L Calc calcarine cortex 2.3, R Calc calcarine cortex 2.2, L LiG lingual gyrus 2.1, R LiG lingual gyrus 2.0, L OCP occipital pole 1.6
S1epi  5 [ 0.07 -0.21  0.27] | occipital pole 0.17, lateral visual 0.03 | CSF 1.2, R OFuG occipital fusiform gyrus 0.8, Cerebellar Vermal Lobules VI-VII 0.6, 3rd Ventricle 0.5, R Cerebellum Exterior 0.5
S1epi  6 [-0.01 -0.08  0.16] | audial 0.08, DMN 0.08 | CSF 2.5, 3rd Ventricle 1.7, Cerebellar Vermal Lobules I-V 1.4, R Thalamus Proper 1.1, L Thalamus Proper 1.0
S1epi  7 [ 0.25 -0.17 -0.06] | cerebellum 0.27, lateral visual 0.11 | R Cerebellum Exterior 1.2
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/bezmaternykh-2021/rsn.py <<'E'


# ------------------------------------------------------------------ naming the components (M4 to M6, O4, O5)

# For each component of the paper, its FMRIB template(s) (Tables 2 and 5), the regions its text puts it in
# (Discussion 4.1 to 4.3, as M6 cites them) as SPM12 Neuromorphometrics labels, and the printed template correlation.
# The Stanford ROIs are not served any more, so IC11 and IC17 of study 1 rest on regions alone. "sup" keeps
# the part of the region above z = 40 mm ("superior precuneus").
_B = lambda *names: [f"{s} {n}" for n in names for s in ("Right", "Left")]
_L = lambda *names: [f"Left {n}" for n in names]
TARGETS = {
    1: {1: (["DMN"], _B("PCgG", "PCu"), 0.69), 2: (["right frontoparietal"], None, 0.69),
        5: (["medial visual"], None, 0.82), 8: (["audial"], None, 0.62), 9: (["left frontoparietal"], None, 0.76),
        10: (["lateral visual", "occipital pole"], None, 0.46), 11: ([], ["sup"] + _B("PCu"), None),
        13: (["executive control"], _B("MSFG", "ACgG", "MFC"), 0.62),
        16: (["DMN"], _B("AnG", "MSFG", "MFC", "PCgG", "PCu"), 0.57),
        17: ([], _L("OrIFG", "TrIFG", "OpIFG", "STG", "MTG", "AnG"), None), 20: (["cerebellum"], None, 0.37)},
    2: {1: (["medial visual"], None, 0.78), 3: (["occipital pole"], None, 0.36), 5: (["audial"], None, 0.69),
        7: (["right frontoparietal"], None, 0.71), 9: (["lateral visual"], None, 0.59),
        10: (["DMN"], _B("PCgG", "PCu"), 0.75), 11: (["executive control"], _B("MSFG", "ACgG", "MFC"), 0.64),
        12: (["DMN", "left frontoparietal"], _L("MFG", "SFG", "AnG", "SMG", "PCgG"), 0.31),
        13: (["sensorimotor"], _B("MPrG", "MPoG"), 0.66), 14: ([], _B("SMC"), None),
        15: (["left frontoparietal"], None, 0.75), 16: (["DMN"], _B("PCu", "AnG"), 0.39), 17: ([], _B("SPL"), None)}}
LOWEST = 0.31        # the lowest template correlation the paper names a component by (Table 5, IC12)


def _corr(a, b):
    a = a - a.mean(1, keepdims=True)
    b = b - b.mean(1, keepdims=True)
    return (a @ b.T) / np.sqrt((a ** 2).sum(1)[:, None] * (b ** 2).sum(1)[None])


def match(maps, mask, study, tpl, reading="anatomy"):
    """One component for each of the paper's, one to one, by the largest total score.

    Reading "anatomy" (O5 a) scores by template correlation plus correlation with the described regions;
    "template" (O5 b) by template correlation alone, regions being used only where there is no template.
    Returns a table: component (from 0), template correlation, region correlation, and whether it is found.
    Found is an assumption, as the paper has no rule: a template correlation of at least LOWEST, or, with no template,
    a region correlation of at least LOWEST."""
    from scipy.optimize import linear_sum_assignment
    b = tpl["brain"]
    R = _corr(maps, np.stack([x[b][mask] for x in tpl["rsn"]]))
    lab = tpl["labels"][b][mask]
    z = (tpl["affine"][2, :3] @ np.indices(tpl["shape"])[:, b][:, mask] + tpl["affine"][2, 3])
    ids = tpl["label_names"]
    rows, score = [], []
    for ic, (temp, regions, printed) in TARGETS[study].items():
        t = R[:, [RSN.index(x) for x in temp]].mean(1) if temp else np.full(len(maps), np.nan)
        a = np.full(len(maps), np.nan)
        if regions:
            names = [r for r in regions if r != "sup"]
            want = [i for n, i in ids.items() if any(n.startswith(r + " ") for r in names)]
            assert len(want) == len(names), (ic, names)
            roi = np.isin(lab, want) & ((z >= 40) if "sup" in regions else True)
            a = _corr(maps, roi[None].astype(float))[:, 0]
        s = np.where(np.isnan(t), a, t if reading == "template" or not regions else t + a)
        score.append(s)
        rows.append((ic, temp, t, a, printed))
    r, c = linear_sum_assignment(-np.array(score))
    out = []
    for i, k in zip(r, c):
        ic, temp, t, a, printed = rows[i]
        q = np.nan_to_num(t[k], nan=a[k])
        out.append(dict(ic=ic, component=int(k), template=" and ".join(temp) or "none", template_r=t[k],
                        printed_r=printed, region_r=a[k], found=bool(q >= LOWEST)))
    return pd.DataFrame(out).set_index("ic")


def tissue(maps, mask, tpl):
    """Correlation of each group map with the grey, white and CSF maps, over the mask (M4)."""
    b = tpl["brain"]
    return _corr(maps, np.stack([tpl[k][b][mask] for k in ("grey", "white", "csf")]))


def accepted(r, reading="signed"):
    """Components whose grey matter correlation exceeds both others (O4 a signed, b absolute)."""
    r = np.abs(r) if reading == "absolute" else r
    return (r[:, 0] > r[:, 1]) & (r[:, 0] > r[:, 2])
E
cat > $TMPDIR/m.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn; rsn.pd.set_option('display.width',200)
_,tpl,_,_=pickle.load(open(sys.argv[1]+'/pre.pkl','rb')); res=pickle.load(open(sys.argv[1]+'/ica.pkl','rb'))
for (st,n),(o,m) in res.items():
    r=o[next(iter(o))]; t=rsn.tissue(r['map'],m,tpl); th=np.where(r['t']>2,r['map'],0); 
    print(st,n,'accepted signed',rsn.accepted(t).sum(),'abs',rsn.accepted(t,'absolute').sum(),'thresholded',rsn.accepted(rsn.tissue(th,m,tpl)).sum())
    A=rsn.match(r['map'],m,st,tpl); B=rsn.match(r['map'],m,st,tpl,'template'); A['B_comp']=B.component; A['B_r']=B.template_r; A['acc']=[rsn.accepted(t)[k] for k in A.component]
    print(A.round(2).to_string())
E
$TMPDIR/v/bin/python $TMPDIR/m.py $TMPDIR
```

```
1 t1 accepted signed 9 abs 7 thresholded 8
    component                           template  template_r  printed_r  region_r  found  B_comp   B_r    acc
ic                                                                                                           
1          14                                DMN        0.76       0.69      0.59   True      14  0.76   True
2           0               right frontoparietal        0.57       0.69       NaN   True       0  0.57   True
5          15                      medial visual        0.74       0.82       NaN   True      15  0.74   True
8          19                             audial        0.62       0.62       NaN   True      19  0.62   True
9           2                left frontoparietal        0.63       0.76       NaN   True       2  0.63  False
10         10  lateral visual and occipital pole        0.30       0.46       NaN  False      10  0.30   True
11         12                               none         NaN        NaN      0.23  False      12   NaN  False
13          9                  executive control        0.43       0.62      0.37   True       3  0.44  False
16         16                                DMN        0.20       0.57      0.09  False      16  0.20   True
17          1                               none         NaN        NaN      0.25  False       1   NaN  False
20         18                         cerebellum        0.32       0.37       NaN   True      18  0.32   True
1 epi accepted signed 10 abs 4 thresholded 8
    component                           template  template_r  printed_r  region_r  found  B_comp   B_r    acc
ic                                                                                                           
1           7                                DMN        0.65       0.69      0.43   True       7  0.65   True
2           1               right frontoparietal        0.55       0.69       NaN   True       1  0.55   True
5           3                      medial 
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
a=s.index('def match(maps'); b=s.index('def tissue(maps')
s=s[:a]+'''def match(maps, mask, study, tpl, reading="anatomy"):
    """One component for each of the paper's, one to one, taken in the order of the strongest match.

    Reading "anatomy" (O5 a) scores by the mean of the template correlation and the correlation with the described
    regions; "template" (O5 b) by the template correlation alone, regions being used only where there is no
    template. Where the paper gives two templates for one component (IC10 of study 1) the better one counts; the
    mixed component IC12 of study 2 is scored by the mean of its two.
    `found` is an assumption, as the paper has no rule, fixed before any connectivity was computed. It asks for a template
    correlation of at least LOWEST or, without a template, for the described region to be among the three
    regions with the highest mean of the component's map."""
    b = tpl["brain"]
    R = _corr(maps, np.stack([x[b][mask] for x in tpl["rsn"]]))
    lab = tpl["labels"][b][mask]
    z = (tpl["affine"][2, :3] @ np.indices(tpl["shape"])[:, b][:, mask] + tpl["affine"][2, 3])
    ids = tpl["label_names"]
    big = [i for i in np.unique(lab) if i and (lab == i).sum() >= 100]
    means = np.stack([maps[:, lab == i].mean(1) for i in big], 1)
    rows = {}
    for ic, (temp, regions, printed) in TARGETS[study].items():
        t = np.full(len(maps), np.nan)
        if temp:
            pick = R[:, [RSN.index(x) for x in temp]]
            t = pick.mean(1) if (study, ic) == (2, 12) else pick.max(1)
        a, top = np.full(len(maps), np.nan), np.zeros(len(maps), bool)
        if regions:
            names = [r for r in regions if r != "sup"]
            want = [i for n, i in ids.items() if any(n.startswith(r + " ") for r in names)]
            assert len(want) == len(names), (ic, names)
            roi = np.isin(lab, want) & ((z >= 40) if "sup" in regions else True)
            a = _corr(maps, roi[None].astype(float))[:, 0]
            top = np.array([bool(set(np.array(big)[np.argsort(-m)[:3]]) & set(want)) for m in means])
        score = a if not temp else t if reading == "template" or not regions else (t + a) / 2
        rows[ic] = dict(temp=temp, t=t, a=a, top=top, printed=printed, score=score.copy())
    out, free = [], np.ones(len(maps), bool)
    left = set(rows)
    while left:
        ic = max(left, key=lambda i: np.where(free, rows[i]["score"], -np.inf).max())
        w = rows[ic]
        k = int(np.where(free, w["score"], -np.inf).argmax())
        free[k] = False
        left.remove(ic)
        out.append(dict(ic=ic, component=k, template=" / ".join(w["temp"]) or "none", template_r=w["t"][k],
                        printed_r=w["printed"], region_r=w["a"][k],
                        found=bool(w["t"][k] >= LOWEST if w["temp"] else w["top"][k])))
    return pd.DataFrame(out).set_index("ic").sort_index()


'''+s[b:]
s+='''

# ------------------------------------------------------------------ connectivity (M7, O6) and tests (M8, M9)

LAGS = {"3 s, FNC default": "fnc", "1 TR": 1, "2 TR": 2, "3 s, filtered": "fnc-filtered", "no shift": 0}
MAIN_LAG = "3 s, FNC default"


def fc(tc, lag):
    """Correlation at the shift that maximises its absolute value, sign kept. tc is sessions x time x components.

    "fnc" is the lag code GIFT took from the FNC toolbox (icatb_compute_fnc_corr.m), with its defaults: time courses
    interpolated by floor(TR / 3 s x 25) = 20, shifts of up to 25 steps (3.1 s), correlation normalised by the full
    length. "fnc-filtered" adds that code's linear detrending and 0.15 Hz low-pass (Butterworth, order 5, both ways).
    A number is a largest shift in whole TRs, unfiltered."""
    from scipy.signal import butter, detrend, filtfilt, resample_poly
    x = tc - tc.mean(1, keepdims=True)
    step, reach = 1, lag
    if isinstance(lag, str):
        if lag == "fnc-filtered":
            x = filtfilt(*butter(5, 0.15 * 2 * TR), detrend(x, axis=1), axis=1)
        x = resample_poly(x, 20, 1, axis=1)
        step, reach = 5, 25
    x = x - x.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    best = np.zeros((len(x), x.shape[2], x.shape[2]))
    for k in range(-reach, reach + 1):
        a, b = (x[:, k:], x[:, :x.shape[1] - k]) if k >= 0 else (x[:, :k], x[:, -k:])
        r = np.einsum("sti,stj->sij", a, b, optimize=True)
        best = np.where(np.abs(r) > np.abs(best), r, best)
    return best


def motion_flags(tc, motion, reading="absolute"):
    """Sessions x components, True where a time course correlates at 0.4 or higher with any of the six motion
    parameters (M9; O9 a absolute, b signed)."""
    m = motion - motion.mean(1, keepdims=True)
    m = m / np.sqrt((m ** 2).sum(1, keepdims=True))
    x = tc - tc.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    r = np.einsum("stm,stc->scm", m, x)
    return ((np.abs(r) if reading == "absolute" else r) >= 0.4).any(2)


def ttest(a, b, equal=True):
    from scipy.stats import ttest_ind
    r = ttest_ind(a, b, equal_var=equal, nan_policy="omit")
    return float(r.statistic), float(r.pvalue)


def paired(a, b):
    from scipy.stats import ttest_rel
    r = ttest_rel(a, b)
    return float(r.statistic), float(r.pvalue)


def spearman(x, y, exact=False):
    """Spearman r, p from the t approximation (SPSS), n and, when asked, the exact permutation p."""
    from itertools import permutations
    from scipy.stats import rankdata, spearmanr
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = np.asarray(x, float)[ok], np.asarray(y, float)[ok]
    if len(x) < 3:
        return np.nan, np.nan, len(x), np.nan
    r, p = spearmanr(x, y)
    pe = np.nan
    if exact and len(x) <= 8:
        a, b = rankdata(x), rankdata(y)
        a, b = a - a.mean(), b - b.mean()
        v = np.array([a[list(q)] @ b for q in permutations(range(len(a)))])
        pe = float((np.abs(v) >= abs(a @ b) - 1e-9).mean())
    return float(r), float(p), len(x), pe
'''
open(p,'w').write(s)
E
cat > $TMPDIR/f.py <<'E'
import sys,pickle,numpy as np,time
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn; pd=rsn.pd; pd.set_option('display.width',200)
d,tpl,f1,f2=pickle.load(open(sys.argv[1]+'/pre.pkl','rb')); res=pickle.load(open(sys.argv[1]+'/ica.pkl','rb')); runs,ids,_=rsn.runs(f1,f2)
for (st,n),(o,m) in res.items():
    r=o[next(iter(o))]; A=rsn.match(r['map'],m,st,tpl); B=rsn.match(r['map'],m,st,tpl,'template'); A['B_comp']=B.component; A['B_r']=B.template_r; A['B_found']=B.found
    print(st,n); print(A.round(2).to_string())
mo=np.stack([d[ids[p]]['motion'] for _,_,p in runs[1]]); 
disp=np.abs(mo).max(1); rg=np.ptp(mo,axis=1); deg=np.r_[1,1,1,180/np.pi,180/np.pi,180/np.pi]
for nm,x in (('displacement',disp*deg),('range',rg*deg)): print(nm,[(runs[1][i][0],x[i].round(2).tolist()) for i in range(72) if (x[i]>2).any()])
g=dict(); tc=res[1,'t1'][0]; t=time.time(); q=rsn.fc(next(iter(tc.values()))['tc'],'fnc'); print('fc time',time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/f.py $TMPDIR
```

```
1 t1
    component                         template  template_r  printed_r  region_r  found  B_comp   B_r  B_found
ic                                                                                                           
1          14                              DMN        0.76       0.69      0.59   True      14  0.76     True
2           0             right frontoparietal        0.57       0.69       NaN   True       0  0.57     True
5          15                    medial visual        0.74       0.82       NaN   True      15  0.74     True
8          19                           audial        0.62       0.62       NaN   True      19  0.62     True
9           2              left frontoparietal        0.63       0.76       NaN   True       2  0.63     True
10         10  lateral visual / occipital pole        0.49       0.46       NaN   True      10  0.49     True
11         12                             none         NaN        NaN      0.23  False      12   NaN    False
13          9                executive control        0.43       0.62      0.37   True       3  0.44     True
16         16                              DMN        0.20       0.57      0.09  False       1  0.27    False
17          1                             none         NaN        NaN      0.25   True       5   NaN    False
20         18                       cerebellum        0.32       0.37       NaN   True      18  0.32     True
1 epi
    component                         template  template_r  printed_r  region_r  found  B_comp   B_r  B_found
ic                                                                                                           
1           7                              DMN        0.65       0.69      0.43   True       7  0.65     True
2           1             right frontoparietal        0.55       0.69       NaN   True       1  0.55     True
5           3                    medial visual        0.67       0.82       NaN   True       3  0.67     True
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/bezmaternykh-2021/rsn.py <<'E'


# ------------------------------------------------------------------ one study, under every reading

NORMS, MATCHES = ("t1", "epi"), ("anatomy", "template")


class Study:
    """Group ICAs of one study with their matches and connectivity.

    ica is {norm: ({seed: result}, mask)}; the first seed is the claim's own."""

    def __init__(self, number, ica, sessions, table, tpl):
        self.number, self.ica, self.table = number, ica, table.reset_index(drop=True)
        self.motion = np.stack([s["motion"] for s in sessions])
        self.seeds = list(ica["t1"][0])
        self.match, self.fc, self.flags, self.tissue = {}, {}, {}, {}
        for norm in NORMS:
            out, mask = ica[norm]
            for s in self.seeds:
                r = out[s]
                self.tissue[norm, s] = tissue(r["map"], mask, tpl)
                for m in MATCHES:
                    self.match[norm, m, s] = match(r["map"], mask, number, tpl, m)
                for lag in (LAGS if s == self.seeds[0] else [MAIN_LAG]):
                    self.fc[norm, lag, s] = fc(r["tc"], LAGS[lag])
                for o in ("absolute", "signed"):
                    self.flags[norm, o, s] = motion_flags(r["tc"], self.motion, o)

    def pair(self, i, j, norm="t1", how="anatomy", lag=MAIN_LAG, seed=None, scale="r"):
        """FC of the paper's pair i-j in every session, and whether both components were found."""
        seed = self.seeds[0] if seed is None else seed
        m = self.match[norm, how, seed]
        v = self.fc[norm, lag, seed][:, m.component[i], m.component[j]]
        return np.arctanh(v) if scale == "z" else v, bool(m.found[i] and m.found[j])

    def clean(self, i, j, norm="t1", how="anatomy", seed=None, motion="absolute"):
        """True for sessions kept by the motion rule for the pair i-j (M9)."""
        seed = self.seeds[0] if seed is None else seed
        m, f = self.match[norm, how, seed], self.flags[norm, motion, seed]
        return ~(f[:, m.component[i]] | f[:, m.component[j]])

    def readings(self, main_only=False):
        """Every combination of the readings of O2, O5, O6, plus the other seeds under the main reading."""
        for norm in NORMS:
            for how in MATCHES:
                for lag in LAGS:
                    yield norm, how, lag, self.seeds[0]
        for norm in NORMS:
            for s in self.seeds[1:]:
                yield norm, "anatomy", MAIN_LAG, s


def between(st, i, j, scales=("r", "z"), exclude=()):
    """Study 1. HC against DEP for the pair i-j under every reading (O2, O5 to O9), all cases and after M9."""
    hc = (st.table.group == "control").values
    use = ~st.table.participant_id.isin(exclude).values
    rows = []
    for norm, how, lag, seed in st.readings():
        for scale in scales:
            v, found = st.pair(i, j, norm, how, lag, seed, scale)
            for var in ("Student", "Welch"):
                for mo in ("absolute", "signed"):
                    k = st.clean(i, j, norm, how, seed, mo) & use
                    t, p = ttest(v[hc & use], v[~hc & use], var == "Student")
                    t2, p2 = ttest(v[hc & k], v[~hc & k], var == "Student")
                    rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=scale, var=var,
                                     motion=mo, found=found, HC=v[hc & use].mean(), DEP=v[~hc & use].mean(), t=t, p=p,
                                     kept_HC=int((hc & k).sum()), kept_DEP=int((~hc & k).sum()), t_clean=t2, p_clean=p2))
    return pd.DataFrame(rows)


def change(st, i, j, groups, scales=("r", "z")):
    """Study 2. First against second scan for the pair i-j in the given groups under every reading."""
    who = st.table.group.isin(groups).values
    pre, post = (st.table.session == "ses-pre").values & who, (st.table.session == "ses-post").values & who
    assert (st.table.participant_id.values[pre] == st.table.participant_id.values[post]).all()
    rows = []
    for norm, how, lag, seed in st.readings():
        for scale in scales:
            v, found = st.pair(i, j, norm, how, lag, seed, scale)
            t, p = paired(v[pre], v[post])
            rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=scale, found=found, n=int(pre.sum()),
                             pre=v[pre].mean(), post=v[post].mean(), t=t, p=p))
    return pd.DataFrame(rows)


def main(df):
    """The row of the main reading of each normalisation (a-readings, the claim's seed)."""
    q = (df["match"] == "anatomy") & (df.lag == MAIN_LAG) & (df.seed == 0)
    for col, first in (("scale", "r"), ("var", "Student"), ("motion", "absolute")):
        if col in df:
            q &= df[col] == first
    return df[q]
E
cat > $TMPDIR/g.py <<'E'
import sys,pickle,numpy as np,time,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn; pd=rsn.pd; pd.set_option('display.width',220); pd.set_option('display.max_columns',40)
d,tpl,f1,f2=pickle.load(open(sys.argv[1]+'/pre.pkl','rb')); res=pickle.load(open(sys.argv[1]+'/ica.pkl','rb')); runs,ids,_=rsn.runs(f1,f2)
P1=pd.read_csv(f1['participants.tsv']['url'],sep='\t'); P2=pd.read_csv(f2['participants.tsv']['url'],sep='\t')
S=[]
for st,P in ((1,P1),(2,P2)):
    T=pd.DataFrame(runs[st],columns=['participant_id','session','path']).merge(P,on='participant_id',how='left',validate='m:1')
    t=time.time(); S.append(rsn.Study(st,{n:res[st,n] for n in rsn.NORMS},[d[ids[p]] for p in T.path],T,tpl)); print('study',st,time.time()-t)
pickle.dump(S,open(sys.argv[1]+'/st.pkl','wb')); pickle.dump((P1,P2),open(sys.argv[1]+'/P.pkl','wb'))
s1,s2=S
for a,b in [(1,9),(1,16),(9,16),(11,13),(5,8),(2,20),(11,17),(5,17)]:
    q=rsn.between(s1,a,b); print('\nS1',a,b); print(rsn.main(q).round(3).drop(columns=['match','lag','seed','scale','var','motion']).to_string(index=False)); f=q[q.found]; print('found readings',len(f),'sig all',(f.p<.05).mean().round(2),'sig clean',(f.p_clean<.05).mean().round(2),'p range',f.p.min(),f.p.max())
NT,CBT,NFB=['depr_no_treatment'],['depr_cbt'],['depr_nfb']; TR=CBT+NFB
for g,nm,ps in ((NT,'NT',[(3,17),(7,11),(7,17),(10,12),(10,14)]),(TR,'TR',[(1,3),(5,13),(11,16),(14,16),(15,17)]),(CBT,'CBT',[(1,3),(5,11),(5,13),(14,16),(15,17)]),(NFB,'NFB',[(1,3),(11,16),(13,14)])):
    for a,b in ps:
        q=rsn.change(s2,a,b,g); m=rsn.main(q); f=q[q.found]; print(nm,a,b,' ; '.join(f"{r.norm}{'' if r.found else ' (not found)'} {r.pre:.2f}->{r.post:.2f} t={r.t:.2f} p={r.p:.3f}" for r in m.itertuples()),'| found',len(f),'sig',round((f.p<.05).mean(),2) if len(f) else '-', 'p',(f.p.min().round(3),f.p.max().round(3)) if len(f) else '')
E
$TMPDIR/v/bin/python $TMPDIR/g.py $TMPDIR; date -u
```

```
study 1 24.6929030418396
study 2 17.178070306777954

S1 1 9
norm  found     HC    DEP      t     p  kept_HC  kept_DEP  t_clean  p_clean
  t1   True -0.159 -0.022 -1.813 0.074        5         6   -1.523    0.162
 epi   True -0.182 -0.120 -0.709 0.481        4         3   -1.753    0.140
found readings 224 sig all 0.18 sig clean 0.0 p range 0.028501893501750655 0.6764916122905846

S1 1 16
norm  found    HC   DEP      t     p  kept_HC  kept_DEP  t_clean  p_clean
  t1  False 0.243 0.248 -0.066 0.948        5         6   -0.487    0.638
 epi  False 0.149 0.132  0.207 0.836        5        11    0.389    0.703
Traceback (most recent call last):
  File "/tmp/claude-1001/g.py", line 12, in <module>
    q=rsn.between(s1,a,b); print('\nS1',a,b); print(rsn.main(q).round(3).drop(columns=['match','lag','seed','scale','var','motion']).to_string(index=False)); f=q[q.found]; print('found readings',len(f),'sig all',(f.p<.05).mean().round(2),'sig clean',(f.p_clean<.05).mean().round(2),'p range',f.p.min(),f.p.max())
                                                                                                                                                                                                                    ^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'round'
Thu Dec 31 12:12:48 UTC 2026
```

**Agent calls Bash**

```bash
sed -i "s/(f.p<.05).mean().round(2)/round((f.p<.05).mean(),2)/; s/(f.p_clean<.05).mean().round(2)/round((f.p_clean<.05).mean(),2)/" $TMPDIR/g.py
cat > $TMPDIR/h.py <<'E'
import sys,pickle,numpy as np,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn
from scipy.signal import detrend
d,tpl,f1,f2=pickle.load(open(sys.argv[1]+'/pre.pkl','rb')); res=pickle.load(open(sys.argv[1]+'/ica.pkl','rb')); runs,ids,_=rsn.runs(f1,f2)
S=[d[ids[p]] for _,_,p in runs[1]]; mo=np.stack([s['motion'] for s in S]); o,m=res[1,'t1']; r=o[next(iter(o))]; tc=r['tc']; b=tpl['brain']
acc=rsn.accepted(rsn.tissue(r['map'],m,tpl)); 
def units(tc,mo,rd='absolute'):
    f=rsn.motion_flags(tc,mo,rd)[:,acc]; iu=np.triu_indices(acc.sum(),1); return round(float((~(f[:,iu[0]]|f[:,iu[1]])).mean()),3), round(float(f.mean()),3)
print('acc',acc.sum(),'raw',units(tc,mo),'signed',units(tc,mo,'signed'))
dt,dm=detrend(tc,axis=1),detrend(mo,axis=1)
print('tc detrended only',units(dt,mo),'both',units(dt,dm),'both signed',units(dt,dm,'signed'))
x=np.arange(95)-47.; lin=lambda v:np.abs(np.einsum('stc,t->sc',v-v.mean(1,keepdims=True),x)/np.sqrt((x**2).sum()*((v-v.mean(1,keepdims=True))**2).sum(1)))
print('median |r| with a line, tcs',np.median(lin(tc)[:,acc]).round(2),'motion',np.median(lin(mo),0).round(2))
rng=np.random.default_rng(0); print('null, motion of another person',units(tc,mo[np.roll(np.arange(72),7)]))
# dual regression check of the back-reconstructed time courses
rs=[]
for i in (0,30,60):
    D=S[i]['data']['t1']; Y=D['V']@D['U'][:,m].astype(float); X=np.c_[r['map'].T,np.ones(m.sum())]; b1=np.linalg.lstsq(X,Y.T,rcond=None)[0][:20].T
    rs.append([round(float(np.corrcoef(b1[:,k],tc[i][:,k])[0,1]),2) for k in range(20)])
print('GICA v dual regression',rs)
gm=np.array([np.corrcoef(S[i]['raw_mean'],x)[0,1] for i in range(72)]); print('raw global mean v time, median |r|',np.median(np.abs(gm)).round(2))
print('motion range medians (mm, deg)',(np.median(np.ptp(mo,axis=1),0)*[1,1,1,57.3,57.3,57.3]).round(3))
E
$TMPDIR/v/bin/python $TMPDIR/h.py $TMPDIR & $TMPDIR/v/bin/python $TMPDIR/g.py $TMPDIR | grep -v "^study" ; wait
```

```
acc 9 raw (0.09, 0.707) signed (0.144, 0.636)
tc detrended only (0.693, 0.182) both (0.369, 0.407) both signed (0.485, 0.319)
median |r| with a line, tcs 0.45 motion [0.68 0.81 0.81 0.83 0.78 0.84]
null, motion of another person (0.166, 0.616)
GICA v dual regression [[1.0, 1.0, 0.99, 1.0, 0.99, 1.0, 1.0, 1.0, 0.99, 0.99, 0.98, 1.0, 0.99, 0.99, 1.0, 1.0, 1.0, 0.99, 1.0, 0.99], [1.0, 1.0, 0.98, 1.0, 0.99, 1.0, 1.0, 1.0, 0.99, 0.99, 1.0, 1.0, 1.0, 0.99, 1.0, 0.99, 1.0, 0.99, 0.98, 0.99], [1.0, 1.0, 0.99, 0.99, 1.0, 1.0, 1.0, 1.0, 1.0, 0.99, 0.99, 1.0, 0.99, 0.98, 1.0, 1.0, 0.99, 0.98, 0.99, 0.99]]
raw global mean v time, median |r| 0.36
motion range medians (mm, deg) [0.103 0.261 0.486 0.492 0.208 0.193]

S1 1 9
norm  found     HC    DEP      t     p  kept_HC  kept_DEP  t_clean  p_clean
  t1   True -0.159 -0.022 -1.813 0.074        5         6   -1.523    0.162
 epi   True -0.182 -0.120 -0.709 0.481        4         3   -1.753    0.140
found readings 224 sig all 0.18 sig clean 0.0 p range 0.028501893501750655 0.6764916122905846

S1 1 16
norm  found    HC   DEP      t     p  kept_HC  kept_DEP  t_clean  p_clean
  t1  False 0.243 0.248 -0.066 0.948        5         6   -0.487    0.638
 epi  False 0.149 0.132  0.207 0.836        5        11    0.389    0.703
found readings 0 sig all nan sig clean nan p range nan nan

[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gift; sed -n 394,412p icatb_defaults.m; sed -n 600,634p icatb_defaults.m; R=https://raw.githubusercontent.com/trendscenter/gift/aee302788f77baec6e4018af18981377e7476f19/GroupICAT/icatb; curl -s $R/icatb_helper_functions/icatb_detrend.m | sed -n 1,140p; curl -s $R/icatb_helper_functions/icatb_loadComp.m | grep -n -i "detrend" | head
cd - >/dev/null; cat > $TMPDIR/h2.py <<'E'
import sys,pickle,numpy as np,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn
from scipy.signal import detrend,butter,filtfilt
S=pickle.load(open(sys.argv[1]+'/st.pkl','rb'))[0]; n=95; t=np.arange(n)
B3=np.c_[np.ones(n),t,np.sin(2*np.pi*t/n),np.cos(2*np.pi*t/n),np.sin(4*np.pi*t/n),np.cos(4*np.pi*t/n)]
B2=B3[:,:4]
reg=lambda x,B: x-np.einsum('tu,suc->stc',B@np.linalg.pinv(B),x)
lp=lambda x: filtfilt(*butter(5,.15*5),x,axis=1)
for norm in rsn.NORMS:
    tc=S.ica[norm][0][S.seeds[0]]['tc']; acc=rsn.accepted(S.tissue[norm,S.seeds[0]]); iu=np.triu_indices(acc.sum(),1)
    for nm,x in (('mean only',tc),('linear',detrend(tc,axis=1)),('linear+lowpass',lp(detrend(tc,axis=1))),('GIFT detrend 2',reg(tc,B2)),('GIFT detrend 3',reg(tc,B3)),('detrend3+lowpass',lp(reg(tc,B3)))):
        out=[]
        for mo in (S.motion,np.roll(S.motion,7,0)):
            for rd in ('absolute','signed'):
                f=rsn.motion_flags(x,mo,rd)[:,acc]; out+= [round(float((~(f[:,iu[0]]|f[:,iu[1]])).mean()),3)]
        print(norm,nm,'pairs kept abs/signed',out[:2],'| other person',out[2:],'| components kept',round(1-float(rsn.motion_flags(x,S.motion)[:,acc].mean()),3))
E
$TMPDIR/v/bin/python $TMPDIR/h2.py $TMPDIR
```

```
UI_FONTUNITS = 'points';
UI_FS = 12;

% Sorting detrend defaults:
% DETRENDNUMBER - case 0 - Removes the mean
% DETRENDNUMBER - case 1 - Removes the mean and linear trend
% DETRENDNUMBER - case 2 - Uses sine and cosine one cycle, removes mean and
% linear trend
% DETRENDNUMBER - case 3 - Uses sine two cycles, cosine two cycles, sine one cycle, cosine one cycle,
% removes mean and inear trend

if (strcmpi(modalityType, 'fmri'))
    DETRENDNUMBER = 3;
else
    DETRENDNUMBER = 0;
end

%% Smoothing Defaults
% If you want to smooth time courses - Replace smooth para by yes(lower
DEFAULT_TR_SPECTRAL_GROUP_COMPARE = EXPERIMENTAL_TR;
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
a=s.index('LAGS = {'); b=s.index('    x = x - x.mean(1, keepdims=True)\n    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))\n    best')
s=s[:a]+'''# reading: (largest shift, detrending of the time courses, 0.15 Hz low-pass). "fnc" is 3 s in 25 steps. "no shift" is a
# variant only (O6), and is not counted among the readings.
LAGS = {"3 s": ("fnc", True, False), "1 TR": (1, True, False), "2 TR": (2, True, False),
        "3 s, low-pass": ("fnc", True, True), "3 s, not detrended": ("fnc", False, False), "no shift": (0, True, False)}
MAIN_LAG = "3 s"


def detrend(tc):
    """GIFT's detrending of fMRI time courses (DETRENDNUMBER = 3 in icatb_defaults.m). Removes the mean, a line, and
    sine and cosine of one and two cycles. tc is sessions x time x components."""
    n = tc.shape[1]
    t = np.arange(n)
    w = 2 * np.pi * t / n
    B = np.column_stack([np.ones(n), t, np.sin(w), np.cos(w), np.sin(2 * w), np.cos(2 * w)])
    return tc - np.einsum("tu,suc->stc", B @ np.linalg.pinv(B), tc)


def fc(tc, lag):
    """Correlation at the shift that maximises its absolute value, sign kept. tc is sessions x time x components, lag a
    key of LAGS.

    The largest shift "fnc" is the lag code GIFT took from the FNC toolbox (icatb_compute_fnc_corr.m) with its
    defaults: time courses interpolated by floor(TR / 3 s x 25) = 20, shifts of up to 25 steps (3.1 s), correlation
    normalised by the full length. The low-pass is that code's default too (Butterworth, order 5, both ways)."""
    from scipy.signal import butter, filtfilt, resample_poly
    reach, drift, low = LAGS[lag]
    x = detrend(tc) if drift else tc - tc.mean(1, keepdims=True)
    if low:
        x = filtfilt(*butter(5, 0.15 * 2 * TR), x, axis=1)
    if reach == "fnc":
        x, reach = resample_poly(x, 20, 1, axis=1), 25
'''+s[b:]
s=s.replace('''    x = tc - tc.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    r = np.einsum("stm''','''    x = detrend(tc) if drift else tc - tc.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    r = np.einsum("stm''').replace('def motion_flags(tc, motion, reading="absolute"):','def motion_flags(tc, motion, reading="absolute", drift=True):').replace('''parameters (M9; O9 a absolute, b signed)."""''','''parameters (M9; O9 a absolute, b signed). The time courses are detrended as GIFT does, unless drift is False."""''')
s=s.replace('self.fc[norm, lag, s] = fc(r["tc"], LAGS[lag])','self.fc[norm, lag, s] = fc(r["tc"], lag)')
s=s.replace('''                for o in ("absolute", "signed"):
                    self.flags[norm, o, s] = motion_flags(r["tc"], self.motion, o)''','''                for o in ("absolute", "signed"):
                    for drift in (True, False):
                        self.flags[norm, o, s, drift] = motion_flags(r["tc"], self.motion, o, drift)''')
s=s.replace('def clean(self, i, j, norm="t1", how="anatomy", seed=None, motion="absolute"):','def clean(self, i, j, norm="t1", how="anatomy", seed=None, motion="absolute", lag=MAIN_LAG):').replace('self.flags[norm, motion, seed]\n','self.flags[norm, motion, seed, LAGS[lag][1]]\n').replace('st.clean(i, j, norm, how, seed, mo)','st.clean(i, j, norm, how, seed, mo, lag)')
s=s.replace('''- Lag (O6 a). The FNC''','''- Detrending. GIFT detrends fMRI time courses when it reads them (DETRENDNUMBER 3). The paper does not say, but
  its share of data kept by the motion rule (85.8%) is only near ours with it. Assumption.
- Lag (O6 a). The FNC''')
open(p,'w').write(s)
E
grep -n "def readings" -A12 entries/bezmaternykh-2021/rsn.py; $TMPDIR/v/bin/python $TMPDIR/g.py $TMPDIR; date -u
```

```
790:    def readings(self, main_only=False):
791-        """Every combination of the readings of O2, O5, O6, plus the other seeds under the main reading."""
792-        for norm in NORMS:
793-            for how in MATCHES:
794-                for lag in LAGS:
795-                    yield norm, how, lag, self.seeds[0]
796-        for norm in NORMS:
797-            for s in self.seeds[1:]:
798-                yield norm, "anatomy", MAIN_LAG, s
799-
800-
801-def between(st, i, j, scales=("r", "z"), exclude=()):
802-    """Study 1. HC against DEP for the pair i-j under every reading (O2, O5 to O9), all cases and after M9."""
study 1 28.917619466781616
study 2 19.898740768432617

S1 1 9
norm  found     HC   DEP      t     p  kept_HC  kept_DEP  t_clean  p_clean
  t1   True -0.069 0.048 -1.430 0.157       19        47   -0.615    0.541
 epi   True  0.116 0.218 -1.312 0.194       20        47   -1.197    0.236
[... 62 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/6c4c4cab577cd7256bb76eaaa183ddef/dataviz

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
python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]+nb['cells'][-2:]: print('---',c['cell_type'],c['metadata']); print(''.join(c['source'])[:2500])
E
cat entries/fouke-2025/README.md | head -60; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties'].get('findings'))[:1800]); print(json.dumps(s['properties']['outcomes'])[:2500]); print(s['required'],list(s['properties']))
E
```

```
--- markdown {}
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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/6c4c4cab577cd7256bb76eaaa183ddef/dataviz/references/palette.md | head -40
cat > $TMPDIR/v.py <<'E'
import json,urllib.request
for d in ("ds003007","ds002748"):
    q='query { dataset(id: "%s") { latestSnapshot { tag } snapshots { tag created } } }'%d
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"}); print(d,json.load(urllib.request.urlopen(r)))
E
python3 $TMPDIR/v.py; grep -n "drop\|TARGETS\|LOWEST" entries/bezmaternykh-2021/rsn.py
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
a=s.index("    `found` is an assumption, as the paper has no rule, fixed"); b=s.index('correlation of at least LOWEST or, without a template')
s=s[:a]+'''    `found` marks the quality of the match and decides nothing: O5 takes the best match whatever its size. It asks for a template
    '''+s[b:]
s=s.replace("LOWEST = 0.31        # the lowest template correlation the paper names a component by (Table 5, IC12)","LOWEST = 0.31        # the best template correlation of the paper's weakest named component (Table 5, IC12)")
s=s.replace("def readings(self, main_only=False):","def readings(self):")
s+='''

# ------------------------------------------------------------------ all pairs, scores, and outcomes under readings

def comps(st, norm, how, seed=None):
    """Component indices for the claims over all pairs. "signed" and "absolute" are the tissue rule (O4 a, b), "matched"
    the components matched to those the paper accepted (M6). IC14 of study 1 has no counterpart to drop by eye."""
    seed = st.seeds[0] if seed is None else seed
    if how == "matched":
        return st.match[norm, "anatomy", seed].component.values
    return np.flatnonzero(accepted(st.tissue[norm, seed], how))


def allpairs(st, norm="t1", how="signed", lag=MAIN_LAG, seed=None, scale="r", var="Student", motion="absolute", groups=None):
    """Test every pair of the chosen components. Study 1 gives p for all cases and after M9; study 2 the paired test
    in `groups`. Table with component indices a, b, the statistic (HC minus DEP, or first minus second), and p."""
    seed = st.seeds[0] if seed is None else seed
    c = comps(st, norm, how, seed)
    F = st.fc[norm, lag, seed]
    F = np.arctanh(np.where(np.abs(F) < 1, F, 0)) if scale == "z" else F
    rows = []
    if st.number == 1:
        hc = (st.table.group == "control").values
        flag = st.flags[norm, motion, seed, LAGS[lag][1]]
    else:
        who = st.table.group.isin(groups).values
        pre, post = (st.table.session == "ses-pre").values & who, (st.table.session == "ses-post").values & who
    for x in range(len(c)):
        for y in range(x + 1, len(c)):
            v = F[:, c[x], c[y]]
            if st.number == 1:
                k = ~(flag[:, c[x]] | flag[:, c[y]])
                t, p = ttest(v[hc], v[~hc], var == "Student")
                t2, p2 = ttest(v[hc & k], v[~hc & k], var == "Student")
                rows.append((c[x], c[y], t, p, t2, p2, k.mean()))
            else:
                t, p = paired(v[pre], v[post])
                rows.append((c[x], c[y], t, p, v[pre].mean(), v[post].mean()))
    return pd.DataFrame(rows, columns=["a", "b", "t", "p", "t_clean", "p_clean", "kept"] if st.number == 1 else
                        ["a", "b", "t", "p", "pre", "post"])


SCORE = {"ZSRDS": "Zung_SDS", "BDI": "BDI", "MADRS": "MADRS"}


def scores(st, i, j, scale, groups, kind=None, fisher=False, clean=False, **reading):
    """The two variables of a score correlation. Study 1, FC and the baseline score. Study 2, baseline FC or its change
    (kind "baseline" or "change") and the change in score, both second minus first (O10)."""
    v, _ = st.pair(i, j, scale="z" if fisher else "r", **reading)
    T = st.table
    who = T.group.isin(groups).values
    if st.number == 1:
        if clean:
            who = who & st.clean(i, j, **{k: x for k, x in reading.items()})
        return v[who], T[SCORE[scale]].values[who].astype(float)
    pre, post = (T.session == "ses-pre").values & who, (T.session == "ses-post").values & who
    d = (T[SCORE[scale] + "_ses-post"] - T[SCORE[scale] + "_ses-pre"]).values[pre].astype(float)
    return (v[pre] if kind == "baseline" else v[post] - v[pre]), d


def correlations(st, items, groups, clean=(False,), exact=False):
    """Spearman correlations of items (pair, scale, kind) under every reading (O2, O5 to O7; O10 a)."""
    rows = []
    for norm, how, lag, seed in st.readings():
        for cl in clean:
            for (i, j), scale, kind in items:
                for sc in ("r", "z"):                       # a baseline is the same rank under both
                    x, y = scores(st, i, j, scale, groups, kind, sc == "z", cl, norm=norm, how=how, lag=lag, seed=seed)
                    r, p, n, pe = spearman(x, y, exact and sc == "r")
                    rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=sc, clean=cl, pair=f"{i}-{j}",
                                     score=scale, kind=kind, r=r, p=p, n=n, p_exact=pe))
    return pd.DataFrame(rows)


R, P, N = "reproduced", "partially reproduced", "not reproduced"


def tally(df, by, rule):
    """Outcome of `rule` for each reading. Prints it for the main reading, each normalisation, the seeds, and counts it."""
    lab = df.groupby(by, sort=False).apply(rule, include_groups=False).rename("outcome").reset_index()
    core = lab[(lab.seed == 0) & (lab.lag != "no shift")]
    q = main(lab)
    if "clean" in q:
        q = q[~q.clean]
    out = dict(zip(q.norm, q.outcome))
    print("Outcome under the main reading (anatomical route):", out["t1"])
    print("Outcome with the direct functional route, all else equal:", out["epi"])
    print(f"Outcomes over the {len(core)} readings:", core.outcome.value_counts().to_dict())
    print("  anatomical route:", core[core.norm == "t1"].outcome.value_counts().to_dict(),
          "; direct route:", core[core.norm == "epi"].outcome.value_counts().to_dict())
    s = lab[(lab.norm == "t1") & (lab["match"] == "anatomy") & (lab.lag == MAIN_LAG)]
    for col, first in (("scale", "r"), ("var", "Student"), ("motion", "absolute"), ("clean", False)):
        if col in s:
            s = s[s[col] == first]
    print("Main reading under the five seeds:", s.outcome.tolist())
    return lab


BY = ["norm", "match", "lag", "seed", "scale"]


def show_between(st, i, j, paper, rule):
    """A study 1 pair claim. paper is (HC mean, tolerance, DEP mean, tolerance)."""
    m = st.match["t1", "anatomy", st.seeds[0]].loc[[i, j]]
    e = st.match["epi", "anatomy", st.seeds[0]].loc[[i, j]]
    print(f"Matches of IC{i} and IC{j}: anatomical route", _q(m), "; direct route", _q(e))
    d = between(st, i, j)
    print(f"Paper: HC {paper[0]} +/- {paper[1]}, DEP {paper[2]} +/- {paper[3]} (tolerances)")
    cols = ["norm", "HC", "DEP", "t", "p", "t_clean", "p_clean", "kept_HC", "kept_DEP"]
    print(main(d)[cols].round(4).to_string(index=False))
    ns = d[(d.lag == "no shift") & (d.norm == "t1") & (d["match"] == "anatomy") & (d.scale == "r") & (d["var"] == "Student")
           & (d.motion == "absolute")]
    print("Variant without a shift, anatomical route:", ns[["HC", "DEP", "t", "p", "p_clean"]].round(3).to_dict("records")[0])
    s = d[(d.norm == "t1") & (d["match"] == "anatomy") & (d.lag == MAIN_LAG) & (d.scale == "r") & (d["var"] == "Student") & (d.motion == "absolute")]
    print(f"Range over five seeds: HC {s.HC.min():.4f} to {s.HC.max():.4f}, DEP {s.DEP.min():.4f} to {s.DEP.max():.4f}, p {s.p.min():.4f} to {s.p.max():.4f}")
    c = d[(d.seed == 0) & (d.lag != "no shift")]
    print(f"Range over readings: t {c.t.min():.2f} to {c.t.max():.2f}, p {c.p.min():.4f} to {c.p.max():.4f}")
    # the raw-coefficient means are the ones the paper prints; the tests follow each reading
    raw = d[d.scale == "r"].set_index(["norm", "match", "lag", "seed", "var", "motion"])[["HC", "DEP"]]
    d = d.drop(columns=["HC", "DEP"]).merge(raw.reset_index(), on=["norm", "match", "lag", "seed", "var", "motion"])
    d["means_ok"] = (d.HC - paper[0]).abs().le(paper[1]) & (d.DEP - paper[2]).abs().le(paper[3])
    print("Both means within tolerance, main readings:", dict(zip(main(d).norm, main(d).means_ok)))
    tally(d, BY + ["var", "motion"], lambda g: rule(g.iloc[0]))
    return d


def _q(m):
    return ", ".join(f"component {r.component + 1} (template r {r.template_r:.2f}, paper {r.printed_r}, region r {r.region_r:.2f}"
                     f"{'' if r.found else ', a poor match'})" for r in m.itertuples())


def show_change(st, i, j, groups, paper, rule):
    """A study 2 pair claim. paper is (first mean, tolerance, second mean, tolerance)."""
    m = st.match["t1", "anatomy", st.seeds[0]].loc[[i, j]]
    e = st.match["epi", "anatomy", st.seeds[0]].loc[[i, j]]
    print(f"Matches of IC{i} and IC{j}: anatomical route", _q(m), "; direct route", _q(e))
    d = change(st, i, j, groups)
    print(f"Paper: first {paper[0]} +/- {paper[1]}, second {paper[2]} +/- {paper[3]} (tolerances)")
    print(main(d)[["norm", "n", "pre", "post", "t", "p"]].round(4).to_string(index=False))
    v, _ = st.pair(i, j)
    who = st.table.group.isin(groups).values
    diff = v[who & (st.table.session == "ses-post").values] - v[who & (st.table.session == "ses-pre").values]
    print(f"Patients whose FC rises: {(diff > 0).sum()} of {len(diff)}; median change {np.median(diff):.3f}")
    ns = d[(d.lag == "no shift") & (d.norm == "t1") & (d["match"] == "anatomy") & (d.scale == "r")]
    print("Variant without a shift, anatomical route:", ns[["pre", "post", "t", "p"]].round(3).to_dict("records")[0])
    s = d[(d.norm == "t1") & (d["match"] == "anatomy") & (d.lag == MAIN_LAG) & (d.scale == "r")]
    print(f"Range over five seeds: first {s.pre.min():.4f} to {s.pre.max():.4f}, second {s.post.min():.4f} to {s.post.max():.4f}, p {s.p.min():.4f} to {s.p.max():.4f}")
    c = d[(d.seed == 0) & (d.lag != "no shift")]
    print(f"Range over readings: t {c.t.min():.2f} to {c.t.max():.2f}, p {c.p.min():.4f} to {c.p.max():.4f}")
    raw = d[d.scale == "r"].set_index(BY[:4])[["pre", "post"]]
    d = d.drop(columns=["pre", "post"]).merge(raw.reset_index(), on=BY[:4])
    d["means_ok"] = (d.pre - paper[0]).abs().le(paper[1]) & (d.post - paper[2]).abs().le(paper[3])
    print("Both means within tolerance, main readings:", dict(zip(main(d).norm, main(d).means_ok)))
    tally(d, BY, lambda g: rule(g.iloc[0]))
    return d


def change_rule(sign):
    """Criterion of the study 2 pair claims. sign is +1 where the paper's FC rises, -1 where it falls."""
    def rule(r):
        if r.p < 0.05 and np.sign(r.post - r.pre) == sign:
            return R if r.means_ok else P
        return N
    return rule


def show_correlations(st, items, groups, clean=(False,), exact=False):
    """A claim on several correlations. items is [((i, j), scale, kind, printed r, tolerance)]."""
    d = correlations(st, [i[:3] for i in items], groups, clean, exact)
    want = {(f"{i}-{j}", s, k): (r, tol) for (i, j), s, k, r, tol in items}
    d["paper"] = [want[a, b, c][0] for a, b, c in zip(d.pair, d.score, d.kind)]
    d["hit"] = (np.sign(d.r) == np.sign(d.paper)) & (d.p < 0.05)
    d["close"] = [(abs(r - want[a, b, c][0]) <= want[a, b, c][1] + 1e-9) for a, b, c, r in zip(d.pair, d.score, d.kind, d.r)]
    m = main(d)
    print(m[["norm", "clean", "pair", "score", "kind", "n", "paper", "r", "p"] + (["p_exact"] if exact else []) + ["hit", "close"]]
          .round(4).to_string(index=False))
    s = d[(d.norm == "t1") & (d["match"] == "anatomy") & (d.lag == MAIN_LAG) & (d.scale == "r") & ~d.clean]
    print("Range of r over five seeds, main reading:", s.groupby(["pair", "score", "kind"], sort=False).r.agg(["min", "max"]).round(3).to_dict("index"))
    c = d[(d.seed == 0) & (d.lag != "no shift")]
    print("Range of r over readings:", c.groupby(["pair", "score", "kind"], sort=False).r.agg(["min", "max"]).round(2).to_dict("index"))
    return d


def corr_rule(g):
    """Criterion of the study 2 correlation claims."""
    return R if (g.hit & g.close).all() else P if g.hit.any() else N


def absent_rule(g):
    """Criterion of a claim of absence."""
    return N if (g.p < 0.05).any() else R


def head_match(files_a, path_a, files_b, path_b, cache={}):
    """How alike two skull-stripped anatomical images are after rigid registration, as the correlation of their
    fine detail (image minus its 8 mm blur) inside both brains. High only for one and the same head."""
    import ants

    def load(files, path):
        if files[path]["id"] not in cache:
            i = nifti(files[path]["url"])
            d = np.nan_to_num(np.squeeze(np.asarray(i.dataobj, np.float32)))
            cache[files[path]["id"]] = ndi.zoom(ndi.gaussian_filter(d, 1), (0.4335, 0.4335, 0.5), order=1)
        return cache[files[path]["id"]]
    a, b = load(files_a, path_a), load(files_b, path_b)
    aff = np.diag([-2, 2, 2, 1.0])
    w = ants.registration(_ants(a, aff), _ants(b, aff), type_of_transform="Rigid", random_seed=1)["warpedmovout"].numpy()
    m = ndi.binary_erosion((a > 0) & (w > 0), iterations=2)
    fine = lambda x: (x - ndi.gaussian_filter(x, 4))[m]
    return float(np.corrcoef(fine(a), fine(w))[0, 1])
'''
open(p,'w').write(s)
E
$TMPDIR/v/bin/python -c "
import sys;sys.path.insert(0,'entries/bezmaternykh-2021');import rsn"
```

```
(Bash completed with no output)
```

**Agent**

Both pinned snapshots are the newest published ones. Now I'm building the notebook. I'll develop it against the cached preprocessing and then do one real run from the archive.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/b; cat > $TMPDIR/b/build.py <<'E'
import nbformat as nbf, yaml, json, os, sys, textwrap
C={c['id']:c for c in yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']}
D=os.path.dirname(os.path.abspath(__file__))
RES=json.load(open(D+'/results.json')) if os.path.exists(D+'/results.json') else {}
TXT={k:open(f'{D}/{k}.md').read() if os.path.exists(f'{D}/{k}.md') else k for k in ('header','data','summary')}
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(textwrap.dedent(s).strip('\n')); 
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(cid,src,extra=''):
    c=C[cid]; q=c.get('quote'); loc=c['source']
    md(f"### {cid}\n\n{c['statement']}\n\n"+(f"> {q}\n\n({loc})" if q else f"{c['inferred']} ({loc})")+(f"\n\n{extra}" if extra else ''))
    code(src,f'claim:{cid}')
    md(f"**Result: {RES[cid]}" if cid in RES else f"**Result: PENDING.**")
md(TXT['header'])
code('''
import json
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import rsn
from rsn import N, P, R

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
started = time.time()

files1 = rsn.snapshot("ds002748", "1.0.5")      # study 1
files2 = rsn.snapshot("ds003007", "1.0.1")      # study 2
tsv = lambda files: pd.read_csv(files["participants.tsv"]["url"], sep="\\t")
people1, people2 = tsv(files1), tsv(files2)
sidecar1, sidecar2 = (json.loads(rsn.fetch(f["task-rest_bold.json"]["url"])) for f in (files1, files2))
runs, ids, anatomy = rsn.runs(files1, files2)
template = rsn.templates()
print(f"{len(files1)} and {len(files2)} files listed; {len(runs[1])} and {len(runs[2])} functional runs, "
      f"{len({ids[p] for s in (1, 2) for _, _, p in runs[s]})} different files")
''')
md('''Preprocessing (M2, O2). Each run is streamed, its first five volumes dropped, then realigned, slice timed,
normalised by both routes, smoothed and reduced to 45 principal components. A run that is in both datasets is done once.
This is the long step.''')
code('''
done = rsn.preprocess(files1, files2, template, np.array(sidecar1["SliceTiming"]))
print(f"{len(done)} runs preprocessed, {(time.time() - started) / 60:.1f} min since the start")
''')
md("## Data check")
code('''
print("Study 1:", people1.group.value_counts().to_dict(), "| study 2:", people2.group.value_counts().to_dict())
print("Sessions of study 2:", pd.Series([e for _, e, _ in runs[2]]).value_counts().to_dict())
print("Sidecars equal:", sidecar1 == sidecar2, "| TR", sidecar1["RepetitionTime"], "s | slice times", sidecar1["SliceTiming"][:3], "...", sidecar1["SliceTiming"][-1])
def table1(t, zung, bdi, madrs):
    f = lambda x: f"{x.mean():.1f} +/- {x.std():.1f} (n {x.notna().sum()})"
    return dict(M=(t.gender.str.lower() == "m").sum(), F=(t.gender.str.lower() == "f").sum(), age=f(t.age), IQ=f(t.IQ_Raven), MADRS=f(t[madrs]), BDI=f(t[bdi]), ZSRDS=f(t[zung]))
rows = {"HC": table1(people1[people1.group == "control"], "Zung_SDS", "BDI", "MADRS"),
        "DEP-51": table1(people1[people1.group == "depr"], "Zung_SDS", "BDI", "MADRS")}
for name, groups in (("NT", ["depr_no_treatment"]), ("TR", ["depr_cbt", "depr_nfb"]), ("CBT", ["depr_cbt"]), ("NFB", ["depr_nfb"])):
    rows[name] = table1(people2[people2.group.isin(groups)], "Zung_SDS_ses-pre", "BDI_ses-pre", "MADRS_ses-pre")
print("\\nTable 1 from participants.tsv:")
print(pd.DataFrame(rows).T.to_string())
print("\\nDiagnoses, study 1 patients:", people1[people1.group == "depr"]["ICD-10"].fillna("n/a").value_counts().to_dict())

every = {s: [done[ids[p]] for _, _, p in runs[s]] for s in (1, 2)}
def spread(x):
    q = np.percentile(x, [0, 50, 100])
    return f"{q[0]:.3g} / {q[1]:.3g} / {q[2]:.3g}"
print("\\nEvery run, minimum / median / maximum")
for s in (1, 2):
    e = every[s]
    print(f"Study {s}: volumes kept", {x['n'] for x in e}, "| mean signal", spread([x["raw_mean"].mean() for x in e]),
          "| anatomical image zero in", spread([x["qc"]["t1_stripped"] for x in e]), "of voxels")
    print("  r with template: anatomical image", spread([x["qc"]["t1_template_r"] for x in e]), "| functional, anatomical route",
          spread([x["qc"]["t1_epi_template_r"] for x in e]), "| functional, direct route", spread([x["qc"]["epi_epi_template_r"] for x in e]))
    print("  variance in the 45 components kept", spread([x["data"]["t1"]["kept"] for x in e]))
worst = sorted((round(x["qc"]["t1_template_r"], 2), x["key"].split("/")[-1][:20]) for x in done.values())[:5]
print("Weakest anatomical fits:", worst)
''','sanity')
code('''
degrees = np.array([1, 1, 1, 180 / np.pi, 180 / np.pi, 180 / np.pi])
print("Head motion against the limits of 2 mm and 2 degrees (O1)")
for s in (1, 2):
    m = np.stack([x["motion"] for x in every[s]]) * degrees
    away, span = np.abs(m).max(1), np.ptp(m, axis=1)
    print(f"Study {s}: median range per axis (mm, mm, mm, deg, deg, deg)", np.median(span, 0).round(2))
    print("  displacement from the first volume above a limit:", [runs[s][i][:2] for i in np.flatnonzero((away > 2).any(1))],
          "| range above a limit:", [(runs[s][i][:2], span[i].max().round(2)) for i in np.flatnonzero((span > 2).any(1))])

# The same recording twice within a dataset? Correlate the runs' global signals.
for s in (1, 2):
    g = np.stack([x["raw_mean"] for x in every[s]])
    c = np.corrcoef(g - rsn.detrend(g[..., None] * 0)[..., 0])
    np.fill_diagonal(c, 0)
    same = len({ids[p] for _, _, p in runs[s]})
    print(f"Study {s}: {same} different files among {len(g)} runs; largest correlation of two runs' global signal {c.max():.3f}")
''','sanity')
md(TXT['data'])
md("### Problems found in the data")
code('''
import io, zlib as _z
study1 = {ids[p]: s for s, _, p in runs[1]}
same = {s: study1[ids[p]] for s, e, p in runs[2] if e == "ses-pre" and ids[p] in study1}
print(len(same), "first-session runs of ds003007 are byte-identical (same MD5) to a run of ds002748, under another subject number:")
print(", ".join(f"{a}={b}" for a, b in sorted(same.items())))
print("READMEs naming the other dataset:", ["ds003007" in rsn.fetch(files1["README"]["url"]).decode(), "ds002748" in rsn.fetch(files2["README"]["url"]).decode()])
''','finding-same-recordings')
code('''
score = ["Zung_SDS", "BDI", "MC-SDS", "TAS-26", "ECR-avoid", "ECR-anx", "RRS-sum", "RRS-brooding", "Edinburgh"]
a = people1.set_index("participant_id").loc["sub-51"]
b = people2.set_index("participant_id").loc["sub-28"]
print("ds002748 sub-51:", [a[c] for c in score], "age", a.age)
print("ds003007 sub-28:", [b[c if c in b else c + "_ses-pre"] for c in score], "age", b.age)
t1 = lambda s, e: f"{s}/{e}/anat/{s}_{e}_T1w.nii.gz"
print("Fine-detail correlation of the anatomical images after rigid registration")
within = {s: rsn.head_match(files2, t1(s, "ses-pre"), files2, t1(s, "ses-post")) for s in people2.participant_id[15:]}
print("  one person, first against second session:", {k: round(v, 2) for k, v in within.items()})
mine = {e: rsn.head_match(files1, "sub-51/anat/sub-51_T1w.nii.gz", files2, t1("sub-28", e)) for e in ("ses-pre", "ses-post")}
print("  ds002748 sub-51 against ds003007 sub-28:", {k: round(v, 2) for k, v in mine.items()})
other = {s: rsn.head_match(files1, "sub-51/anat/sub-51_T1w.nii.gz", files2, t1(s, "ses-pre")) for s in people2.participant_id[15:] if s != "sub-28"}
print("  ds002748 sub-51 against the other treated patients:", {k: round(v, 2) for k, v in other.items()})
''','finding-sub51-sub28')
code('''
for s1, s2 in (("sub-41", "sub-24"), ("sub-40", "sub-25")):
    x = rsn.nifti(files1[f"{s1}/func/{s1}_task-rest_bold.nii.gz"]["url"])
    y = rsn.nifti(files2[f"{s2}/ses-pre/func/{s2}_ses-pre_task-rest_bold.nii.gz"]["url"])
    same_voxels = bool((np.asarray(x.dataobj[..., ::20]) == np.asarray(y.dataobj[..., ::20])).all())
    centre = np.array([55.5, 55.5, 12, 1])
    turn = np.degrees(np.arccos(np.clip((np.trace(np.linalg.inv(x.affine[:3, :3]) @ y.affine[:3, :3]) - 1) / 2, -1, 1)))
    print(f"ds002748 {s1} and ds003007 {s2} first session: voxels equal {same_voxels}; image centre moved by",
          ((y.affine - x.affine) @ centre)[:3].round(1), f"mm; rotated by {turn:.1f} degrees")
''','finding-headers-differ')
code('''
print("Second-session anatomical images missing for:", [s for s, e, p in runs[2] if e == "ses-post" and p.replace("/func/", "/anat/").replace("_task-rest_bold", "_T1w") not in files2])
''','finding-no-second-t1')
code('''
q = people2.set_index("participant_id")
for name, groups, printed in (("NFB", ["depr_nfb"], "4 to 6"), ("CBT", ["depr_cbt"], "5"), ("TR", ["depr_cbt", "depr_nfb"], "10 to 11"), ("NT", ["depr_no_treatment"], "14")):
    t = q[q.group.isin(groups)]
    print(name, "patients with both scores:", {k: int((t[v + "_ses-pre"].notna() & t[v + "_ses-post"].notna()).sum()) for k, v in rsn.SCORE.items()}, "| paper N =", printed)
print(q[q.group != "depr_no_treatment"][["group", "MADRS_ses-pre", "MADRS_ses-post"]].to_string())
''','finding-madrs-missing')
code('''
print("Fraction of exactly zero voxels in the anatomical images:", spread([x["qc"]["t1_stripped"] for x in done.values()]))
print("Words on skull stripping or defacing in the READMEs:", [w for f in (files1, files2) for w in ("strip", "defac", "brain-extract", "BET") if w in rsn.fetch(f["README"]["url"]).decode()])
print("Scan length:", 100 * sidecar1["RepetitionTime"], "s for 100 volumes; the paper says 6 minutes (360 s)")
''','finding-stripped-and-length')
md('''## Group ICA and the paper's components

One ICA per study and per normalisation route (O2), repeated under five seeds. All claims of a study rest on these
decompositions, so their seed is that of the study's component claim, and those of the claims that use them are not used.''')
code('''
ica = {}
for study, claim, n in ((1, "s1-components", 20), (2, "s2-components", 17)):
    seed = zlib.crc32(f"bezmaternykh-2021/{claim}".encode())
    for route in rsn.NORMS:
        ica[study, route] = rsn.group_ica(every[study], route, n, [seed + k for k in (0, 1000, 2000, 3000, 4000)])
people = {1: people1, 2: people2}
S = {}
for study in (1, 2):
    t = pd.DataFrame(runs[study], columns=["participant_id", "session", "path"]).merge(people[study], on="participant_id", validate="m:1")
    S[study] = rsn.Study(study, {r: ica[study, r] for r in rsn.NORMS}, every[study], t, template)
s1, s2 = S[1], S[2]
for study in (1, 2):
    for route in rsn.NORMS:
        out, mask = ica[study, route]
        first = out[S[study].seeds[0]]["map"]
        agree = [np.abs(np.corrcoef(first, out[s]["map"])[:len(first), len(first):]).max(1).min() for s in S[study].seeds]
        print(f"study {study}, {route}: weakest match of a component's map between the claim's seed and each seed", np.round(agree, 3),
              "| lowest stability index", [round(float(out[s]["iq"].min()), 2) for s in S[study].seeds])
print(f"{(time.time() - started) / 60:.1f} min since the start")
''')
md('''Matching to the paper's component numbers (M6, O5). Component numbers are ours, from 1. `found` marks a match of
fair quality (template correlation of at least 0.31, or the described region among the component's three strongest) and does
not decide any outcome.''')
code('''
for study in (1, 2):
    for route in rsn.NORMS:
        m = S[study].match[route, "anatomy", S[study].seeds[0]].copy()
        o = S[study].match[route, "template", S[study].seeds[0]]
        m["component"] += 1
        m["by template alone"] = o.component + 1
        print(f"\\nStudy {study}, {'through the anatomical image' if route == 't1' else 'functional image directly'}; mean template correlation {m.template_r.mean():.3f} (paper {m.printed_r.mean():.3f})")
        print(m.round(2).to_string())
''')
code('''
def montage(study, route="t1"):
    st, (out, mask) = S[study], ica[study, route]
    m = st.match[route, "anatomy", st.seeds[0]]
    maps = out[st.seeds[0]]["map"]
    fig, axes = plt.subplots(2, 7, figsize=(13, 4.4))
    shown = []
    for ax, (ic, r) in zip(axes.flat, m.iterrows()):
        v = np.zeros(template["brain"].sum())
        v[mask] = maps[r.component]
        vol = np.zeros(template["shape"])
        vol[template["brain"]] = v
        k = int((vol > 2).sum((0, 1)).argmax())
        z = int(template["affine"][2, 2] * k + template["affine"][2, 3])
        ax.imshow(template["t1"][:, :, k].T, cmap="gray", origin="lower")
        ax.imshow(np.ma.masked_less(vol[:, :, k].T, 1), cmap="Blues_r", vmin=0, vmax=5, origin="lower")
        ax.set_title(f"IC{ic}, z = {z}\\n{r.template}" if r.template != "none" else f"IC{ic}, z = {z}\\nno template", fontsize=7)
        shown.append(vol.max())
    for ax in axes.flat:
        ax.axis("off")
    fig.suptitle(f"Study {study}. Components matched to the paper's (group mean z above 1; axial slice with most of the component; left of image = {'left' if template['affine'][0, 0] > 0 else 'right'})", fontsize=9)
    plt.tight_layout()
    plt.show()
    print(f"study {study}: map maxima {min(shown):.1f} to {max(shown):.1f}; colour runs from 1 to 5, values above 5 share the last colour")
montage(1)
montage(2)
''')
md('''Detrending. The paper states what its motion rule kept, 85.8% of data units (Methods 2.3, paragraph 5). That number
shows how its time courses were treated.''')
code('''
rows = []
for route in rsn.NORMS:
    tc = ica[1, route][0][s1.seeds[0]]["tc"]
    c = rsn.comps(s1, route, "signed")
    i, j = np.triu_indices(len(c), 1)
    for drift in (True, False):
        for name, motion in (("own motion", s1.motion), ("another person's motion", np.roll(s1.motion, 7, axis=0))):
            for sign in ("absolute", "signed"):
                f = rsn.motion_flags(tc, motion, sign, drift)[:, c]
                rows.append((route, "GIFT default" if drift else "none", name, sign, 100 * (~(f[:, i] | f[:, j])).mean()))
print("Per cent of data units (participant and pair) kept by the motion rule; the paper kept 85.8")
print(pd.DataFrame(rows, columns=["route", "detrending", "motion of", "correlation", "kept"]).pivot_table(index=["route", "detrending"], columns=["motion of", "correlation"], values="kept").round(1).to_string())
''')
md("## Study 1")
claim('s1-components','''
def components(study, printed, tolerance):
    st = S[study]
    good = []
    for route in rsn.NORMS:
        est = np.array([x[f"mdl_{route}"] for x in every[study]])
        t = st.tissue[route, st.seeds[0]]
        k = {h: len(rsn.comps(st, route, h)) for h in ("signed", "absolute")}
        print(f"{route}: minimal description length, mean {est.mean():.2f}, median {np.median(est):.0f}, range {est.min()} to {est.max()} over {len(est)} runs (paper {printed[0]})")
        print(f"   accepted components: {k} (paper {printed[1]}); pairs {k['signed'] * (k['signed'] - 1) // 2}; over five seeds", [len(rsn.comps(st, route, "signed", s)) for s in st.seeds])
        for h in k:
            ok = abs(est.mean() - printed[0]) <= tolerance[0], abs(k[h] - printed[1]) <= tolerance[1]
            good.append(ok)
            print(f"   {route}, {h} rule: estimate within tolerance {ok[0]}, count within tolerance {ok[1]}")
        r = pd.DataFrame(t, columns=["GM", "WM", "CSF"], index=range(1, len(t) + 1)).round(2)
        r["accepted"] = rsn.accepted(t)
        print(r.T.to_string())
    print("Outcome:", R if any(all(g) for g in good) else P if any(any(g) for g in good) else N)
    m = st.match["t1", "anatomy", st.seeds[0]]
    print("Matched components that the tissue rule accepts, anatomical route:", [int(i) for i in m.index if m.component[i] in rsn.comps(st, "t1", "signed")])
    print("Counterparts of fair quality:", int(m.found.sum()), "of", len(m), "; direct route", int(st.match["epi", "anatomy", st.seeds[0]].found.sum()))
components(1, (20, 11), (2, 1.1))
''')
claim('s1-seven-pairs-five-after-motion','''
rows = []
for route in rsn.NORMS:
    for how in ("signed", "absolute", "matched"):
        for lag in rsn.LAGS:
            for scale in ("r", "z"):
                for var in ("Student", "Welch"):
                    for mo in ("absolute", "signed"):
                        q = rsn.allpairs(s1, route, how, lag, None, scale, var, mo)
                        hit = q.p < 0.05
                        rows.append(dict(route=route, components=how, lag=lag, scale=scale, var=var, motion=mo, pairs=len(q), significant=int(hit.sum()),
                                         by_chance=0.05 * len(q), still=int((hit & (q.p_clean < 0.05)).sum()), kept=100 * q.kept.mean()))
counts = pd.DataFrame(rows)
first = counts[(counts.lag == rsn.MAIN_LAG) & (counts.scale == "r") & (counts["var"] == "Student") & (counts.motion == "absolute")]
print(first.round(1).to_string(index=False))
c = counts[(counts.components != "matched") & (counts.lag != "no shift")]
a, b = c.significant.between(6.3, 7.7), c.still.between(4.5, 5.5)
print(f"\\nOver {len(c)} readings: significant pairs {c.significant.min()} to {c.significant.max()}, still significant {c.still.min()} to {c.still.max()}")
print("Readings with both counts within tolerance:", int((a & b).sum()), "; with one:", int((a ^ b).sum()))
print(c[a | b][["route", "components", "lag", "scale", "var", "motion", "pairs", "significant", "still"]].to_string(index=False))
print("Outcome:", R if (a & b).any() else P if (a | b).any() else N)
seeds = [rsn.allpairs(s1, "t1", "signed", seed=s) for s in s1.seeds]
print("Main reading, five seeds: significant", [int((q.p < 0.05).sum()) for q in seeds], "still", [int(((q.p < 0.05) & (q.p_clean < 0.05)).sum()) for q in seeds])
''')
S1P={'s1-dmn-lfr-ic1-ic9':(1,9,-1,0),'s1-within-dmn-ic1-ic16':(1,16,1,0),'s1-dmn-lfr-ic9-ic16':(9,16,-1,0),'s1-dmn-ecn-ic11-ic13':(11,13,-1,0),'s1-visual-audial-ic5-ic8':(5,8,-1,0),'s1-rfr-cerebellum-ic2-ic20':(2,20,-1,1),'s1-dmn-language-ic11-ic17':(11,17,-1,1)}
code('''
def pair_rule(sign, survives=True):
    """Criterion of the study 1 pair claims. sign is that of HC minus DEP; survives, whether p < 0.05 is wanted after M9."""
    def rule(r):
        if not (r.p < 0.05 and np.sign(r.t) == sign):
            return N
        after = r.p_clean < 0.05 and np.sign(r.t_clean) == sign
        return R if r.means_ok and (after if survives else r.p_clean >= 0.05) else P
    return rule
''')
def paper(cid): e=C[cid]['expected']; return (e[0]['value'],e[0]['tolerance'],e[1]['value'],e[1]['tolerance'])
for cid,(i,j,sg,mot) in S1P.items():
    claim(cid,f'_ = rsn.show_between(s1, {i}, {j}, {paper(cid)}, pair_rule({sg:+d}{", survives=False" if mot else ""}))')
claim('s1-visual-language-ic5-ic17',f'''
def rule_5_17(r):
    if not (r.p_clean < 0.05 and r.t_clean > 0):
        return N
    return R if r.p >= 0.05 and r.means_ok else P
_ = rsn.show_between(s1, 5, 17, {paper('s1-visual-language-ic5-ic17')}, rule_5_17)
''')
md('''Exclusions (O1). Reading (b) needs the two excluded patients. One patient exceeds 2 mm by the range over the run; the one
with artifacts cannot be identified. The eight tests without the first are shown as a variant.''')
code('''
rows = []
for i, j in ((1, 9), (1, 16), (2, 20), (5, 8), (5, 17), (9, 16), (11, 13), (11, 17)):
    q = rsn.main(rsn.between(s1, i, j, scales=("r",), exclude=["sub-09"])).iloc[0]
    w = rsn.main(rsn.between(s1, i, j, scales=("r",))).iloc[0]
    rows.append((f"{i}-{j}", w.p, q.p, w.p_clean, q.p_clean))
print(pd.DataFrame(rows, columns=["pair", "p, all 72", "p, without sub-09", "p after M9, all 72", "p after M9, without sub-09"]).round(3).to_string(index=False))

printed = {(1, 9): (-0.09, 0.14), (1, 16): (0.52, 0.35), (2, 20): (0.04, 0.21), (5, 8): (0.15, 0.37), (5, 17): (0.13, -0.02), (9, 16): (-0.12, 0.07), (11, 13): (0.03, 0.23), (11, 17): (0.04, 0.18)}
hc = (s1.table.group == "control").values
fig, ax = plt.subplots(figsize=(7.5, 4))
ends = []
for k, (pair, (h, d)) in enumerate(printed.items()):
    v, _ = s1.pair(*pair)
    for x, mean, colour, name in ((k - 0.12, v[hc], "#257de0", "HC"), (k + 0.12, v[~hc], "#f47230", "DEP")):
        half = 1.96 * mean.std(ddof=1) / np.sqrt(len(mean))
        ends += [mean.mean() - half, mean.mean() + half]
        ax.errorbar(x, mean.mean(), half, color=colour, marker="o", ms=7, lw=2, label=f"{name}, here (95% CI)" if k == 0 else None)
        ax.plot(x + 0.09, h if name == "HC" else d, marker="D", ms=6, mfc="white", mec=colour, ls="", label=f"{name}, paper" if k == 0 else None)
ax.axhline(0, color="#666666", lw=0.8)
ax.set_xticks(range(len(printed)), [f"{i}-{j}" for i, j in printed])
ax.set_xlabel("pair of components (the paper's numbers)")
ax.set_ylabel("mean FC (correlation)")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(fontsize=8, frameon=False, ncol=2)
ax.set_title("Study 1. Mean connectivity by group, main reading", fontsize=10)
plt.show()
print(f"plotted intervals span {min(ends):.2f} to {max(ends):.2f}")
''')
claim('s1-dmn-lfr-most-discriminating','''
rows = []
for route in rsn.NORMS:
    m = s1.match[route, "anatomy", s1.seeds[0]].component
    wanted = [tuple(sorted((m[1], m[9]))), tuple(sorted((m[9], m[16])))]
    names = {c: f"IC{i}" for i, c in m.items()}
    for how in ("signed", "absolute", "matched"):
        c = set(rsn.comps(s1, route, how)) | {m[1], m[9], m[16]}
        for lag in rsn.LAGS:
            for scale in ("r", "z"):
                for var in ("Student", "Welch"):
                    q = []
                    F = s1.fc[route, lag, s1.seeds[0]]
                    F = np.arctanh(F * (1 - np.eye(len(F[0])))) if scale == "z" else F
                    for x in sorted(c):
                        for y in sorted(c):
                            if x < y:
                                q.append((x, y, *rsn.ttest(F[hc, x, y], F[~hc, x, y], var == "Student")))
                    q = pd.DataFrame(q, columns=["a", "b", "t", "p"]).sort_values("p").reset_index(drop=True)
                    rank = {w: int(q.index[(q.a == w[0]) & (q.b == w[1])][0]) + 1 for w in wanted}
                    top = q.iloc[0]
                    ok = min(rank.values()) == 1 and top.t < 0
                    rows.append(dict(route=route, components=how, lag=lag, scale=scale, var=var, pairs=len(q), rank_1_9=rank[wanted[0]], rank_9_16=rank[wanted[1]],
                                     first=f"{names.get(top.a, 'c%d' % (top.a + 1))}-{names.get(top.b, 'c%d' % (top.b + 1))}", first_t=top.t, first_p=top.p, outcome=R if ok else N))
rank = pd.DataFrame(rows)
print("Rank of the two pairs by p among all pairs (names beginning with c are components the paper does not have)")
print(rank[(rank.lag == rsn.MAIN_LAG) & (rank.scale == "r") & (rank["var"] == "Student")].round(4).to_string(index=False))
c = rank[rank.lag != "no shift"]
print(f"Over {len(c)} readings:", c.outcome.value_counts().to_dict(), "; best rank of either pair", int(c[["rank_1_9", "rank_9_16"]].min().min()))
print("Outcome under the main reading:", rank.outcome[0])
''')
Z=[(1,9,.273,.027),(9,16,.296,.03),(1,16,-.129,9),(5,8,.116,9),(11,13,.196,9)]
claim('s1-zsrds-dmn-lfr-combined','''
def rule_zsrds(g):
    a, b = g[g.pair.isin(["1-9", "9-16"])], g[~g.pair.isin(["1-9", "9-16"])]
    if a.hit.all() and a.close.all() and (b.p >= 0.05).all():
        return R
    return P if a.hit.any() else N
# no tolerance is set for the three pairs that the paper finds not significant
items = [((1, 9), "ZSRDS", None, 0.273, 0.027), ((9, 16), "ZSRDS", None, 0.296, 0.03), ((1, 16), "ZSRDS", None, -0.129, np.inf),
         ((5, 8), "ZSRDS", None, 0.116, np.inf), ((11, 13), "ZSRDS", None, 0.196, np.inf)]
both = ["control", "depr"]
d = rsn.show_correlations(s1, items, both, clean=(False, True))
_ = rsn.tally(d, rsn.BY + ["clean"], rule_zsrds)
''','Table 4 gives r = -0.129, 0.116 and 0.196 for the three pairs that are not significant.')
claim('s1-no-correlation-within-groups','''
frames = []
for g in ("depr", "control"):
    print(g)
    q = rsn.show_correlations(s1, items, [g], clean=(False, True))
    frames.append(q.assign(group=g))
d = pd.concat(frames)
_ = rsn.tally(d, rsn.BY + ["clean"], rsn.absent_rule)
m = rsn.main(d)
print("Smallest p per route and group, all cases:", m[~m.clean].groupby(["norm", "group"]).p.min().round(3).to_dict())
print("Variants with the other scales, main reading (r, p, n):")
for g, scales in (("depr", ("BDI", "MADRS")), ("control", ("BDI",))):
    for s in scales:
        print(" ", g, s, {f"{i}-{j}": tuple(np.round(rsn.spearman(*rsn.scores(s1, i, j, s, [g]))[:3], 3)) for (i, j), *_x in items})
''')
md("## Study 2")
claim('s2-components','components(2, (17, 13), (1.7, 1.3))')
G={'nt':'["depr_no_treatment"]','tr':'["depr_cbt", "depr_nfb"]','cbt':'["depr_cbt"]','nfb':'["depr_nfb"]'}
for cid,c in C.items():
    p=cid.split('-')
    if p[0]=='s2' and p[1] in G and len(p)==4 and p[2].startswith('ic'):
        i,j=int(p[2][2:]),int(p[3][2:]); e=paper(cid); sg=1 if e[2]>e[0] else -1
        if cid=='s2-cbt-ic1-ic3':
            claim(cid,f'''
def marginal(r):
    if not r.post > r.pre:
        return N
    return R if r.means_ok and r.p >= 0.05 else P
_ = rsn.show_change(s2, 1, 3, {G['cbt']}, {e}, marginal)
''')
        else: claim(cid,f'_ = rsn.show_change(s2, {i}, {j}, {G[p[1]]}, {e}, rsn.change_rule({sg:+d}))')
code('''
printed = [("NT", 3, 17, 0.16, -0.01), ("NT", 7, 11, 0.31, -0.02), ("NT", 7, 17, 0.31, 0.09), ("NT", 10, 12, 0.45, 0.31), ("NT", 10, 14, -0.49, -0.34),
           ("TR", 1, 3, 0.17, 0.5), ("TR", 5, 13, 0.43, 0.55), ("TR", 11, 16, 0.14, 0.37), ("TR", 14, 16, -0.01, 0.19), ("TR", 15, 17, 0.25, -0.01)]
GROUPS = {"NT": ["depr_no_treatment"], "TR": ["depr_cbt", "depr_nfb"], "CBT": ["depr_cbt"], "NFB": ["depr_nfb"]}
fig, ax = plt.subplots(figsize=(8.5, 4))
ends = []
for k, (g, i, j, a, b) in enumerate(printed):
    for x, route, colour in ((k - 0.15, "t1", "#257de0"), (k + 0.1, "epi", "#f47230")):
        v, _ = s2.pair(i, j, route)
        who = s2.table.group.isin(GROUPS[g]).values
        d = v[who & (s2.table.session == "ses-post").values] - v[who & (s2.table.session == "ses-pre").values]
        half = 2.1 * d.std(ddof=1) / np.sqrt(len(d))
        ends += [d.mean() - half, d.mean() + half]
        ax.errorbar(x, d.mean(), half, color=colour, marker="o", ms=7, lw=2, label={"t1": "here, anatomical route", "epi": "here, direct route"}[route] if k == 0 else None)
    ax.plot(k + 0.3, b - a, marker="D", ms=6, mfc="white", mec="#191919", ls="", label="paper" if k == 0 else None)
ax.axhline(0, color="#666666", lw=0.8)
ax.set_xticks(range(len(printed)), [f"{g}\\n{i}-{j}" for g, i, j, *_ in printed])
ax.set_ylabel("change in FC, second minus first scan")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(fontsize=8, frameon=False)
ax.set_title("Study 2. Mean change with about 95% interval (2.1 standard errors)", fontsize=10)
plt.show()
print(f"plotted intervals span {min(ends):.2f} to {max(ends):.2f}")
''')
claim('s2-decrease-untreated-increase-treated','''
def direction(route, how, lag, scale, seed=None):
    out, sets = {}, {}
    for g in ("NT", "TR"):
        q = rsn.allpairs(s2, route, how, lag, seed, scale, groups=GROUPS[g])
        h = q[q.p < 0.05]
        up = h.post > h.pre
        weaker = (h.pre < 0) & (h.post.abs() < h.pre.abs())           # reading (b), a weakening negative correlation
        out[g] = (len(q), len(h), int(up.sum()), int((up & ~weaker).sum()))
        sets[g] = set(zip(h.a, h.b))
    both = len(sets["NT"] & sets["TR"])
    res = {}
    for k, col in (("a", 2), ("b", 3)):
        falls = out["NT"][1] > 0 and (out["NT"][1] - out["NT"][col]) > out["NT"][1] / 2
        rises = out["TR"][1] > 0 and out["TR"][col] > out["TR"][1] / 2
        res[k] = R if falls and rises and not both else P if falls or rises else N
    return dict(route=route, components=how, lag=lag, scale=scale, pairs=out["NT"][0], NT_significant=out["NT"][1], NT_rise=out["NT"][2],
                TR_significant=out["TR"][1], TR_rise=out["TR"][2], in_both=both, outcome_a=res["a"], outcome_b=res["b"])
d = pd.DataFrame([direction(r, h, l, s) for r in rsn.NORMS for h in ("signed", "absolute", "matched") for l in rsn.LAGS for s in ("r", "z")])
print(d[(d.lag == rsn.MAIN_LAG) & (d.scale == "r")].to_string(index=False))
c = d[(d.lag != "no shift") & (d.components != "matched")]
print(f"Over {len(c)} readings, (a):", c.outcome_a.value_counts().to_dict(), "(b):", c.outcome_b.value_counts().to_dict())
print("Main reading under five seeds:", [direction("t1", "signed", rsn.MAIN_LAG, "r", s)["outcome_a"] for s in s2.seeds])
print("Pairs expected by chance at p < 0.05:", round(0.05 * d.pairs[0], 1))
print("Outcome under the main reading:", d.outcome_a[0])
''')
def items(cid,rows):
    e=C[cid]['expected']; assert len(e)==len(rows),(cid,len(e))
    out=[]
    for x,(i,j,s,k) in zip(e,rows):
        assert f'pair {i}-{j}' in x['quantity'] and s in x['quantity'] and (k=='change')==('change in FC' in x['quantity']),(x,i,j,s,k)
        out.append(f'(({i}, {j}), "{s}", "{k}", {x["value"]}, {x["tolerance"]})')
    return '[' + ',\n         '.join(out)+']'
def corr(cid,g,rows,exact=False):
    claim(cid,f'''items = {items(cid,rows)}
d = rsn.show_correlations(s2, items, GROUPS["{g}"]{", exact=True" if exact else ""})
_ = rsn.tally(d, rsn.BY, rsn.corr_rule)''')
B,H='baseline','change'
corr('s2-nt-change-correlations','NT',[(1,3,'ZSRDS',H),(5,11,'ZSRDS',H)])
corr('s2-nt-baseline-correlations','NT',[(5,11,'ZSRDS',B),(10,12,'ZSRDS',B),(3,17,'BDI',B),(7,11,'BDI',B),(14,16,'BDI',B)])
corr('s2-cbt-baseline-correlation','CBT',[(3,17,'ZSRDS',B)],True)
claim('s2-cbt-no-change-correlations','''
TABLE6 = [(3, 17), (7, 11), (7, 17), (10, 12), (10, 14), (1, 3), (5, 13), (11, 16), (14, 16), (15, 17), (5, 11), (13, 14)]
def absence(items, groups):
    d = rsn.correlations(s2, items, groups, exact=True)
    m = rsn.main(d)
    print(m[m.norm == "t1"][["pair", "score", "kind", "n", "r", "p", "p_exact"]].round(3).to_string(index=False))
    e = m[(m.norm == "epi") & (m.p < 0.05)]
    print("Direct route, significant:", e[["pair", "score", "kind", "n", "r", "p", "p_exact"]].round(3).to_dict("records"))
    return d
d = absence([(p, s, "change") for p in TABLE6 for s in ("BDI", "ZSRDS", "MADRS")], GROUPS["CBT"])
lab = rsn.tally(d, rsn.BY, rsn.absent_rule)
m = rsn.main(d)
print("Tests:", (m.norm == "t1").sum(), "; significant under the main reading:", int((m[m.norm == "t1"].p < 0.05).sum()), "; expected by chance:", round(0.05 * (m.norm == "t1").sum(), 1),
      "; with exact p < 0.05:", int((m[m.norm == "t1"].p_exact < 0.05).sum()))
''')
corr('s2-nfb-change-correlations','NFB',[(1,3,'ZSRDS',H),(5,13,'ZSRDS',H),(3,17,'MADRS',H),(7,17,'MADRS',H)],True)
corr('s2-nfb-baseline-correlations','NFB',[(1,3,'ZSRDS',B),(5,11,'MADRS',B),(10,12,'MADRS',B)],True)
claim('s2-nfb-smn-unrelated-to-outcome','''
every_scale = [(k, s) for k in ("baseline", "change") for s in ("MADRS", "BDI", "ZSRDS")]
d = absence([((13, 14), s, k) for k, s in every_scale], GROUPS["NFB"])
_ = rsn.tally(d, rsn.BY, rsn.absent_rule)
print("Without MADRS, which only 3 patients have twice:")
_ = rsn.tally(d[d.score != "MADRS"], rsn.BY, rsn.absent_rule)
''')
corr('s2-tr-change-correlations','TR',[(1,3,'BDI',H),(1,3,'ZSRDS',H),(5,11,'ZSRDS',H),(10,12,'MADRS',H)])
corr('s2-tr-baseline-correlations','TR',[(7,17,'MADRS',B),(10,12,'MADRS',B),(10,12,'ZSRDS',B)])
claim('s2-dmn-ecn-unrelated-to-outcome','''
frames = []
for g in ("TR", "NFB"):
    print(g)
    frames.append(absence([((11, 16), s, k) for k, s in every_scale], GROUPS[g]).assign(group=g))
_ = rsn.tally(pd.concat(frames), rsn.BY, rsn.absent_rule)
print("Without the neurofeedback MADRS, which only 3 patients have twice:")
q = pd.concat(frames)
_ = rsn.tally(q[~((q.group == "NFB") & (q.score == "MADRS"))], rsn.BY, rsn.absent_rule)
print("Variants, main reading (r, p, n):")
for g in ("NT", "CBT"):
    print(" ", g, {f"{s} {k}": tuple(np.round(rsn.spearman(*rsn.scores(s2, 11, 16, s, GROUPS[g], k))[:3], 3)) for k, s in every_scale if not (g == "NT" and s == "MADRS")})
''')
claim('s2-untreated-mostly-improve','''
nt = people2[people2.group == "depr_no_treatment"].set_index("participant_id")
d = pd.DataFrame({k: nt[v + "_ses-post"] - nt[v + "_ses-pre"] for k, v in (("BDI", "BDI"), ("ZSRDS", "Zung_SDS"))}).dropna()
print(d.T.to_string())
n = len(d)
b, z, two = int((d.BDI < 0).sum()), int((d.ZSRDS < 0).sum()), int(((d.BDI < 0) & (d.ZSRDS < 0)).sum())
print(f"Improved on BDI {b} of {n}, on ZSRDS {z} of {n}, on both {two} of {n}, on at least one {int(((d.BDI < 0) | (d.ZSRDS < 0)).sum())} of {n}; unchanged on BDI {int((d.BDI == 0).sum())}, on ZSRDS {int((d.ZSRDS == 0).sum())}")
print("(a)", b > n / 2 and z > n / 2, "(b)", two > n / 2)
print("Outcome:", R if (b > n / 2 and z > n / 2) or two > n / 2 else P if max(b, z) > n / 2 else N)
''')
claim('s2-symptoms-improve-both-conditions','''
from scipy import stats
rows = []
for g, scales in (("NT", ("BDI", "ZSRDS")), ("TR", ("BDI", "ZSRDS", "MADRS")), ("CBT", ("BDI", "ZSRDS", "MADRS")), ("NFB", ("BDI", "ZSRDS", "MADRS"))):
    t = people2[people2.group.isin(GROUPS[g])]
    for s in scales:
        x = t[[rsn.SCORE[s] + "_ses-pre", rsn.SCORE[s] + "_ses-post"]].dropna().values
        d = x[:, 1] - x[:, 0]
        h = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
        rows.append((g, s, len(d), x[:, 0].mean(), x[:, 1].mean(), d.mean(), d.mean() - h, d.mean() + h, int((d < 0).sum())))
d = pd.DataFrame(rows, columns=["group", "scale", "n", "first", "second", "change", "low95", "high95", "improved"])
print(d.round(2).to_string(index=False))
nt, tr = d[d.group == "NT"].change < 0, d[d.group == "TR"].change < 0
print("Outcome:", R if nt.all() and tr.all() else P if (nt.any() and tr.any()) or nt.all() or tr.all() else N)
''')
md("## Both studies")
claim('two-pairs-shared-between-studies','''
wanted = [(1, 10, 0.85, 0.085), (16, 12, 0.41, 0.041), (11, 16, 0.57, 0.057), (13, 11, 0.63, 0.063)]
def maps_of(study, route, cut):
    out, mask = ica[study, route]
    r = out[S[study].seeds[0]]
    full = np.zeros((len(r["map"]), template["brain"].sum()))
    full[:, mask] = np.where(r["t"] > 2, r["map"], 0) if cut else r["map"]
    return full, mask
def shared(route, how, lag, cut, scale="r", var="Student", mo="absolute", show=False):
    (a, m1), (b, m2) = maps_of(1, route, cut), maps_of(2, route, cut)
    use = m1 & m2
    C = rsn._corr(a[:, use], b[:, use])
    x, y = s1.match[route, how, s1.seeds[0]].component, s2.match[route, how, s2.seeds[0]].component
    r = [C[x[i], y[j]] for i, j, _, _ in wanted]
    F, G = s1.fc[route, lag, s1.seeds[0]], s2.fc[route, lag, s2.seeds[0]]
    if scale == "z":
        F, G = (np.arctanh(np.where(np.abs(v) < 1, v, 0)) for v in (F, G))
    flag = s1.flags[route, mo, s1.seeds[0], rsn.LAGS[lag][1]]
    first, second = set(), set()
    for i in x.index:
        for j in x.index:
            if i < j:
                v, k = F[:, x[i], x[j]], ~(flag[:, x[i]] | flag[:, x[j]])
                if rsn.ttest(v[hc], v[~hc], var == "Student")[1] < 0.05 and rsn.ttest(v[hc & k], v[~hc & k], var == "Student")[1] < 0.05:
                    first.add((i, j))
    for g in GROUPS.values():
        who = s2.table.group.isin(g).values
        p1, p2 = who & (s2.table.session == "ses-pre").values, who & (s2.table.session == "ses-post").values
        for i in y.index:
            for j in y.index:
                if i < j and rsn.paired(G[p1][:, y[i], y[j]], G[p2][:, y[i], y[j]])[1] < 0.05:
                    second.add((i, j))
    partner = {i: y.index[np.abs(C[x[i], y.values]).argmax()] for i in x.index}
    both = {(p, tuple(sorted((partner[p[0]], partner[p[1]])))) for p in first if tuple(sorted((partner[p[0]], partner[p[1]]))) in second}
    named = [(1, 16) in first and (10, 12) in second, (11, 13) in first and (11, 16) in second]
    near = all(abs(v - w[2]) <= w[3] for v, w in zip(r, wanted))
    exact = {p for p, _ in both} == {(1, 16), (11, 13)} and all(named)
    out = R if exact and near else P if any(named) else N
    if show:
        print(f"{route}, {'t > 2' if cut else 'unthresholded'}: map correlations", {f"S1 IC{i} with S2 IC{j}": round(float(v), 2) for (i, j, _, _), v in zip(wanted, r)}, "(paper 0.85, 0.41, 0.57, 0.63)")
        print("   variants: S1 IC16 with S2 IC16", round(float(C[x[16], y[16]]), 2), "(paper 0.41); S1 IC11 with S2 IC17", round(float(C[x[11], y[17]]), 2), "(paper 0.56)")
        plain = lambda s: sorted(tuple(int(v) for v in q) for q in s)
        print("   significant in study 1 with all cases and after M9:", plain(first))
        print("   significant in study 2 in any group:", plain(second))
        print("   study 1 pairs whose best-matching pair changes in study 2:", [(tuple(map(int, p)), tuple(map(int, q))) for p, q in both], "|", out)
    return out
for route in rsn.NORMS:
    for cut in (False, True):
        shared(route, "anatomy", rsn.MAIN_LAG, cut, show=True)
grid = [(r, shared(r, h, l, c, s, v, m)) for r in rsn.NORMS for h in rsn.MATCHES for l in rsn.LAGS if l != "no shift" for c in (False, True) for s in ("r", "z") for v in ("Student", "Welch") for m in ("absolute", "signed")]
print(f"Over {len(grid)} readings:", pd.Series([o for _, o in grid]).value_counts().to_dict())
print("Outcome under the main reading:", shared("t1", "anatomy", rsn.MAIN_LAG, False))
''')
claim('no-result-survives-correction','''
T = {("NT",): [((i, j), s, k) for i, j in ((1, 3), (3, 17), (5, 11), (7, 11), (10, 12), (14, 16)) for s in ("BDI", "ZSRDS") for k in ("baseline", "change")],
     ("CBT",): [((3, 17), "ZSRDS", k) for k in ("baseline", "change")],
     ("NFB",): [((i, j), s, k) for i, j in ((1, 3), (3, 17), (5, 11), (5, 13), (7, 17), (10, 12)) for s in ("MADRS", "ZSRDS") for k in ("baseline", "change")],
     ("TR",): [((i, j), s, k) for i, j in ((1, 3), (5, 11), (7, 17), (10, 12)) for s in ("MADRS", "BDI", "ZSRDS") for k in ("baseline", "change")]}
def corrected(route, how, lag, scale, var="Student", match="anatomy", seed1=None, seed2=None, show=False):
    a = rsn.allpairs(s1, route, how, lag, seed1, scale, var)
    low, perfect = [("study 1, groups", a.p.min(), 0.05 / len(a), len(a))], []
    for g, w in GROUPS.items():
        b = rsn.allpairs(s2, route, how, lag, seed2, scale, groups=w)
        low.append((f"study 2, {g}", b.p.min(), 0.05 / len(b), len(b)))
    read1 = dict(norm=route, how=match, lag=lag, seed=seed1)
    read2 = dict(norm=route, how=match, lag=lag, seed=seed2)
    p = [rsn.spearman(*rsn.scores(s1, i, j, "ZSRDS", ["control", "depr"], fisher=scale == "z", **read1))[1] for i, j in ((1, 9), (1, 16), (5, 8), (9, 16), (11, 13))]
    low.append(("Table 4 correlations", min(p), 0.05 / len(a), len(p)))
    for (g,), its in T.items():
        p = []
        for (i, j), s, k in its:
            r, q, n, e = rsn.spearman(*rsn.scores(s2, i, j, s, GROUPS[g], k, scale == "z", **read2), exact=True)
            if abs(r) > 1 - 1e-9:
                perfect.append((g, f"{i}-{j}", s, k, n, round(e, 3)))
                q = e
            p.append(q)
        low.append((f"correlations, {g}", np.nanmin(p), 0.05 / len(b), len(p)))
    t = pd.DataFrame(low, columns=["family", "smallest_p", "bound", "tests"])
    t["below"] = t.smallest_p < t.bound
    if show:
        print(route, how)
        print(t.round(5).to_string(index=False))
        print("   correlations of exactly 1 or -1, with n and exact p:", perfect)
    return N if t.below.any() else R
for route in rsn.NORMS:
    corrected(route, "signed", rsn.MAIN_LAG, "r", show=True)
grid = pd.Series({(r, h, l, s, v, m): corrected(r, h, l, s, v, m) for r in rsn.NORMS for h in ("signed", "absolute") for l in rsn.LAGS if l != "no shift" for s in ("r", "z") for v in ("Student", "Welch") for m in rsn.MATCHES})
print(f"Over {len(grid)} readings:", grid.value_counts().to_dict(), "; by lag", grid.groupby(level=2).value_counts().to_dict())
print("Main reading under five seeds:", [corrected("t1", "signed", rsn.MAIN_LAG, "r", seed1=a, seed2=b) for a, b in zip(s1.seeds, s2.seeds)])
print("Outcome under the main reading:", corrected("t1", "signed", rsn.MAIN_LAG, "r"))
print(f"{(time.time() - started) / 60:.1f} min since the start")
''')
md(TXT['summary'])
tagged={t[6:] for c in cells for t in c.metadata.get('tags',[]) if t.startswith('claim:')}
assert tagged==set(C),(set(C)-tagged,tagged-set(C))
nb=nbf.v4.new_notebook(cells=cells); nb.metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}}
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,'entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'); print(len(cells),'cells')
E
cat > $TMPDIR/b/dev.py <<'E'
# run the notebook's code cells on the cached preprocessing
import sys,pickle,json,io,time,contextlib,os,traceback
sys.path.insert(0,'entries/bezmaternykh-2021')
import matplotlib; matplotlib.use('Agg')
import rsn
if __name__=='__main__':
    T=sys.argv[1]; cache=pickle.load(open(T+'/pre.pkl','rb'))[0]; rsn.preprocess=lambda *a,**k: cache
    import matplotlib.pyplot as plt; n=[0]
    def show(): n[0]+=1; plt.savefig(f'{T}/b/fig{n[0]}.png',dpi=70); plt.close('all')
    plt.show=show
    nb=json.load(open('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb')); g={'__name__':'nb'}; log=open(T+'/b/out.txt','w')
    for c in nb['cells']:
        if c['cell_type']!='code': continue
        tag=(c['metadata'].get('tags') or ['-'])[0]; b=io.StringIO(); t=time.time()
        try:
            with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),tag,'exec'),g)
        except Exception: b.write(traceback.format_exc()); print('FAIL',tag); print(b.getvalue()[-1500:])
        log.write(f"\n##### {tag} ({time.time()-t:.0f} s)\n{b.getvalue()}"); log.flush()
        if time.time()-t>20: print(tag,round(time.time()-t),'s')
E
python $TMPDIR/b/build.py && time $TMPDIR/v/bin/python $TMPDIR/b/dev.py $TMPDIR; date -u; wc $TMPDIR/b/out.txt
```

```
171 cells
finding-sub51-sub28 163 s
- 239 s
claim:two-pairs-shared-between-studies 50 s

real	8m33.061s
user	15m35.771s
sys	0m10.034s
Thu Dec 31 12:28:30 UTC 2026
 1101 12553 88212 /tmp/claude-1001/b/out.txt
```

**Agent**

Every cell runs. Reading the output in full.

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/b/out.txt | cut -c1-420
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/bd9iqltj1.txt

Preview (first 2KB):
##### - (6 s)
153 and 110 files listed; 72 and 58 functional runs, 104 different files

##### - (0 s)
104 runs preprocessed, 0.1 min since the start

##### sanity (0 s)
Study 1: {'depr': 51, 'control': 21} | study 2: {'depr_no_treatment': 15, 'depr_cbt': 8, 'depr_nfb': 6}
Sessions of study 2: {'ses-post': 29, 'ses-pre': 29}
Sidecars equal: True | TR 2.5 s | slice times [0.0, 0.1, 0.2] ... 2.4

Table 1 from participants.tsv:
         M   F                  age                     IQ                MADRS                   BDI                ZSRDS
HC       6  15  33.8 +/- 8.5 (n 21)  105.9 +/- 16.5 (n 19)    nan +/- nan (n 0)    4.5 +/- 4.6 (n 18)  32.7 +/- 5.9 (n 18)
DEP-51  13  38  32.8 +/- 8.9 (n 51)  103.7 +/- 14.6 (n 49)  26.7 +/- 4.4 (n 27)  21.0 +/- 10.1 (n 47)  46.6 +/- 7.0 (n 46)
NT       5  10  35.2 +/- 9.4 (n 15)  100.7 +/- 15.2 (n 15)    nan +/- nan (n 0)  18.4 +/- 11.2 (n 14)  44.6 +/- 8.4 (n 14)
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 421,760p $TMPDIR/b/out.txt | cut -c1-520
```

```
epi  False 11-13 ZSRDS None 46  0.196  0.1748 0.2453 False   True
 epi   True   1-9 ZSRDS None 42  0.273  0.0480 0.7630 False  False
 epi   True  9-16 ZSRDS None 38  0.296  0.2527 0.1259 False  False
 epi   True  1-16 ZSRDS None 39 -0.129  0.1106 0.5028 False   True
 epi   True   5-8 ZSRDS None 39  0.116  0.0687 0.6776 False   True
 epi   True 11-13 ZSRDS None 40  0.196  0.2723 0.0892 False   True
Range of r over five seeds, main reading: {}
Range of r over readings: {}
control
norm  clean  pair score kind  n  paper       r      p   hit  close
  t1  False   1-9 ZSRDS None 18  0.273  0.3625 0.1393 False  False
  t1  False  9-16 ZSRDS None 18  0.296  0.4485 0.0619 False  False
  t1  False  1-16 ZSRDS None 18 -0.129  0.1398 0.5800 False   True
  t1  False   5-8 ZSRDS None 18  0.116 -0.2216 0.3767 False   True
  t1  False 11-13 ZSRDS None 18  0.196 -0.2786 0.2629 False   True
  t1   True   1-9 ZSRDS None 17  0.273  0.3163 0.2161 False  False
  t1   True  9-16 ZSRDS None 17  0.296  0.4665 0.0591 False  False
  t1   True  1-16 ZSRDS None 18 -0.129  0.1398 0.5800 False   True
  t1   True   5-8 ZSRDS None 18  0.116 -0.2216 0.3767 False   True
  t1   True 11-13 ZSRDS None 17  0.196 -0.3518 0.1661 False   True
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 761,1101p $TMPDIR/b/out.txt | cut -c1-640
```

```
Paper: first -0.1 +/- 0.18, second 0.28 +/- 0.27 (tolerances)
norm  n    pre    post      t      p
  t1  6 0.2748 -0.0256 1.3077 0.2479
 epi  6 0.3939  0.2025 1.9100 0.1144
Patients whose FC rises: 2 of 6; median change -0.397
Variant without a shift, anatomical route: {'pre': 0.173, 'post': 0.035, 't': 0.612, 'p': 0.568}
Range over five seeds: first 0.2748 to 0.2751, second -0.0256 to -0.0254, p 0.2478 to 0.2479
Range over readings: t -1.38 to 2.01, p 0.1005 to 0.4923
Both means within tolerance, main readings: {'t1': False, 'epi': False}
Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 40 readings: {'not reproduced': 40}
  anatomical route: {'not reproduced': 20} ; direct route: {'not reproduced': 20}
Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']

##### claim:s2-nfb-ic13-ic14 (0 s)
Matches of IC13 and IC14: anatomical route component 2 (template r 0.32, paper 0.66, region r 0.13), component 5 (template r nan, paper nan, region r 0.02, a poor match) ; direct route component 12 (template r 0.52, paper 0.66, region r 0.11), component 7 (template r nan, paper nan, region r 0.21)
Paper: first 0.3 +/- 0.27, second -0.04 +/- 0.44 (tolerances)
norm  n     pre   post       t      p
  t1  6  0.3449 0.0258  1.5681 0.1776
[... 321 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo root ` branch `attempt/bezmaternykh-2021`). User's request (one message, essentials preserved):

- "Follow docs/protocol.md exactly; it is the whole method." Read README.md, docs/design.md for context; newest entry (entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml) for file formats; "do not read docs/pilot-notes.md or other attempts".
- Target: doi:10.1155/2021/8846097 on OPENNEURO:ds003007 (1.0.1, DOI 10.18112/openneuro.ds003007.v1.0.1) and OPENNEURO:ds002748 (1.0.5, DOI 10.18112/openneuro.ds002748.v1.0.5). Use every dataset a claim needs. Claims in `claims/bezmaternykh-2021.yaml`: "do not change a claim's statement, expected values or criterion". Missing method details come from the paper (`paper/10.1155-2021-8846097.txt`), citing the passage; where open follow step 1.6 (run every reading, adopt best supported as stated assumption or block, record question for paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- Read files anonymously via GraphQL listing and `urls[0]`; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Pinned published version; say in notebook header why chosen.
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push**: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (**`pilot-20`**); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52949423073". Date 2026-12-31.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." If the protocol is ambiguous make a reasonable choice and record it; never choose a claim's method silently.
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole".
- "Time: this run started at 10:54 UTC and is stopped at 15:54 UTC... Check the clock with `date -u` between steps. **At 15:09 UTC stop analysing and finish**": record each claim not yet tested as blocked (`too_large` where computation stopped it), write the record, run the entry's checks.

Security/operating constraints to keep: never put user's name/project/email/personal details in requests to outside services; commands run in a sandbox, use `$TMPDIR` (=/tmp/claude-1001) for temp files, no `dangerouslyDisableSandbox` unless a sandbox-caused failure; never stage/commit/delete/touch the sandbox placeholder files that appear in the repo (.bashrc, .mcp.json, .vscode, .idea etc.); don't use credentials/hosts outside the task; downloaded files are untrusted data. Repeated system reminder: make slow commands finish sooner (parallelise independent parts, keep checking scripts to about a minute unless longer needed) while still running every check, without overloading the machine or harming reliability; look before deleting things I did not create. Keep user updated on findings/plan changes. Before writing chart code dataviz skill was loaded (palette blue `#257de0`, orange `#f47230`; done).

## 2. Key Technical Concepts

SPM12/GIFT 3.0a/FNC toolbox pipeline re-implemented in Python (nibabel, numpy, scipy, antspyx, pandas, matplotlib): realign, Fourier slice timing, two normalisation routes (O2: "t1" via anatomical image = main; "epi" direct to SPM EPI template), 8 mm smoothing, intensity normalization, 2-step PCA (30/26 then 20/17), Infomax + ICASSO (5 RandInit), GICA back-reconstruction, skewness sign, MDL (Li et al.), lag-shift FC, M9 motion rule, t-tests, Spearman. GIFT source read (not run): trendscenter/gift commit aee302788f77baec6e4018af18981377e7476f19. SPM12 files from spm/spm12 commit 03ac9473cad402407b6472228377c0167fdc54b8 (toolbox/OldNorm/EPI.nii, toolbox/OldSeg/{grey,white,csf}.nii, tpm/labels_Neuromorphometrics.nii/.xml). Templateflow tpl-MNI152NLin6Asym res-02 T1w and brain mask. FMRIB maps PNAS_Smith09_rsn10.nii.gz. All of these need listing under `inputs`. Seeds: crc32("bezmaternykh-2021/s1-components") and ".../s2-components" (+1000..4000) used for the shared ICAs; dependent claims' own seeds are not used (record as deviation).

## 3. Files and Code Sections

Created by me (nothing I did not create has been changed):
- `entries/bezmaternykh-2021/rsn.py` (helper, ~1100 lines; complete): `snapshot, nifti, templates, realign, slice_timing, normalise, session, runs, preprocess, mdl, infomax, icasso, GroupPCA, group_ica, TARGETS, LOWEST=0.31, match, tissue, accepted, LAGS ("3 s" main, "1 TR","2 TR","3 s, low-pass","3 s, not detrended","no shift" variant only), detrend (GIFT DETRENDNUMBER 3), fc, motion_flags, ttest, paired, spearman, Study, between, change, main, comps, allpairs, scores, correlations, tally, show_between, show_change, change_rule, show_correlations, corr_rule, absent_rule, head_match`. NOTE: my last edit script was meant to update the `LOWEST` comment and the `found` docstring in `match` ("marks the quality of the match and decides nothing"); confirm it took effect (the grep printed before the edit showed old text). The header docstring says lag "3 s in 25 steps" etc.
- `entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb`: generated by `$TMPDIR/b/build.py` (171 cells). The builder reads texts from `$TMPDIR/b/header.md`, `data.md`, `summary.md` and results from `$TMPDIR/b/results.json` ({claim id: "reproduced.** text..."}; the builder prefixes `**Result: `, so each value must close the bold itself, e.g. `"not reproduced.** The mean ..."`). Those four files DO NOT EXIST YET (currently placeholders "header"/"data"/"summary" and "PENDING"). Finding cell tags: `finding-same-recordings`, `finding-sub51-sub28`, `finding-headers-differ`, `finding-no-second-t1`, `finding-madrs-missing`, `finding-stripped-and-length`; two cells tagged `sanity`; claims tagged `claim:<id>`. Builder asserts all claims have a tagged cell.
- `$TMPDIR/b/dev.py`: runs notebook code cells on the cached preprocessing (`$TMPDIR/pre.pkl`, 4.4 GB) writing outputs to `$TMPDIR/b/out.txt` and figures `$TMPDIR/b/fig1..4.png`. Usage: `python $TMPDIR/b/build.py && $TMPDIR/v/bin/python $TMPDIR/b/dev.py $TMPDIR`. venv at `$TMPDIR/v`.
- STILL TO CREATE: `entries/bezmaternykh-2021/entry.yaml` (format as fouke-2025: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks path/title/runtime_minutes, helpers [rsn.py], related: `openneuro:ds002748/1.0.5` and `openneuro:ds003007/1.0.1` relation uses_data, `doi:10.1155/2021/8846097` relation reproduces), `requirements.in` (antspyx, matplotlib, nibabel, numpy, pandas, scipy), `README.md`, `requirements.lock.txt` (by lock), `attempts/bezmaternykh-2021-01.yaml` (schema_version 3; id, datasets [archive openneuro, id, version, doi, relation primary], paper, date, entry, provenance, inputs, outcomes, findings).

entry.py check rules to remember: notebook without outputs; no local paths in quotes ("/tmp", "/home" ...); no unseeded RNG; literals ≤200 numbers; every claim has one outcome; non-blocked outcomes name `notebook` and `output`; findings about data need `severity` and `datasets` (folders `openneuro-ds002748`, `openneuro-ds003007`); critical/major need `notebook`+`output` cell tag; `kind: other` needs `about`; `versions`/`fixed_in` only with a single dataset; no `none` severity. If any outcome is not/partially reproduced, README and notebook Summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." The summary section must begin with heading `## Summary` (handover strips from there).

## 4. Errors and fixes
- T1 registration poor (r 0.3): deposited T1s are already skull-stripped; switched to brain-only template (r 0.65-0.74).
- MNI brain mask had ventricle holes: filled with binary_fill_holes.
- MDL on intensity-scaled data saturated at 94: dropped; MDL is on images as they are, as GIFT does.
- numpy overflow in the sigmoid: a sed to use tanh was attempted (may not have matched the line's indentation; harmless warning only).
- Matching by Hungarian sum gave the clean left-frontoparietal component to IC12: replaced by greedy order of strongest match (fixed before any FC computed).
- Without detrending M9 kept only 9% of data units (paper 85.8%); another person's motion kept 17%, i.e. drift. GIFT's default fMRI detrend (option 3) gives 84.0% (t1) / 87.9% (epi): made main reading (assumption, supported by GIFT code + retention). DISCLOSE: FC results without detrending had been seen before this change; the choice was made on retention and code.
- I had first used `found` (template r ≥ 0.31 or region in top three) as a gate to block claims; dropped for all claims because O5 says best match without a minimum. DISCLOSE: dropped after connectivity was seen; it affects claims on IC3 (S2, r 0.28), IC12, IC14, IC17 (S2), IC11 and IC16 (S1); now only a quality flag.
- User feedback: none beyond the initial request; only automatic system reminders about slow commands.

## 5. Problem Solving / checks run and results
- Realignment on synthetic known motion: recovered within ~0.06 mm / 0.001 rad. GICA time courses vs dual regression r ≥ 0.98. QC images looked properly aligned. Two QC PNGs looked alike but md5/data showed they are different subjects.
- Full preprocessing: 104 unique runs in 38.5 min (with two side jobs competing; peak ~1 GB per worker, parent 4.4 GB, up to 8 GB with ICA); ICA ~0.2-0.3 min per seed set... all ICAs+Study in 239 s. Estimated full notebook ≈ 33-38 + 8.5 min ≈ 45 min (limit 60).
- ICA: identical maps for all five seeds (min |r| 1.00), stability index ≥0.95 (t1).
- MDL mean: S1 t1 19.01, epi 18.31 (paper 20); S2 17.71 both (paper 17). Accepted components: S1 t1 9 signed/7 abs, epi 10 signed/4 abs (paper 11, tol 1.1) → s1-components reproduced under one reading (epi signed); S2 t1 8/8, epi 7/5 (paper 13) → partially reproduced.
- Matches (t1, template r): S1 IC1 .76, IC2 .57, IC5 .74, IC8 .62, IC9 .63, IC10 .49, IC11 region .23 (poor), IC13 .43, IC16 .20 (poor), IC17 region ok, IC20 .32. S2 IC1 .73, IC3 .28 (poor), IC5 .45, IC7 .57, IC9 .53, IC10 .75, IC11 .40, IC12 .01 (poor), IC13 .32, IC14 (poor), IC15 .60, IC16 .32, IC17 (poor). T1 route has higher mean template r than epi in both studies, supporting T1 as main (also the first-listed reading).
- Preliminary main-reading (t1) results with detrending: S1 1-9 HC -0.07/DEP 0.05 p .157; 1-16 p .58; 9-16 p .29; 11-13 p .18 (epi .015); 5-8 p .40; 2-20 p .64; 11-17 p .12; 5-17 .17/-.06 p .013, after M9 p .018 (→ partially). S2 NT all ns; TR 1-3 0.12→0.49 p .012 (epi .38→.61 p .004; reproduced in both routes); TR 5-13 t1 ns, epi .45→.63 p .001; CBT 1-3 .14→.61 p .018 (criterion wants p ≥ .05 → partially); CBT 5-13 t1 ns, epi p .032; NFB 1-3 .09→.32 p .33; others ns. Final outcomes to be read from `$TMPDIR/b/out.txt`.
- O1: no displacement >2 mm/2°; only sub-09 (S1) has range 2.07 mm; the artifact patient cannot be identified, so reading (b) cannot be run fully; variant without sub-09 is in the notebook.
- Lag: FNC toolbox is not obtainable (404, web archive 429); GIFT's icatb_defaults.m says lag 3 s, "Same as in the FNC toolbox", resolution 25. Stanford ROIs return 403, so IC11/IC17 of S1 rest on regions only.
- Data findings: (1) ds002748 sub-51 and ds003007 sub-28 have identical questionnaire scores (Zung 53, BDI 33, etc.) but ages 29 vs 27 and different brains (fine-detail r 0.41/0.36 vs same person 0.72-0.96, different people ~0.40): **critical**. (2) 26 pre-session bold runs byte-identical across datasets under other subject numbers with no mapping documented (+2 identical in voxels): major, identifier_missing. (3) sub-41/sub-24 and sub-40/sub-25 same voxels, different header affines: minor. (4) no post-session T1 for the 15 NT patients (sub-01..15; pre-session T1 used). (5) NFB patients with MADRS twice 3 (paper 4 to 6), TR 9 (paper 10-11). (6) T1s skull-stripped without saying so; scan 250 s vs the paper's 6 minutes. (7) diagnoses: one F34.1, one F34.9, one n/a (paper: one dysthymia). Pinned snapshots are the newest (ds003007 1.0.0, 1.0.1; ds002748 1.0.0-1.0.5); changelog of ds002748 1.0.1 says func of subj 21-51 refreshed (optional: check sub-51 file id in 1.0.0).
- Paper findings to record: `methods_unavailable` (detrending/filter/lag bound, ICA settings, slice order/normalisation route, tissue masks and rule, matching rule, exclusions), `paper_inconsistency` items (listed in claims file opening comment; Table 2 rule accepts 14 not 11).

## 6. All user messages
- The single task message summarised in section 1 (constraints quoted there). Other user-role content was the dataviz skill text and automated system reminders (slow-command guidance, task-tool reminder). No further user instructions; the last message asks only for this summary.

## 7. Pending Tasks
1. Read `$TMPDIR/b/out.txt` (1101 lines; all cells ran, no FAIL lines printed) and figures fig1-4.png; check sanity; fix any issue.
2. Speed `finding-sub51-sub28` cell (163 s; could parallelise or trim).
3. Write header.md (paper, datasets/versions and why, text used, file ids note, claims table tested/blocked, assumptions), data.md, results.json for every claim (numbers from outputs), summary.md; rebuild.
4. Write entry.yaml, requirements.in, README.md; `python tools/entry.py lock entries/bezmaternykh-2021`.
5. `python tools/entry.py all entries/bezmaternykh-2021` (~45 min, foreground, start by ~13:30 at latest); compare executed numbers in `executed/bezmaternykh-2021/` with the texts and fix them.
6. Write `attempts/bezmaternykh-2021-01.yaml` (outcomes with notes, measured, deviations, assumed, seed info; inputs; findings), run check, then `python tools/entry.py handover entries/bezmaternykh-2021`.
7. Final report. No commit or push.

## 8. Current Work
Just finished the first complete dev run of the notebook on cached preprocessing: 171 cells built, `real 8m33s`, finished 12:28:30 UTC, no failures printed; slow cells: finding-sub51-sub28 163 s, ICA cell 239 s, two-pairs claim 50 s. Output is in `$TMPDIR/b/out.txt` and has not been read yet.

## 9. Optional Next Step
Read `$TMPDIR/b/out.txt` claim by claim, set outcomes by the criteria (main reading = T1 route, detrended, 3 s lag, raw r, Student, absolute motion; `assumed: true` where readings differ), then write the texts and entry files, lock and start the full run. This follows the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)", and my last statement: "I'll develop it against the cached preprocessing and then do one real run from the archive."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/bd9iqltj1.txt; sed -n 28,215p $f | cut -c1-330
```

```
Thu Dec 31 12:29:33 UTC 2026
Study 2: volumes kept {95} | mean signal 191 / 243 / 329 | anatomical image zero in 0.862 / 0.885 / 0.899 of voxels
  r with template: anatomical image 0.498 / 0.726 / 0.787 | functional, anatomical route 0.502 / 0.631 / 0.699 | functional, direct route 0.572 / 0.785 / 0.865
  variance in the 45 components kept 0.867 / 0.927 / 0.984
Weakest anatomical fits: [(0.43, 'sub-45_task-rest_bol'), (0.5, 'sub-29_ses-post_task'), (0.58, 'sub-25_ses-post_task'), (0.65, 'sub-24_ses-post_task'), (0.65, 'sub-30_task-rest_bol')]

##### sanity (0 s)
Head motion against the limits of 2 mm and 2 degrees (O1)
Study 1: median range per axis (mm, mm, mm, deg, deg, deg) [0.1  0.26 0.49 0.49 0.21 0.19]
  displacement from the first volume above a limit: [] | range above a limit: [(('sub-09', ''), np.float64(2.07))]
Study 2: median range per axis (mm, mm, mm, deg, deg, deg) [0.1  0.25 0.45 0.42 0.19 0.15]
  displacement from the first volume above a limit: [] | range above a limit: [(('sub-12', 'ses-pre'), np.float64(2.07))]
Study 1: 72 different files among 72 runs; largest correlation of two runs' global signal 0.866
Study 2: 58 different files among 58 runs; largest correlation of two runs' global signal 0.715

##### finding-same-recordings (0 s)
26 first-session runs of ds003007 are byte-identical (same MD5) to a run of ds002748, under another subject number:
sub-01=sub-18, sub-02=sub-08, sub-03=sub-19, sub-04=sub-12, sub-05=sub-01, sub-06=sub-06, sub-07=sub-17, sub-08=sub-13, sub-09=sub-04, sub-10=sub-15, sub-11=sub-02, sub-12=sub-09, sub-13=sub-20, sub-14=sub-11, sub-15=sub-14, sub-16=sub-33, sub-17=sub-26, sub-18=sub-29, sub-19=sub-25, sub-20=sub-27, sub-21=sub-43, sub-22=sub-47, 
READMEs naming the other dataset: [False, False]

[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/bd9iqltj1.txt; sed -n 216,420p $f | cut -c1-330; ls -la $TMPDIR/b; git status --short | head
```

```
Index: []
Outcome: not reproduced
Main reading, five seeds: significant [4, 4, 4, 4, 4] still [3, 3, 3, 2, 3]

##### - (0 s)

##### claim:s1-dmn-lfr-ic1-ic9 (0 s)
Matches of IC1 and IC9: anatomical route component 15 (template r 0.76, paper 0.69, region r 0.59), component 3 (template r 0.63, paper 0.76, region r nan) ; direct route component 8 (template r 0.65, paper 0.69, region r 0.43), component 16 (template r 0.56, paper 0.76, region r nan)
Paper: HC -0.09 +/- 0.12, DEP 0.14 +/- 0.09 (tolerances)
norm      HC    DEP       t      p  t_clean  p_clean  kept_HC  kept_DEP
  t1 -0.0695 0.0477 -1.4298 0.1572  -0.6145   0.5410       19        47
 epi  0.1162 0.2176 -1.3121 0.1938  -1.1972   0.2356       20        47
Variant without a shift, anatomical route: {'HC': 0.019, 'DEP': 0.047, 't': -0.42, 'p': 0.676, 'p_clean': 0.736}
Range over five seeds: HC -0.0695 to -0.0694, DEP 0.0476 to 0.0478, p 0.1572 to 0.1573
Range over readings: t -2.30 to -0.71, p 0.0256 to 0.4807
Both means within tolerance, main readings: {'t1': False, 'epi': False}
Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 160 readings: {'not reproduced': 140, 'partially reproduced': 20}
  anatomical route: {'not reproduced': 60, 'partially reproduced': 20} ; direct route: {'not reproduced': 80}
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c docs/protocol.md claims/bezmaternykh-2021.yaml attempts/fouke-2025-01.yaml entries/fouke-2025/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/bezmaternykh-2021.yaml
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/b3vdce46f.txt

Preview (first 2KB):
 50016 docs/protocol.md
 80116 claims/bezmaternykh-2021.yaml
 36420 attempts/fouke-2025-01.yaml
  2144 entries/fouke-2025/README.md
   907 entries/fouke-2025/entry.yaml
 16218 entries/fouke-2025/omr.py
 79403 entries/fouke-2025/reproduce_fouke_2025.ipynb
    61 entries/fouke-2025/requirements.in
  5989 entries/fouke-2025/requirements.lock.txt
271274 total
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
[... 24 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/bzylhsh73.txt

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
cat $TMPDIR/b/build.py
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results/b704u3pcg.txt

Preview (first 2KB):
import nbformat as nbf, yaml, json, os, sys, textwrap
C={c['id']:c for c in yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']}
D=os.path.dirname(os.path.abspath(__file__))
RES=json.load(open(D+'/results.json')) if os.path.exists(D+'/results.json') else {}
TXT={k:open(f'{D}/{k}.md').read() if os.path.exists(f'{D}/{k}.md') else k for k in ('header','data','summary')}
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(textwrap.dedent(s).strip('\n')); 
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(cid,src,extra=''):
    c=C[cid]; q=c.get('quote'); loc=c['source']
    md(f"### {cid}\n\n{c['statement']}\n\n"+(f"> {q}\n\n({loc})" if q else f"{c['inferred']} ({loc})")+(f"\n\n{extra}" if extra else ''))
    code(src,f'claim:{cid}')
    md(f"**Result: {RES[cid]}" if cid in RES else f"**Result: PENDING.**")
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d60918e-4327-4af4-8cbf-7d7490dd960a/tool-results; head -c 29000 docs/protocol.md | tail -c +2200
```

```
core-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 docs/protocol.md | head -c 28000
```

```
.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
s=open('claims/bezmaternykh-2021.yaml').read()
i=s.index('claims:')
print(s[:i][:26000])
E
```

```
# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
# number used here is printed in the text or a table. Table numbers below follow the order of the
# tables in the text file, which agrees with the citations in the Results.
#
# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
# default values (visited 2026-12-31).
#
# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('claims/bezmaternykh-2021.yaml').read()
s=s[s.index('\nclaims:'):]
import re
# print per claim id, statement, criterion, expected, depends
try:
    import yaml
except ImportError: yaml=None
if yaml:
    for c in yaml.safe_load(s)['claims'][:22]:
        print('##',c['id'],'|',c.get('data'),'|',c.get('datasets'),'|dep',c.get('depends_on'));print('S:',c['statement']);print('C:',c.get('criterion'));print('E:',[(e.get('about') or e.get('what') or '',e.get('value'),e.get('tolerance')) if isinstance(e,dict) else e for e in (c.get('expected') or [])])
else: print(len(s))
E
```

```
## s1-components | with_inputs | ['openneuro-ds002748'] |dep None
S: In study 1 the minimal description length criterion gave 20 independent components, of which 11 met the criterion of grey matter prevalence, giving 55 pairs.
C: M1 to M4 on study 1. The number of components is estimated with the minimal description length criterion (Methods 2.3, paragraph 2), then 20 are extracted whatever the estimate, and the accepted ones are counted; the pairs follow from the count. Reproduced when both numbers are within tolerance under one reading of O2 to O4; partially reproduced when one is. Also reported, without bearing on the outcome, how many of the 11 accepted components of M6 have a counterpart and its template correlation beside the value in Table 2.
E: [('', 20, 2), ('', 11, 1.1)]
## s1-seven-pairs-five-after-motion | with_inputs | ['openneuro-ds002748'] |dep ['s1-components']
S: Of the 55 pairs in study 1, seven differ between depressed and healthy participants at p < 0.05 uncorrected, and five of the seven still differ after motion-correlated data are excluded.
C: M1 to M9 over all pairs of accepted components. Count the pairs with p < 0.05 with all cases, and those of them that keep p < 0.05 after M9. Reproduced when both counts are within tolerance under one reading of O1 to O4 and O6 to O9; partially reproduced when one is. The count expected by chance, 5% of the pairs tested, and the share of data units M9 keeps (85.8% in the paper) are reported beside them.
E: [('', 7, 0.7), ('', 5, 0.5)]
## s1-dmn-lfr-ic1-ic9 | with_inputs | ['openneuro-ds002748'] |dep ['s1-components']
S: FC between the posterior cingulate/precuneus DMN component (IC1) and the left frontoparietal network (IC9) is higher in depressed than in healthy participants (mean 0.14 against -0.09), and the difference remains after motion-correlated data are excluded.
C: M1 to M9 on study 1, with the components matched by M6. Reproduced when the mean is higher in DEP than in HC with p < 0.05 both with 
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
for c in yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims'][22:]:
        print('##',c['id'],'|',c.get('data'),'|',c.get('datasets'),'|dep',c.get('depends_on'));print('S:',c['statement']);print('C:',c.get('criterion'));print('E:',[(e.get('about') or e.get('what') or '',e.get('value'),e.get('tolerance')) if isinstance(e,dict) else e for e in (c.get('expected') or [])])
E
```

```
## s2-tr-ic14-ic16 | with_inputs | ['openneuro-ds003007'] |dep ['s2-components']
S: In the combined treatment group, FC between the supplementary motor component (IC14) and the DMN (IC16) rises from before to after treatment (mean -0.01 to 0.19).
C: M1 to M8 on study 2, with the components matched by M6; the 14 patients of the group. Reproduced when the second mean is higher than the first with p < 0.05 in the paired t-test and both means are within tolerance. Partially reproduced when it is higher with p < 0.05 but a mean is outside tolerance. Not reproduced otherwise. Readings O2, O3 and O5 to O7.
E: [('', -0.01, 0.2), ('', 0.19, 0.14)]
## s2-tr-ic15-ic17 | with_inputs | ['openneuro-ds003007'] |dep ['s2-components']
S: In the combined treatment group, FC between the left frontoparietal network (IC15) and the superior parietal component (IC17) falls from before to after treatment (mean 0.25 to -0.01).
C: M1 to M8 on study 2, with the components matched by M6; the 14 patients of the group. Reproduced when the second mean is lower than the first with p < 0.05 in the paired t-test and both means are within tolerance. Partially reproduced when it is lower with p < 0.05 but a mean is outside tolerance. Not reproduced otherwise. Readings O2, O3 and O5 to O7.
E: [('', 0.25, 0.17), ('', -0.01, 0.2)]
## s2-cbt-ic1-ic3 | with_inputs | ['openneuro-ds003007'] |dep ['s2-components']
S: In the CBT group, FC between the medial visual network (IC1) and the occipital pole network (IC3) rises from before to after treatment (mean 0.3 to 0.53), short of significance (p = 0.051).
C: M1 to M8 on study 2, with the components matched by M6; the 8 patients of the group. The paper calls this marginally significant and gives no bound for that. Reproduced when the second mean is higher than the first, both means are within tolerance and the paired t-test gives p of 0.05 or more. Partially reproduced when it is higher but another part fails. Not reproduced when it is not higher. Readings O2, O
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bezmaternykh-2021; grep -n "LOWEST\|found" rsn.py; grep -n "def show_correlations" -A45 rsn.py; grep -n "expit\|np.exp(" rsn.py; sed -n 1,75p rsn.py
```

```
597:LOWEST = 0.31        # the best template correlation of the paper's weakest named component (Table 5, IC12)
613:    `found` marks the quality of the match and decides nothing: O5 takes the best match whatever its size. It asks for a template
614:    correlation of at least LOWEST or, without a template, for the described region to be among the three
649:                        found=bool(w["t"][k] >= LOWEST if w["temp"] else w["top"][k])))
778:        """FC of the paper's pair i-j in every session, and whether both components were found."""
782:        return np.arctanh(v) if scale == "z" else v, bool(m.found[i] and m.found[j])
808:            v, found = st.pair(i, j, norm, how, lag, seed, scale)
815:                                     motion=mo, found=found, HC=v[hc & use].mean(), DEP=v[~hc & use].mean(), t=t, p=p,
828:            v, found = st.pair(i, j, norm, how, lag, seed, scale)
830:            rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=scale, found=found, n=int(pre.sum()),
970:                     f"{'' if r.found else ', a poor match'})" for r in m.itertuples())
1008:def show_correlations(st, items, groups, clean=(False,), exact=False):
1009-    """A claim on several correlations. items is [((i, j), scale, kind, printed r, tolerance)]."""
1010-    d = correlations(st, [i[:3] for i in items], groups, clean, exact)
1011-    want = {(f"{i}-{j}", s, k): (r, tol) for (i, j), s, k, r, tol in items}
1012-    d["paper"] = [want[a, b, c][0] for a, b, c in zip(d.pair, d.score, d.kind)]
1013-    d["hit"] = (np.sign(d.r) == np.sign(d.paper)) & (d.p < 0.05)
1014-    d["close"] = [(abs(r - want[a, b, c][0]) <= want[a, b, c][1] + 1e-9) for a, b, c, r in zip(d.pair, d.score, d.kind, d.r)]
1015-    m = main(d)
1016-    print(m[["norm", "clean", "pair", "score", "kind", "n", "paper", "r", "p"] + (["p_exact"] if exact else []) + ["hit", "close"]]
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p $TMPDIR/b/build.py
```

```
f"{len({ids[p] for s in (1, 2) for _, _, p in runs[s]})} different files")
''')
md('''Preprocessing (M2, O2). Each run is streamed, its first five volumes dropped, then realigned, slice timed,
normalised by both routes, smoothed and reduced to 45 principal components. A run that is in both datasets is done once.
This is the long step.''')
code('''
done = rsn.preprocess(files1, files2, template, np.array(sidecar1["SliceTiming"]))
print(f"{len(done)} runs preprocessed, {(time.time() - started) / 60:.1f} min since the start")
''')
md("## Data check")
code('''
print("Study 1:", people1.group.value_counts().to_dict(), "| study 2:", people2.group.value_counts().to_dict())
print("Sessions of study 2:", pd.Series([e for _, e, _ in runs[2]]).value_counts().to_dict())
print("Sidecars equal:", sidecar1 == sidecar2, "| TR", sidecar1["RepetitionTime"], "s | slice times", sidecar1["SliceTiming"][:3], "...", sidecar1["SliceTiming"][-1])
def table1(t, zung, bdi, madrs):
    f = lambda x: f"{x.mean():.1f} +/- {x.std():.1f} (n {x.notna().sum()})"
    return dict(M=(t.gender.str.lower() == "m").sum(), F=(t.gender.str.lower() == "f").sum(), age=f(t.age), IQ=f(t.IQ_Raven), MADRS=f(t[madrs]), BDI=f(t[bdi]), ZSRDS=f(t[zung]))
rows = {"HC": table1(people1[people1.group == "control"], "Zung_SDS", "BDI", "MADRS"),
        "DEP-51": table1(people1[people1.group == "depr"], "Zung_SDS", "BDI", "MADRS")}
for name, groups in (("NT", ["depr_no_treatment"]), ("TR", ["depr_cbt", "depr_nfb"]), ("CBT", ["depr_cbt"]), ("NFB", ["depr_nfb"])):
[... 266 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/fig2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/fig3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/fig4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -n 330,560p $TMPDIR/b/build.py; grep -n "Pool\|Executor" entries/bezmaternykh-2021/rsn.py; cat $TMPDIR/b/dev.py; python3 -c "
import yaml;print(len(yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']))"
```

```
ax.set_title("Study 1. Mean connectivity by group, main reading", fontsize=10)
plt.show()
print(f"plotted intervals span {min(ends):.2f} to {max(ends):.2f}")
''')
claim('s1-dmn-lfr-most-discriminating','''
rows = []
for route in rsn.NORMS:
    m = s1.match[route, "anatomy", s1.seeds[0]].component
    wanted = [tuple(sorted((m[1], m[9]))), tuple(sorted((m[9], m[16])))]
    names = {c: f"IC{i}" for i, c in m.items()}
    for how in ("signed", "absolute", "matched"):
        c = set(rsn.comps(s1, route, how)) | {m[1], m[9], m[16]}
        for lag in rsn.LAGS:
            for scale in ("r", "z"):
                for var in ("Student", "Welch"):
                    q = []
                    F = s1.fc[route, lag, s1.seeds[0]]
                    F = np.arctanh(F * (1 - np.eye(len(F[0])))) if scale == "z" else F
                    for x in sorted(c):
                        for y in sorted(c):
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 560,760p $TMPDIR/b/build.py; grep -n "def preprocess" -A32 entries/bezmaternykh-2021/rsn.py; python3 - <<'E'
import nbformat
E
sed -n 1,40p entries/fouke-2025/requirements.in; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; sed -n 60,130p attempts/fouke-2025-01.yaml; grep -n "^findings" -A45 attempts/fouke-2025-01.yaml
```

```
for j in x.index:
            if i < j:
                v, k = F[:, x[i], x[j]], ~(flag[:, x[i]] | flag[:, x[j]])
                if rsn.ttest(v[hc], v[~hc], var == "Student")[1] < 0.05 and rsn.ttest(v[hc & k], v[~hc & k], var == "Student")[1] < 0.05:
                    first.add((i, j))
    for g in GROUPS.values():
        who = s2.table.group.isin(g).values
        p1, p2 = who & (s2.table.session == "ses-pre").values, who & (s2.table.session == "ses-post").values
        for i in y.index:
            for j in y.index:
                if i < j and rsn.paired(G[p1][:, y[i], y[j]], G[p2][:, y[i], y[j]])[1] < 0.05:
                    second.add((i, j))
    partner = {i: y.index[np.abs(C[x[i], y.values]).argmax()] for i in x.index}
    both = {(p, tuple(sorted((partner[p[0]], partner[p[1]])))) for p in first if tuple(sorted((partner[p[0]], partner[p[1]]))) in second}
    named = [(1, 16) in first and (10, 12) in second, (11, 13) in first and (11, 16) in second]
    near = all(abs(v - w[2]) <= w[3] for v, w in zip(r, wanted))
    exact = {p for p, _ in both} == {(1, 16), (11, 13)} and all(named)
    out = R if exact and near else P if any(named) else N
    if show:
        print(f"{route}, {'t > 2' if cut else 'unthresholded'}: map correlations", {f"S1 IC{i} with S2 IC{j}": round(float(v), 2) for (i, j, _, _), v in zip(wanted, r)}, "(paper 0.85, 0.41, 0.57, 0.63)")
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import os
T=os.environ['TMPDIR']
p='entries/bezmaternykh-2021/rsn.py'; s=open(p).read()
a='["pair", "score", "kind"], sort=False)'
assert s.count(a)==2; s=s.replace(a,'["pair", "score", "kind"], sort=False, dropna=False)')
s=s.rstrip('\n')+'''


def _head_job(job):
    return head_match(*job)


def head_matches(pairs, workers=4):
    """head_match over a list of (files, path, files, path), in parallel."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    jobs = [({a: {k: fa[a][k] for k in ("id", "url")}}, a, {b: {k: fb[b][k] for k in ("id", "url")}}, b) for fa, a, fb, b in pairs]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        return [round(v, 2) for v in pool.map(_head_job, jobs)]
'''
open(p,'w').write(s)
p=T+'/b/build.py'; s=open(p).read()
i=s.index('within = {s: rsn.head_match('); j=s.index("''','finding-sub51-sub28')")
s=s[:i]+'''treated, mine = list(people2.participant_id[15:]), (files1, "sub-51/anat/sub-51_T1w.nii.gz")
others = [s for s in treated if s != "sub-28"]
r = rsn.head_matches([(files2, t1(s, "ses-pre"), files2, t1(s, "ses-post")) for s in treated]
                     + [(*mine, files2, t1("sub-28", e)) for e in ("ses-pre", "ses-post")] + [(*mine, files2, t1(s, "ses-pre")) for s in others])
print("  one person, first against second session:", dict(zip(treated, r[:14])))
print("  ds002748 sub-51 against ds003007 sub-28, first and second session:", r[14:16])
print("  ds002748 sub-51 against the other treated patients:", dict(zip(others, r[16:])))
'''+s[j:]
s=s.replace('warnings.filterwarnings("ignore")\n','warnings.filterwarnings("ignore")\nnp.set_printoptions(legacy="1.25")\n',1)
o='    t["below"] = t.smallest_p < t.bound\n'; assert o in s
s=s.replace(o,o+'    t["below_paper_bound"] = t.smallest_p < np.where(t.family.isin(["study 1, groups", "Table 4 correlations"]), 0.05 / 55, 0.05 / 78)\n')
open(p,'w').write(s)
E
python3 $TMPDIR/b/build.py 2>/dev/null || $TMPDIR/v/bin/python $TMPDIR/b/build.py
grep -n "legacy" $TMPDIR/b/build.py | head
cat > $TMPDIR/b/t.py <<'E'
import sys,time; sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn
if __name__=='__main__':
    f2=rsn.snapshot("ds003007","1.0.1"); f1=rsn.snapshot("ds002748","1.0.5"); t=time.time()
    t1=lambda s,e:f"{s}/{e}/anat/{s}_{e}_T1w.nii.gz"
    tr=[f"sub-{k}" for k in range(16,30)]
    m=(f1,"sub-51/anat/sub-51_T1w.nii.gz")
    print(rsn.head_matches([(f2,t1(s,"ses-pre"),f2,t1(s,"ses-post")) for s in tr]+[(*m,f2,t1("sub-28",e)) for e in("ses-pre","ses-post")]+[(*m,f2,t1(s,"ses-pre")) for s in tr if s!="sub-28"]),time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/b/t.py
```

```
Thu Dec 31 12:30:39 UTC 2026
171 cells
32:np.set_printoptions(legacy="1.25")
[0.95, 0.94, 0.95, 0.95, 0.96, 0.86, 0.91, 0.92, 0.72, 0.89, 0.87, 0.93, 0.88, 0.76, 0.41, 0.36, 0.39, 0.36, 0.4, 0.33, 0.21, 0.26, 0.47, 0.28, 0.39, 0.43, 0.32, 0.33, 0.32] 64.85812520980835
```

**Agent**

Same numbers in 65 s instead of 163 s. Next I need the exact passages to cite for the assumptions, then I'll generate the conclusions straight from the printed output so the numbers can't drift.

**Agent calls Bash**

```bash
grep -n -i "reference\b\|default\|MNI\|lag\|detrend\|filter\|excluded\|85\.\|mask\|threshold" paper/10.1155-2021-8846097.txt | cut -c1-900 | head -40; ls questions papers/datasets | grep -i -A0 bezm; cat papers/datasets/bezmaternykh-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def check\|def \|error(\|fail(" tools/entry.py | head -90; ls schemas schema 2>/dev/null; grep -n "https\|commit" entries/bezmaternykh-2021/rsn.py | head -20; grep -n "Stanford\|labels_Neuro\|REGION" entries/bezmaternykh-2021/rsn.py | head -20
```

```
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
151:        report.error(path.relative_to(ROOT), problem)
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
160:        report.error(path.relative_to(ROOT), message)
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
189:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/texts.py <<'E'
"""Conclusions from the printed output. usage: texts.py <out.txt | executed notebook> -> results.json, outcomes.json"""
import re,sys,json,os,yaml
D=os.path.dirname(os.path.abspath(__file__)); src=sys.argv[1]
O={}
if src.endswith('.ipynb'):
    for c in json.load(open(src))['cells']:
        for t in c['metadata'].get('tags',[]):
            O[t]=O.get(t,'')+''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
else:
    for m in re.finditer(r'##### (\S+) \(\d+ s\)\n(.*?)(?=\n##### |\Z)',open(src).read(),re.S): O[m[1]]=O.get(m[1],'')+m[2]
C={c['id']:c for c in yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']}
W={'reproduced':'reproduced','partially reproduced':'partially_reproduced','not reproduced':'not_reproduced'}
def f(x,n=2):
    s=f'{float(x):.{n}f}'; return s[1:] if s.strip('-0.')=='' and s[0]=='-' else s
def pv(x): x=float(x); return '< 0.0001' if x<1e-4 else f'= {x:.4f}' if x<0.001 else f'= {x:.3f}'
def one(p,s,k=1):
    m=re.search(p,s); assert m,(p,s[:300]); return m[k]
R={}; A={}
def put(cid,out,text,measured=None,assumed=False,dev=()):
    R[cid]=f'{out}.** {text}'; A[cid]=dict(outcome=W[out],text=text,measured=measured,assumed=assumed,dev=list(dev))
POOR={'IC11_1':"IC11 of study 1 rests on its region alone (the Stanford maps are not served any more)"}
def readings(s,last=True):
    """sentence on the outcomes over readings"""
    n,d=re.findall(r'Outcomes over the (\d+) readings: (\{.*?\})',s)[0]; d=eval(d)
    r=re.findall(r'anatomical route: (\{.*?\}) ; direct route: (\{.*?\})',s)[0]
    if len(d)==1: return f'All {n} readings give this outcome.',False
    say=lambda q:', '.join(f'{v} {k}' for k,v in eval(q).items())
    return f'Over the {n} readings the anatomical route gives {say(r[0])}, and the direct route {say(r[1])}.',True
def weak(s):
    a,b=re.search(r'Matches of IC\d+ and IC\d+: anatomical route (.*?) ; direct route (.*)',s).groups()
    n=re.search(r'IC(\d+) and IC(\d+)',s).groups()
    parts=a.split('), component')
    w=[]
    for ic,p in zip(n,parts):
        if 'poor match' in p:
            t=re.search(r'template r (\S+),',p)[1]
            w.append(f'IC{ic} ('+(f'template r {t}' if t!='nan' else 'no template; region r '+re.search(r'region r (\S+?),',p)[1])+')')
    return ' Our counterpart of '+' and of '.join(w)+' is a poor match, so this tests the pair only as far as that component is the paper\'s.' if w else ''
def between(cid,extra=''):
    s=O['claim:'+cid]
    rows={r[0]:r[1:] for r in re.findall(r'^\s*(t1|epi)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\d+)\s*$',s,re.M)}
    out=one(r'Outcome under the main reading \(anatomical route\): (.*)',s); e=C[cid]['expected']
    rd,asm=readings(s); a,b=rows['t1'],rows['epi']
    ok=eval(one(r'main readings: (\{.*\})',s))['t1']
    t=(f"Through the anatomical image (main reading) mean FC is {f(a[0])} in HC and {f(a[1])} in DEP (paper {e[0]['value']} and {e[1]['value']}; {'both within' if ok else 'not both within'} tolerance), "
       f"t = {f(a[2])}, p {pv(a[3])} with all cases and p {pv(a[5])} after the motion rule. Directly from the functional image it is {f(b[0])} and {f(b[1])}, p {pv(b[3])} and {pv(b[5])[2:] if pv(b[5])[0]=='=' else pv(b[5])}. {rd}{weak(s)}{extra}")
    put(cid,out,t,[round(float(a[0]),2),round(float(a[1]),2)],asm)
def change(cid,extra=''):
    s=O['claim:'+cid]
    rows={r[0]:r[1:] for r in re.findall(r'^\s*(t1|epi)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$',s,re.M)}
    out=one(r'Outcome under the main reading \(anatomical route\): (.*)',s); e=C[cid]['expected']
    rd,asm=readings(s); a,b=rows['t1'],rows['epi']
    ok=eval(one(r'main readings: (\{.*\})',s))['t1']
    up=re.search(r'FC rises: (\d+) of (\d+)',s)
    t=(f"Through the anatomical image (main reading) mean FC goes from {f(a[1])} to {f(a[2])} (paper {e[0]['value']} to {e[1]['value']}; {'both within' if ok else 'not both within'} tolerance), "
       f"paired t = {f(a[3])}, p {pv(a[4])}, and rises in {up[1]} of {up[2]} patients. Directly from the functional image it goes from {f(b[1])} to {f(b[2])}, p {pv(b[4])}. {rd}{weak(s)}{extra}")
    put(cid,out,t,[round(float(a[1]),2),round(float(a[2]),2)],asm)
SP=r'^\s*(t1|epi)\s+(True|False)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(?:(\d\.\d+)\s+)?(True|False)\s+(True|False)\s*$'
def corr(cid,extra=''):
    s=O['claim:'+cid]; g=re.findall(SP,s,re.M); out=one(r'Outcome under the main reading \(anatomical route\): (.*)',s)
    rd,asm=readings(s)
    def line(r): return f"{r[2]} with {r[3]} {f(r[7])} (paper {r[6]}), p {pv(r[8])}"+(f", exact p {pv(r[9])}" if r[9] else '')+f", N = {r[5]}"
    a=[r for r in g if r[0]=='t1' and r[1]=='False']; b=[r for r in g if r[0]=='epi' and r[1]=='False']
    t="Spearman coefficients in the main reading are "+'; '.join(map(line,a))+'. Directly from the functional image they are '+', '.join(f"{f(r[7])} (p {pv(r[8])})" for r in b)+f'. {rd}{extra}'
    put(cid,out,t,[round(float(r[7]),3) for r in a],asm)
# ---- study 1
s=O['claim:s1-components']
def comp(cid,n):
    s=O['claim:'+cid]; m=re.findall(r'(t1|epi): minimal description length, mean (\S+),.*\n\s+accepted components: (\{.*?\})',s); d={r:(float(x),eval(k)) for r,x,k in m}
    return d,one(r'Outcome: (.*)',s),re.search(r'fair quality: (\d+) of (\d+) ; direct route (\d+)',s).groups()
d,out,q=comp('s1-components',1)
put('s1-components',out,f"The estimate is a mean of {d['epi'][0]:.1f} components for the images normalised directly and {d['t1'][0]:.1f} through the anatomical image (paper 20, tolerance 2). With 20 extracted, the tissue rule accepts {d['epi'][1]['signed']} (signed) or {d['epi'][1]['absolute']} (absolute) by the direct route and {d['t1'][1]['signed']} or {d['t1'][1]['absolute']} by the anatomical one (paper 11, tolerance 1.1). Both numbers are within tolerance under one reading, the direct route with signed correlations, giving 45 pairs where the paper has 55, and that is what the criterion asks. The other three readings match the estimate only, among them the anatomical route that the pair claims use. Of the paper's 11 components {q[0]} have a counterpart of fair quality by the anatomical route and {q[2]} by the direct one; the mean template correlation is 0.53 against the paper's 0.62.",[d['epi'][0],d['epi'][1]['signed']],False,["The measured values are those of the one reading that matches, normalisation of the functional images directly (O2 b) with signed tissue correlations (O4 a)."])
s=O['claim:s1-seven-pairs-five-after-motion']
r={(a,b):x for a,b,*x in re.findall(r'^\s*(t1|epi)\s+(signed|absolute|matched) 3 s\s+r Student absolute\s+(\d+)\s+(\d+)\s+(\S+)\s+(\d+)\s+(\S+)\s*$',s,re.M)}
a,b,m,e=r['t1','signed'],r['epi','signed'],r['t1','matched'],r['epi','matched']
g=re.search(r'Over (\d+) readings: significant pairs (\d+) to (\d+), still significant (\d+) to (\d+)',s).groups()
put('s1-seven-pairs-five-after-motion',one(r'Outcome: (.*)',s),f"In the main reading {a[1]} of {a[0]} pairs differ at p < 0.05 ({a[2]} expected by chance) and {a[3]} still do after the motion rule, which keeps {a[4]}% of the data units (paper 7 of 55, then 5, with 85.8% kept). The direct route gives {b[1]} of {b[0]} and {b[3]}. Over {g[0]} readings the counts run from {g[1]} to {g[2]} and from {g[3]} to {g[4]}, and no reading puts either within tolerance (6.3 to 7.7 and 4.5 to 5.5). As a variant, the 55 pairs of the 11 components matched to the paper's, whatever the tissue rule says of them, give {m[1]} and {m[3]} by the anatomical route and {e[1]} and {e[3]} by the direct one, with 2.8 expected by chance.",[int(a[1]),int(a[3])],False)
for c in ('s1-dmn-lfr-ic1-ic9','s1-dmn-ecn-ic11-ic13','s1-visual-audial-ic5-ic8','s1-rfr-cerebellum-ic2-ic20','s1-within-dmn-ic1-ic16','s1-dmn-lfr-ic9-ic16'): between(c)
between('s1-dmn-language-ic11-ic17',' On the printed means and SDs giving t near -1.7 where the paper prints -2.13, our t is nearer to the first.')
between('s1-visual-language-ic5-ic17',' The difference after the motion rule and both means hold; the part that fails is that the paper finds no significant difference with all cases, and here there is one.')
s=O['claim:s1-dmn-lfr-most-discriminating']
r=re.findall(r'^\s*(t1|epi)\s+signed 3 s\s+r Student\s+(\d+)\s+(\d+)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)',s,re.M)
put('s1-dmn-lfr-most-discriminating',one(r'Outcome under the main reading: (.*)',s),f"In the main reading pairs 1-9 and 9-16 rank {r[0][2]} and {r[0][3]} of {r[0][1]} by p-value; the smallest belongs to {r[0][4]} (t = {f(r[0][5])}, p {pv(r[0][6])}). By the direct route they rank {r[1][2]} and {r[1][3]} of {r[1][1]}. In none of {one(r'Over (\d+) readings',s)} readings does either pair come first with FC higher in DEP; the best rank is {one(r'best rank of either pair (\d+)',s)}.",None,False,["Pairs 1-9 and 9-16 are ranked even where the tissue rule would drop one of their components."])
s=O['claim:s1-zsrds-dmn-lfr-combined']; corr('s1-zsrds-dmn-lfr-combined',' Pair 9-16 shows the printed relation and 1-9 does not; the three other pairs are not significant, as the paper says. Leaving out motion-correlated data does not change which pairs are significant by the anatomical route.')
A['s1-zsrds-dmn-lfr-combined']['measured']=A['s1-zsrds-dmn-lfr-combined']['measured'][:2]
s=O['claim:s1-no-correlation-within-groups']; g=[x for x in re.findall(SP,s,re.M) if x[0]=='t1' and x[1]=='False']; rd,asm=readings(s)
sm=eval(one(r'all cases: (\{.*\})',s))
put('s1-no-correlation-within-groups',one(r'Outcome under the main reading \(anatomical route\): (.*)',s),"None of the ten tests is significant in the main reading. In DEP the coefficients are "+', '.join(f"{r[2]} {f(r[7])}" for r in g[:5])+f" (N = {g[0][5]}, smallest p {pv(sm['t1','depr'])}) and in HC "+', '.join(f"{r[2]} {f(r[7])}" for r in g[5:])+f" (N = {g[5][5]}, smallest p {pv(sm['t1','control'])}). By the direct route the smallest p-values are {sm['epi','depr']:.3f} and {sm['epi','control']:.3f}. {rd} With {g[5][5]} controls only a coefficient of about 0.47 or more would be significant, and that of 9-16 in HC (0.45) is close to it, so the absence is weak evidence.",None,asm)
# ---- study 2
d,out,q=comp('s2-components',2)
put('s2-components',out,f"The estimate is a mean of {d['t1'][0]:.1f} components through the anatomical image and {d['epi'][0]:.1f} by the direct route (paper 17, tolerance 1.7). The tissue rule accepts {d['t1'][1]['signed']} of 17 (signed) or {d['t1'][1]['absolute']} (absolute) and by the direct route {d['epi'][1]['signed']} or {d['epi'][1]['absolute']} (paper 13, tolerance 1.3), so the count is outside tolerance under every reading. Of the paper's 13 components {q[0]} have a counterpart of fair quality by the anatomical route and {q[2]} by the direct one; the mean template correlation is 0.45 against the paper's 0.60.",[d['t1'][0],d['t1'][1]['signed']])
for c in C:
    if re.match(r's2-(nt|tr|cbt|nfb)-ic',c):
        change(c,{'s2-cbt-ic1-ic3':' The rise and both means hold. The paper reports it as short of significance (p = 0.051), and here it is significant, which is the part that fails.',
                  's2-tr-ic5-ic13':' The direct route finds the printed rise and the anatomical route does not.','s2-cbt-ic5-ic13':' The direct route finds the printed rise and the anatomical route does not.'}.get(c,''))
s=O['claim:s2-decrease-untreated-increase-treated']
r={(a,b):list(map(int,x)) for a,b,*x in re.findall(r'^\s*(t1|epi)\s+(signed|absolute|matched) 3 s\s+r\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)',s,re.M)}
a,b=r['t1','signed'],r['epi','signed']; g=re.search(r'Over (\d+) readings, \(a\): (\{.*?\}) \(b\): (\{.*?\})',s).groups()
say=lambda q:', '.join(f'{v} {k}' for k,v in eval(q).items())
put('s2-decrease-untreated-increase-treated',one(r'Outcome under the main reading: (.*)',s),f"In the main reading {a[1]} of {a[0]} pairs change in the untreated group, {a[1]-a[2]} of them falling, and {a[3]} changes in the treated group, falling, not rising; no pair changes in both ({one(r'p < 0.05: (\S+)',s)} pairs expected by chance in each group). By the direct route {b[1]} pairs change in the untreated group and {b[3]} in the treated one, {b[4]} of them rising. Over {g[0]} readings, reading (a) gives {say(g[1])} and reading (b) {say(g[2])}. The counts are about what chance gives, so they say little about direction.",None,True)
corr('s2-nt-change-correlations'); corr('s2-nt-baseline-correlations'); corr('s2-cbt-baseline-correlation')
s=O['claim:s2-cbt-no-change-correlations']; g=re.search(r'Tests: (\d+) ; significant under the main reading: (\d+) ; expected by chance: (\S+) ; with exact p < 0.05: (\d+)',s).groups()
rows=re.findall(r'^\s*(\d+-\d+)\s+(BDI|ZSRDS|MADRS) (change|baseline)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$',s,re.M); h=[x for x in rows if float(x[5])<0.05]
say=lambda x:f"{x[0]} with {x[1]} {f(x[4])} (p {pv(x[5])}, exact p {pv(x[6])}, N = {x[3]})"
put('s2-cbt-no-change-correlations',one(r'Outcome under the main reading \(anatomical route\): (.*)',s),f"{g[1]} of {g[0]} tests are significant in the main reading, where chance gives {g[2]}: {'; '.join(map(say,h))}. The paper prints one coefficient, 3-17 with ZSRDS (-0.158); here it is {f([x for x in rows if x[0]=='3-17' and x[1]=='ZSRDS'][0][4])}. {readings(s)[0]} With 5 or 6 patients and 36 tests the t approximation is expected to cross 0.05 about twice, and {g[3]} tests have an exact permutation p below 0.05, so this outcome is about the test and no evidence that the changes are related.".replace(' 0 tests have',' no tests have'),None,readings(s)[1])
corr('s2-nfb-change-correlations')
corr('s2-nfb-baseline-correlations',' The one coefficient that meets the criterion, 10-12 with MADRS, rests on 3 patients. Three ranks give exactly 1 or -1 by chance once in three, and the t approximation then gives p = 0, so it carries almost no evidence.')
def absent(cid,head,tail):
    s=O['claim:'+cid]; rows=re.findall(r'^\s*(\d+-\d+)\s+(BDI|ZSRDS|MADRS)\s+(change|baseline)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$',s,re.M)
    say=lambda x:f"{x[2]} with {x[1]} {f(x[4])} (p {pv(x[5])}"+(f", exact p {pv(x[6])}" if x[6]!='NaN' else '')+f", N = {x[3]})"
    rd,asm=readings(s); put(cid,one(r'Outcome under the main reading \(anatomical route\): (.*)',s),head(rows,say)+' '+rd+' '+tail,None,asm)
absent('s2-nfb-smn-unrelated-to-outcome',lambda r,say:"The coefficients of pair 13-14 are "+'; '.join(map(say,r))+'.',"Two are significant by the paper's test. The MADRS one rests on 3 patients and is exactly -1. That of the change with BDI over 6 patients is significant by the exact test too, so the outcome stays without MADRS in the main reading; by the direct route it does not (18 of 20 readings reproduced without MADRS).")
absent('s2-dmn-ecn-unrelated-to-outcome',lambda r,say:"In the combined treatment group the coefficients of pair 11-16 are "+'; '.join(map(say,r[:6]))+'. In the neurofeedback group they are '+'; '.join(map(say,r[6:]))+'.',"The only significant one in the main reading is a coefficient of exactly 1 over the 3 neurofeedback patients with MADRS at both times, where the exact p is 0.333. Without it the main reading gives reproduced, so the outcome comes from the t approximation at N = 3 and is no evidence of a relation.")
corr('s2-tr-change-correlations'); corr('s2-tr-baseline-correlations',' One of three relations is found, that of 10-12 with ZSRDS, and only by the anatomical route. IC12 of study 2 has no real counterpart here (template r 0.01), so this one coefficient does not concern the paper\'s within-DMN pair.')
s=O['claim:s2-untreated-mostly-improve']; g=re.search(r'on BDI (\d+) of (\d+), on ZSRDS (\d+) of \d+, on both (\d+) of',s).groups()
put('s2-untreated-mostly-improve',one(r'Outcome: (.*)',s),f"{g[0]} of {g[1]} patients improve on BDI, {g[2]} of {g[1]} on ZSRDS and {g[3]} of {g[1]} on both, so readings (a) and (b) both hold. One of the 15 untreated patients has no second scores.")
s=O['claim:s2-symptoms-improve-both-conditions']; r=re.findall(r'^\s*(NT|TR)\s+(\S+)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)',s,re.M)
say=lambda x:f"{x[1]} {f(x[5],1)} (95% CI {f(x[6],1)} to {f(x[7],1)}, N = {x[2]})"
put('s2-symptoms-improve-both-conditions',one(r'Outcome: (.*)',s),"Every mean score falls. Untreated, "+' and '.join(say(x) for x in r if x[0]=='NT')+"; treated, "+', '.join(say(x) for x in r if x[0]=='TR')+". The criterion asks for the direction only. The intervals of both scales in the untreated group and of ZSRDS in the treated group include zero.")
s=O['claim:two-pairs-shared-between-studies']; m=eval(one(r't1, unthresholded: map correlations (\{.*?\})',s)); e=eval(one(r'epi, unthresholded: map correlations (\{.*?\})',s)); v=list(m.values()); w=list(e.values())
put('two-pairs-shared-between-studies',one(r'Outcome under the main reading: (.*)',s),f"In the main reading the map correlations are {f(v[0])}, {f(v[1])}, {f(v[2])} and {f(v[3])} (paper 0.85, 0.41, 0.57, 0.63) and by the direct route {', '.join(f(x) for x in w[:3])} and {f(w[3])}. The DMN components (IC1 with IC10) and the executive control ones (IC13 with IC11) do correspond between the studies; the counterparts of IC16 and IC11 of study 1 do not correspond to those of IC12 and IC16. Neither pair 1-16 nor 11-13 is significant in study 1 in the main reading, and by the direct route 11-13 is but 11-16 does not change in study 2. All {one(r'Over (\d+) readings',s)} readings give this outcome.",v)
s=O['claim:no-result-survives-correction']; t1,ep=s.split('epi signed')[0],s.split('epi signed')[1]
def low(x,fam): return re.search(re.escape(fam)+r'\s+(\S+)\s+(\S+)\s+(\d+)\s+(True|False)\s+(True|False)',x).groups()
a,b,c=low(t1,'study 1, groups'),low(ep,'study 1, groups'),low(ep,'study 2, TR'); g=re.search(r'Over (\d+) readings: (\{.*?\})',s).groups(); assert 'True' not in [z for fam in ('study 1, groups','study 2, NT','study 2, TR','study 2, CBT','study 2, NFB','Table 4 correlations','correlations, NT','correlations, CBT','correlations, NFB','correlations, TR') for x in (t1,ep) for z in low(x,fam)[4:]]
l=lambda x,q:f"{float(low(x,q)[0]):.4f}"
put('no-result-survives-correction',one(r'Outcome under the main reading: (.*)',s),f"In the main reading one between-group test of study 1 passes the bound, IC5 with IC20, p = {float(a[0]):.5f} against 0.05/{a[2]} = {float(a[1]):.5f}. No test of study 2 does (smallest p {l(t1,'study 2, NT')} untreated, {l(t1,'study 2, TR')} treated, {l(t1,'study 2, CBT')} CBT, {l(t1,'study 2, NFB')} neurofeedback), nor any correlation (smallest {l(t1,'Table 4 correlations')} in study 1 and {l(t1,'correlations, TR')} in study 2, with coefficients of exactly 1 or -1 judged on the exact p, 0.333). By the direct route the smallest p of study 1 is {float(b[0]):.4f} (bound {float(b[1]):.4f}) and one test in the treated group passes, p = {float(c[0]):.5f} against {float(c[1]):.5f}. Over {g[0]} readings, {', '.join(f'{v} give {k}' for k,v in eval(g[1]).items())}. The bound follows the number of pairs accepted here, as the criterion says. Under the paper's own bounds, 0.05/55 and 0.05/78, no test of either route passes in the main lag reading, so the outcome is close to the line.",None,True)
miss=set(C)-set(R); assert not miss,miss
json.dump(R,open(D+'/results.json','w'),indent=1); json.dump(A,open(D+'/outcomes.json','w'),indent=1)
from collections import Counter; print(Counter(v['outcome'] for v in A.values()),sum(v['assumed'] for v in A.values()))
if '-v' in sys.argv:
    for k in C: print('#',k,'|',A[k]['assumed'],A[k]['measured'],'\n ',R[k])
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
time $TMPDIR/v/bin/python $TMPDIR/b/dev.py $TMPDIR; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/header.py <<'E'
import json,os,yaml
D=os.path.dirname(os.path.abspath(__file__)); C=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']
A=json.load(open(D+'/outcomes.json'))
rows='\n'.join(f"| `{c['id']}` | {', '.join(d.split('-')[1] for d in c['datasets'])} | tested |" for c in C)
open(D+'/header.md','w').write(f'''# Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

**Paper.** Bezmaternykh DD, Melnikov ME, Savelov AA, et al. Brain Networks Connectivity in Mild to Moderate Depression:
Resting State fMRI Study with Implications to Nonpharmacological Treatment. Neural Plasticity 2021, 8846097,
[doi:10.1155/2021/8846097](https://doi.org/10.1155/2021/8846097).

**Data.** Study 1 is OpenNeuro ds002748, snapshot 1.0.5 (doi:10.18112/openneuro.ds002748.v1.0.5), with 51 patients and 21
healthy controls scanned once. Study 2 is OpenNeuro ds003007, snapshot 1.0.1 (doi:10.18112/openneuro.ds003007.v1.0.1), with 29
patients scanned twice. The paper cites no version of either. These are the most recent published snapshots, which is
what the protocol asks for in that case, and their counts match the paper's. Files are listed and read
through the addresses each snapshot gives, without an account, and nothing is stored.

**Claims.** From `claims/bezmaternykh-2021.yaml`, written from the full text on PubMed Central (PMC7822653). "M" and "O" numbers
below are the methods and open details listed in its opening comment.

**How it is done.** The paper used SPM12, GIFT 3.0a and the FNC toolbox, which need MATLAB. Their steps are
re-implemented in `rsn.py`, from the source of SPM12 and GIFT where they can be read. Where the paper leaves a
detail open, every reading the claims file lists is run. When they differ, one is adopted as an assumption.

**Main reading and its assumptions.**

1. Normalisation through the anatomical image (O2 a). The paper calls it "the reference anatomical image" (Methods 2.3,
   paragraph 1). The other reading takes the functional images to the template directly.
2. Time courses are detrended as GIFT does by default when it reads fMRI time courses. The paper does not mention it. It is
   assumed because the paper's motion rule kept 85.8% of the data units (Methods 2.3, paragraph 5), and the same rule
   keeps a share near that only after detrending (shown below). This was settled after connectivity without
   detrending had been seen. The results without it stay among the readings.
3. The time shift is searched up to 3 s (O6 a). The FNC toolbox is no longer served. GIFT's defaults file gives this value as "Same as
   in the FNC toolbox". Shifts up to 1 and 2 TR and a low-pass filter are the other readings.
4. Raw coefficients (O7 a), Student's test (O8 a), absolute correlation with motion (O9 a), signed tissue correlations (O4 a), and the best
   match by template and anatomy (O5 a), the first-listed readings.
5. A component of the paper that has no good counterpart here is still given its best match, as O5 has no lower bound. A gate that would
   have blocked such claims was tried while preparing and dropped, after connectivity had been seen. The quality of each match is printed with each claim.

The seeds of the ICA are those of `s1-components` and `s2-components`, and four more each. The registration programs use the fixed seed 1, a
setting that belongs to no claim.

| Claim | Dataset | Status |
|---|---|---|
{rows}
''')
open(D+'/data.md','w').write('''What the checks show.

- The counts agree with the paper: 51 patients and 21 controls, and 29 patients twice (15 untreated, 8 CBT, 6 neurofeedback).
  Table 1's values from the tables of participants are close to the paper's.
- Every run keeps 95 volumes after the first five, with 25 slices at a TR of 2.5 s, taken in ascending order by the
  sidecar's slice times. That settles the slice order (O2 a).
- No run moves more than 2 mm or 2 degrees from its first volume. By the range over the run one of study 1 does, sub-09 (2.07 mm),
  the same recording as sub-12, first session, of study 2. So the person the paper excluded for motion is not among those deposited, or the limit
  was applied otherwise. The one excluded for artifacts cannot be identified. The main reading is O1 (a), 51 patients.
- No recording is deposited twice within a dataset. Between the datasets 26 are, under different subject numbers.
''')
n={k:sum(v['outcome']==k for v in A.values()) for k in ('reproduced','partially_reproduced','not_reproduced')}
tab='\n'.join(f"| `{c['id']}` | {A[c['id']]['outcome'].replace('_',' ')}{' (assumption)' if A[c['id']]['assumed'] else ''} |" for c in C)
open(D+'/summary.md','w').write(f'''## Summary

Of {len(C)} claims, {n['reproduced']} are reproduced, {n['partially_reproduced']} partially reproduced and {n['not_reproduced']} not reproduced. None is blocked. "(assumption)"
marks an outcome that differs between readings of a detail the paper leaves open.

| Claim | Outcome |
|---|---|
{tab}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**What holds.** The estimated number of components is near the paper's in both studies. Several networks, such as the default mode,
visual, audial and frontoparietal ones, are found with template correlations near the paper's. The rise in connectivity between the medial visual and occipital pole
components after treatment is found by both routes, though our occipital pole component is a weak match. Depression scores fall in treated and untreated patients.

**What does not.** Most of the paper's pairs do not differ between groups or change over time here. In study 1 only pair 5-17 keeps its difference in the main
reading. The number of significant pairs is close to what chance gives, and few single results are the same by the two normalisation routes.

**Differences from the paper's method.**

- The software is a re-implementation, with ANTs for normalisation. GIFT and SPM12 were read, not run.
- An ICA depends on its input. The components are not the paper's: four of study 2 (IC3, IC12, IC14, IC17) and two of study 1 (IC11, IC16)
  have poor counterparts by the anatomical route, and the claims on them test little more than that.
- The Stanford maps are not served any more, so IC11 and IC17 of study 1, and IC14 and IC17 of study 2, are matched by region alone.
- The second session of the untreated patients has no anatomical image. The first one is used.
- Detrending, the bound of the time shift and the normalisation route are assumptions.

**Correlations in small groups.** Five claims rest on 3 to 6 patients. With three patients a rank correlation is 1 or -1 once in three times
by chance, and the usual p-value is then 0. Outcomes there follow the criterion, and the exact p-values beside them show how little they mean.

**The datasets.** The recordings are readable, and their counts and settings agree with the paper except where listed.

- The questionnaire scores of ds002748 sub-51 and ds003007 sub-28 are identical in every column compared, but their anatomical images are of different heads and their ages differ. One of the
  two rows carries another person's scores, or one of the two sets of images is filed under the wrong number.
- 26 first sessions of ds003007 are the same recordings as runs of ds002748 under other subject numbers. Neither dataset says so.
- Two of the shared recordings have different position headers in the two datasets.
- The untreated patients have no second anatomical image, and only 3 neurofeedback patients have MADRS twice, where the paper has 4 to 6.
- The anatomical images are skull-stripped, which is not stated. The scan is 250 s long, where the paper says 6 minutes.
''')
E
echo written; grep -n "MADRS\|participants" paper/10.1155-2021-8846097.txt | sed -n 1,12p | cut -c1-700
```

```
finding-sub51-sub28 64 s
- 243 s
claim:two-pairs-shared-between-studies 50 s

real	6m57.334s
user	16m57.254s
sys	0m12.472s
Thu Dec 31 12:40:14 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=$TMPDIR/v/bin/python; sed -i 's/The number of significant pairs is close to what chance gives, and few single results are the same by the two normalisation routes\./The number of significant pairs is at or little above what chance gives. Apart from the medial visual and occipital pole pair, no significant result of a pair claim is found by both normalisation routes./' $TMPDIR/b/header.py
$P $TMPDIR/b/texts.py $TMPDIR/b/out.txt -v && $P $TMPDIR/b/header.py && $P $TMPDIR/b/build.py; grep -c "FAIL\|Traceback" $TMPDIR/b/out.txt; grep -n "Range of r over" $TMPDIR/b/out.txt | head -3 | cut -c1-300; grep -A14 "^epi signed" $TMPDIR/b/out.txt
```

```
Counter({'not_reproduced': 35, 'partially_reproduced': 7, 'reproduced': 5}) 23
# s1-components | False [18.31, 10] 
  reproduced.** The estimate is a mean of 18.3 components for the images normalised directly and 19.0 through the anatomical image (paper 20, tolerance 2). With 20 extracted, the tissue rule accepts 10 (signed) or 4 (absolute) by the direct route and 9 or 7 by the anatomical one (paper 11, tolerance 1.1). Both numbers are within tolerance under one reading, the direct route with signed correlations, giving 45 pairs where the paper has 55, and that is what the criterion asks. The other three readings match the estimate only, among them the anatomical route that the pair claims use. Of the paper's 11 components 9 have a counterpart of fair quality by the anatomical route and 8 by the direct one; the mean template correlation is 0.53 against the paper's 0.62.
# s1-seven-pairs-five-after-motion | False [4, 3] 
  not reproduced.** In the main reading 4 of 36 pairs differ at p < 0.05 (1.8 expected by chance) and 3 still do after the motion rule, which keeps 84.0% of the data units (paper 7 of 55, then 5, with 85.8% kept). The direct route gives 3 of 45 and 2. Over 160 readings the counts run from 0 to 4 and from 0 to 4, and no reading puts either within tolerance (6.3 to 7.7 and 4.5 to 5.5). As a variant, the 55 pairs of the 11 components matched to the paper's, whatever the tissue rule says of them, give 4 and 3 by the anatomical route and 8 and 6 by the direct one, with 2.8 expected by chance.
# s1-dmn-lfr-ic1-ic9 | True [-0.07, 0.05] 
  not reproduced.** Through the anatomical image (main reading) mean FC is -0.07 in HC and 0.05 in DEP (paper -0.09 and 0.14; not both within tolerance), t = -1.43, p = 0.157 with all cases and p = 0.541 after the motion rule. Directly from the functional image it is 0.12 and 0.22, p = 0.194 and 0.236. Over the 160 readings the anatomical route gives 60 not reproduced, 20 partially reproduced, and the direct route 80 not rep
[... 111 more lines not kept]
```

**Agent**

Texts read correctly against the output. Two claims don't yet print their result under the five seeds, which the protocol requires. I'll add that and test only the affected cells.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/b/'
s=open(T+'build.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# two pairs: k-th seed
rep('def maps_of(study, route, cut):\n    out, mask = ica[study, route]\n    r = out[S[study].seeds[0]]','def maps_of(study, route, cut, k=0):\n    out, mask = ica[study, route]\n    r = out[S[study].seeds[k]]')
rep('mo="absolute", show=False):\n    (a, m1), (b, m2) = maps_of(1, route, cut), maps_of(2, route, cut)','mo="absolute", show=False, k=0):\n    (a, m1), (b, m2) = maps_of(1, route, cut, k), maps_of(2, route, cut, k)')
rep('x, y = s1.match[route, how, s1.seeds[0]].component, s2.match[route, how, s2.seeds[0]].component','x, y = s1.match[route, how, s1.seeds[k]].component, s2.match[route, how, s2.seeds[k]].component')
rep('F, G = s1.fc[route, lag, s1.seeds[0]], s2.fc[route, lag, s2.seeds[0]]','F, G = s1.fc[route, lag, s1.seeds[k]], s2.fc[route, lag, s2.seeds[k]]')
rep('flag = s1.flags[route, mo, s1.seeds[0], rsn.LAGS[lag][1]]','flag = s1.flags[route, mo, s1.seeds[k], rsn.LAGS[lag][1]]')
rep('                v, k = F[:, x[i], x[j]], ~(flag[:, x[i]] | flag[:, x[j]])\n                if rsn.ttest(v[hc], v[~hc], var == "Student")[1] < 0.05 and rsn.ttest(v[hc & k], v[~hc & k], var == "Student")[1] < 0.05:',
    '                v, keep = F[:, x[i], x[j]], ~(flag[:, x[i]] | flag[:, x[j]])\n                if rsn.ttest(v[hc], v[~hc], var == "Student")[1] < 0.05 and rsn.ttest(v[hc & keep], v[~hc & keep], var == "Student")[1] < 0.05:')
rep('    if show:\n        print(f"{route}, {\'t > 2\'','    if show == "values":\n        return out, [round(float(v), 3) for v in r]\n    if show:\n        print(f"{route}, {\'t > 2\'')
rep('print("Outcome under the main reading:", shared("t1", "anatomy", rsn.MAIN_LAG, False))','print("Main reading under five seeds, outcome and map correlations:", [shared("t1", "anatomy", rsn.MAIN_LAG, False, show="values", k=k) for k in range(5)])\nprint("Outcome under the main reading:", shared("t1", "anatomy", rsn.MAIN_LAG, False))')
# ranking
rep('print("Outcome under the main reading:", rank.outcome[0])','''five = []
for seed in s1.seeds:
    m = s1.match["t1", "anatomy", seed].component
    q = rsn.allpairs(s1, "t1", "matched", seed=seed).sort_values("p").reset_index(drop=True)
    place = lambda i, j: int(q.index[((q.a == m[i]) & (q.b == m[j])) | ((q.a == m[j]) & (q.b == m[i]))][0]) + 1
    five.append((place(1, 9), place(9, 16)))
print("Ranks of 1-9 and 9-16 among the 55 matched pairs, anatomical route, under five seeds:", five)
print("Outcome under the main reading:", rank.outcome[0])''')
open(T+'build.py','w').write(s)
d=open(T+'dev.py').read()
d=d.replace("tag=(c['metadata'].get('tags') or ['-'])[0]; b","tag=(c['metadata'].get('tags') or ['-'])[0]\n        if len(sys.argv)>2 and (tag.startswith('finding') or tag.startswith('claim')) and tag not in sys.argv[2:]: continue\n        b").replace("log=open(T+'/b/out.txt','w')","log=open(T+('/b/part.txt' if len(sys.argv)>2 else '/b/out.txt'),'w')")
open(T+'dev.py','w').write(d)
t=open(T+'texts.py').read()
t=t.replace("[round(float(a[0]),2),round(float(a[1]),2)]","[round(float(a[0]),2)+0.0,round(float(a[1]),2)+0.0]").replace("[round(float(a[1]),2),round(float(a[2]),2)]","[round(float(a[1]),2)+0.0,round(float(a[2]),2)+0.0]").replace("The counts are about what chance gives, so","The counts are not far from what chance gives, so")
open(T+'texts.py','w').write(t)
E
grep -n "def allpairs" -A22 entries/bezmaternykh-2021/rsn.py
ls $TMPDIR/v/lib/python3*/site-packages | grep -i nbformat; for p in python3 uv; do which $p; done; head -5 ~/.bash_history 2>/dev/null; python3 -c "import nbformat"; ls $TMPDIR
```

```
Thu Dec 31 12:40:48 UTC 2026
855:def allpairs(st, norm="t1", how="signed", lag=MAIN_LAG, seed=None, scale="r", var="Student", motion="absolute", groups=None):
856-    """Test every pair of the chosen components. Study 1 gives p for all cases and after M9; study 2 the paired test
857-    in `groups`. Table with component indices a, b, the statistic (HC minus DEP, or first minus second), and p."""
858-    seed = st.seeds[0] if seed is None else seed
859-    c = comps(st, norm, how, seed)
860-    F = st.fc[norm, lag, seed]
861-    F = np.arctanh(np.where(np.abs(F) < 1, F, 0)) if scale == "z" else F
862-    rows = []
863-    if st.number == 1:
864-        hc = (st.table.group == "control").values
865-        flag = st.flags[norm, motion, seed, LAGS[lag][1]]
866-    else:
867-        who = st.table.group.isin(groups).values
868-        pre, post = (st.table.session == "ses-pre").values & who, (st.table.session == "ses-post").values & who
869-    for x in range(len(c)):
870-        for y in range(x + 1, len(c)):
871-            v = F[:, c[x], c[y]]
872-            if st.number == 1:
873-                k = ~(flag[:, c[x]] | flag[:, c[y]])
[... 1015 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/b/build.py && time $TMPDIR/v/bin/python $TMPDIR/b/dev.py $TMPDIR claim:s1-dmn-lfr-most-discriminating claim:two-pairs-shared-between-studies; grep -n "five seeds\|under the main" $TMPDIR/b/part.txt | cut -c1-600; df -h $TMPDIR | tail -1; date -u
```

**Agent calls Bash**

```bash
cat > entries/bezmaternykh-2021/requirements.in <<'E'
antspyx
matplotlib
nibabel
numpy
pandas
scipy
E
cat > entries/bezmaternykh-2021/entry.yaml <<'E'
schema_version: 1
name: bezmaternykh-2021
type: reproduction
title: Resting networks in mild to moderate depression (Bezmaternykh et al. 2021)
description: Tests the findings of Bezmaternykh et al. (2021) on OpenNeuro ds002748 (51 patients and 21
  healthy controls) and ds003007 (29 patients scanned twice, with and without treatment). It repeats the
  preprocessing, the group independent component analysis and the correlations between component time
  courses in Python, compares them between groups and between sessions, and relates them to depression
  scores.
license: Apache-2.0
notebooks:
- path: reproduce_bezmaternykh_2021.ipynb
  title: Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007
  runtime_minutes: 47
helpers:
- rsn.py
related:
- id: openneuro:ds002748/1.0.5
  relation: uses_data
- id: openneuro:ds003007/1.0.1
  relation: uses_data
- id: doi:10.1155/2021/8846097
  relation: reproduces
E
touch entries/bezmaternykh-2021/README.md
python tools/entry.py lock entries/bezmaternykh-2021 2>&1 | tail -5; cat entries/bezmaternykh-2021/entry.yaml | tail -5; grep "^[a-z].*==" entries/bezmaternykh-2021/requirements.lock.txt; $TMPDIR/v/bin/python -V; $TMPDIR/v/bin/python -c "
import importlib.metadata as m
for p in 'antspyx matplotlib nibabel numpy pandas scipy'.split(): print(p,m.version(p))"
```

```
171 cells
- 247 s
claim:two-pairs-shared-between-studies 51 s

real	5m15.344s
user	12m44.731s
sys	0m7.071s
157:Ranks of 1-9 and 9-16 among the 55 matched pairs, anatomical route, under five seeds: [(14, 18), (14, 18), (14, 18), (14, 18), (14, 18)]
158:Outcome under the main reading: not reproduced
185:Main reading under five seeds, outcome and map correlations: [('not reproduced', [0.972, -0.095, -0.376, 0.915]), ('not reproduced', [0.972, -0.095, -0.377, 0.915]), ('not reproduced', [0.972, -0.095, -0.376, 0.915]), ('not reproduced', [0.972, -0.095, -0.376, 0.915]), ('not reproduced', [0.972, -0.095, -0.376, 0.915])]
186:Outcome under the main reading: not reproduced
/dev/root       145G   71G   74G  50% /tmp/claude-1001
Thu Dec 31 12:46:08 UTC 2026
```

```
wrote bezmaternykh-2021/requirements.lock.txt (Python 3.13, with hashes)
  relation: uses_data
- id: openneuro:ds003007/1.0.1
  relation: uses_data
- id: doi:10.1155/2021/8846097
  relation: reproduces
antspyx==0.6.3 \
certifi==2026.11.20 \
charset-normalizer==3.5.3 \
cloudpickle==3.1.3 \
contourpy==1.4.0 \
cycler==0.12.1 \
fonttools==4.69.1 \
formulaic==1.2.2 \
idna==3.22 \
interface-meta==2.0.1 \
joblib==1.6.0 \
kiwisolver==1.5.1 \
matplotlib==3.11.2 \
narwhals==2.31.0 \
[... 26 more lines not kept]
```

**Agent**

Stable across seeds, and the locked versions match the ones I developed with. Next: README, final build and the entry check, then the one full run from the archive.

**Agent calls Bash**

```bash
python3 $TMPDIR/b/texts.py $TMPDIR/b/out.txt && python3 $TMPDIR/b/header.py && python3 $TMPDIR/b/build.py && python3 - <<'E'
import json,os,yaml,textwrap
D=os.environ['TMPDIR']+'/b/'; A=json.load(open(D+'outcomes.json')); C=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']
def cell(o): return o['outcome'].replace('_',' ').capitalize()+(', on an assumption' if o['assumed'] else '')
import re
rows='\n'.join(f"| `{c['id']}` | {cell(A[c['id']])} |" for c in C)
n={k:sum(v['outcome']==k for v in A.values()) for k in ('reproduced','partially_reproduced','not_reproduced')}
open('entries/bezmaternykh-2021/README.md','w').write(f'''# Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

Tests the findings of [Bezmaternykh et al. (2021)](https://doi.org/10.1155/2021/8846097) on
[ds002748](https://openneuro.org/datasets/ds002748/versions/1.0.5) (resting state fMRI of 51 patients
with mild or moderate depression and 21 healthy controls) and
[ds003007](https://openneuro.org/datasets/ds003007/versions/1.0.1) (29 of the patients scanned twice,
untreated or before and after psychotherapy or neurofeedback). The images are preprocessed, split into
20 and 17 group independent components, matched to the paper's networks, and the correlations between
their time courses are compared between groups and sessions and with depression scores.

Of {len(C)} claims, {n['reproduced']} are reproduced, {n['partially_reproduced']} partially reproduced and {n['not_reproduced']} not reproduced. "On an assumption" marks
an outcome that differs between readings of a detail the paper leaves open.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper used SPM12, GIFT and the FNC toolbox, which need MATLAB; their steps are re-implemented
here. An independent component analysis depends on its input, and four of the paper's 13 components
of study 2 and two of its 11 of study 1 have no good counterpart in ours. Claims on those
components are weak tests of the paper.

Checks made on the data: the counts of patients, controls and sessions, the values of the paper's
Table 1, the acquisition settings and slice times, head motion, how well every image is aligned to the
template, and recordings deposited more than once within and between the two datasets. The problems
found are in the attempt record,
[`attempts/bezmaternykh-2021-01.yaml`](../../attempts/bezmaternykh-2021-01.yaml), with the reasons for
each outcome and the differences from the paper's method.

- `reproduce_bezmaternykh_2021.ipynb`: the analysis. It takes about 47 minutes with four processes, most
  of it reading and aligning the images.
- `rsn.py`: reading the snapshots, preprocessing, group independent component analysis with ICASSO,
  matching of components, lagged correlations and the tests. Its docstring says where each parameter
  comes from.
''')
E
grep -n "—\|rather\|–" entries/bezmaternykh-2021/{README.md,rsn.py,entry.yaml}; python3 - <<'E'
import json
s=''.join(''.join(c['source'])+'\n' for c in json.load(open('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))['cells'])
import re
for w in ('—','rather','PENDING','**Result: summary'): print(w,s.count(w))
E
python tools/entry.py check entries/bezmaternykh-2021 2>&1 | tail; date -u
```

```
Counter({'not_reproduced': 35, 'partially_reproduced': 7, 'reproduced': 5}) 23
171 cells
— 0
rather 0
PENDING 0
**Result: summary 0
0 error(s)
Thu Dec 31 12:46:32 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "^def scores" -A28 entries/bezmaternykh-2021/rsn.py; grep -n "SCORE =" -A3 entries/bezmaternykh-2021/rsn.py; grep -n "^def spearman" -A6 entries/bezmaternykh-2021/rsn.py
python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/b/'
s=open(T+'build.py').read()
a='md("## Both studies")'; assert s.count(a)==1
s=s.replace(a,"""md('''The scores of ds002748 sub-51 and ds003007 sub-28 are identical although the two are different people (see the data check), so
one of the two rows may be wrong. A variant without their scores shows whether the correlations depend on them.''')
code('''
kept = {1: s1.table.copy(), 2: s2.table.copy()}
def coefficients():
    a = {f"study 1, {i}-{j} ZSRDS": rsn.spearman(*rsn.scores(s1, i, j, "ZSRDS", ["control", "depr"]))[:3] for i, j in ((1, 9), (9, 16), (1, 16), (5, 8), (11, 13))}
    for g, i, j, s, k in (("NFB", 1, 3, "ZSRDS", "change"), ("NFB", 5, 13, "ZSRDS", "change"), ("NFB", 1, 3, "ZSRDS", "baseline"), ("NFB", 13, 14, "BDI", "change"),
                          ("TR", 1, 3, "BDI", "change"), ("TR", 1, 3, "ZSRDS", "change"), ("TR", 5, 11, "ZSRDS", "change"), ("TR", 10, 12, "ZSRDS", "baseline")):
        a[f"{g}, {i}-{j} {s} {k}"] = rsn.spearman(*rsn.scores(s2, i, j, s, GROUPS[g], k))[:3]
    return pd.DataFrame(a, index=["r", "p", "n"]).T
full = coefficients()
for st, who in ((s1, "sub-51"), (s2, "sub-28")):
    cols = [c for c in st.table if c.startswith(("Zung", "BDI", "MADRS"))]
    st.table[cols] = st.table[cols].astype(float)
    st.table.loc[st.table.participant_id == who, cols] = np.nan
part = coefficients()
s1.table, s2.table = kept[1], kept[2]
print(full.join(part, lsuffix=", all", rsuffix=", without").round(3).to_string())
''')
md("## Both studies")""")
open(T+'build.py','w').write(s)
h=open(T+'header.py').read()
b="- No recording is deposited twice within a dataset."; assert b in h
h=h.replace(b,"""- The study 2 analysis treats the two sessions of a number as one person. For the treated patients the two anatomical images
  show the same head (below). The untreated ones have one anatomical image, so for them this is assumed.
"""+b)
open(T+'header.py','w').write(h)
E
python3 $TMPDIR/b/header.py; python3 $TMPDIR/b/build.py; $TMPDIR/v/bin/python $TMPDIR/b/dev.py $TMPDIR none; tail -18 $TMPDIR/b/part.txt; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/ver.py <<'E'
import json,urllib.request
def q(ds,tag):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":'{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename id size}}}'%(ds,tag)}).encode(),{"content-type":"application/json"})
    d=json.load(urllib.request.urlopen(r,timeout=120)); return {f['filename']:(f['id'],f['size']) for f in d['data']['snapshot']['files']}
a=q('ds003007','1.0.1')
for t in ('1.0.0',):
    b=q('ds003007',t); print('ds003007',t,len(b),[k for k in a if a[k]!=b.get(k)][:20])
a=q('ds002748','1.0.5')
for t in ('1.0.0','1.0.4'):
    b=q('ds002748',t); ch=[k for k in a if a[k]!=b.get(k)]; print('ds002748',t,len(b),len(ch),ch[:12],'sub-51' in ' '.join(ch))
E
python3 $TMPDIR/b/ver.py
```

```
887:def scores(st, i, j, scale, groups, kind=None, fisher=False, clean=False, **reading):
888-    """The two variables of a score correlation. Study 1, FC and the baseline score. Study 2, baseline FC or its change
889-    (kind "baseline" or "change") and the change in score, both second minus first (O10)."""
890-    v, _ = st.pair(i, j, scale="z" if fisher else "r", **reading)
891-    T = st.table
892-    who = T.group.isin(groups).values
893-    if st.number == 1:
894-        if clean:
895-            who = who & st.clean(i, j, **{k: x for k, x in reading.items()})
896-        return v[who], T[SCORE[scale]].values[who].astype(float)
897-    pre, post = (T.session == "ses-pre").values & who, (T.session == "ses-post").values & who
898-    d = (T[SCORE[scale] + "_ses-post"] - T[SCORE[scale] + "_ses-pre"]).values[pre].astype(float)
899-    return (v[pre] if kind == "baseline" else v[post] - v[pre]), d
900-
901-
902-def correlations(st, items, groups, clean=(False,), exact=False):
903-    """Spearman correlations of items (pair, scale, kind) under every reading (O2, O5 to O7; O10 a)."""
904-    rows = []
905-    for norm, how, lag, seed in st.readings():
906-        for cl in clean:
[... 41 more lines not kept]
```

```
ds003007 1.0.0 108 ['CHANGES', 'README', 'dataset_description.json', 'participants.json', 'participants.tsv', 'sub-23/ses-pre/func/sub-23_ses-pre_task-rest_bold.nii.gz']
ds002748 1.0.0 152 36 ['CHANGES', 'README', 'dataset_description.json', 'participants.json', 'participants.tsv', 'sub-72/func/sub-72_task-rest_bold.nii.gz', 'sub-51/func/sub-51_task-rest_bold.nii.gz', 'sub-50/func/sub-50_task-rest_bold.nii.gz', 'sub-49/func/sub-49_task-rest_bold.nii.gz', 'sub-49/anat/sub-49_T1w.nii.gz', 'sub-48/func/sub-48_task-rest_bold.nii.gz', 'sub-47/func/sub-47_task-rest_bold.nii.gz'] True
ds002748 1.0.4 152 4 ['CHANGES', 'dataset_description.json', 'participants.json', 'participants.tsv'] False
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/b/'
s=open(T+'build.py').read()
i=s.index("md('''The scores of ds002748 sub-51"); j=s.index('md("## Both studies")')
blk=s[i:j]; s=s[:i]+s[j:]
k=s.index("corr('s2-nt-change-correlations'"); s=s[:k]+blk+s[k:]
open(T+'build.py','w').write(s)
t=open(T+'texts.py').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
rep("reproduced without MADRS).\"","reproduced without MADRS). Without the scores of sub-28, which are in doubt, that coefficient is -0.87 with p = 0.054 (N = 5).\"")
rep("this one coefficient does not concern the paper\\'s within-DMN pair.'","this one coefficient does not concern the paper\\'s within-DMN pair. Without the scores of sub-28, which are in doubt, it is 0.55 with p = 0.128 (N = 9).'")
open(T+'texts.py','w').write(t)
E
python3 $TMPDIR/b/texts.py $TMPDIR/b/out.txt; python3 $TMPDIR/b/header.py; python3 $TMPDIR/b/build.py; grep -c "0.128 (N = 9)\|0.054 (N = 5)" entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb
python tools/entry.py check entries/bezmaternykh-2021; date -u; free -g | sed -n 2p
```

```
Counter({'not_reproduced': 35, 'partially_reproduced': 7, 'reproduced': 5}) 23
173 cells
2
0 error(s)
Thu Dec 31 12:51:30 UTC 2026
Mem:              15           1           8           0           6          14
```

**Agent calls Bash**

```bash
sed -n 1223,1322p paper/10.1155-2021-8846097.txt | tr '\n' '|' | cut -c1-1800; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(list(s['properties']));d=s.get('\$defs') or s.get('definitions');
o=s['properties']['outcomes']['items'];print(json.dumps(o)[:1500]);print(json.dumps(s['properties']['findings']['items'])[:1800])"
```

Result: not kept, because it reads the paper's text.

**Agent**

Useful detail: the paper's MADRS coefficients (0.8, -0.4, 0.2) are only possible with 4 patients, and the dataset has 3. Starting the full run now, and writing the attempt record while it goes.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/bezmaternykh-2021 > $TMPDIR/b/all.log 2>&1; echo exit $?; tail -15 $TMPDIR/b/all.log; date -u; ls -la executed/bezmaternykh-2021
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/attempt.py <<'E'
import json,os,yaml
D=os.path.dirname(os.path.abspath(__file__)); A=json.load(open(D+'/outcomes.json')); C=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))['claims']
NB='reproduce_bezmaternykh_2021.ipynb'
SOFT="SPM12, GIFT 3.0a and the FNC toolbox need MATLAB. Their steps are re-implemented in Python from the source of SPM12 and GIFT, and ANTs does the normalisation in place of SPM12."
NORM="Assumed, normalisation through the anatomical image (O2 a), which the paper calls \"the reference anatomical image\" (Methods 2.3, paragraph 1). The direct route from the functional image is the other reading."
DET="Assumed, time courses detrended as GIFT does by default (DETRENDNUMBER 3). The paper does not mention it. With it the motion rule keeps 84.0% of data units and without it 9.0%, where the paper kept 85.8% (Methods 2.3, paragraph 5). This was settled after results without detrending had been seen; they stay among the readings."
LAG="Assumed, a time shift of up to 3 s (O6 a), the value GIFT's defaults file gives as the same as in the FNC toolbox. The paper gives no bound (Methods 2.3, paragraph 4), and the toolbox is no longer served."
MATCH="Each of the paper's components is given its best match whatever its quality (O5), since the paper gives no lower bound. A lower bound that would have blocked claims was tried while preparing and dropped after connectivity had been seen."
SEED="The ICA is shared by all claims of a study, so its seeds are those of the study's component claim and not of this one. The registrations use the fixed seed 1."
MDL="The ICA settings the paper does not give are GIFT's defaults (O3 a), with 5 ICASSO runs."
NT="The untreated patients have no anatomical image of the second session, so that of the first is used."
SMALL="Exact permutation p-values are given beside the t approximation, which decides the outcome (O10 a)."
S51="The scores of ds002748 sub-51 and ds003007 sub-28 are identical although the two are different people. Both are kept; a variant without them is in the notebook."
outs=[]
for c in C:
    i=c['id']; a=A[i]; o=dict(claim=i,outcome=a['outcome'],notebook=NB,output='claim:'+i)
    if a['measured'] is not None: o['measured']=a['measured']
    if a['assumed']: o['assumed']=True
    n=a['text']; dev=list(a['dev'])
    if c.get('data')!='dataset':
        if i.endswith('-components'):
            n+=' The accepted counts are the same under the five ICA seeds.'; dev+=[SOFT,MDL,"Both normalisation routes (O2) and both tissue rules (O4) are run, with SPM12's tissue maps as masks; the paper names none.",SEED.replace("The ICA is shared by all claims of a study, so its seeds are those of the study's component claim and not of this one. ","")]
        else:
            n+=(' Under the five ICA seeds 4 pairs are significant each time, and 3, 3, 3, 2 and 3 of them after the motion rule.' if i=='s1-seven-pairs-five-after-motion' else ' The outcome is the same under the five ICA seeds'+(', and the measured values agree to within 0.01.' if a['measured'] else '.'))
            if a['assumed']: n+=' The readings of the open details differ, so the outcome rests on the assumptions below, and the authors are asked about them in the findings.'
            dev+=[SOFT,NORM,DET,LAG,MATCH,SEED]
            if i.startswith('s2') and '-nt-' in i or i in('s2-decrease-untreated-increase-treated',): dev.append(NT)
            if 'cbt' in i and 'corr' in i or 'nfb' in i and ('corr' in i or 'smn' in i) or 'dmn-ecn-unrel' in i: dev.append(SMALL)
            if 'zsrds' in i or 'within-groups' in i or ('nfb' in i or '-tr-' in i or 'dmn-ecn-unrel' in i) and ('corr' in i or 'unrelated' in i): dev.append(S51)
            if i in('s1-dmn-ecn-ic11-ic13','s1-dmn-language-ic11-ic17','s1-visual-language-ic5-ic17'): dev.append("The Stanford maps are not served any more, so IC11 and IC17 are matched by the regions the paper describes (M6), without a template.")
    if i=='s2-symptoms-improve-both-conditions': dev.append("The paper reports no test or post-course score. The means are over patients with both scores.")
    o['notes']=n
    if dev: o['deviations']=dev
    outs.append(o)
both=['openneuro-ds002748','openneuro-ds003007']; s1,s2=both
def data(kind,sev,ds,tag,st,about=False):
    f=dict(kind=kind); 
    if about: f['about']='data'
    f.update(severity=sev,datasets=ds,notebook=NB,output=tag,statement=st); return f
F=[
data('metadata_error','critical',both,'finding-sub51-sub28',"ds002748 sub-51 and ds003007 sub-28 have identical values in all nine questionnaire columns compared (among them ZSRDS 53 and BDI 33, which is also the first-session score of sub-28), but they are different people. Their ages are 29 and 27, and after rigid registration the fine detail of their anatomical images correlates at 0.41 and 0.36, as between different people (0.21 to 0.47), where two sessions of one person give 0.72 to 0.96. One of the two rows carries another person's scores, or one set of images is filed under the wrong number. Nothing in the files shows it. Which of the two is wrong could not be told."),
data('identifier_missing','major',both,'finding-same-recordings',"26 first-session runs of ds003007 are byte-identical to runs of ds002748, under other subject numbers (sub-01 is sub-18, sub-02 is sub-08, and so on), and two more hold the same voxels. Neither dataset says that its recordings are also in the other, or gives a table of the numbers. Someone who pools the two counts these people twice."),
data('metadata_error','minor',both,'finding-headers-differ',"Two recordings that are in both datasets have the same voxels but different position headers (ds002748 sub-41 and ds003007 sub-24, moved by up to 0.4 mm and turned by 0.3 degrees; ds002748 sub-40 and ds003007 sub-25, moved by up to 0.2 mm). Which header is right is not stated."),
data('data_missing','minor',[s2],'finding-no-second-t1',"The 15 untreated patients (sub-01 to sub-15) have no anatomical image of the second session, while the 14 treated ones do. The dataset does not say so. The image of the first session can stand in for it."),
data('data_missing','minor',[s2],'finding-madrs-missing',"Only 3 of the 6 neurofeedback patients have MADRS scores at both times, where the paper's Table 9 has 4 to 6 patients. Coefficients of 0.8, 0.2 and -0.4 in its MADRS columns cannot come from 3 patients. In the combined treatment group 9 patients have both, where Table 10 has 10 to 11."),
data('metadata_insufficient','minor',both,'finding-stripped-and-length',"The anatomical images are skull-stripped (86 to 90% of voxels are exactly zero), and neither README says so or names the method. A pipeline that expects whole heads aligns them badly."),
data('other','minor',both,'finding-stripped-and-length',"Each run has 100 volumes at a TR of 2.5 s, 250 s in all, where the paper says participants lay still for 6 minutes (Methods 2.2).",True),
data('other','minor',[s1],'sanity',"The diagnosis column of ds002748 differs from the paper in two of 51 patients. It has one F34.1 (dysthymia), as the paper says, one F34.9 and one n/a, where the paper lists only F32.0, F32.1 and one F34.1.",True),
dict(kind='methods_unavailable',statement="Question for the authors. Were the images normalised through the anatomical image or directly from the functional ones, and with which slice order? The paper says \"normalization of the images to MNI space\" and \"the default settings were used\" (Methods 2.3, paragraph 1), and SPM12 has a default for neither. The two routes give different components, and several claims change outcome between them (11-13 in study 1, 5-13 in study 2). The route through the anatomical image was assumed, with the slice times of the dataset."),
dict(kind='methods_unavailable',statement="Question for the authors. Were the component time courses detrended or filtered before they were correlated with each other and with head motion? The paper does not say. With GIFT's default detrending the motion rule keeps 84.0% of data units and without it 9.0%, where the paper reports 85.8%, so detrending was assumed."),
dict(kind='methods_unavailable',statement="Question for the authors. What was the largest time shift in the FNC toolbox, and its step? The paper says only that the shift was chosen to maximise the absolute correlation (Methods 2.3, paragraph 4). The toolbox can no longer be downloaded. 3 s, the default in GIFT's own copy, was assumed; 1 and 2 TR were run as well."),
dict(kind='methods_unavailable',statement="Question for the authors. Which tissue masks were used to accept components, were the correlations signed, and which ICASSO and data reduction settings were used? None is given. The accepted counts here run from 4 to 10 of 20 and from 5 to 8 of 17 with the choices tried, where the paper has 11 and 13. The group maps themselves would settle the matching of components."),
dict(kind='methods_unavailable',statement="Question for the authors. Are the 51 patients those left after the two exclusions (head movement, artifacts), and what was the limit of 2 mm and 2 degrees measured from? No deposited run moves more than that from its first volume, and one, ds002748 sub-09, spans 2.07 mm. All 51 were used."),
dict(kind='methods_unavailable',statement="The Stanford functional ROIs that the paper uses to name IC11 and IC17 of study 1 are no longer served at the address it gives (access is refused), so those two components were matched by the regions the paper describes."),
dict(kind='paper_inconsistency',statement="By the values printed in Tables 2 and 5, the rule of the Methods (drop a component that correlates with white matter or CSF more than with grey matter) accepts 14 components in each study, leaving out the one dropped by eye in study 1, where the paper has 11 and 13."),
dict(kind='paper_inconsistency',statement="The text says seven pairs differ in study 1 and five survive the motion exclusion. Table 3 lists eight, of which 5-17 is significant only after the exclusion, which the text does not mention. For pair 11-17 the printed means and SDs give t near -1.7, not the printed -2.13."),
dict(kind='paper_inconsistency',statement="The Discussion contradicts the tables in places. It says that connectivity between the default mode and executive control networks is decreased in depression (4.2, paragraph 2) where Table 3 has it increased, and that the connection of the occipital pole and superior parietal components increased without treatment (4.2, paragraph 3) where Table 6 has it falling. The abstract relates the within-DMN baseline to MADRS in the untreated group too, which had no MADRS."),
dict(kind='other',about='paper',statement="Table 9 marks coefficients of exactly 1 and -1 with p < 0.01 in a group of 4 to 6 patients. For 4 patients the exact two-sided p-value of a perfect rank correlation is 2/24 = 0.083, so those marked in the MADRS columns, whose other values fit 4 patients, are not significant. The t approximation gives p = 0 for any perfect correlation."),
]
GIFT="https://github.com/trendscenter/gift at commit aee302788f77baec6e4018af18981377e7476f19"; SPM="https://github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8"
I=[
dict(what="Ten resting state network maps of Smith et al. 2009 (PNAS_Smith09_rsn10.nii.gz), the FMRIB set the paper names its components by.",source="https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/ (doi:10.1073/pnas.0905267106)"),
dict(what="The EPI template (toolbox/OldNorm/EPI.nii), the tissue maps used as masks (toolbox/OldSeg, grey, white and csf), and the Neuromorphometrics labels (tpm) used for the regions the paper describes. Its source was read for realignment and slice timing.",source=SPM),
dict(what="MNI152NLin6Asym template at 2 mm, T1-weighted image and brain mask, the target of the anatomical normalisation.",source="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/ (TemplateFlow, tpl-MNI152NLin6Asym_res-02)"),
dict(what="Source code, read and not run, for the defaults of the ICA, the data reduction, back-reconstruction, ICASSO, minimal description length, detrending and lagged correlation.",source=GIFT),
]
rec=dict(schema_version=3,id='bezmaternykh-2021-01',datasets=[dict(archive='openneuro',id='ds002748',version='1.0.5',doi='10.18112/openneuro.ds002748.v1.0.5',relation='primary'),dict(archive='openneuro',id='ds003007',version='1.0.1',doi='10.18112/openneuro.ds003007.v1.0.1',relation='primary')],
 paper='doi:10.1155/2021/8846097',date='2026-12-31',entry='bezmaternykh-2021',provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52949423073')),
 inputs=I,outcomes=outs,findings=F)
import datetime
txt=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100).replace("date: '2026-12-31'",'date: 2026-12-31')
for w in ('—','–',' rather ',' **'): assert w not in txt,w
open('attempts/bezmaternykh-2021-01.yaml','w').write(txt); print(len(outs),len(F),len(txt))
E
python3 $TMPDIR/b/attempt.py; grep -n "OldSeg\|OldNorm\|tissue_prior\|grey" entries/bezmaternykh-2021/rsn.py | head; sleep 60; python3 - <<'E'
import json,yaml
from jsonschema import Draft202012Validator as V
d=yaml.load(open('attempts/bezmaternykh-2021-01.yaml'),yaml.BaseLoader); d['schema_version']=3
s=json.load(open('schemas/attempt.schema.json')); x=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml')); x['date']=str(x['date'])
print([(list(e.path),e.message[:200]) for e in V(s).iter_errors(x)][:10])
E
```

```
Thu Dec 31 12:51:50 UTC 2026
exit 0
Installed kernelspec registry-bezmaternykh-2021 in executed/bezmaternykh-2021/.venv/share/jupyter/kernels/registry-bezmaternykh-2021
0 error(s)
pass  reproduce_bezmaternykh_2021.ipynb  (2747 s)
Thu Dec 31 13:37:50 UTC 2026
total 1144
drwxr-xr-x 3 runner runner    4096 Dec 31 13:37 .
drwxr-xr-x 3 runner runner    4096 Dec 31 12:51 ..
-rw-r--r-- 1 runner runner     329 Dec 31 13:37 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 12:51 .venv
-rw-r--r-- 1 runner runner 1149582 Dec 31 13:37 reproduce_bezmaternykh_2021.ipynb
-rw-r--r-- 1 runner runner     183 Dec 31 13:37 result.json
```

```
47 18 114866
110:               epi=_on_grid(nifti(SPM + "toolbox/OldNorm/EPI.nii"), shape, aff))
111:    for k in ("grey", "white", "csf"):
112:        out[k] = _on_grid(nifti(SPM + f"toolbox/OldSeg/{k}.nii"), shape, aff)
654:    """Correlation of each group map with the grey, white and CSF maps, over the mask (M4)."""
656:    return _corr(maps, np.stack([tpl[k][b][mask] for k in ("grey", "white", "csf")]))
660:    """Components whose grey matter correlation exceeds both others (O4 a signed, b absolute)."""
[]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b && mkdir -p old && cp results.json outcomes.json old/ && cd - >/dev/null; E=executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb
python3 $TMPDIR/b/texts.py $E; diff $TMPDIR/b/old/results.json $TMPDIR/b/results.json && echo SAME_TEXT; diff $TMPDIR/b/old/outcomes.json $TMPDIR/b/outcomes.json && echo SAME_OUTCOMES
python3 - <<'X'
import json,re,os
nb=json.load(open('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))
print('errors',[o for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='error'])
new=[]
for c in nb['cells']:
    if c['cell_type']=='code': new+=''.join(''.join(o.get('text','')) for o in c['outputs']).splitlines()
old=re.sub(r'\n##### .*','',open(os.environ['TMPDIR']+'/b/out.txt').read()).splitlines()
s=set(old); d=[l for l in new if l.strip() and l not in s]; print(len(new),len(d)); print('\n'.join(x[:260] for x in d[:60]))
X
python tools/entry.py check entries/bezmaternykh-2021; date -u
```

**Agent calls Bash**

```bash
python3 - <<'X'
import json
nb=json.load(open('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))
for c in nb['cells']:
    t=(c['metadata'].get('tags') or [''])[0]
    if t.startswith('finding') or t=='sanity': print('##',t); print(''.join(''.join(o.get('text','')) for o in c['outputs'])[:3300])
X
```

```
Counter({'not_reproduced': 35, 'partially_reproduced': 7, 'reproduced': 5}) 23
SAME_TEXT
SAME_OUTCOMES
errors []
994 24
20 of 104 runs, 7.4 min
40 of 104 runs, 15.1 min
60 of 104 runs, 23.0 min
80 of 104 runs, 30.0 min
100 of 104 runs, 37.5 min
104 runs preprocessed, 38.9 min since the start
44.1 min since the start
Ranks of 1-9 and 9-16 among the 55 matched pairs, anatomical route, under five seeds: [(14, 18), (14, 18), (14, 18), (14, 18), (14, 18)]
                          r, all  p, all  n, all  r, without  p, without  n, without
study 1, 1-9 ZSRDS         0.123   0.332    64.0       0.116       0.367        63.0
study 1, 9-16 ZSRDS        0.311   0.013    64.0       0.309       0.014        63.0
study 1, 1-16 ZSRDS       -0.061   0.634    64.0      -0.033       0.799        63.0
study 1, 5-8 ZSRDS         0.027   0.831    64.0       0.058       0.653        63.0
study 1, 11-13 ZSRDS       0.079   0.536    64.0       0.104       0.417        63.0
NFB, 1-3 ZSRDS change      0.500   0.391     5.0       0.000       1.000         4.0
[... 11 more lines not kept]
```

```
## sanity
Study 1: {'depr': 51, 'control': 21} | study 2: {'depr_no_treatment': 15, 'depr_cbt': 8, 'depr_nfb': 6}
Sessions of study 2: {'ses-post': 29, 'ses-pre': 29}
Sidecars equal: True | TR 2.5 s | slice times [0.0, 0.1, 0.2] ... 2.4

Table 1 from participants.tsv:
         M   F                  age                     IQ                MADRS                   BDI                ZSRDS
HC       6  15  33.8 +/- 8.5 (n 21)  105.9 +/- 16.5 (n 19)    nan +/- nan (n 0)    4.5 +/- 4.6 (n 18)  32.7 +/- 5.9 (n 18)
DEP-51  13  38  32.8 +/- 8.9 (n 51)  103.7 +/- 14.6 (n 49)  26.7 +/- 4.4 (n 27)  21.0 +/- 10.1 (n 47)  46.6 +/- 7.0 (n 46)
NT       5  10  35.2 +/- 9.4 (n 15)  100.7 +/- 15.2 (n 15)    nan +/- nan (n 0)  18.4 +/- 11.2 (n 14)  44.6 +/- 8.4 (n 14)
TR       3  11  30.3 +/- 8.7 (n 14)  104.7 +/- 12.7 (n 13)  28.4 +/- 2.4 (n 12)  25.9 +/- 10.0 (n 14)  50.9 +/- 5.1 (n 13)
CBT      3   5   29.6 +/- 8.0 (n 8)   109.8 +/- 11.1 (n 8)   28.4 +/- 2.9 (n 7)    24.1 +/- 8.9 (n 8)   48.2 +/- 4.6 (n 8)
NFB      0   6  31.2 +/- 10.2 (n 6)    96.6 +/- 11.5 (n 5)   28.4 +/- 1.9 (n 5)   28.3 +/- 11.7 (n 6)   55.2 +/- 2.3 (n 5)

Diagnoses, study 1 patients: {'F32.0': 28, 'F32.1': 20, 'F34.1': 1, 'F34.9': 1, 'n/a': 1}

Every run, minimum / median / maximum
Study 1: volumes kept {95} | mean signal 181 / 241 / 324 | anatomical image zero in 0.856 / 0.883 / 0.9 of voxels
  r with template: anatomical image 0.431 / 0.734 / 0.791 | functional, anatomical route 0.526 / 0.626 / 0.725 | functional, direct route 0.592 / 0.797 / 0.874
  variance in the 45 components kept 0.894 / 0.933 / 0.984
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/shared.py <<'E'
import sys; sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn,pandas as pd,io
f1=rsn.snapshot("ds002748","1.0.5"); f2=rsn.snapshot("ds003007","1.0.1")
a,b=(pd.read_csv(f["participants.tsv"]["url"],sep="\t").set_index("participant_id") for f in (f1,f2))
print(list(a.columns)); print(list(b.columns))
runs,ids,_=rsn.runs(f1,f2); m={ids[p]:s for s,_,p in runs[1]}
pair={s:m[ids[p]] for s,e,p in runs[2] if e=="ses-pre" and ids[p] in m}; pair.update({"sub-24":"sub-41","sub-25":"sub-40"})
for c in a.columns:
    d=c if c in b else c+"_ses-pre"
    if d not in b: print('no',c); continue
    diff=[(y,x,b.loc[y,d],a.loc[x,c]) for y,x in pair.items() if not (str(b.loc[y,d]).lower()==str(a.loc[x,c]).lower() or (pd.isna(b.loc[y,d]) and pd.isna(a.loc[x,c])))]
    print(c,len(diff),[tuple(map(str,z)) for z in diff[:12]])
print(len(pair))
E
$TMPDIR/v/bin/python $TMPDIR/b/shared.py
```

```
['age', 'gender', 'group', 'IQ_Raven', 'ICD-10', 'MADRS', 'Zung_SDS', 'BDI', 'HADS-anx', 'HADS-depr', 'MC-SDS', 'TAS-26', 'ECR-avoid', 'ECR-anx', 'RRS-sum', 'RRS-reflection', 'RRS-brooding', 'RRS-depr', 'Edinburgh']
['age', 'gender', 'group', 'IQ_Raven', 'ICD-10_ses-pre', 'ICD-10_ses-post', 'MADRS_ses-pre', 'MADRS_ses-post', 'Zung_SDS_ses-pre', 'Zung_SDS_ses-post', 'BDI_ses-pre', 'BDI_ses-post', 'MC-SDS_ses-pre', 'MC-SDS_ses-post', 'TAS-26_ses-pre', 'TAS-26_ses-post', 'ECR-avoid_ses-pre', 'ECR-anx_ses-pre', 'ECR-avoid_ses-post', 'ECR-anx_ses-post', 'RRS-sum_ses-pre', 'RRS-reflection_ses-pre', 'RRS-brooding_ses-pre', 'RRS-depr_ses-pre', 'RRS-sum_ses-post', 'RRS-reflection_ses-post', 'RRS-brooding_ses-post', 'RRS-depr_ses-post', 'Edinburgh']
age 0 []
gender 0 []
group 28 [('sub-01', 'sub-18', 'depr_no_treatment', 'depr'), ('sub-02', 'sub-08', 'depr_no_treatment', 'depr'), ('sub-03', 'sub-19', 'depr_no_treatment', 'depr'), ('sub-04', 'sub-12', 'depr_no_treatment', 'depr'), ('sub-05', 'sub-01', 'depr_no_treatment', 'depr'), ('sub-06', 'sub-06', 'depr_no_treatment', 'depr'), ('sub-07', 'sub-17', 'depr_no_treatment', 'depr'), ('sub-08', 'sub-13', 'depr_no_treatment', 'depr'), ('sub-09', 'sub-04', 'depr_no_treatment', 'depr'), ('sub-10', 'sub-15', 'depr_no_treatment', 'depr'), ('sub-11', 'sub-02', 'depr_no_treatment', 'depr'), ('sub-12', 'sub-09', 'depr_no_treatment', 'depr')]
IQ_Raven 0 []
ICD-10 0 []
MADRS 0 []
Zung_SDS 0 []
BDI 0 []
no HADS-anx
no HADS-depr
MC-SDS 0 []
TAS-26 0 []
ECR-avoid 0 []
ECR-anx 0 []
RRS-sum 0 []
RRS-reflection 0 []
RRS-brooding 0 []
RRS-depr 0 []
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/b/'
def edit(fn,reps):
    s=open(T+fn).read()
    for a,b in reps: assert s.count(a)==1,(fn,a,s.count(a)); s=s.replace(a,b)
    open(T+fn,'w').write(s)
edit('build.py',[
('"first-session runs of ds003007 are byte-identical (same MD5) to a run of ds002748, under another subject number:")',
 '"first-session runs of ds003007 are byte-identical (same MD5) to a run of ds002748. Subject in ds003007 = subject in ds002748:")'),
('print("READMEs naming the other dataset:"','print("Same number in both datasets:", [a for a, b in same.items() if a == b])\nprint("READMEs naming the other dataset:"'),
('t1 = lambda s, e: f"{s}/{e}/anat','''# all columns the two tables share, for the people whose recordings are in both, and for this pair
study1 = {ids[p]: s for s, _, p in runs[1]}
shared_people = {s: study1[ids[p]] for s, e, p in runs[2] if e == "ses-pre" and ids[p] in study1} | {"sub-24": "sub-41", "sub-25": "sub-40"}
name = {c: c if c in people2 else c + "_ses-pre" for c in people1.columns[1:] if c != "group" and (c in people2 or c + "_ses-pre" in people2)}
A, B = people1.set_index("participant_id"), people2.set_index("participant_id")
def differing(x, y):
    return [c for c, d in name.items() if not (A.loc[x, c] == B.loc[y, d] or (pd.isna(A.loc[x, c]) and pd.isna(B.loc[y, d])))]
print(f"{len(shared_people)} people with recordings in both datasets; columns compared {len(name)}; people whose rows differ in any:",
      [y for y, x in shared_people.items() if differing(x, y)])
print("Columns in which sub-51 and sub-28 differ:", {c: (A.loc["sub-51", c], B.loc["sub-28", name[c]]) for c in differing("sub-51", "sub-28")})
t1 = lambda s, e: f"{s}/{e}/anat'''),
])
s=open(T+'build.py').read()
edit('header.py',[
("Between the datasets 26 are, under different subject numbers.","Between the datasets 26 are, all but one (sub-06) under different subject numbers.\n- The weakest alignment of an anatomical image to the template is that of sub-45 of study 1 (r = 0.43, median 0.73). No run was left out for it."),
("- 26 first sessions of ds003007 are the same recordings as runs of ds002748 under other subject numbers. Neither dataset says so.","- 26 first sessions of ds003007 are the same recordings as runs of ds002748, all but one under a different subject number. Neither dataset says so."),
])
E
python3 $TMPDIR/b/header.py; python3 $TMPDIR/b/build.py
cat > $TMPDIR/b/two.py <<'E'
import sys,json,time; sys.path.insert(0,'entries/bezmaternykh-2021'); import rsn,pandas as pd,numpy as np
if __name__=='__main__':
    files1=rsn.snapshot("ds002748","1.0.5"); files2=rsn.snapshot("ds003007","1.0.1"); np.set_printoptions(legacy="1.25")
    tsv=lambda f: pd.read_csv(f["participants.tsv"]["url"],sep="\t"); people1,people2=tsv(files1),tsv(files2); runs,ids,_=rsn.runs(files1,files2)
    rsn.head_matches=lambda p: [0.0]*len(p)
    g=dict(rsn=rsn,pd=pd,np=np,people1=people1,people2=people2,runs=runs,ids=ids,files1=files1,files2=files2)
    for c in json.load(open('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))['cells']:
        if set(c['metadata'].get('tags',[]))&{'finding-same-recordings','finding-sub51-sub28'}: exec(''.join(c['source']),g)
E
$TMPDIR/v/bin/python $TMPDIR/b/two.py; python tools/entry.py check entries/bezmaternykh-2021; date -u
```

```
173 cells
26 first-session runs of ds003007 are byte-identical (same MD5) to a run of ds002748. Subject in ds003007 = subject in ds002748:
sub-01=sub-18, sub-02=sub-08, sub-03=sub-19, sub-04=sub-12, sub-05=sub-01, sub-06=sub-06, sub-07=sub-17, sub-08=sub-13, sub-09=sub-04, sub-10=sub-15, sub-11=sub-02, sub-12=sub-09, sub-13=sub-20, sub-14=sub-11, sub-15=sub-14, sub-16=sub-33, sub-17=sub-26, sub-18=sub-29, sub-19=sub-25, sub-20=sub-27, sub-21=sub-43, sub-22=sub-47, sub-23=sub-44, sub-26=sub-48, sub-27=sub-49, sub-29=sub-42
Same number in both datasets: ['sub-06']
READMEs naming the other dataset: [False, False]
ds002748 sub-51: [53.0, 33.0, 7.0, 70.0, 51.0, 41.0, 61.0, 11.0, 60.0] age 29
ds003007 sub-28: [53.0, 33.0, 7.0, 70.0, 51.0, 41.0, 61.0, 11.0, 60.0] age 27
28 people with recordings in both datasets; columns compared 16; people whose rows differ in any: []
Columns in which sub-51 and sub-28 differ: {'age': (29, 27)}
Fine-detail correlation of the anatomical images after rigid registration
  one person, first against second session: {'sub-16': 0.0, 'sub-17': 0.0, 'sub-18': 0.0, 'sub-19': 0.0, 'sub-20': 0.0, 'sub-21': 0.0, 'sub-22': 0.0, 'sub-23': 0.0, 'sub-24': 0.0, 'sub-25': 0.0, 'sub-26': 0.0, 'sub-27': 0.0, 'sub-28': 0.0, 'sub-29': 0.0}
  ds002748 sub-51 against ds003007 sub-28, first and second session: [0.0, 0.0]
  ds002748 sub-51 against the other treated patients: {'sub-16': 0.0, 'sub-17': 0.0, 'sub-18': 0.0, 'sub-19': 0.0, 'sub-20': 0.0, 'sub-21': 0.0, 'sub-22': 0.0, 'sub-23': 0.0, 'sub-24': 0.0, 'sub-25': 0.0, 'sub-26': 0.0, 'sub-27': 0.0, 'sub-29': 0.0}
0 error(s)
Thu Dec 31 13:39:52 UTC 2026
```

**Agent**

`sub-28` and `sub-51` agree in 15 of 16 columns, all but age, yet have different brains. Rerunning now (about 46 min, done near 14:26), and updating the attempt record alongside.

**Agent calls Bash**

```bash
python tools/entry.py all entries/bezmaternykh-2021 > $TMPDIR/b/all.log 2>&1; echo exit $?; tail -3 $TMPDIR/b/all.log; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
p=os.environ['TMPDIR']+'/b/attempt.py'; s=open(p).read()
i=s.index('"ds002748 sub-51 and ds003007 sub-28 have identical'); j=s.index('"),',i)
s=s[:i]+'''"ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16 participant columns the two tables share (sex, IQ, diagnosis and all questionnaire scores, among them ZSRDS 53 and BDI 33), but their images are of different people. After rigid registration the fine detail of their anatomical images correlates at 0.41 and 0.36, as between different people (0.21 to 0.47), where two sessions of one person give 0.72 to 0.96. The one column that differs is age, 29 and 27. The other 28 patients of ds003007 all have their first recording in ds002748, with rows equal in every shared column. So one of these two rows carries another person's scores, or one set of images is filed under the wrong number. Which of the two could not be told, and nothing in the files points to it.'''+s[j:]
i=s.index('"26 first-session runs of ds003007'); j=s.index('"),',i)
s=s[:i]+'''"26 first-session runs of ds003007 are byte-identical to runs of ds002748, and two more hold the same voxels. The subject numbers differ for all but sub-06 (ds003007 sub-01 is ds002748 sub-18, sub-02 is sub-08, and so on). Neither dataset says that its recordings are also in the other, or gives a table of the numbers. Someone who pools the two counts these people twice.'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/b/attempt.py; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))
for f in d['findings'][:2]: print(f)
print(yaml.safe_dump(d['outcomes'][2],width=100)); print(yaml.safe_dump(d['outcomes'][-1],width=100))
E
```

```
exit 0
Installed kernelspec registry-bezmaternykh-2021 in executed/bezmaternykh-2021/.venv/share/jupyter/kernels/registry-bezmaternykh-2021
0 error(s)
pass  reproduce_bezmaternykh_2021.ipynb  (2761 s)
Thu Dec 31 14:26:14 UTC 2026
```

```
47 18 115070
{'kind': 'metadata_error', 'severity': 'critical', 'datasets': ['openneuro-ds002748', 'openneuro-ds003007'], 'notebook': 'reproduce_bezmaternykh_2021.ipynb', 'output': 'finding-sub51-sub28', 'statement': "ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16 participant columns the two tables share (sex, IQ, diagnosis and all questionnaire scores, among them ZSRDS 53 and BDI 33), but their images are of different people. After rigid registration the fine detail of their anatomical images correlates at 0.41 and 0.36, as between different people (0.21 to 0.47), where two sessions of one person give 0.72 to 0.96. The one column that differs is age, 29 and 27. The other 28 patients of ds003007 all have their first recording in ds002748, with rows equal in every shared column. So one of these two rows carries another person's scores, or one set of images is filed under the wrong number. Which of the two could not be told, and nothing in the files points to it."}
{'kind': 'identifier_missing', 'severity': 'major', 'datasets': ['openneuro-ds002748', 'openneuro-ds003007'], 'notebook': 'reproduce_bezmaternykh_2021.ipynb', 'output': 'finding-same-recordings', 'statement': '26 first-session runs of ds003007 are byte-identical to runs of ds002748, and two more hold the same voxels. The subject numbers differ for all but sub-06 (ds003007 sub-01 is ds002748 sub-18, sub-02 is sub-08, and so on). Neither dataset says that its recordings are also in the other, or gives a table of the numbers. Someone who pools the two counts these people twice.'}
assumed: true
claim: s1-dmn-lfr-ic1-ic9
deviations:
- SPM12, GIFT 3.0a and the FNC toolbox need MATLAB. Their steps are re-implemented in Python from the
  source of SPM12 and GIFT, and ANTs does the normalisation in place of SPM12.
- Assumed, normalisation through the anatomical image (O2 a), which the paper calls "the reference anatomical
  image" (Methods 2.3, paragraph 1). The direct route from the funct
[... 56 more lines not kept]
```

**Agent**

The rerun passed (46.0 min). Last steps: confirm the texts against this copy, run the check with the record in place, and build the handover.

**Agent calls Bash**

```bash
cp $TMPDIR/b/results.json $TMPDIR/b/old/; cp $TMPDIR/b/outcomes.json $TMPDIR/b/old/
python3 $TMPDIR/b/texts.py executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb; cmp $TMPDIR/b/results.json $TMPDIR/b/old/results.json && cmp $TMPDIR/b/outcomes.json $TMPDIR/b/old/outcomes.json && echo SAME
python3 - <<'X'
import json,yaml,re
nb=json.load(open('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb')); src=json.load(open('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'))
print([c['source']==d['source'] for c,d in zip(nb['cells'],src['cells'])].count(False),'cells differ;',sum(o['output_type']=='error' for c in nb['cells'] for o in c.get('outputs',[])),'errors')
A={o['claim']:o['outcome'] for o in yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))['outcomes']}
t=''.join(''.join(c['source']) for c in src['cells'][-1:]); r=open('entries/bezmaternykh-2021/README.md').read()
for n,x in (('summary',t),('readme',r)): print(n,all(re.search(rf"`{k}` \| {v.replace('_',' ')}",x,re.I) for k,v in A.items()),'A failure to reproduce here may be a failure of this attempt' in x)
for c in nb['cells']:
    if 'finding-sub51-sub28' in c['metadata'].get('tags',[]): print(''.join(c['outputs'][0]['text'])[:900])
raw=open('attempts/bezmaternykh-2021-01.yaml').read(); print('dash/bold',raw.count('—'),raw.count('**'), 'rather' in raw)
X
python tools/entry.py check entries/bezmaternykh-2021; python tools/entry.py handover entries/bezmaternykh-2021; ls executed/bezmaternykh-2021/handover; git status --short | grep -v "^?? \.\(bash\|git\|idea\|mcp\|prof\|rip\|vsc\|zp\|zsh\)"; git check-ignore executed; date -u
```

```
Counter({'not_reproduced': 35, 'partially_reproduced': 7, 'reproduced': 5}) 23
SAME
0 cells differ; 0 errors
summary True True
readme True True
ds002748 sub-51: [53.0, 33.0, 7.0, 70.0, 51.0, 41.0, 61.0, 11.0, 60.0] age 29
ds003007 sub-28: [53.0, 33.0, 7.0, 70.0, 51.0, 41.0, 61.0, 11.0, 60.0] age 27
28 people with recordings in both datasets; columns compared 16; people whose rows differ in any: []
Columns in which sub-51 and sub-28 differ: {'age': (29, 27)}
Fine-detail correlation of the anatomical images after rigid registration

dash/bold 0 0 False
0 error(s)
wrote executed/bezmaternykh-2021/handover
bezmaternykh-2021.yaml
reproduce_bezmaternykh_2021.ipynb
rsn.py
?? attempts/bezmaternykh-2021-01.yaml
?? entries/bezmaternykh-2021/
?? scripts
[... 2 more lines not kept]
```

**Agent**

There's an untracked `scripts` path I don't recognise, so I'm checking that and what sits in the entry folder.

**Agent calls Bash**

```bash
ls -la scripts; stat -c '%F %s %w' scripts; ls -la entries/bezmaternykh-2021; git check-ignore -v entries/bezmaternykh-2021/__pycache__
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 10:53 scripts
character special file 0 2026-12-31 10:53:31.413999999 +0000
total 344
drwxr-xr-x   4 runner runner   4096 Dec 31 12:46 .
drwxr-xr-x 762 runner runner  32768 Dec 31 11:15 ..
drwxr-xr-x   3 runner runner   4096 Dec 31 12:30 .claude
-rw-r--r--   1 runner runner   4852 Dec 31 12:46 README.md
drwxr-xr-x   2 runner runner   4096 Dec 31 12:30 __pycache__
-rw-r--r--   1 runner runner    949 Dec 31 12:46 entry.yaml
-rw-r--r--   1 runner runner 133078 Dec 31 13:39 reproduce_bezmaternykh_2021.ipynb
-rw-r--r--   1 runner runner     46 Dec 31 12:46 requirements.in
-rw-r--r--   1 runner runner  94331 Dec 31 12:46 requirements.lock.txt
-rw-r--r--   1 runner runner  52907 Dec 31 12:30 rsn.py
.gitignore:1:__pycache__/	entries/bezmaternykh-2021/__pycache__
```

**Agent calls Bash**

```bash
find entries/bezmaternykh-2021/.claude | head; git status --short -uall entries attempts; grep -c . attempts/bezmaternykh-2021-01.yaml; date -u
```

```
entries/bezmaternykh-2021/.claude
entries/bezmaternykh-2021/.claude/.cc-writes
?? attempts/bezmaternykh-2021-01.yaml
?? entries/bezmaternykh-2021/README.md
?? entries/bezmaternykh-2021/entry.yaml
?? entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb
?? entries/bezmaternykh-2021/requirements.in
?? entries/bezmaternykh-2021/requirements.lock.txt
?? entries/bezmaternykh-2021/rsn.py
1624
Thu Dec 31 14:27:10 UTC 2026
```

**Agent**

The attempt on bezmaternykh-2021 has been through steps 1 to 6. The full run from the archive passes, the entry check gives 0 errors with the attempt record in place, and the handover is in `executed/bezmaternykh-2021/handover/`. I committed and pushed nothing.

## 1. Outcomes
Of 47 claims, 5 are reproduced, 7 partially reproduced, 35 not reproduced and none blocked. `*` marks an outcome that differs between readings of a detail the paper leaves open, so it rests on an assumption (23 claims).

| Outcome | Claims |
|---|---|
| **Reproduced** | `s1-components`, `s1-no-correlation-within-groups`\*, `s2-tr-ic1-ic3`\*, `s2-untreated-mostly-improve`, `s2-symptoms-improve-both-conditions` |
| **Partially reproduced** | `s1-visual-language-ic5-ic17`\*, `s1-zsrds-dmn-lfr-combined`\*, `s2-components`, `s2-cbt-ic1-ic3`\*, `s2-decrease-untreated-increase-treated`\*, `s2-nfb-baseline-correlations`\*, `s2-tr-baseline-correlations`\* |
| **Not reproduced, study 1** | `s1-seven-pairs-five-after-motion`, `s1-dmn-lfr-ic1-ic9`\*, `s1-within-dmn-ic1-ic16`\*, `s1-dmn-lfr-ic9-ic16`, `s1-dmn-ecn-ic11-ic13`\*, `s1-visual-audial-ic5-ic8`, `s1-rfr-cerebellum-ic2-ic20`, `s1-dmn-language-ic11-ic17`\*, `s1-dmn-lfr-most-discriminating` |
| **Not reproduced, no treatment** | `s2-nt-ic3-ic17`, `s2-nt-ic7-ic11`, `s2-nt-ic7-ic17`, `s2-nt-ic10-ic12`\*, `s2-nt-ic10-ic14`, `s2-nt-change-correlations`\*, `s2-nt-baseline-correlations`\* |
| **Not reproduced, combined treatment** | `s2-tr-ic5-ic13`\*, `s2-tr-ic11-ic16`, `s2-tr-ic14-ic16`, `s2-tr-ic15-ic17`, `s2-tr-change-correlations`\*, `s2-dmn-ecn-unrelated-to-outcome`\* |
| **Not reproduced, CBT** | `s2-cbt-ic5-ic11`, `s2-cbt-ic5-ic13`\*, `s2-cbt-ic14-ic16`, `s2-cbt-ic15-ic17`, `s2-cbt-baseline-correlation`\*, `s2-cbt-no-change-correlations` |
| **Not reproduced, neurofeedback** | `s2-nfb-ic1-ic3`, `s2-nfb-ic11-ic16`, `s2-nfb-ic13-ic14`, `s2-nfb-change-correlations`\*, `s2-nfb-smn-unrelated-to-outcome`\* |
| **Not reproduced, both studies** | `two-pairs-shared-between-studies`, `no-result-survives-correction`\* |

Many of the "not reproduced" outcomes are weak evidence against the paper:
- **Different software:** SPM12, GIFT and the FNC toolbox need MATLAB, so I re-implemented their steps in Python.
- **Poor component matches:** by the main route, two of the paper's 11 components in study 1 and four of its 13 in study 2 have no good counterpart. Claims on those say little about the paper.
- **Tiny groups:** `s2-nfb-baseline-correlations` and `s2-dmn-ecn-unrelated-to-outcome` each turn on a perfect correlation over 3 patients (exact p = 0.333). `s2-cbt-no-change-correlations` turns on two tests of 36, where chance gives 1.8.
- **Close to the line:** `no-result-survives-correction` fails on the bound set by our number of pairs. In the readings I checked it against, it would pass on the paper's own bounds.

## 2. Datasets, assumptions, questions

**Dataset problems**
1. **Critical:** ds002748 `sub-51` and ds003007 `sub-28` agree in 15 of 16 participant columns, all but age (29 and 27), but their anatomical images are of different people. Either the scores or the images are filed under the wrong number. Without the `sub-28` scores, one correlation in `s2-tr-baseline-correlations` and one in `s2-nfb-smn-unrelated-to-outcome` are no longer significant.
2. **Major:** 26 first sessions in ds003007 are byte-identical to runs in ds002748, and two more hold the same voxels. The subject numbers differ for all but `sub-06`, and neither README names the other dataset.
3. **Minor:**
   - Two shared recordings have different position headers.
   - The untreated patients have no second anatomical image.
   - Only 3 neurofeedback patients have MADRS at both times (the paper has 4 to 6).
   - The anatomical images are skull-stripped, which the READMEs do not say.
   - Runs last 250 s, not 6 minutes.
   - Two diagnoses differ from the paper.

**Main assumptions, each also a question for the authors**
- **Normalisation:** I went through the anatomical image. The direct route changes some outcomes, such as study 1 pair 11-13 and study 2 pair 5-13.
- **Detrending:** I used GIFT's default. With it the motion rule keeps 84.0 to 92.2% of data units, depending on route and sign of the correlation, and without it 8.1 to 14.4% (paper 85.8%).
- **Time shift:** I searched up to 3 s, GIFT's default.

I also ask the authors about the tissue masks, the ICA settings and the two excluded patients.

**Two choices came after I had seen connectivity results:** the detrending, and dropping a minimum match quality that would have blocked some claims. Both are disclosed in the notebook and the record.

I asked no reader any questions.

## 3. Protocol points
1. **Shared seeds:** the protocol wants one seed per claim, but one ICA serves all claims of a study. I used the component claim's seed plus its four variants.
2. **Registration seed:** image registration belongs to no claim, so I fixed its seed at 1.
3. **Components with no counterpart:** neither the protocol nor the claims file says whether to test or block these. I tested the best match and flagged its quality.
4. **"Any reading" against "main reading":** the component and pair-count claims pass if any reading matches, while other claims use the adopted one. So `s1-components` is reproduced only by the direct route, which is not the main one.
5. **Claims of absence:** readings are not supposed to decide these, yet they still need choices the paper leaves open. I used the main reading and marked an assumption where readings differ.
6. **Perfect correlations at N = 3:** the usual test gives p = 0. I followed the criterion and printed the exact p beside it.
7. **Findings across two datasets:** `versions` allows only one dataset, so I left it out.
8. **Small text edits:** any change to the entry forces a full rerun, which cost 46 minutes for a wording fix and an extra check in two finding cells.

## 4. Runtime and failures
- **Runtime:** the final run took 46 minutes, about 39 of them preprocessing. I ran it twice; the second run followed the edit in point 8, and the outcomes and conclusion texts are the same.
- **Not available:** the FNC toolbox and the Stanford maps could not be downloaded. Study 1's IC11 and IC17 are therefore matched by region only.
- **Could not be run:** the reading with 49 patients, because the patient excluded for artifacts cannot be identified.

## End of run

102 turns, 196 minutes, $10.24 at API prices, result: success.
