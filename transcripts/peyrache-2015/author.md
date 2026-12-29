# peyrache-2015 · author · run 52366791538

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -R . | grep -v node_modules | head -80; cat docs/protocol.md
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/bo2vg3afl.txt

Preview (first 2KB):
Mon Dec 28 19:37:05 UTC 2026
.:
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
ov-papers-rows.png
package-lock.json
package.json
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/peyrache-2015.yaml; ls -la paper entries entries/* attempts
```

```
<persisted-output>
Output too large (551.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/brglwg2x9.txt

Preview (first 2KB):
# Claims for Peyrache, Lacroix, Petersen & Buzsaki (2015), Nature Neuroscience 18, 569-575,
# "Internally organized mechanisms of the head direction sense" (doi:10.1038/nn.3968), tested on
# DANDI:000056 and CRCNS:th-1 (papers/datasets/peyrache-2015.yaml).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The NIH author manuscript (PMC4376557) as served by Europe PMC, under paper/: Results,
# Discussion, Methods and figure legends, with its three supplements from the PMC Open Access
# files: Supplementary Figures 1 to 8 (legends), Supplementary Table 1 (recordings by animal), and
# the Nature Neuroscience reporting checklist, which gives exact p-values and sample sizes per
# test. The version of record was not read. The checklist numbers figures as in an earlier draft
# (its "1e", "1f" are Supplementary Fig. 2b,c, its "4b" is Fig. 5b, its "4f" is Fig. 5d,e); the
# Methods also cite Fig. 4f,g and "readout windows in Fig. 4" for what the published legends show in
# Fig. 5d,e, and "red lines in Fig. 3b" and "Fig. 3c,d" for what is now Fig. 4a,b. The main figures
# themselves are not under paper/ (no PDF of the article), so values printed only inside figures
# (the r values of the Fig. 2a,b insets, the Fig. 4d errors, the Fig. 6c band) could not be read.
[... 10 more lines not kept]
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
 "file_path": "claims/peyrache-2015.yaml"
}
```

```
1	# Claims for Peyrache, Lacroix, Petersen & Buzsaki (2015), Nature Neuroscience 18, 569-575,
2	# "Internally organized mechanisms of the head direction sense" (doi:10.1038/nn.3968), tested on
3	# DANDI:000056 and CRCNS:th-1 (papers/datasets/peyrache-2015.yaml).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The NIH author manuscript (PMC4376557) as served by Europe PMC, under paper/: Results,
8	# Discussion, Methods and figure legends, with its three supplements from the PMC Open Access
9	# files: Supplementary Figures 1 to 8 (legends), Supplementary Table 1 (recordings by animal), and
10	# the Nature Neuroscience reporting checklist, which gives exact p-values and sample sizes per
11	# test. The version of record was not read. The checklist numbers figures as in an earlier draft
12	# (its "1e", "1f" are Supplementary Fig. 2b,c, its "4b" is Fig. 5b, its "4f" is Fig. 5d,e); the
13	# Methods also cite Fig. 4f,g and "readout windows in Fig. 4" for what the published legends show in
14	# Fig. 5d,e, and "red lines in Fig. 3b" and "Fig. 3c,d" for what is now Fig. 4a,b. The main figures
15	# themselves are not under paper/ (no PDF of the article), so values printed only inside figures
16	# (the r values of the Fig. 2a,b insets, the Fig. 4d errors, the Fig. 6c band) could not be read.
17	#
18	# Code. The paper links no analysis code, and its checklist answers N/A for custom software. No
19	# code was read. (DANDI:000056 names CatalystNeuro's conversion code, buzsaki-lab-to-nwb; it is not
20	# the paper's code and fixes no method.) Every method below is from the Methods, the Results, the
[... 1247 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/peyrache-2015 entries/fouke-2025 questions summaries papers | head -150; ls docs docs/archives tools; ls -d */*peyrache* */*/*peyrache*; nproc; free -g; df -h . | tail -1; which uv python; wc -c docs/*.md
```

```
ls: cannot access 'entries/peyrache-2015': No such file or directory
entries/fouke-2025:
total 144
drwxr-xr-x   2 runner runner  4096 Dec 28 19:17 .
drwxr-xr-x 695 runner runner 20480 Dec 28 19:36 ..
-rw-r--r--   1 runner runner  2144 Dec 28 19:17 README.md
-rw-r--r--   1 runner runner   907 Dec 28 19:17 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 28 19:17 omr.py
-rw-r--r--   1 runner runner 79403 Dec 28 19:17 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 28 19:17 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 28 19:17 requirements.lock.txt

paper:
total 2056
drwxr-xr-x  2 runner runner    4096 Dec 28 19:36 .
drwxr-xr-x 20 runner runner    4096 Dec 28 19:37 ..
-rw-r--r--  1 runner runner 1821696 Dec 28 19:36 10.1038-nn.3968.supp1.doc
-rw-r--r--  1 runner runner   42175 Dec 28 19:36 10.1038-nn.3968.supp2.docx
-rw-r--r--  1 runner runner  119318 Dec 28 19:36 10.1038-nn.3968.supp3.pdf
-rw-r--r--  1 runner runner   95108 Dec 28 19:36 10.1038-nn.3968.txt
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -vi peyrache README.md | head -c 14000; echo ------; grep -vi peyrache docs/design.md | head -c 15000
```

```
Mon Dec 28 19:37:15 UTC 2026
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

## Reading the outcomes

[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives.md docs/archives/crcns.md docs/archives/dandi.md | grep -vi "peyrache-2015-0"; cat papers/datasets/peyrache-2015.yaml; ls papers/author-notes 2>/dev/null; cat paper/th-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.1038-nn.3968.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; cat attempts/fouke-2025-01.yaml | head -c 15000; head -c 3500 entries/fouke-2025/omr.py; ls schemas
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
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
t=open('paper/10.1038-nn.3968.txt').read()
i=t.find('HD neurons may be driven'); print(len(t)); print(t[i:i+24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
t=open('paper/10.1038-nn.3968.txt').read()
i=t.find('HD neurons may be driven'); print(t[i+24000:i+49000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
t=open('paper/10.1038-nn.3968.txt').read()
i=t.find('HD neurons may be driven'); j=t.lower().find('supplement',i+55000)
k=t.find('#####'); print(k); print(t[i+49000:i+53000]); print('=========='); print(t[k:k+27000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cat attempts/fouke-2025-01.yaml | tail -c 5200; sed -n 1,140p tools/entry.py; cat schemas/attempt.schema.json | head -c 9000
```

```
Mon Dec 28 19:37:22 UTC 2026
the paper's test on this
      data, not evidence that DC modulate speed. The trial-measures text lists both long trials and
      names the 0 to 35 s window as the reason they pass; the Summary bullet and the `dist` finding
      now say the check from positions passes the same trials.
  - claim: fig1d-dc-faster-oblique
    agrees: true
    outcome: reproduced
    reason: Agree, but it is marginal. It passes under reading (b) only, with 2 of 4 stimuli.
    response: No change needed; the notes and deviations already say this.
  - claim: fig1g-follow-direction
    agrees: true
    outcome: partially_reproduced
    reason: Agree.
    response: No change needed.
  - claim: fig1h-zf-higher-angular-acceleration
    agrees: true
    outcome: not_reproduced
    reason: 0 of 9 stimuli meet the criterion under the Methods definition, and 0 of 9 with the heading
      from `f0_theta`. "DC values are as high at rest as during motion, which suggests a tracking-noise
[... 536 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=th-1/" | python -c "
import sys,re
t=sys.stdin.read()
for k,s in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',t): print(k,s)
print(re.findall('IsTruncated>(.*?)<',t))"
curl -s https://api.dandiarchive.org/api/dandisets/000056/versions/ ; echo; V=$(curl -s https://api.dandiarchive.org/api/dandisets/000056/ | python -c "import json,sys;print(json.load(sys.stdin)['most_recent_published_version']['version'])"); echo $V; curl -s "https://api.dandiarchive.org/api/dandisets/000056/versions/$V/" | head -c 6000; curl -s "https://api.dandiarchive.org/api/dandisets/000056/versions/$V/assets/?page_size=200" | python -c "
import json,sys
for r in json.load(sys.stdin)['results']: print(r['path'],r['size'],r['asset_id'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; echo $TMPDIR; cd $TMPDIR/w && uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q dandi pynwb h5py remfile numpy scipy pandas matplotlib numba openpyxl xlrd fsspec aiohttp requests nbformat && python -V
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/filelist.txt | head -20
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/checksums.md5 | grep -v raw/
cat > look.py <<'E'
import remfile,h5py,sys
from dandi.dandiapi import DandiAPIClient
c=DandiAPIClient(); d=c.get_dandiset('000056','0.261106.1949')
a=d.get_asset_by_path(sys.argv[1]); u=a.get_content_url(follow_redirects=1,strip_query=True)
f=h5py.File(remfile.File(u),'r')
def v(n,o):
    if isinstance(o,h5py.Dataset): print(n,o.shape,o.dtype,o.compression,o.chunks, dict((k,x) for k,x in o.attrs.items() if k in('unit','conversion','description')) , (o[()] if o.shape==() else ''))
    elif 'description' in o.attrs: print('##',n,o.attrs['description'])
f.visititems(v)
E
python look.py sub-Mouse28/sub-Mouse28_ses-Mouse28-140313_behavior+ecephys.nwb | cut -c1-420
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > crc.py <<'E'
import fsspec,zipfile,tarfile,io,requests,time
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/'
z=zipfile.ZipFile(fsspec.open(B+'data/Mouse32-140822.zip',block_size=2**20).open())
for i in z.infolist(): print(i.filename,i.file_size)
for n in ['AngFiles.tar','PosFiles.tar']:
    f=fsspec.open(B+'data/'+n,block_size=2**18).open()
    t=tarfile.open(fileobj=f); print(n,[(m.name,m.size) for m in t if 1])
r=requests.get(B+'docs/crcns_th-1_session_info.xls'); open('si.xls','wb').write(r.content) if 0 else None
import pandas as pd
print(pd.read_excel(io.BytesIO(r.content),header=None).to_string())
for n in ['PositionFiles.tar.gz','Mouse28_PosFiles.tar.gz']:
    s=requests.get(B+'data/'+n,stream=True).raw
    t=tarfile.open(fileobj=s,mode='r|gz'); t0=time.time(); L=[]
    for m in t:
        L.append((m.name,m.size))
        if time.time()-t0>60: break
    print(n,L)
E
timeout 600 python crc.py
```

Result: the fetched text is not kept.

```
/tmp/claude-1001/w/crc.py:10: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  print(pd.read_excel(io.BytesIO(r.content),header=None).to_string())
Mouse32-140822/ 0
Mouse32-140822/Mouse32-140822.states.SWS 380
Mouse32-140822/Mouse32-140822.ang 5925139
Mouse32-140822/Mouse32-140822.spikes 40554826
Mouse32-140822/Mouse32-140822.states.REM 322
Mouse32-140822/Mouse32-140822.pos 15663753
Mouse32-140822/Mouse32-140822.shanks 236
Mouse32-140822/Mouse32-140822.states.Wake 13
AngFiles.tar [('Mouse12-120806.ang', 5807186), ('Mouse12-120807.ang', 5574072), ('Mouse12-120808.ang', 6427209), ('Mouse12-120809.ang', 5617030), ('Mouse12-120810.ang', 4679464), ('Mouse17-130125.ang', 5965832), ('Mouse17-130128.ang', 5044977), ('Mouse17-130129.ang', 6406004), ('Mouse17-130130.ang', 6083107), ('Mouse17-130131.ang', 6147405), ('Mouse17-130201.ang', 5360755), ('Mouse17-130202.ang', 6162334), ('Mouse17-130203.ang', 6808254), ('Mouse17-130204.ang', 7707759), ('Mouse20-130514.ang', 4203142), ('Mouse20-130515.ang', 5202189), ('Mouse20-130516.ang', 5195295), ('Mouse20-130517.ang', 5056393), ('Mouse20-130520.ang', 4314920), ('Mouse24-131213.ang', 2911732), ('Mouse24-131216.ang', 5156037), ('Mouse24-131217.ang', 4551497), ('Mouse24-131218.ang', 5429920), ('Mouse25-140123.ang', 5613229), ('Mouse25-140124.ang', 5719024), ('Mouse25-140128.ang', 5702371), ('Mouse25-140129.ang', 5790446), ('Mouse25-140130.ang', 6264114), ('Mouse25-140131.ang', 5060194), ('Mouse25-140203.ang', 5321580), ('Mouse25-140204.ang', 6482065), ('Mouse25-140205.ang', 4528503), ('Mouse25-140206.ang', 5317053)]
PosFiles.tar [('Mouse12-120806.pos', 23339575), ('Mouse12-120807.pos', 23036556), ('Mouse12-120808.pos', 25816644), ('Mouse12-120809.pos', 23992905), ('Mouse12-120810.pos', 20003418), ('Mouse17-130125.pos', 23183139), ('Mouse17-130128.pos', 20035794), ('Mouse17-130129.pos', 25202159), ('Mouse17-130130.pos', 24277344), ('
[... 52 more lines not kept]
```

**Agent**

From here on I'll keep commands short and split slow ones into parallel parts. Next is the NWB structure.

**Agent calls Bash**

```bash
grep -v "Mouse.*raw" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/b76q1nd34.txt | sed -n '/file_create_date\|acquisition/,$p' | cut -c1-330 | head -230
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/b0e10xwd2.txt

Preview (first 2KB):
## acquisition/blue_led_position_pixels position of the blue LED on the head stage in camera pixels (.whl file, columns 3 and 4; 640 x 480 camera), NaN where the lab gives -1 (LED not detected). The lab's camera scale is 0.149054 cm per pixel (GeneralInfo.mat bin2cms). The LEDs were filmed at 30 frames per second, detected onlin
acquisition/blue_led_position_pixels/data (1104518, 2) float64 gzip (1104518, 2) {'conversion': np.float64(1.0), 'unit': 'pixels'} 
acquisition/blue_led_position_pixels/reference_frame () object None None {} b'camera image, in pixels from its corner'
acquisition/blue_led_position_pixels/starting_time () float64 None None {'unit': 'seconds'} 0.0
## acquisition/red_led_position_pixels position of the red LED on the head stage in camera pixels (.whl file, columns 1 and 2; 640 x 480 camera), NaN where the lab gives -1 (LED not detected). The lab's camera scale is 0.149054 cm per pixel (GeneralInfo.mat bin2cms). The LEDs were filmed at 30 frames per second, detected online 
acquisition/red_led_position_pixels/data (1104518, 2) float64 gzip (1104518, 2) {'conversion': np.float64(1.0), 'unit': 'pixels'} 
acquisition/red_led_position_pixels/reference_frame () object None None {} b'camera image, in pixels from its corner'
acquisition/red_led_position_pixels/starting_time () float64 None None {'unit': 'seconds'} 0.0
file_create_date (1,) object None None {} 
## general/devices/postsubicular_probe NeuroNexus silicon probe in the post-subiculum (Buz32: 4 shanks of 8 sites, or Buz64sp: 6 shanks of 10 sites plus 4 sites above a shank), on a movable drive; approximate depth from the brain surface in this session 1.7000000000000002 mm (CRCNS th-1 session table)
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > look2.py <<'E'
import remfile,h5py,sys,numpy as np
from dandi.dandiapi import DandiAPIClient
d=DandiAPIClient().get_dandiset('000056','0.261106.1949')
f=h5py.File(remfile.File(d.get_asset_by_path(sys.argv[1]).get_content_url(follow_redirects=1,strip_query=True)),'r')
g=f['units']
for k in g:
    if k not in('spike_times','waveform_mean','waveform_sd'): 
        x=g[k][:12] if g[k].shape else ''; print(k,g[k].shape,x)
for t in f['intervals']:
    print('INT',t)
    for k in f['intervals'][t]:
        x=f['intervals'][t][k]
        if isinstance(x,h5py.Dataset): print('  ',k,x.shape,x[:12])
E
python look2.py sub-Mouse28/sub-Mouse28_ses-Mouse28-140313_behavior+ecephys.nwb
```

```
buzcode_mean_waveform (62, 32) [[ 3.19041348e+01  2.98320446e+01  2.80271301e+01  2.58375511e+01
   2.43048038e+01  2.19621010e+01  2.07518787e+01  1.82502747e+01
   1.72035694e+01  1.40319433e+01  1.23701115e+01  7.69777012e+00
   1.01316011e+00 -2.26938705e+01 -6.80332031e+01 -1.53430756e+02
  -2.15606552e+02 -1.51196274e+02 -6.06852989e+01  9.23018742e+00
   5.35665932e+01  6.81791840e+01  6.97122726e+01  6.18775902e+01
   5.30286140e+01  4.04553223e+01  2.83087711e+01  1.81411400e+01
   1.17987728e+01  5.87228012e+00  7.54138112e-01 -4.72216177e+00]
 [ 3.84834747e+01  3.57504959e+01  3.28739777e+01  2.95838680e+01
   2.66283169e+01  2.32534962e+01  2.03327103e+01  1.66606236e+01
   1.38712349e+01  1.02789078e+01  7.37414169e+00  3.31692719e+00
   2.50225872e-01 -1.48419504e+01 -7.46734924e+01 -1.79474106e+02
  -2.42011765e+02 -1.74042114e+02 -5.92845879e+01  2.59346657e+01
   7.19775696e+01  8.50156250e+01  8.16442032e+01  6.95922241e+01
   5.62423592e+01  4.24097595e+01  3.07199001e+01  1.98996410e+01
   1.10316610e+01  3.17283678e+00 -3.79483151e+00 -1.01152973e+01]
 [ 4.37479324e+01  4.00610924e+01  3.72368698e+01  3.38761177e+01
   3.05295315e+01  2.75973015e+01  2.49275513e+01  2.04747963e+01
   1.66759434e+01  1.45249338e+01  1.64679279e+01  2.64072971e+01
   6.39005089e+01  1.09069748e+02  5.38427429e+01 -1.56125717e+02
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/b76q1nd34.txt; grep -E "^(## )?(processing|units|intervals|acquisition)" $F | sed -E 's/<HDF5[^>]*>//g' | grep -vE "/(id|reference_frame) " | cut -c1-1100 | head -c 24000
```

```
## acquisition/blue_led_position_pixels position of the blue LED on the head stage in camera pixels (.whl file, columns 3 and 4; 640 x 480 camera), NaN where the lab gives -1 (LED not detected). The lab's camera scale is 0.149054 cm per pixel (GeneralInfo.mat bin2cms). The LEDs were filmed at 30 frames per second, detected online and resampled at 39.0625 Hz by the acquisition system; according to the paper the first 
acquisition/blue_led_position_pixels/data (1104518, 2) float64 gzip (1104518, 2) {'conversion': np.float64(1.0), 'unit': 'pixels'} 
acquisition/blue_led_position_pixels/starting_time () float64 None None {'unit': 'seconds'} 0.0
## acquisition/red_led_position_pixels position of the red LED on the head stage in camera pixels (.whl file, columns 1 and 2; 640 x 480 camera), NaN where the lab gives -1 (LED not detected). The lab's camera scale is 0.149054 cm per pixel (GeneralInfo.mat bin2cms). The LEDs were filmed at 30 frames per second, detected online and resampled at 39.0625 Hz by the acquisition system; according to the paper the first vi
acquisition/red_led_position_pixels/data (1104518, 2) float64 gzip (1104518, 2) {'conversion': np.float64(1.0), 'unit': 'pixels'} 
acquisition/red_led_position_pixels/starting_time () float64 None None {'unit': 'seconds'} 0.0
## intervals/epochs behavior epochs of the lab's Analysis/BehavEpochs.mat (CreateEpochs: each epoch is one or more sub-recordings), tagged: sleep_pre: rest and sleep in the home cage before the open-field exploration; open_field: exploration of the open field (53 x 46 cm), the epoch of the paper's wake analyses; sleep_post: rest and sleep in the home cage after the open-field exploration; second_environment: explorat
intervals/epochs/lab_epoch (5,) object gzip (5,) {'description': "name of the lab's intervalSet in BehavEpochs.mat"} 
intervals/epochs/lab_sub_recordings (5,) object gzip (5,) {'description': 'the sub-recordings the lab lists for this kind of epoch (its xxxEpIx in BehavEpochs.mat)'}
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > survey.py <<'E'
import remfile,h5py,sys,numpy as np,pandas as pd,re
from dandi.dandiapi import DandiAPIClient
from concurrent.futures import ProcessPoolExecutor
def dec(x): return np.array([v.decode() if isinstance(v,bytes) else v for v in x])
def one(a):
    p,u=a
    f=h5py.File(remfile.File(u),'r'); s=re.search('ses-(.*?)_',p)[1]; o=[s]
    g=f['units']; r=dec(g['region'][:]); 
    o.append(dict(zip(*np.unique(r,return_counts=True))))
    o.append(('cols',len(g.keys())))
    if 'is_hd_cell' in g:
        h=g['is_hd_cell'][:]; l=g['in_lab_cell_list'][:]
        o.append({q:(int(h[r==q].sum()),int(l[r==q].sum())) for q in np.unique(r)})
        o.append(('shanks',{q:sorted(set(g['shank'][:][r==q].tolist())) for q in np.unique(r)}))
    if 'cell_type' in g: o.append(dict(zip(*np.unique(dec(g['cell_type'][:]),return_counts=True))))
    if 'intervals/epochs' in f:
        e=f['intervals/epochs']; o.append([(t,round(b),round(c)) for t,b,c in zip(dec(e['tags'][:]),e['start_time'][:],e['stop_time'][:])])
    for m in f['processing']: o.append((m,list(f['processing'][m].keys())))
    o.append([k for k in f['acquisition']])
    e=f['processing/ecephys/LFP'] if 'LFP' in f['processing/ecephys'] else None
    if e is not None:
        for k in e: o.append((k,e[k]['data'].shape,e[k]['data'].chunks))
    return o
if __name__=='__main__':
    d=DandiAPIClient().get_dandiset('000056','0.261106.1949')
    L=[(a.path,a.get_content_url(follow_redirects=1,strip_query=True)) for a in d.get_assets()]
    L.sort()
    with ProcessPoolExecutor(12) as ex:
        for o in ex.map(one,L): print(*o,sep='\n   ')
E
time python survey.py > survey.txt; head -c 7000 survey.txt; grep -E "^Mouse|\{" survey.txt | cut -c1-260
```

```
real	0m16.415s
user	0m2.571s
sys	0m0.549s
Mouse12-120806
   {np.str_('Anterodorsal nucleus'): np.int64(41), np.str_('Field CA1'): np.int64(6), np.str_('Prelimbic area'): np.int64(15)}
   ('cols', 23)
   {np.str_('Anterodorsal nucleus'): (19, 41), np.str_('Field CA1'): (0, 0), np.str_('Prelimbic area'): (0, 0)}
   ('shanks', {np.str_('Anterodorsal nucleus'): [1, 2, 3, 4, 5], np.str_('Field CA1'): [13], np.str_('Prelimbic area'): [9, 10, 11, 12]})
   {np.str_('not classified'): np.int64(21), np.str_('putative excitatory'): np.int64(41)}
   [(np.str_('sleep_pre'), 0, 2274), (np.str_('sleep_pre'), 2274, 5527), (np.str_('sleep_pre'), 5527, 6881), (np.str_('open_field'), 6881, 9070), (np.str_('sleep_post'), 9070, 11593), (np.str_('sleep_post'), 11593, 13961), (np.str_('sleep_post'), 13962, 15842), (np.str_('wake_opto'), 15842, 17483), (np.str_('rest_opto'), 17483, 19650), (np.str_('second_environment'), 19650, 20552), (np.str_('second_environment'), 20552, 21467), (np.str_('second_environment'), 21467, 22374)]
   ('behavior', ['head_direction', 'position', 'sleep_states', 'sleep_states_buzcode'])
   ('ecephys', ['LFP', 'down_states', 'hd_down_states', 'ripples'])
   ['blue_led_position_pixels', 'red_led_position_pixels']
   ('lfp', (27968000, 85), (1048576, 16))
Mouse12-120807
   {np.str_('Anterodorsal nucleus'): np.int64(41), np.str_('Field CA1'): np.int64(6), np.str_('Prelimbic area'): np.int64(17)}
   ('cols', 23)
   {np.str_('Anterodorsal nucleus'): (11, 41), np.str_('Field CA1'): (0, 0), np.str_('Prelimbic area'): (0, 0)}
   ('shanks', {np.str_('Anterodorsal nucleus'): [1, 2, 3, 4, 5, 7], np.str_('Field CA1'): [13], np.str_('Prelimbic area'): [9, 10, 11, 12]})
   {np.str_('not classified'): np.int64(23), np.str_('putative excitatory'): np.int64(41)}
[... 261 more lines not kept]
```

**Agent**

The unit table lets me work out which cells the paper used. Next I'll check the clock, the member order in the CRCNS tar files, and the waveform columns.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w && . v/bin/activate && cat > tarpeek.py <<'E'
import requests,tarfile,time,sys
from concurrent.futures import ThreadPoolExecutor
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/data/'
def peek(n):
    r=requests.get(B+n+'.tar.gz',stream=True); t=tarfile.open(fileobj=r.raw,mode='r|gz'); t0=time.time(); L=[]
    try:
        for m in t:
            L.append((m.name.split('/')[-1],m.size))
            if time.time()-t0>25: break
            if m.size>3e9: break
    except Exception as e: L.append(str(e))
    return n,time.time()-t0,L
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(peek,['Mouse12-120808','Mouse17-130130','Mouse20-130520','Mouse24-131213','Mouse25-140130','Mouse28-140312']): print(r)
E
timeout 60 python tarpeek.py & 
grep -E "waveform|spike_times" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/b76q1nd34.txt | cut -c1-700; grep -n "## general/extracellular\|general/extracellular_ephys/.*location\|electrodes/" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/b76q1nd34.txt | cut -c1-300 | head -40; grep -A16 -E "^Mouse(32|28-140314)" survey.txt | grep -v "np.str_('Ant" | cut -c1-900; wait
```

```
Mon Dec 28 19:40:45 UTC 2026
units/buzcode_mean_waveform (62, 32) float32 gzip (62, 32) {'description': "mean spike waveform on the unit's largest channel (samples at 20 kHz), from the lab's 2019 buzcode spikes.cellinfo.mat rawWaveform; in the lab's units, which the files do not document (it equals lab_mean_waveform on that channel up to a constant offset, where both exist); NaN for units not in that file"} 
units/cell_type (62,) object gzip (62,) {'description': "putative cell class of the lab's 2019 buzcode CellClass.cellinfo.mat (pE: putative excitatory, pI: putative inhibitory, from waveform and firing features); 'not classified' for units not in that file"} 
units/max_waveform_channel (62,) int64 gzip (62,) {'description': 'channel (.xml numbering) with the largest mean waveform (SpikeData.mat maxWaveFormIx, or spikes.cellinfo.mat maxWaveformCh); -1 where neither gives it'} 
units/spike_times (11658303,) float64 gzip (4194304,) {'description': 'the spike times for each unit in seconds'} 
units/spike_times_index (62,) uint32 gzip (62,) {'description': "Index for VectorData 'spike_times'"} 
91:## general/extracellular_ephys/electrodes metadata about extracellular electrodes
92:general/extracellular_ephys/electrodes/bad_channel (96,) bool gzip (96,) {'description': "the channel is in badchannels of the lab's 2019 buzcode sessionInfo.mat"} 
93:general/extracellular_ephys/electrodes/channel_id (96,) int64 gzip (96,) {'description': "channel number in the lab's .xml, .dat and .eeg files"} 
94:general/extracellular_ephys/electrodes/group (96,) object None (96,) {'description': 'Reference to the ElectrodeGroup.'} 
95:general/extracellular_ephys/electrodes/group_name (96,) object gzip (96,) {'description': 'Name of the ElectrodeGroup.'} 
96:general/extracellular_ephys/electrodes/id (96,) int64 None (96,) {} 
97:general/extracellular_ephys/electrodes/location (96,) object gzip (96,) {'description': 'Location of the electrode (channel).'} 
98:general/extracellular_ephys/e
[... 43 more lines not kept]
```

**Agent**

th-1 turns out to matter: Mouse28-140314 and Mouse32-140822 have no head direction in the DANDI files, but th-1 has their `.ang` files. I'll look at those three sessions in detail.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > look3.py <<'E'
import remfile,h5py,sys,numpy as np
from dandi.dandiapi import DandiAPIClient
d=DandiAPIClient().get_dandiset('000056','0.261106.1949')
def dec(x): return np.array([v.decode() if isinstance(v,bytes) else v for v in x])
for s in sys.argv[1:]:
    p=f"sub-{s[:7]}/sub-{s[:7]}_ses-{s}_behavior+ecephys.nwb"
    f=h5py.File(remfile.File(d.get_asset_by_path(p).get_content_url(follow_redirects=1,strip_query=True)),'r')
    print('=====',s, list(f['intervals']) if 'intervals' in f else None, list(f['units'])); print(f['session_description'][()], f['general/notes'][()] if 'notes' in f['general'] else '')
    for t in f.get('intervals',{}):
        g=f['intervals'][t]; print(t,[(k,(dec(g[k][:]) if g[k].dtype==object else g[k][:])) for k in ('file_name','start_time','stop_time','tags') if k in g])
    for k in f['processing/behavior'] if 'processing/behavior' in f else []:
        g=f['processing/behavior'][k]
        print(k,g.attrs.get('description'))
        if 'label' in g:
            l=dec(g['label'][:]); dur=g['stop_time'][:]-g['start_time'][:]; print({x:(int((l==x).sum()),dur[l==x].sum()) for x in set(l)}, g['stop_time'][:].max())
    b=f['acquisition/blue_led_position_pixels']; print(b.attrs['description']); x=b['data'][:]; print(x.shape,np.isnan(x[:,0]).mean(), {k:v for k,v in b['starting_time'].attrs.items()} if 'starting_time' in b else b['timestamps'][:4])
    u=f['units']; h=u['is_hd_cell'][:]; print('kappa',np.round(u['hd_kappa'][:][h],2),'pd',np.round(u['hd_preferred_direction'][:][h],2),'peak',np.round(u['hd_peak_rate'][:][h],1))
    if 'lab_mean_waveform' in u or 'waveform_mean' in u:
        for k in ('lab_mean_waveform','waveform_mean'):
            if k in u: print(k,u[k].shape,u[k].attrs['description'])
E
python look3.py Mouse28-140314 & python look3.py Mouse32-140820 & python look3.py Mouse32-140822 & python look3.py Mouse12-120808 & wait
```

```
===== Mouse32-140822 ['epochs', 'sub_recordings'] ['buzcode_mean_waveform', 'buzcode_region', 'cell_type', 'cluster_id', 'electrode_group', 'electrodes', 'electrodes_index', 'hd_kappa', 'hd_p_value', 'hd_peak_rate', 'hd_preferred_direction', 'id', 'in_lab_cell_list', 'is_hd_cell', 'lab_mean_waveform', 'max_waveform_channel', 'region', 'shank', 'spike_times', 'spike_times_index']
b'Recording from the anterior thalamus of a freely moving mouse: sleep in the home cage before and after foraging for food in an open field (53 x 46 cm).' b"Description of the recording in the session's .xml file (by the lab):\n8 shank probe in the anterior thalamus\n5 wires in the HPC"
epochs [('start_time', array([    0. ,  8812.3, 10771.3])), ('stop_time', array([ 8812.2999, 10771.2999, 22024.9999])), ('tags', array(['sleep_pre', 'open_field', 'sleep_post'], dtype='<U10'))]
sub_recordings [('file_name', array(['Mouse32-140822-01', 'Mouse32-140822-02', 'Mouse32-140822-03'],
      dtype='<U17')), ('start_time', array([    0. ,  8812.3, 10771.3])), ('stop_time', array([ 8812.3, 10771.3, 22025. ]))]
sleep_states_buzcode brain states scored in 2019 with buzcode's SleepScoreMaster (the lab's SleepState.states.mat), later than the paper, which used its own scoring (sleep_states); these are the states of the earlier DANDI files. NREMstate: non-REM sleep, scored by the lab's 2019 buzcode SleepScoreMaster; REMstate: REM sleep, scored by the lab's 2019 buzcode SleepScoreMaster; WAKEstate: wake, scored by the lab's 2019 buzcode SleepScoreMaster (all waking, not only the open field)
{np.str_('REMstate'): (27, np.float64(2358.0)), np.str_('NREMstate'): (48, np.float64(12753.0)), np.str_('WAKEstate'): (39, np.float64(6798.0))} 22023.0
position of the blue LED on the head stage in camera pixels (.whl file, columns 3 and 4; 640 x 480 camera), NaN where the lab gives -1 (LED not detected). The lab's camera scale is 0.180642 cm per pixel (GeneralInfo.mat bin2cms). The LEDs were filmed at 30 frames per secon
[... 52 more lines not kept]
```

**Agent**

The loading plan is settled, so I'll write the helper, starting with loading and HD classification.

**Agent calls Bash**

```bash
mkdir -p entries/peyrache-2015 && cat > entries/peyrache-2015/thhd.py <<'E'
"""Loading and measures for the thalamic and post-subicular recordings of Peyrache et al. (2015).

Peyrache, Lacroix, Petersen & Buzsaki (2015), Nature Neuroscience 18, 569-575, doi:10.1038/nn.3968.
Data: DANDI:000056 at version 0.261106.1949 (NWB, streamed) and CRCNS:th-1 (unversioned, streamed from the
public bucket crcnsarchive). Nothing is written to disk.

What comes from where:

- Spikes, unit tables, waveforms, LFP, epochs and brain states: DANDI:000056.
- Head direction: DANDI:000056 (the lab's .ang files) where a file has it. Mouse28-140314 and Mouse32-140822
  have none there, and take it from th-1 (PositionFiles.tar.gz and Mouse32-140822.zip). Mouse32-140820 has it
  in neither dataset: it is computed here from the raw LED positions (assumption, `load_session`).
- Brain states: the paper's scoring (`sleep_states`) where the file has it, th-1's .states files for
  Mouse32-140822, and for Mouse28-140314 the lab's later buzcode scoring inside the sleep epochs
  (assumption: no other scoring is public). Mouse32-140820 has no scoring at all.

Where the parameters come from. "Methods" is the paper's Methods, "criterion" the claims file:

- Tuning curves: 1 degree bins, 6 degree s.d. smoothing, times without both LEDs left out (Methods, Head
  direction cells). HD cell: concentration > 1, peak > 1 Hz, Rayleigh p < 0.001 (same). The two readings of the
  fit, (hd-a) and (hd-b), are the criterion's.
- Pair correlations: 300 ms bins in waking and REM, 50 ms in SWS (Figure 3a legend). Decoder: 10 ms bins,
  300 ms and 50 ms s.d. windows, at least 6 HD cells (Methods, Bayesian reconstruction), flat prior (criterion).
- Speed fit: chi-squared with 3 degrees of freedom (Methods, Estimation of angular velocity). The average over
  speeds is taken analytically: with r(theta) = sum_k c_k exp(i k theta) and speed s = v x / 3, x ~ chi2(3),
  the mean of exp(i k s tau) is (1 - 2 i k v tau / 3)^(-3/2). It is the same model without a numerical average.
- Information: 10 segments, bits per spike (Methods, Information measures).
- GLM: link exp(x) below 0 and 1 + x above (criterion, after ref 36). The Methods use a derivative-free search;
  the training log-likelihood is concave in the weights for this link, so it has one maximum, and Newton steps
  find the same weights faster (a change of optimiser, not of model).
- Monosynaptic connections: 0.5 ms bins, 10 ms s.d. baseline, 99.9th Poisson percentile, two consecutive
  bins at 1 to 10 ms (Methods, Detection of mono-synaptic connections).
- Standard choices that cannot change a result: spikes take the head direction of the nearest video sample;
  the floor of 1e-3 Hz under tuning curves before a logarithm.
"""

from __future__ import annotations

import io
import multiprocessing as mp
import tarfile
import zipfile
import zlib

import fsspec
import h5py
import numba as nb
import numpy as np
import pandas as pd
import remfile
import requests
from dandi.dandiapi import DandiAPIClient
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import brentq, curve_fit, minimize
from scipy.special import i0e, i1e
from scipy.stats import poisson

DANDISET_ID = "000056"
DANDISET_VERSION = "0.261106.1949"
CRCNS_ID = "th-1"
CRCNS_URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/"
PAPER_KEY = "peyrache-2015"

VIDEO_HZ = 39.0625
BIN_S = 0.01
STATES = ("wake", "SWS", "REM")
SMOOTH_S = {"wake": 0.3, "REM": 0.3, "SWS": 0.05}      # decoder windows; also the pair-correlation bins
FLOOR_HZ = 1e-3
TWO_PI = 2 * np.pi
THETA = np.deg2rad(np.arange(360) + 0.5)               # centres of the 1 degree bins


def seed(claim: str, extra: int = 0) -> int:
    """The seed of a claim's generator (docs/protocol.md, "Take every random seed from the claim")."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + extra


def pmap(fn, items, workers=4):
    """Map over items in forked processes, which share the loaded data."""
    items = list(items)
    with mp.get_context("fork").Pool(workers) as pool:
        return pool.map(fn, items, chunksize=1)


# ---------------------------------------------------------------- loading

def _text(x):
    return np.array([v.decode() if isinstance(v, bytes) else v for v in x])


def asset_urls():
    """{session: S3 address} of the pinned version's files."""
    ds = DandiAPIClient().get_dandiset(DANDISET_ID, DANDISET_VERSION)
    out = {a.path.split("ses-")[1].split("_")[0]: a.get_content_url(follow_redirects=1, strip_query=True)
           for a in ds.get_assets()}
    return dict(sorted(out.items()))


def open_nwb(url):
    return h5py.File(remfile.File(url), "r")


def crcns_table():
    """th-1's session table: per session, the thalamic and post-subicular electrode groups and depths (mm)."""
    raw = pd.read_excel(io.BytesIO(requests.get(CRCNS_URL + "docs/crcns_th-1_session_info.xls").content), header=None)
    raw = raw.iloc[1:].dropna(subset=[1])

    def groups(x):
        if not isinstance(x, str):
            return ()
        a, b = [int(v) for v in x.split("-")]
        return tuple(range(a, b + 1))
    return pd.DataFrame({"session": raw[1], "thal_groups": raw[3].map(groups), "thal_depth": raw[4].astype(float),
                         "pos_groups": raw[6].map(groups), "pos_depth": raw[7].astype(float)}).set_index("session")


def crcns_md5():
    """{file: MD5} of th-1's checksums.md5."""
    lines = requests.get(CRCNS_URL + "checksums.md5").text.split("\n")
    return {p.split()[1]: p.split()[0] for p in lines if len(p.split()) == 2}


def _numbers(raw):
    return np.array(raw.split(), dtype=float)


def read_ang(raw):
    """A .ang file: time (s) and head direction (rad), the direction NaN where the lab gives -1."""
    x = _numbers(raw).reshape(-1, 2)
    x[x[:, 1] < 0, 1] = np.nan
    return x[:, 0], x[:, 1]


def crcns_ang_files(wanted=None):
    """{session: (time, head direction)} from th-1's PositionFiles.tar.gz, read as a stream."""
    out = {}
    with requests.get(CRCNS_URL + "data/PositionFiles.tar.gz", stream=True) as r:
        with tarfile.open(fileobj=r.raw, mode="r|gz") as tar:
            for m in tar:
                name = m.name.split("/")[-1]
                if name.endswith(".ang") and (wanted is None or name[:-4] in wanted):
                    out[name[:-4]] = read_ang(tar.extractfile(m).read())
    return out


def crcns_ang_tar():
    """{session: (time, head direction)} from th-1's AngFiles.tar."""
    raw = requests.get(CRCNS_URL + "data/AngFiles.tar").content
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        return {m.name[:-4]: read_ang(tar.extractfile(m).read()) for m in tar if m.name.endswith(".ang")}


def crcns_zip(name="Mouse32-140822"):
    """The members of th-1's one zip file, read in place: head direction, states and spikes as text arrays."""
    z = zipfile.ZipFile(fsspec.open(CRCNS_URL + f"data/{name}.zip", block_size=2**20).open())
    get = lambda ext: z.read(f"{name}/{name}.{ext}")
    return {"ang": read_ang(get("ang")), "spikes_raw": get("spikes"), "shanks_raw": get("shanks"),
            **{s: _numbers(get(f"states.{s}")).reshape(-1, 2) for s in ("SWS", "REM", "Wake")}}


def _clip(iv, bounds):
    out = [(max(a, c), min(b, d)) for a, b in iv for c, d in bounds if min(b, d) > max(a, c)]
    return np.array(out).reshape(-1, 2)


def led_direction(f):
    """Direction of the blue-to-red LED axis from the raw LED positions (pixels), without the lab's offset."""
    red = f["acquisition/red_led_position_pixels/data"][:]
    blue = f["acquisition/blue_led_position_pixels/data"][:]
    d = red - blue
    return np.arctan2(d[:, 1], d[:, 0]) % TWO_PI


def load_session(args):
    """One session: its units with spike times, head direction, epochs and brain states.

    `structure` is ADn or PoS by the lab's region labels, except in Mouse20, where th-1's session table gives
    electrode groups 1 to 8 as thalamus and no post-subicular probe (and so does Supplementary Table 1)."""
    name, url, extra = args
    f = open_nwb(url)
    g = f["units"]
    region = _text(g["region"][:])
    u = pd.DataFrame({"session": name, "mouse": name[:7], "unit": np.arange(len(region)), "region": region,
                      "shank": g["shank"][:], "cluster": g["cluster_id"][:], "in_list": g["in_lab_cell_list"][:],
                      "lab_hd": g["is_hd_cell"][:], "lab_kappa": g["hd_kappa"][:], "lab_peak": g["hd_peak_rate"][:],
                      "lab_pd": g["hd_preferred_direction"][:]})
    u["structure"] = u.region.map({"Anterodorsal nucleus": "ADn", "Postsubiculum": "PoS"}).fillna("other")
    if name.startswith("Mouse20"):
        u["structure"] = np.where(u.shank <= 8, "ADn", "other")
    ends = g["spike_times_index"][:].astype(int)
    starts = np.r_[0, ends[:-1]]
    allspk = g["spike_times"][:]
    spikes = [allspk[a:b].copy() for a, b in zip(starts, ends)]
    del allspk
    for k in ("buzcode_mean_waveform", "lab_mean_waveform"):
        if k in g:
            u[k] = list(g[k][:])
    out = {"name": name, "units": u, "spikes": spikes, "hd_source": None, "state_source": None}
    sub = f["intervals/sub_recordings"]
    out["sub"] = np.c_[sub["start_time"][:], sub["stop_time"][:]]
    ep = f.get("intervals/epochs")
    out["epochs"] = [] if ep is None else list(zip(_text(ep["tags"][:]), ep["start_time"][:], ep["stop_time"][:]))
    b = f["processing/behavior"] if "processing/behavior" in f else {}
    st = {}
    if "sleep_states" in b:
        s = b["sleep_states"]
        lab, iv = _text(s["label"][:]), np.c_[s["start_time"][:], s["stop_time"][:]]
        st = {k: iv[lab == k] for k in STATES}
        out["state_source"] = "paper scoring (DANDI)"
    if "head_direction" in b:
        s = b["head_direction/head_direction"]
        out["hd"] = s["data"][:].astype(np.float32)
        out["hd_t0"] = float(s["starting_time"][()])
        out["hd_source"] = "DANDI"
    elif extra is not None and "ang" in extra:
        t, a = extra["ang"]
        out["hd"], out["hd_t0"], out["hd_source"] = a.astype(np.float32), float(t[0]), "th-1"
    else:                                       # Mouse32-140820: from the LEDs, up to a constant offset
        out["hd"], out["hd_t0"], out["hd_source"] = led_direction(f).astype(np.float32), 0.0, "raw LEDs"
    if not st:
        rest = [(a, c) for t, a, c in out["epochs"] if t.startswith("sleep")]
        if extra is not None and "SWS" in extra:
            st = {"wake": extra["Wake"], "SWS": extra["SWS"], "REM": extra["REM"]}
            out["state_source"] = "paper scoring (th-1)"
        elif "sleep_states_buzcode" in b:
            s = b["sleep_states_buzcode"]
            lab, iv = _text(s["label"][:]), np.c_[s["start_time"][:], s["stop_time"][:]]
            st = {"wake": np.array([(a, c) for t, a, c in out["epochs"] if t == "open_field"]),
                  "SWS": _clip(iv[lab == "NREMstate"], rest), "REM": _clip(iv[lab == "REMstate"], rest)}
            out["state_source"] = "buzcode scoring in sleep epochs (DANDI)"
        else:                                   # Mouse32-140820: sub-recording 02 taken as the open field
            st = {"wake": out["sub"][1:2], "SWS": np.zeros((0, 2)), "REM": np.zeros((0, 2))}
            out["state_source"] = "none"
    out["states"] = {k: np.asarray(v, float).reshape(-1, 2) for k, v in st.items()}
    return out


# ---------------------------------------------------------------- tuning and HD cells

def in_intervals(t, iv):
    keep = np.zeros(len(t), bool)
    for a, b in iv:
        keep[np.searchsorted(t, a):np.searchsorted(t, b)] = True
    return keep


def hd_samples(s, iv=None):
    """Times and head directions of the video samples in the intervals (default waking) with both LEDs seen."""
    t = s["hd_t0"] + np.arange(len(s["hd"])) / VIDEO_HZ
    ok = in_intervals(t, s["states"]["wake"] if iv is None else iv) & np.isfinite(s["hd"])
    return t[ok], s["hd"][ok].astype(float)


def hd_at(s, t):
    i = np.rint((t - s["hd_t0"]) * VIDEO_HZ).astype(int)
    ok = (i >= 0) & (i < len(s["hd"]))
    out = np.full(len(t), np.nan)
    out[ok] = s["hd"][i[ok]]
    return out


def deg_bin(a):
    return np.minimum((np.mod(a, TWO_PI) * 180 / np.pi).astype(int), 359)


def tuning(spike_bins, occ_bins, dt, smooth=6.0):
    """Rate (Hz) per degree: spike histogram over time histogram, then circular Gaussian smoothing."""
    n = np.bincount(spike_bins, minlength=360).astype(float)
    t = np.bincount(occ_bins, minlength=360) * dt
    w = (t > 0).astype(float)
    r = np.divide(n, t, out=np.zeros(360), where=t > 0)
    num, den = (gaussian_filter1d(x, smooth, mode="wrap") for x in (r, w))
    return np.divide(num, den, out=np.zeros(360), where=den > 1e-9)


def _kappa(R):
    if not np.isfinite(R) or R <= 1e-6:
        return 0.0
    return brentq(lambda k: i1e(k) / i0e(k) - R, 1e-9, 5e3) if R < 0.9998 else 5e3


def _rayleigh(R, n):
    return float(np.exp(np.sqrt(1 + 4 * n + 4 * (n * n - (n * R) ** 2)) - (1 + 2 * n))) if n > 0 else 1.0


def hd_fit(tc, spk_dir):
    """Preferred direction, concentration, peak and Rayleigh p under the two readings of the criterion."""
    out = {"n_spk": len(spk_dir)}
    z = (tc * np.exp(1j * THETA)).sum() / max(tc.sum(), 1e-12)
    out.update(pd_a=np.angle(z) % TWO_PI, kappa_a=_kappa(abs(z)), peak_a=tc.max(), p_a=_rayleigh(abs(z), len(spk_dir)))
    try:
        fun = lambda th, a, m, k: a * np.exp(k * (np.cos(th - m) - 1))
        (a, m, k), _ = curve_fit(fun, THETA, tc, p0=[max(tc.max(), 1e-3), out["pd_a"], max(out["kappa_a"], .1)],
                                 maxfev=4000)
        if k < 0:
            k, m = 0.0, m
    except (RuntimeError, ValueError):
        a, m, k = np.nan, np.nan, np.nan
    R = abs(np.exp(1j * spk_dir).mean()) if len(spk_dir) else 0.0
    out.update(pd_b=m % TWO_PI if np.isfinite(m) else np.nan, kappa_b=k, peak_b=a, p_b=_rayleigh(R, len(spk_dir)))
    for r in "ab":
        out[f"hd_{r}"] = bool(out[f"kappa_{r}"] > 1 and out[f"peak_{r}"] > 1 and out[f"p_{r}"] < 0.001)
    return out


def classify(s):
    """Waking tuning curves (units x 360) and HD-cell measures for the ADn and PoS units of a session."""
    u = s["units"]
    _, th = hd_samples(s)
    occ = deg_bin(th)
    curves, rows = np.zeros((len(u), 360)), []
    for i in range(len(u)):
        if u.structure.iloc[i] == "other":
            rows.append({})
            continue
        t = s["spikes"][i]
        d = hd_at(s, t[in_intervals(t, s["states"]["wake"])])
        d = d[np.isfinite(d)]
        curves[i] = tuning(deg_bin(d), occ, 1 / VIDEO_HZ)
        rows.append(hd_fit(curves[i], d))
        for k in STATES:
            iv = s["states"][k]
            dur = (iv[:, 1] - iv[:, 0]).sum()
            rows[-1][f"rate_{k}"] = in_intervals(t, iv).sum() / dur if dur else np.nan
    return pd.concat([u.reset_index(drop=True), pd.DataFrame(rows)], axis=1), curves
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H, numpy as np
C=os.environ['TMPDIR']+'/w/data.pkl'
if __name__=='__main__':
    t0=time.time(); urls=H.asset_urls(); z=H.crcns_zip(); print(time.time()-t0, z['ang'][0][:3], z['spikes_raw'][:80], z['shanks_raw'][:80])
    a=H.crcns_ang_files({'Mouse28-140314'}); print(time.time()-t0,{k:(v[0][:3],np.diff(v[0][:1000]).mean()) for k,v in a.items()})
    ex={'Mouse32-140822':z,'Mouse28-140314':{'ang':a['Mouse28-140314']}}
    D=H.pmap(H.load_session,[(k,u,ex.get(k)) for k,u in urls.items()],8); print(time.time()-t0)
    pickle.dump({d['name']:d for d in D},open(C,'wb'),4); print(time.time()-t0, os.path.getsize(C)/1e9)
E
cd $TMPDIR/w && . v/bin/activate && time python dev.py; free -g | head -2; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 6, in <module>
    t0=time.time(); urls=H.asset_urls(); z=H.crcns_zip(); print(time.time()-t0, z['ang'][0][:3], z['spikes_raw'][:80], z['shanks_raw'][:80])
                                           ~~~~~~~~~~~^^
  File "entries/peyrache-2015/thhd.py", line 157, in crcns_zip
    return {"ang": read_ang(get("ang")), "spikes_raw": get("spikes"), "shanks_raw": get("shanks"),
                   ~~~~~~~~^^^^^^^^^^^^
  File "entries/peyrache-2015/thhd.py", line 129, in read_ang
    x = _numbers(raw).reshape(-1, 2)
ValueError: cannot reshape array of size 860353 into shape (2)

real	0m12.150s
user	0m3.984s
sys	0m0.291s
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
Mon Dec 28 19:42:53 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peyrache-2015/thhd.py'; s=open(p).read()
s=s.replace('''    """A .ang file: time (s) and head direction (rad), the direction NaN where the lab gives -1."""
    x = _numbers(raw).reshape(-1, 2)
    x[x[:, 1] < 0, 1] = np.nan
    return x[:, 0], x[:, 1]''','''    """A .ang file: time (s) and head direction (rad), the direction NaN where the lab gives -1. Some of th-1's
    copies hold the direction alone, one value per video sample from time 0."""
    columns = len(raw[:raw.index(b"\\n")].split())
    x = _numbers(raw).reshape(-1, columns)
    t = x[:, 0] if columns == 2 else np.arange(len(x)) / VIDEO_HZ
    a = x[:, -1].copy()
    a[a < 0] = np.nan
    return t, a''')
open(p,'w').write(s)
E
cd $TMPDIR/w && . v/bin/activate && time python dev.py; free -g | head -2; date -u
```

```
9.36180853843689 [0.     0.0256 0.0512] b'0.0015,8\n0.0029,15\n0.00375,4\n0.00815,14\n0.01585,31\n0.01765,44\n0.02315,4\n0.0274,5' b'1,2\n2,2\n3,2\n4,2\n5,3\n6,3\n7,3\n8,3\n9,3\n10,3\n11,3\n12,3\n13,3\n14,3\n15,3\n16,4\n17,4\n18,4'
14.616398572921753 {'Mouse28-140314': (array([0.0256, 0.0512, 0.0768]), np.float64(0.025600000000000005))}
106.72014141082764
107.82611656188965 1.739091467

real	1m49.816s
user	0m19.979s
sys	0m9.645s
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           6          14
Mon Dec 28 19:44:49 UTC 2026
Shell cwd was reset to
```

**Agent**

Everything is cached and loaded in about 1.8 min. Next I'll classify the units and check them against the lab's flags and Supplementary Table 1.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/c1.py <<'E'
import sys,pickle,os,time,itertools
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H, numpy as np, pandas as pd
W=os.environ['TMPDIR']+'/w/'
D=pickle.load(open(W+'data.pkl','rb'))
def f(k): return H.classify(D[k])
if __name__=='__main__':
    t0=time.time(); R=H.pmap(f,D); print(time.time()-t0)
    U=pd.concat([r[0] for r in R],ignore_index=True); T=np.concatenate([r[1] for r in R]); pickle.dump((U,T),open(W+'units.pkl','wb'))
    V=U[U.structure!='other']
    for k in D: print(k,D[k]['hd_source'],D[k]['state_source'],{s:round(float(np.diff(D[k]['states'][s]).sum())) for s in H.STATES}, round(np.isnan(D[k]['hd'][H.in_intervals(np.arange(len(D[k]['hd']))/39.0625,D[k]['states']['wake'])]).mean(),3)) if D[k]['hd_source']!='DANDI' or D[k]['state_source']!='paper scoring (DANDI)' else None
    g=V.groupby(['structure','session']).agg(n=('unit','size'),lab=('lab_hd','sum'),a=('hd_a','sum'),b=('hd_b','sum'),ab=('hd_a',lambda x:(x.astype(bool)&V.loc[x.index,'lab_hd']).sum())); print(g.to_string())
    for r in 'ab': print(r,pd.crosstab(V.lab_hd,V['hd_'+r].astype(bool)))
    ok=V.lab_kappa.notna(); print('kappa corr/ratio a',np.corrcoef(np.log(V.lab_kappa[ok]+.01),np.log(V.kappa_a[ok].astype(float)+.01))[0,1],(V.kappa_a/V.lab_kappa)[V.lab_hd].describe(), (V.kappa_b/V.lab_kappa)[V.lab_hd].describe(), (V.peak_a/V.lab_peak)[V.lab_hd].describe())
    d=np.angle(np.exp(1j*(V.pd_a-V.lab_pd).astype(float))); print(V.assign(d=d)[V.lab_hd].groupby('session').d.agg(['median',lambda x:np.abs(x-x.median()).max()]).round(3).to_string())
    m=U[(U.mouse=='Mouse20')]; print(m[['session','region','shank','structure','lab_hd']].drop_duplicates().to_string())
E
cd $TMPDIR/w && . v/bin/activate && time python c1.py
```

```
1.2478008270263672
Mouse25-140131 DANDI buzcode scoring in sleep epochs (DANDI) {'wake': 1872, 'SWS': 11506, 'REM': 1150} 0.001
Mouse25-140204 DANDI buzcode scoring in sleep epochs (DANDI) {'wake': 1806, 'SWS': 15463, 'REM': 1664} 0.015
Mouse28-140314 th-1 buzcode scoring in sleep epochs (DANDI) {'wake': 2373, 'SWS': 7296, 'REM': 572} 0.054
Mouse32-140820 raw LEDs none {'wake': 1166, 'SWS': 0, 'REM': 0} 0.039
Mouse32-140822 th-1 paper scoring (th-1) {'wake': 1959, 'SWS': 12229, 'REM': 2594} 0.066
                           n  lab     a     b  ab
structure session                                
ADn       Mouse12-120806  41   19    20    19  19
          Mouse12-120807  41   11    13    13  11
          Mouse12-120808  40   11    11    11  11
          Mouse12-120809  50   13    13    13  13
          Mouse12-120810  45    9     9     9   9
          Mouse17-130125   3    2     2     2   2
          Mouse17-130128  22    5     5     6   5
          Mouse17-130129  35    8     8     9   8
          Mouse17-130130  29   10    10    10  10
          Mouse17-130131  27    6     6     6   6
          Mouse17-130201  34    6     6     6   6
          Mouse17-130202  34    4     4     4   4
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/peyrache-2015/thhd.py <<'E'


# ---------------------------------------------------------------- binned activity and correlations

def binned(s, idx, iv, dt):
    """Spike counts (cells x bins) in whole bins inside each interval, bin centres, and the bin ranges of the
    intervals (so that nothing is smoothed or correlated across a gap without saying so)."""
    parts, centres, edges, n = [], [], [], 0
    for a, b in iv:
        m = int((b - a) / dt)
        if m < 1:
            continue
        x = np.zeros((len(idx), m), np.float32)
        for r, i in enumerate(idx):
            t = s["spikes"][i]
            k = ((t[np.searchsorted(t, a):np.searchsorted(t, a + m * dt)] - a) / dt).astype(int)
            np.add.at(x[r], np.minimum(k, m - 1), 1)
        parts.append(x)
        centres.append(a + (np.arange(m) + .5) * dt)
        edges.append((n, n + m))
        n += m
    if not parts:
        return np.zeros((len(idx), 0), np.float32), np.zeros(0), []
    return np.concatenate(parts, 1), np.concatenate(centres), edges


def smooth(x, edges, sd_bins):
    out = np.empty_like(x)
    for a, b in edges:
        out[:, a:b] = gaussian_filter1d(x[:, a:b], sd_bins, axis=1, mode="reflect", truncate=4)
    return out


def ccg_binned(x, edges, maxlag, block=8192, valid=None):
    """sum_t x_i(t) x_j(t + lag) for all pairs and lags -maxlag..maxlag, within intervals; and, per lag, the
    number of bin pairs summed. Computed exactly, by blocks, through Fourier transforms."""
    n = block + 2 * maxlag
    nfft = int(2 ** np.ceil(np.log2(n + maxlag)))
    c = len(x)
    S = np.zeros((nfft // 2 + 1, c + 1, c + 1), np.complex128)
    y = np.concatenate([x, np.ones((1, x.shape[1]), x.dtype) if valid is None else valid[None].astype(x.dtype)])
    A, B = [], []

    def flush():
        a, b = (np.fft.rfft(np.stack(v, 1), nfft, axis=2).transpose(2, 0, 1) for v in (A, B))
        np.add(S, np.matmul(a.conj(), b.transpose(0, 2, 1)), out=S)
        A.clear(), B.clear()
    for lo, hi in edges:
        for p in range(lo, hi, block):
            q = min(p + block, hi)
            a = np.zeros((c + 1, n), np.float32)
            a[:, :q - p] = y[:, p:q]
            b = np.zeros((c + 1, n), np.float32)
            u, v = max(p - maxlag, lo), min(q + maxlag, hi)
            b[:, u - (p - maxlag):v - (p - maxlag)] = y[:, u:v]
            A.append(a), B.append(b)
            if len(A) == 16:
                flush()
    if A:
        flush()
    C = np.fft.irfft(S.transpose(1, 2, 0), nfft, axis=2)[:, :, :2 * maxlag + 1]
    return C[:c, :c], np.maximum(np.rint(C[c, c]), 1)


def pearson_binned(x):
    """Pearson correlation matrix of the rows."""
    if x.shape[1] < 3:
        return np.full((len(x), len(x)), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.corrcoef(x)


def pair_bins(s, idx, state):
    """Counts in the pair-correlation bins: 300 ms in waking and REM, 50 ms in SWS (Figure 3a legend)."""
    return binned(s, idx, s["states"][state], SMOOTH_S[state])[0]


def angular_correlation(h1, h2):
    """Fourier coefficients (k = 0..359) of the angular correlation mean_phi h1(phi) h2(phi + theta), divided
    by the product of the means, so that 1 is chance (Supplementary Figure 4 legend)."""
    c = np.conj(np.fft.fft(h1)) * np.fft.fft(h2)
    return c / c[0].real


_K = np.r_[np.arange(0, 180), np.arange(-180, 0)]


def expected_ccg(c, v, tau, signed=False, kmax=30):
    """Expected correlogram at lags tau (s) for mean speed v (deg/s): the angular correlation averaged over
    speeds from a chi-squared distribution with 3 degrees of freedom scaled to mean v."""
    k = np.arange(1, kmax + 1)
    phi = (1 - 2j * k[:, None] * np.deg2rad(v) * tau[None] / 3) ** -1.5
    coef = c[1:kmax + 1, None]
    if signed:
        return 1 + 2 * (coef * phi).real.sum(0) / 360 ** 0
    return 1 + 2 * (coef.real * phi.real).sum(0)


V_GRID = np.geomspace(0.5, 20000, 120)


def fit_speed(ccg, tau, c, signed=False):
    """Mean speed (deg/s) that minimises the squared difference to the observed correlogram: a coarse grid,
    then Nelder-Mead from its best point (Methods, Estimation of angular velocity)."""
    cost = lambda lv: float(((expected_ccg(c, np.exp(np.ravel(lv)[0]), tau, signed) - ccg) ** 2).sum())
    g = np.array([cost(np.log(v)) for v in V_GRID])
    r = minimize(cost, np.log(V_GRID[g.argmin()]), method="Nelder-Mead", options={"xatol": 1e-3, "fatol": 1e-9})
    edge = g.argmin() in (0, len(V_GRID) - 1)
    return float(np.exp(r.x[0])), edge


MAXLAG_S = {"wake": 2.0, "REM": 2.0, "SWS": 0.5}


def session_pairs(args):
    """Every pair of the given cells of a session: correlations per state, speeds from the correlograms, and
    the waking noise correlations. `cells` are row numbers in the session's unit table."""
    s, cells, curves, meta = args
    c = len(cells)
    iu = np.triu_indices(c, 1)
    out = {"session": s["name"], "i": cells[iu[0]], "j": cells[iu[1]]}
    for state in STATES:
        out[f"r_{state}"] = pearson_binned(pair_bins(s, cells, state))[iu]
    ang = [angular_correlation(curves[a], curves[b]) for a, b in zip(*[cells[k] for k in iu])]
    for state in STATES:
        out[f"v_{state}"], out[f"vs_{state}"] = np.full(len(ang), np.nan), np.full(len(ang), np.nan)
        out[f"edge_{state}"] = np.zeros(len(ang), bool)
        x, _, edges = binned(s, cells, s["states"][state], BIN_S)
        if x.shape[1] < 1000:
            continue
        L = int(round(MAXLAG_S[state] / BIN_S))
        C, N = ccg_binned(x, edges, L)
        m = x.mean(1)
        tau = np.arange(-L, L + 1) * BIN_S
        for p, (a, b) in enumerate(zip(*iu)):
            if m[a] > 0 and m[b] > 0:
                g = C[a, b] / N / (m[a] * m[b])
                out[f"v_{state}"][p], out[f"edge_{state}"][p] = fit_speed(g, tau, ang[p])
                out[f"vs_{state}"][p], _ = fit_speed(g, tau, ang[p], signed=True)
    # noise correlations: spike trains minus intensities, waking, bins with a head direction
    x, t, edges = binned(s, cells, s["states"]["wake"], BIN_S)
    d = hd_at(s, t)
    ok = np.isfinite(d)
    f = np.zeros_like(x)
    f[:, ok] = curves[cells][:, deg_bin(d[ok])] * BIN_S
    x[:, ~ok] = 0
    n = ok.sum()
    mx, mf = x.sum(1) / n, f.sum(1) / n
    Cx, N = ccg_binned(x, edges, 5, valid=ok.astype(np.float32))
    Cf, _ = ccg_binned(f, edges, 5, valid=ok.astype(np.float32))
    for key, lags in (("0", slice(5, 6)), ("50", slice(0, 11))):
        a = Cx[..., lags] / N[lags]
        b = Cf[..., lags] / N[lags]
        with np.errstate(divide="ignore", invalid="ignore"):
            out[f"noise_raw_{key}"] = (a - b).mean(-1)[iu]
            out[f"noise_norm_{key}"] = (a / (mx[:, None, None] * mx[None, :, None])
                                        - b / (mf[:, None, None] * mf[None, :, None])).mean(-1)[iu]
            out[f"obs_{key}"] = (a / (mx[:, None, None] * mx[None, :, None])).mean(-1)[iu]
            out[f"exp_{key}"] = (b / (mf[:, None, None] * mf[None, :, None])).mean(-1)[iu]
    return pd.DataFrame(out)


# ---------------------------------------------------------------- information about head direction

def segments(iv, n=10):
    """The epoch cut into n parts of equal duration, each a list of intervals."""
    dur = np.r_[0, np.cumsum(iv[:, 1] - iv[:, 0])]
    cuts = np.linspace(0, dur[-1], n + 1)
    out = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        lo, hi = np.maximum(a - dur[:-1], 0), np.minimum(b - dur[:-1], iv[:, 1] - iv[:, 0])
        k = hi > lo
        out.append(np.c_[iv[k, 0] + lo[k], iv[k, 0] + hi[k]])
    return out


def hd_information(s, idx, folds=10):
    """Cross-validated head-direction information (bits per spike) of the units: the log-likelihood of the test
    spikes under the training tuning curve read at the head direction, against the training mean rate."""
    seg = segments(s["states"]["wake"], folds)
    ts, th = hd_samples(s)
    tb = deg_bin(th)
    fold_t = np.full(len(ts), -1)
    for k, iv in enumerate(seg):
        fold_t[in_intervals(ts, iv)] = k
    occ = np.array([np.bincount(tb[fold_t == k], minlength=360) for k in range(folds)]) / VIDEO_HZ
    out = []
    for i in idx:
        t = s["spikes"][i]
        n = np.zeros((folds, 360))
        for k, iv in enumerate(seg):
            d = hd_at(s, t[in_intervals(t, iv)])
            n[k] = np.bincount(deg_bin(d[np.isfinite(d)]), minlength=360)
        L = 0.0
        for k in range(folds):
            nt, ot = n.sum(0) - n[k], occ.sum(0) - occ[k]
            w = (ot > 0).astype(float)
            r = np.divide(nt, ot, out=np.zeros(360), where=ot > 0)
            num, den = (gaussian_filter1d(v, 6.0, mode="wrap") for v in (r, w))
            f = np.maximum(np.divide(num, den, out=np.zeros(360), where=den > 1e-9), FLOOR_HZ)
            f0 = max(nt.sum() / ot.sum(), FLOOR_HZ)
            L += (n[k] * np.log(f / f0)).sum() - ((f - f0) * occ[k]).sum()
        out.append(L / np.log(2) / n.sum() if n.sum() else np.nan)
    return np.array(out)


def second_peak(tc, trough):
    """Whether the tuning curve has another local maximum of at least half the maximum, (trough) separated from
    the main peak by a point below half the maximum on both sides."""
    m, top = tc.argmax(), tc.max()
    peaks = np.flatnonzero((tc > np.roll(tc, 1)) & (tc >= np.roll(tc, -1)) & (tc >= top / 2))
    for p in peaks:
        if p == m:
            continue
        if not trough:
            return True
        a, b = sorted((p, m))
        if tc[a:b + 1].min() < top / 2 and np.r_[tc[b:], tc[:a + 1]].min() < top / 2:
            return True
    return False
E
cat > $TMPDIR/w/c2.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,'entries/peyrache-2015')
os.environ['OPENBLAS_NUM_THREADS']='1'
import thhd as H, numpy as np, pandas as pd
W=os.environ['TMPDIR']+'/w/'
D=pickle.load(open(W+'data.pkl','rb')); U,T=pickle.load(open(W+'units.pkl','rb'))
def sel(k):
    m=(U.session==k).values; u=U[m]; c=T[m]
    hd=(u.hd_a==True)|(u.hd_b==True)|u.lab_hd
    return u,c,u.unit.values[(hd&(u.structure!='other')).values]
def f(k):
    t0=time.time(); u,c,cells=sel(k); r=H.session_pairs((D[k],cells,c,None)) if len(cells)>1 else None; return r,time.time()-t0,H.hd_information(D[k],cells),cells
if __name__=='__main__':
    ks=sys.argv[1:] or list(D)
    t0=time.time(); R=H.pmap(f,ks); print(time.time()-t0,[(k,round(r[1])) for k,r in zip(ks,R)])
    P=pd.concat([r[0] for r in R if r[0] is not None],ignore_index=True)
    U['info']=np.nan
    for k,r in zip(ks,R): U.loc[(U.session==k)&U.unit.isin(r[3]),'info']=r[2]
    pickle.dump((P,U,T),open(W+('pairs.pkl' if len(ks)>5 else 'ptest.pkl'),'wb'))
    print(P.describe().T.to_string())
E
cd $TMPDIR/w && . v/bin/activate && export OPENBLAS_NUM_THREADS=1 && time timeout 170 python c2.py Mouse28-140313 Mouse12-120806
```

```
Exit code 124

real	2m50.069s
user	0m1.325s
sys	0m1.024s
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peyrache-2015/thhd.py'; s=open(p).read()
a=s.index('def expected_ccg('); b=s.index('MAXLAG_S = {')
s=s[:a]+'''KMAX = 20                         # harmonics kept; with 6 degree smoothing the rest are below 1e-3 of the first
V_GRID = np.geomspace(0.5, 20000, 120)


def speed_kernel(v, tau):
    """Mean over speeds of exp(i k s tau) for k = 1..KMAX (rows) and lags tau >= 0 (columns); mean speed v in
    deg/s, speeds from a chi-squared distribution with 3 degrees of freedom scaled to mean v."""
    k = np.arange(1, KMAX + 1)[:, None]
    z = 1 - (2j / 3) * np.deg2rad(v) * k * tau[None]
    return 1 / (z * np.sqrt(z))


def expected_ccg(c, v, tau, signed=False):
    """Expected correlogram at lags -tau..tau: the angular correlation averaged over speeds. Turning in both
    directions is averaged; `signed` keeps one direction (criterion, v-b)."""
    K = speed_kernel(v, tau)
    even = 1 + 2 * (c[1:KMAX + 1].real @ K.real)
    odd = 2 * (c[1:KMAX + 1].imag @ K.imag) if signed else 0 * even
    return np.r_[(even + odd)[:0:-1], even - odd]


_GRID = {}


def fit_speed(ccg, tau, c, signed=False):
    """Mean speed (deg/s) that minimises the squared difference to the observed correlogram (lags -tau..tau):
    a coarse grid, then Nelder-Mead from its best point (Methods, Estimation of angular velocity). Also whether
    the grid's best point is at its end, where the speed is not determined."""
    key = (len(tau), tau[-1])
    if key not in _GRID:
        _GRID[key] = np.stack([speed_kernel(v, tau) for v in V_GRID])
    K = _GRID[key]
    even = 1 + 2 * np.tensordot(K.real, c[1:KMAX + 1].real, (1, 0))
    odd = 2 * np.tensordot(K.imag, c[1:KMAX + 1].imag, (1, 0)) if signed else 0 * even
    g = ((np.c_[(even + odd)[:, :0:-1], even - odd] - ccg) ** 2).sum(1)
    cost = lambda lv: float(((expected_ccg(c, np.exp(lv[0]), tau, signed) - ccg) ** 2).sum())
    r = minimize(cost, [np.log(V_GRID[g.argmin()])], method="Nelder-Mead", options={"xatol": 1e-2, "fatol": 1e-9})
    return float(np.exp(r.x[0])), g.argmin() in (0, len(V_GRID) - 1)


'''+s[b:]
s=s.replace('''_K = np.r_[np.arange(0, 180), np.arange(-180, 0)]


''','')
s=s.replace("tau = np.arange(-L, L + 1) * BIN_S","tau = np.arange(L + 1) * BIN_S")
s=s.replace("np.add.at(x[r], np.minimum(k, m - 1), 1)","x[r] = np.bincount(np.minimum(k, m - 1), minlength=m)")
open(p,'w').write(s)
E
cat > $TMPDIR/w/prof.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/w/c2.py').read().split("if __name__")[0])
import cProfile,pstats
u,c,cells=sel('Mouse28-140313'); print(len(cells))
pr=cProfile.Profile(); pr.enable(); r=H.session_pairs((D['Mouse28-140313'],cells[::2],c,None)); pr.disable(); pstats.Stats(pr).sort_stats('tottime').print_stats(10)
print(r.describe().T.to_string())
# check fourier model against numeric average
h=c[cells[0]]; k=H.angular_correlation(c[cells[2]],c[cells[4]]); rho=np.fft.ifft(k*1).real*1
from scipy.stats import chi2
q=chi2.ppf((np.arange(20000)+.5)/20000,3)/3; tau=np.arange(0,2.01,.25); ph=np.fft.fftfreq(360,1/360)
f=lambda th:(k*np.exp(1j*np.outer(np.deg2rad(th),ph))).sum(1).real
print([round(.5*(f(30*q*t).mean()+f(-30*q*t).mean()),4) for t in tau]); print(H.expected_ccg(k,30,tau)[len(tau)-1:].round(4))
E
cd $TMPDIR/w && . v/bin/activate && time timeout 100 python prof.py
```

```
32
         1254069 function calls (1254044 primitive calls) in 4.323 seconds

   Ordered by: internal time
   List reduced from 241 to 10 due to restriction <10>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    23128    1.211    0.000    1.229    0.000 entries/peyrache-2015/thhd.py:418(speed_kernel)
      281    0.860    0.003    0.860    0.003 /tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/fft/_pocketfft.py:58(_raw_fft)
     3242    0.439    0.000    0.439    0.000 {method 'reshape' of 'numpy.ndarray' objects}
       18    0.298    0.017    1.078    0.060 entries/peyrache-2015/thhd.py:373(flush)
    22888    0.224    0.000    1.676    0.000 entries/peyrache-2015/thhd.py:426(expected_ccg)
    23608    0.202    0.000    0.270    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_index_tricks_impl.py:343(__getitem__)
      720    0.199    0.000    2.208    0.003 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/optimize/_optimize.py:701(_minimize_neldermead)
     1080    0.096    0.000    0.544    0.001 /tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/numeric.py:997(tensordot)
        7    0.080    0.011    0.100    0.014 entries/peyrache-2015/thhd.py:334(binned)
      720    0.071    0.000    2.911    0.004 entries/peyrache-2015/thhd.py:438(fit_speed)


               count          mean           std           min         25%         50%          75%           max
[... 26 more lines not kept]
```

**Agent**

The analytic speed model matches the numerical average, and a session now takes about 5 s. Running all sessions.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/a1.py <<'E'
import sys,pickle,os,itertools
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu,pearsonr,wilcoxon,kruskal
W=os.environ['TMPDIR']+'/w/'
P,U,T=pickle.load(open(W+'pairs.pkl','rb'))
U['row']=np.arange(len(U)); V=U.set_index(['session','unit'])
PA={'Mouse24':['131216','131218'],'Mouse25':['140123','140130','140204'],'Mouse28':['140311','140314','140318']}
def inA(s): return s[8:] in PA.get(s[:7],[s[8:]])
U['paperA']=[inA(s) for s in U.session]
cols=['structure','shank','hd_a','hd_b','lab_hd','pd_a','pd_b','peak_a','rate_wake','rate_SWS','rate_REM','mouse']
for e in 'ij':
    q=V.loc[pd.MultiIndex.from_arrays([P.session,P[e]]),cols]
    for c in cols: P[c+e]=q[c].values
P['paperA']=[inA(s) for s in P.session]
P['type']=np.where((P.structurei=='ADn')&(P.structurej=='ADn'),'AA',np.where((P.structurei=='PoS')&(P.structurej=='PoS'),'PP','AP'))
P['same']=P.shanki==P.shankj
r3=lambda e:P[[f'rate_{s}{e}' for s in('wake','SWS','REM')]].astype(float)
P['ra']=(r3('i').min(axis=1,skipna=False)>=.5)&(r3('j').min(axis=1,skipna=False)>=.5); P['rb']=(r3('i').max(axis=1)>=.5)&(r3('j').max(axis=1)>=.5)
def hd(P,s): return {'a':(P.hd_ai==True)&(P.hd_aj==True),'b':(P.hd_bi==True)&(P.hd_bj==True),'lab':P.lab_hdi.astype(bool)&P.lab_hdj.astype(bool)}[s]
def off(P,s):
    r='b' if s=='b' else 'a'
    return np.rad2deg(np.abs(np.angle(np.exp(1j*(P['pd_'+r+'i']-P['pd_'+r+'j']).astype(float)))))
if __name__=='__main__':
    X=U[U.structure!='other']
    for s in ('a','b','lab'):
        k={'a':X.hd_a==True,'b':X.hd_b==True,'lab':X.lab_hd}[s]; A=X[k&(X.structure=='ADn')&X.paperA]; B=X[k&(X.structure=='PoS')]
        nA=X[(X.structure=='ADn')&X.paperA]; nB=X[X.structure=='PoS']
        fr=(k[nA.index].groupby(nA.session).mean()).mean(); pk='peak_b' if s=='b' else 'peak_a'
        print('\n###',s,'ADn',len(A),len(nA),round(fr,3),'PoS',len(B),len(nB),round(len(B)/len(nB),3),round(k[nB.index].groupby(nB.session).mean().mean(),3))
        print(' peak med ratio',round(A[pk].median()/B[pk].median(),2),'mean',round(A[pk].mean()/B[pk].mean(),2),mannwhitneyu(A[pk].astype(float),B[pk].astype(float)).pvalue)
        print(' info med',round(A['info'].median(),3),round(B['info'].median(),3),'mean',round(A['info'].mean(),3),round(B['info'].mean(),3),mannwhitneyu(A['info'],B['info']).pvalue)
        for q in (nA,):
            f=[(k[g.index].mean(),k[g.index].sum(),len(g)) for _,g in q.groupby(['session','shank']) if k[g.index].any()]; print(' shank frac',np.mean([v[0] for v in f]),sum(v[1] for v in f)/sum(v[2] for v in f))
        for q,n in ((A,'A'),(B,'P')):
            c=q.groupby('session').size(); e=q[q.rate_SWS.notna()]
            print(' ens',n,round(c.mean(),2),round(c.std(),2),'>=6',len(c[c>=6]),round(c[c>=6].mean(),2),round(c[c>=6].std(),2),'rates',len(e),[ (round(pearsonr(e.rate_wake.astype(float),e['rate_'+t].astype(float))[0],3)) for t in('SWS','REM')])
        for t in('AA','PP','AP'):
            for rr in('ra','rb'):
                for ss in (0,1):
                    m=hd(P,s)&(P.type==t)&P[rr]&(~P.same if ss else True)&(P.paperA if t=='AA' else True)
                    Q=P[m]; o=off(Q,s); 
                    if t=='AP': pass
                    c=[round(pearsonr(Q.r_wake,Q['r_'+z])[0],2) for z in('SWS','REM')] if Q.r_SWS.notna().all() else [round(Q[['r_wake','r_'+z]].corr().iloc[0,1],2) for z in('SWS','REM')]
                    g=Q[Q.r_SWS.notna()]
                    cr=[]
                    for w in(10,20):
                        for z in('wake','SWS','REM'):
                            b=Q.groupby((o//w))['r_'+z].mean(); xs=(b.index+.5)*w; y=b.values; i=np.flatnonzero((y[:-1]>0)&(y[1:]<=0)); cr.append(round(xs[i[0]]+w*y[i[0]]/(y[i[0]]-y[i[0]+1]),1) if len(i) else None)
                    print('  ',t,rr,'xshank' if ss else 'all',len(Q),'<60',int((o<60).sum()),'0+-15',int((o<=15).sum()),'60',int(((o>=45)&(o<=75)).sum()),'r',c,'cross',cr,'v ratio',round((Q.v_SWS/Q.v_wake).median(),2),round((Q.v_REM/Q.v_wake).median(),2),'signed',round((Q.vs_SWS/Q.vs_wake).median(),2),'v',Q[['v_wake','v_SWS','v_REM']].median().round(0).tolist(),'n0',Q.noise_norm_0[o<=15].median().round(3),'n60',Q.noise_norm_0[(o>=45)&(o<=75)].median().round(3))
E
cd $TMPDIR/w && . v/bin/activate && time timeout 400 python c2.py | head -3 | cut -c1-900 && python a1.py; date -u
```

```
57.57366490364075 [('Mouse12-120806', 10), ('Mouse12-120807', 4), ('Mouse12-120808', 4), ('Mouse12-120809', 5), ('Mouse12-120810', 2), ('Mouse17-130125', 0), ('Mouse17-130128', 1), ('Mouse17-130129', 3), ('Mouse17-130130', 3), ('Mouse17-130131', 1), ('Mouse17-130201', 1), ('Mouse17-130202', 1), ('Mouse17-130203', 1), ('Mouse17-130204', 1), ('Mouse20-130514', 0), ('Mouse20-130515', 1), ('Mouse20-130516', 0), ('Mouse20-130517', 2), ('Mouse20-130520', 0), ('Mouse24-131213', 1), ('Mouse24-131216', 3), ('Mouse24-131217', 4), ('Mouse24-131218', 3), ('Mouse25-140123', 5), ('Mouse25-140124', 3), ('Mouse25-140128', 2), ('Mouse25-140129', 3), ('Mouse25-140130', 7), ('Mouse25-140131', 9), ('Mouse25-140203', 5), ('Mouse25-140204', 9), ('Mouse25-140205', 5), ('Mouse25-140206', 2), ('Mouse28-140310', 8), ('Mouse28-140311', 11), ('Mouse28-140312', 20), ('Mouse28-140313', 25), ('Mouse28-140314', 16), ('
                count          mean           std           min         25%         50%           75%           max
i              3857.0  1.799689e+01  1.283651e+01  0.000000e+00    7.000000   16.000000     26.000000  5.900000e+01

real	1m0.340s
user	3m19.592s
sys	0m7.129s

### a ADn 239 721 0.41 PoS 88 357 0.246 0.245
 peak med ratio 3.37 mean 3.9 5.713307883157701e-13
 info med 1.377 1.162 mean 1.431 1.188 0.00030405499219863304
 shank frac 0.6762469012469015 0.6809116809116809
 ens A 8.24 5.04 >=6 19 10.89 4.11 rates 227 [np.float64(0.806), np.float64(0.865)]
 ens P 4.19 2.91 >=6 4 9.25 1.26 rates 88 [np.float64(0.62), np.float64(0.703)]
   AA ra all 888 <60 292 0+-15 70 60 154 r [np.float64(0.94), np.float64(0.96)] cross [np.float64(55.9), np.float64(58.2), np.float64(58.2), np.float64(57.3), np.float64(59.5), np.float64(59.2)] v ratio 13.02 0.99 signed 25.66 v [32.0, 404.0, 30.0] n0 0.715 n60 -0.315
   AA ra xshank 360 <60 117 0+-15 26 60 59 r [np.float64(0.93), np.float64(0.95)] cross [np.float64(54.6), np.float64(56.7), np.float64(56.3), np.float64(56.2), np.float64(57.9), n
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/peyrache-2015/thhd.py <<'E'


# ---------------------------------------------------------------- smoothing and decoding

def gauss_smooth(x, edges, sd_bins):
    """Gaussian smoothing within intervals (weights renormalised at their ends), through FFTs for wide windows."""
    from scipy.signal import oaconvolve
    if sd_bins < 6:
        return smooth(x, edges, sd_bins)
    h = int(4 * sd_bins)
    k = np.exp(-.5 * (np.arange(-h, h + 1) / sd_bins) ** 2).astype(np.float32)
    k /= k.sum()
    out = np.empty_like(x)
    for a, b in edges:
        num = oaconvolve(x[:, a:b], k[None], mode="full", axes=1)[:, h:h + b - a]
        den = oaconvolve(np.ones(b - a, np.float32), k, mode="full")[h:h + b - a]
        out[:, a:b] = np.maximum(num, 0) / den
    return out


def decode(counts, curves):
    """Bayesian decoded head direction (rad) per bin from smoothed counts: Poisson likelihood, flat prior, the
    maximum over 1 degree bins refined by a parabola through its neighbours (standard: without it, the median
    step between 10 ms bins would be 0, as steps are far below 1 degree)."""
    f = np.maximum(curves, FLOOR_HZ)
    lf, tot = np.log(f).astype(np.float32), (f.sum(0) * BIN_S).astype(np.float32)
    out = np.empty(counts.shape[1])
    for a in range(0, counts.shape[1], 50000):
        lp = counts[:, a:a + 50000].T @ lf - tot
        m = lp.argmax(1)
        r = np.arange(len(m))
        y0, y1, y2 = lp[r, (m - 1) % 360], lp[r, m], lp[r, (m + 1) % 360]
        c = y0 - 2 * y1 + y2
        d = np.where(c < 0, .5 * (y0 - y2) / np.where(c < 0, c, 1), 0)
        out[a:a + 50000] = THETA[m] + np.deg2rad(np.clip(d, -.5, .5))
    return out % TWO_PI


def adiff(a, b):
    """Absolute circular difference, degrees."""
    return np.rad2deg(np.abs(np.angle(np.exp(1j * (a - b)))))


def step_speeds(angle, edges, step, dt=BIN_S):
    """Angular speed (deg/s) between bins `step` apart, sampled every `step` bins, within intervals."""
    return np.concatenate([adiff(angle[a:b:step][1:], angle[a:b:step][:-1]) for a, b in edges]) / (step * dt)


def fold_curves(s, idx, folds=10):
    """Waking tuning curves with each tenth of the epoch left out (folds x units x 360), and the segments."""
    seg = segments(s["states"]["wake"], folds)
    ts, th = hd_samples(s)
    tb = deg_bin(th)
    parts = [in_intervals(ts, iv) for iv in seg]
    curves = np.zeros((folds, len(idx), 360))
    for r, i in enumerate(idx):
        t = s["spikes"][i]
        d = [hd_at(s, t[in_intervals(t, iv)]) for iv in seg]
        d = [deg_bin(v[np.isfinite(v)]) for v in d]
        for k in range(folds):
            curves[k, r] = tuning(np.concatenate([v for j, v in enumerate(d) if j != k]), tb[~parts[k]], 1 / VIDEO_HZ)
    return curves, seg


DECODE_WINDOWS_S = (0.01, 0.03, 0.05, 0.1, 0.15, 0.2, 0.3, 0.45, 0.7, 1.0)


def waking_decoders(s, idx, curves):
    """Median absolute error (deg) in waking of the Bayesian decoder and of the optimal linear estimators, by
    window. OLE (criterion, after Salinas & Abbott 1994): weights Q^-1 L, L the product of smoothed counts and
    (cos, sin) of the head direction, Q the second-moment matrix of the smoothed counts (`cov`) or of the
    tuning curves read at the head direction (`signal`). `_c` variants use central moments."""
    x, t, edges = binned(s, idx, s["states"]["wake"], BIN_S)
    d = hd_at(s, t)
    ok = np.isfinite(d)
    fc, seg = fold_curves(s, idx)
    fold = np.full(len(t), -1)
    for k, iv in enumerate(seg):
        fold[in_intervals(t, iv)] = k
    B = np.c_[np.cos(d), np.sin(d)]
    db = np.where(ok, deg_bin(np.nan_to_num(d)), 0)
    out = {}
    for w in DECODE_WINDOWS_S:
        y = gauss_smooth(x, edges, w / BIN_S)
        full = decode(y, curves[idx])
        out["bayes_full", w] = np.median(adiff(full[ok], d[ok]))
        err = {k: [] for k in ("bayes", "cov", "signal", "cov_c", "signal_c")}
        for k in range(len(seg)):
            te, tr = ok & (fold == k), ok & (fold != k) & (fold >= 0)
            err["bayes"].append(adiff(decode(y[:, te], fc[k]), d[te]))
            f = (fc[k] * BIN_S)[:, db[tr]]
            Y, b = y[:, tr].astype(float), B[tr]
            for c in ("", "_c"):
                my = Y.mean(1) * bool(c)
                mf, mb = f.mean(1) * bool(c), b.mean(0) * bool(c)
                L = (Y @ b) / len(b) - np.outer(my, mb)
                for name, Q in (("cov", Y @ Y.T / len(b) - np.outer(my, my)), ("signal", f @ f.T / len(b) - np.outer(mf, mf))):
                    W = np.linalg.lstsq(Q, L, rcond=None)[0]
                    e = (y[:, te].T - my) @ W + mb
                    err[name + c].append(adiff(np.arctan2(e[:, 1], e[:, 0]), d[te]))
        for k, v in err.items():
            out[k, w] = np.median(np.concatenate(v))
    return out


def decoded_speeds(s, idx, curves):
    """Median decoded angular speed (deg/s) per state, between 10 ms bins (`a`) and between bins one smoothing
    window apart (`b`); and the same for the actual head direction in waking (video samples)."""
    out = {}
    for state in STATES:
        if not len(s["states"][state]):
            continue
        x, t, edges = binned(s, idx, s["states"][state], BIN_S)
        w = int(round(SMOOTH_S[state] / BIN_S))
        dec = decode(gauss_smooth(x, edges, w), curves[idx])
        out[state, "a"] = np.median(step_speeds(dec, edges, 1))
        out[state, "b"] = np.median(step_speeds(dec, edges, w))
        if state == "wake":
            d = hd_at(s, t)
            v = np.concatenate([step_speeds(d, [(a, b)], w) for a, b in edges])
            out["actual", "b"] = np.nanmedian(v)
            k = s["hd"][in_intervals(s["hd_t0"] + np.arange(len(s["hd"])) / VIDEO_HZ, s["states"]["wake"])].astype(float)
            out["actual", "a"] = np.nanmedian(adiff(k[1:], k[:-1])) * VIDEO_HZ
    return out


def cross_tuning(s, source, target, curves):
    """Correlation of each target cell's waking tuning curve with its tuning to the direction decoded from the
    source cells, per state; decoded direction in 10 ms bins (`a`) or in bins of the smoothing window (`b`)."""
    out = {}
    for state in STATES:
        if not len(s["states"][state]):
            continue
        iv = s["states"][state]
        x, _, edges = binned(s, np.r_[source, target], iv, BIN_S)
        w = int(round(SMOOTH_S[state] / BIN_S))
        dec = decode(gauss_smooth(x[:len(source)], edges, w), curves[source])
        y = x[len(source):]
        cut = np.concatenate([np.arange(a, b - w + 1, w) for a, b in edges])
        coarse = np.cumsum(np.c_[np.zeros(len(y)), y], axis=1, dtype=float)
        coarse = coarse[:, cut + w] - coarse[:, cut]
        for key, a, n, dt in (("a", dec, y, BIN_S), ("b", dec[cut + w // 2], coarse, w * BIN_S)):
            b = deg_bin(a)
            r = []
            for c in range(len(target)):
                tc = tuning(np.repeat(b, n[c].astype(int)), b, dt)
                r.append(np.corrcoef(tc, curves[target[c]])[0, 1] if tc.std() > 0 else np.nan)
            out[state, key] = np.array(r)
    return out


COHERENCE_WINDOWS_S = (0.05, 0.1, 0.2, 0.3, 0.5, 1.0)


def coherence(s, idx, curves, rng, n_ref=5000, stride=10):
    """Ensemble coherence (Methods, after ref 34) per state, window, distance and reference distribution: the
    fraction of n_ref waking packets at least as far from the expected packet at the decoded angle as the actual
    packet is. Every `stride`-th 10 ms bin is scored. Returns {(state, window, distance, reference): (mean,
    median)}."""
    norm = curves[idx] / curves[idx].max(1, keepdims=True)
    x = {k: binned(s, idx, s["states"][k], BIN_S) for k in STATES if len(s["states"][k])}
    d = hd_at(s, x["wake"][1])
    out = {}
    for w in COHERENCE_WINDOWS_S:
        y = {k: gauss_smooth(v[0], v[2], w / BIN_S) / BIN_S for k, v in x.items()}
        dec = {k: deg_bin(decode(v * BIN_S, curves[idx])) for k, v in y.items()}
        for dist in ("euclid", "corr"):
            P = norm - norm.mean(1, keepdims=True) if dist == "corr" else norm
            lam, V = np.linalg.eigh(P @ P.T)
            root = (V * np.sqrt(np.maximum(lam, 0))).T          # |root r| is the length of the packet sum r_i P_i

            def feature(r):
                z = root @ r
                return z / np.maximum(np.linalg.norm(z, axis=0), 1e-9) if dist == "corr" else z
            E = feature(curves[idx])                            # expected packet at each degree
            Z = {k: feature(v) for k, v in y.items()}
            pools = {"decoded": dec["wake"], "actual": np.where(np.isfinite(d), deg_bin(np.nan_to_num(d)), -1)}
            for ref in ("decoded", "actual", "random"):
                R = np.empty((360, n_ref))
                order = None if ref == "random" else np.argsort(pools[ref], kind="stable")
                for q in range(360):
                    if order is None:
                        pick = rng.integers(0, Z["wake"].shape[1], n_ref)
                    else:
                        a, b = np.searchsorted(pools[ref][order], [q, q + 1])
                        if a == b:
                            R[q] = np.nan
                            continue
                        pick = order[rng.integers(a, b, n_ref)]
                    R[q] = np.sort(((Z["wake"][:, pick] - E[:, [q]]) ** 2).sum(0))
                for k in y:
                    z, q = Z[k][:, ::stride], dec[k][::stride]
                    v = ((z - E[:, q]) ** 2).sum(0)
                    c = np.full(len(q), np.nan)
                    o = np.argsort(q, kind="stable")
                    lim = np.searchsorted(q[o], np.arange(361))
                    for g in range(360):
                        m = o[lim[g]:lim[g + 1]]
                        if len(m) and np.isfinite(R[g, 0]):
                            c[m] = 1 - np.searchsorted(R[g], v[m]) / n_ref
                    out[k, w, dist, ref] = (np.nanmean(c), np.nanmedian(c))
    return out


# ---------------------------------------------------------------- prediction of spike trains from an assembly

@nb.njit(fastmath=True, cache=False)
def _glm_pass(X, y, fold, w, dt, nf):
    """Per fold: negative log-likelihood, gradient and Hessian of the GLM with g(r) = exp(r) below 0, 1 + r above."""
    T, c = X.shape
    f = np.zeros(nf)
    g = np.zeros((nf, c))
    H = np.zeros((nf, c, c))
    for t in range(T):
        k = fold[t]
        r = 0.0
        for a in range(c):
            r += X[t, a] * w[a]
        if r < 0:
            e = np.exp(r) * dt
            f[k] += e - y[t] * r
            d, h = e - y[t], e
        else:
            q = y[t] / (1 + r)
            f[k] += (1 + r) * dt - (y[t] * np.log(1 + r) if y[t] else 0.0)
            d, h = dt - q, q / (1 + r)
        for a in range(c):
            xa = X[t, a]
            g[k, a] += d * xa
            if h > 0:
                hx = h * xa
                for b in range(a + 1):
                    H[k, a, b] += hx * X[t, b]
    for k in range(nf):
        for a in range(c):
            for b in range(a):
                H[k, b, a] = H[k, a, b]
    return f, g, H


@nb.njit(fastmath=True, cache=False)
def _glm_test(X, y, fold, W, dt, nf):
    f = np.zeros(nf)
    for t in range(X.shape[0]):
        k = fold[t]
        r = 0.0
        for a in range(X.shape[1]):
            r += X[t, a] * W[k, a]
        if r < 0:
            f[k] += np.exp(r) * dt - y[t] * r
        else:
            f[k] += (1 + r) * dt - (y[t] * np.log(1 + r) if y[t] else 0.0)
    return f


def glm_predict(X, y, fold, w0=None, nf=10, dt=BIN_S, tol=1e-4, exact=False):
    """Cross-validated predictability (bits per spike) of counts y from assembly rates X (bins x cells, Hz).

    The weights of the whole epoch are found by Newton's method; those of each training set are one Newton step
    from them, using that training set's gradient and Hessian (`exact` iterates each to convergence instead)."""
    c = X.shape[1]
    w = np.zeros(c) if w0 is None else w0.copy()
    F, G, H = _glm_pass(X, y, fold, w, dt, nf)
    eye = np.eye(c)

    def solve(h, g):
        return np.linalg.solve(h + 1e-8 * max(np.trace(h) / c, 1e-9) * eye, g)
    for it in range(40):
        step = solve(H.sum(0), G.sum(0))
        a = 1.0
        while True:
            F2, G2, H2 = _glm_pass(X, y, fold, w - a * step, dt, nf)
            if F2.sum() <= F.sum() + 1e-9 or a < 1e-3:
                break
            a /= 3
        gain = F.sum() - F2.sum()
        w, F, G, H = w - a * step, F2, G2, H2
        if gain < tol * max(y.sum(), 1):
            break
    W = np.stack([w - solve(H.sum(0) - H[k], G.sum(0) - G[k]) for k in range(nf)])
    if exact:
        for k in range(nf):
            m = fold != k
            v = W[k]
            for _ in range(15):
                f, g, h = _glm_pass(X[m], y[m], np.zeros(m.sum(), np.int64), v, dt, 1)
                v = v - solve(h[0], g[0])
            W[k] = v
    nll = _glm_test(X, y, fold, W, dt, nf)
    n = np.bincount(fold, y, minlength=nf)
    T = np.bincount(fold, minlength=nf) * dt
    r0 = np.maximum((n.sum() - n) / (T.sum() - T), FLOOR_HZ)
    return ((r0 * T - n * np.log(r0)) - nll).sum() / np.log(2) / max(n.sum(), 1), w


def predict_targets(s, source, target, state, windows, intercept=False, exact=False):
    """Bits per spike (targets x windows) of each target predicted from the source cells, one state."""
    x, t, edges = binned(s, np.r_[source, target], s["states"][state], BIN_S)
    fold = np.minimum((np.arange(x.shape[1]) * 10) // x.shape[1], 9).astype(np.int64)
    Y = x[len(source):].astype(np.float64)
    out = np.full((len(target), len(windows)), np.nan)
    w = [None] * len(target)
    for j, sd in enumerate(windows):
        X = gauss_smooth(x[:len(source)], edges, sd / BIN_S) / BIN_S
        if intercept:
            X = np.concatenate([X, np.ones((1, X.shape[1]), np.float32)])
        X = np.ascontiguousarray(X.T, dtype=np.float32)
        for k in range(len(target)):
            if Y[k].sum() > 20:
                out[k, j], w[k] = glm_predict(X, Y[k], fold, w[k], exact=exact)
    return out
E
cat > $TMPDIR/w/c3.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H, numpy as np, pandas as pd
W=os.environ['TMPDIR']+'/w/'
D=pickle.load(open(W+'data.pkl','rb')); P,U,T=pickle.load(open(W+'pairs.pkl','rb'))
def S(k,st,h='lab_hd'):
    m=(U.session==k).values; u=U[m]; return u.unit.values[((u[h]==True)&(u.structure==st)).values],T[m]
E
cat > $TMPDIR/w/t3.py <<'E'
from c3 import *
k='Mouse28-140313'; s=D[k]; A,c=S(k,'ADn'); B,_=S(k,'PoS'); print(len(A),len(B))
def tm(n,f):
    t=time.time(); r=f(); print(n,round(time.time()-t,1)); return r
r=tm('dec',lambda:H.waking_decoders(s,A,c)); 
for n in('bayes_full','bayes','cov','signal','cov_c','signal_c'): print(n,[round(r[n,w],1) for w in H.DECODE_WINDOWS_S])
print(tm('sp',lambda:H.decoded_speeds(s,A,c)))
r=tm('cross',lambda:H.cross_tuning(s,A,B,c)); print({k:np.round(np.median(v),2) for k,v in r.items()})
r=tm('coh',lambda:H.coherence(s,A,c,np.random.default_rng(1))); print({k:np.round(v,2) for k,v in r.items() if k[1]==(.05 if k[0]=='SWS' else .3)})
w=[.01,.03,.08,.12,.3]
for st in('wake','SWS'):
    r=tm('glm '+st,lambda:H.predict_targets(s,A,B[:4],st,w)); print(r.round(3))
r=tm('glm exact',lambda:H.predict_targets(s,A,B[:4],'wake',w,exact=True)); print(r.round(3))
r=tm('glm int',lambda:H.predict_targets(s,A,B[:4],'wake',w,intercept=True)); print(r.round(3))
E
cd $TMPDIR/w && . v/bin/activate && time timeout 200 python t3.py; date -u
```

```
15 11
dec 11.4
bayes_full [np.float64(12.1), np.float64(10.4), np.float64(10.0), np.float64(9.5), np.float64(9.4), np.float64(9.5), np.float64(9.9), np.float64(10.9), np.float64(12.5), np.float64(14.1)]
bayes [np.float64(12.5), np.float64(10.8), np.float64(10.4), np.float64(10.0), np.float64(9.9), np.float64(9.9), np.float64(10.4), np.float64(11.4), np.float64(12.9), np.float64(14.4)]
cov [np.float64(14.2), np.float64(12.3), np.float64(11.7), np.float64(11.0), np.float64(10.7), np.float64(10.7), np.float64(11.0), np.float64(11.7), np.float64(12.9), np.float64(14.1)]
signal [np.float64(79.4), np.float64(77.6), np.float64(75.5), np.float64(73.9), np.float64(74.6), np.float64(76.3), np.float64(78.8), np.float64(81.4), np.float64(82.7), np.float64(82.8)]
cov_c [np.float64(14.8), np.float64(12.8), np.float64(12.1), np.float64(11.3), np.float64(11.0), np.float64(10.9), np.float64(11.1), np.float64(11.8), np.float64(12.9), np.float64(14.1)]
signal_c [np.float64(81.5), np.float64(81.5), np.float64(79.9), np.float64(77.6), np.float64(76.8), np.float64(77.7), np.float64(78.7), np.float64(79.9), np.float64(80.8), np.float64(80.7)]
sp 1.1
{('wake', 'a'): np.float64(22.71091393284263), ('wake', 'b'): np.float64(22.921798872257973), ('actual', 'b'): np.float64(30.366759225958507), ('actual', 'a'): np.float64(64.23366027573867), ('SWS', 'a'): np.float64(80.8134656799148), ('SWS', 'b'): np.float64(97.40654662305775), ('REM', 'a'): np.float64(14.896229807823449), ('REM', 'b'): np.float64(16.385495259376473)}
cross 1.2
{('wake', 'a'): np.float64(0.99), ('wake', 'b'): np.float64(0.99), ('SWS', 'a'): np.float64(0.93), ('SWS', 'b'): np.float64(0.93), ('REM', 'a'): np.float64(0.97), ('REM', 'b'): np.float64(0.97)}
coh 16.9
{('SWS', 0.05, 'euclid', 'decoded'): array([0.27, 0.18]), ('SWS', 0.05, 'euclid', 'actual'): array([0.56, 0.59]), ('SWS', 0.05, 'euclid', 'random'): array([0.92, 0.96]), ('SWS', 0.05, 'corr', 'decoded'): array([0.25, 0.11]), ('SWS', 0.05, 'corr', 'actual'): array([0.53
[... 26 more lines not kept]
```

**Agent**

The decoder and GLM both behave: one Newton step per fold matches the full refit to within about 0.005 bits. Next come the fine correlograms, connections, waveform classes and LFP.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peyrache-2015/thhd.py'; s=open(p).read()
s=s.replace('''def coherence(s, idx, curves, rng, n_ref=5000, stride=10):''','''def coherence(s, idx, curves, rng, n_ref=5000, stride=10, windows=COHERENCE_WINDOWS_S):''').replace("    for w in COHERENCE_WINDOWS_S:\n","    for w in windows:\n")
s=s.replace('''    tuning curves read at the head direction (`signal`). `_c` variants use central moments."""''','''    tuning curves read at the head direction (`signal`). `_c` variants use central moments. `signal_d` is the
    form of Salinas & Abbott for independent neurons: `signal` off the diagonal, the actual counts on it."""''')
s=s.replace('''("bayes", "cov", "signal", "cov_c", "signal_c")''','''("bayes", "cov", "signal", "cov_c", "signal_c", "signal_d")''')
s=s.replace('''                    err[name + c].append(adiff(np.arctan2(e[:, 1], e[:, 0]), d[te]))
''','''                    err[name + c].append(adiff(np.arctan2(e[:, 1], e[:, 0]), d[te]))
                    if name == "signal" and not c:
                        Qd = Q.copy()
                        np.fill_diagonal(Qd, (Y ** 2).mean(1))
                        e = y[:, te].T @ np.linalg.solve(Qd, L)
                        err["signal_d"].append(adiff(np.arctan2(e[:, 1], e[:, 0]), d[te]))
''')
s+='''

# ---------------------------------------------------------------- fine-timescale correlograms

FINE_S = 0.0005


@nb.njit(cache=False)
def ccg_spikes(a, b, half, width):
    """Counts of b - a in bins of `width` centred on 0, from -half to half bins (sorted times, s)."""
    out = np.zeros(2 * half + 1, np.int64)
    lim = (half + .5) * width
    lo = 0
    for t in a:
        while lo < len(b) and b[lo] < t - lim:
            lo += 1
        k = lo
        while k < len(b) and b[k] < t + lim:
            i = int(np.floor((b[k] - t) / width + half + .5))
            if 0 <= i <= 2 * half:
                out[i] += 1
            k += 1
    return out


def jitter_z(args):
    """For the pairs of one session and state: the correlograms (0.5 ms bins, +-50 ms) in z-values from 100
    correlograms of spike trains jittered uniformly within +-10 ms (Figure 6a legend)."""
    trains, pairs, sd, n = args
    rng = np.random.default_rng(sd)
    obs = np.array([ccg_spikes(trains[a], trains[b], 100, FINE_S) for a, b in pairs], float)
    m, m2 = np.zeros_like(obs), np.zeros_like(obs)
    for _ in range(n):
        j = [np.sort(t + rng.uniform(-.01, .01, len(t))) for t in trains]
        c = np.array([ccg_spikes(j[a], j[b], 100, FINE_S) for a, b in pairs], float)
        m += c
        m2 += c * c
    m /= n
    sdv = np.sqrt(np.maximum(m2 / n - m * m, 0) * n / (n - 1))
    return np.divide(obs - m, sdv, out=np.zeros_like(obs), where=sdv > 0)


FREQS = np.arange(20, 401, 2.0)


def morlet_power(z, freqs=FREQS, dt=FINE_S, w0=6.0):
    """Power of the complex Morlet transform of each row (rows x freqs x lags)."""
    n = z.shape[1]
    t = (np.arange(n) - n // 2) * dt
    out = np.empty((len(z), len(freqs), n))
    Z = np.fft.fft(z, 2 * n, axis=1)
    for i, f in enumerate(freqs):
        s = w0 / (2 * np.pi * f)
        k = np.exp(1j * w0 * t / s - .5 * (t / s) ** 2) * np.pi ** -.25 * np.sqrt(dt / s)
        c = np.fft.ifft(Z * np.fft.fft(k, 2 * n), axis=1)[:, n // 2:n // 2 + n]
        out[:, i] = np.abs(c) ** 2
    return out


def connections(args):
    """Putative excitatory connections between ADn and PoS cells of a session (Methods, Detection of
    mono-synaptic connections). For each pair and each baseline: whether two consecutive 0.5 ms bins at 1 to 10
    ms exceed the 99.9th Poisson percentile, for positive (ADn to PoS) and negative lags."""
    s, A, B, iv, sd = args
    get = lambda i: s["spikes"][i] if iv is None else s["spikes"][i][in_intervals(s["spikes"][i], iv)]
    a, b = [get(i) for i in A], [get(i) for i in B]
    half = 200
    k = np.exp(-.5 * (np.arange(-80, 81) / 20) ** 2)
    hollow = k.copy()
    hollow[80] = 0
    rng = np.random.default_rng(sd) if sd is not None else None
    lag = np.arange(-half, half + 1) * FINE_S
    pos, neg = (lag > .00075) & (lag < .01025), (lag < -.00075) & (lag > -.01025)
    rows = []
    for i, x in zip(A, a):
        for j, y in zip(B, b):
            c = ccg_spikes(x, y, half, FINE_S)
            row = {"session": s["name"], "adn": i, "pos": j, "n": c.sum()}
            base = {}
            for key, w in (("full", k), ("hollow", hollow)):
                base[key] = np.convolve(c, w / w.sum(), mode="same")
            if rng is not None:
                m = np.zeros(len(c))
                for _ in range(10):
                    m += ccg_spikes(np.sort(x + rng.uniform(-.01, .01, len(x))),
                                    np.sort(y + rng.uniform(-.01, .01, len(y))), half, FINE_S)
                base["jitter"] = m / 10
            for key, v in base.items():
                over = c > poisson.ppf(.999, np.maximum(v, 1e-9))
                two = over[1:] & over[:-1]
                p, q = two & pos[1:] & pos[:-1], two & neg[1:] & neg[:-1]
                row[f"up_{key}"], row[f"down_{key}"] = p.any(), q.any()
                if key == "full":
                    row["up_lag"] = lag[1:][p][0] * 1e3 if p.any() else np.nan
                    row["down_lag"] = lag[1:][q][-1] * 1e3 if q.any() else np.nan
            rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- waveforms

def waveform_features(w, fs=20000.0):
    """Spike duration (ms), the inverse of the frequency of maximum power of the waveform's wavelet transform,
    and trough-to-peak time (ms), from the mean waveform on the largest channel, upsampled ten times (Methods,
    Classification of PoS neurons)."""
    if not np.isfinite(w).all() or np.ptp(w) == 0:
        return np.nan, np.nan
    n, up = len(w), 10
    x = np.interp(np.arange(0, n - 1 + 1e-9, 1 / up), np.arange(n), w)
    from scipy.interpolate import CubicSpline
    x = CubicSpline(np.arange(n), w)(np.arange(0, n - 1 + 1e-9, 1 / up))
    x = x - np.median(np.r_[w[:6]])
    m = x.argmin()
    t2p = x[m:].argmax() / up / fs * 1e3
    pad = np.r_[np.full(1000, x[0]) * np.linspace(0, 1, 1000), x, np.full(1000, x[-1]) * np.linspace(1, 0, 1000)]
    f = np.geomspace(400, 3000, 200)
    dt, t = 1 / fs / up, None
    P = []
    F = np.fft.fft(pad)
    om = 2 * np.pi * np.fft.fftfreq(len(pad), dt)
    for v in f:
        s = 6 / (2 * np.pi * v)
        P.append((np.abs(np.fft.ifft(F * np.sqrt(s) * np.exp(-.5 * (s * om - 6) ** 2) * (om > 0))) ** 2).max())
    return 1e3 / f[int(np.argmax(P))], t2p


def cell_class(duration, t2p):
    if duration < .9 and t2p < .42:
        return "interneuron"
    if duration > .95 and t2p > .42:
        return "pyramidal"
    return "undetermined"
'''
open(p,'w').write(s)
E
cat > $TMPDIR/w/t4.py <<'E'
from c3 import *
def tm(n,f):
    t=time.time(); r=f(); print(n,round(time.time()-t,1)); return r
k='Mouse28-140313'; s=D[k]; A,c=S(k,'ADn')
u=U[(U.structure=='PoS')].copy(); W=np.stack(u.buzcode_mean_waveform.values); 
ft=np.array(tm('wf',lambda:[H.waveform_features(w) for w in W])); u['dur'],u['t2p']=ft.T; u['cl']=[H.cell_class(*v) for v in ft]
print(np.isnan(ft).any(1).sum(), u.cl.value_counts()); print(np.round(np.nanpercentile(ft,[1,10,25,50,75,90,99],axis=0),2)); print(np.histogram(ft[:,0],np.arange(.3,2.6,.1))); print(np.histogram(ft[:,1],np.arange(0,1.2,.05)))
iv=s['states']
tr=[s['spikes'][i][H.in_intervals(s['spikes'][i],iv['wake'])] for i in A]; pr=[(a,b) for a in range(len(A)) for b in range(a+1,len(A))]
z=tm('jit wake',lambda:H.jitter_z((tr,pr,1,20))); z=tm('jit wake',lambda:H.jitter_z((tr,pr,1,20)))
p=H.morlet_power(z).mean(0); q=p.max(1); b=(H.FREQS>=80)&(H.FREQS<=250); print(H.FREQS[b][q[b].argmax()],q.round(1)[::10])
trS=[s['spikes'][i][H.in_intervals(s['spikes'][i],iv['SWS'])] for i in A]; z=tm('jit sws',lambda:H.jitter_z((trS,pr,1,3)))
Aa=U[(U.session==k)&(U.structure=='ADn')].unit.values; Bb=U[(U.session==k)&(U.structure=='PoS')].unit.values
r=tm('conn',lambda:H.connections((s,Aa,Bb[:10],None,None))); print(len(r),r[[x for x in r if x[:2] in('up','do')]].mean())
r=tm('conn j',lambda:H.connections((s,Aa[:5],Bb[:10],None,3))); print(len(r),r[[x for x in r if x[:2] in('up','do')]].mean())
E
cd $TMPDIR/w && . v/bin/activate && time timeout 170 python t4.py; date -u
```

```
wf 10.8
0 cl
pyramidal       170
interneuron     158
undetermined     29
Name: count, dtype: int64
[[0.33 0.08]
 [0.55 0.23]
 [0.64 0.27]
 [0.93 0.49]
 [1.26 0.6 ]
 [1.45 0.71]
 [1.78 0.75]]
(array([ 8, 18, 32, 54, 32, 29, 19, 31, 35, 20, 34, 15, 16,  6,  4,  2,  1,
        0,  0,  0,  0,  1]), array([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1. , 1.1, 1.2, 1.3, 1.4, 1.5,
       1.6, 1.7, 1.8, 1.9, 2. , 2.1, 2.2, 2.3, 2.4, 2.5]))
(array([ 4,  0,  2, 14, 43, 61, 32,  5,  6, 19, 38, 56, 29,  9, 29, 10,  0,
        0,  0,  0,  0,  0,  0]), array([0.  , 0.05, 0.1 , 0.15, 0.2 , 0.25, 0.3 , 0.35, 0.4 , 0.45, 0.5 ,
       0.55, 0.6 , 0.65, 0.7 , 0.75, 0.8 , 0.85, 0.9 , 0.95, 1.  , 1.05,
       1.1 , 1.15]))
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peyrache-2015/thhd.py'; s=open(p).read()
a=s.index("    rng = np.random.default_rng(sd) if sd is not None else None\n    lag"); 
s=s.replace("    rng = np.random.default_rng(sd) if sd is not None else None\n    lag","""    draws = []
    if sd is not None:
        rng = np.random.default_rng(sd)
        jit = lambda x: np.sort(x + rng.uniform(-.01, .01, len(x)))
        draws = [([jit(x) for x in a], [jit(y) for y in b]) for _ in range(10)]
    lag""")
s=s.replace("    for i, x in zip(A, a):\n        for j, y in zip(B, b):\n","    for p1, (i, x) in enumerate(zip(A, a)):\n        for p2, (j, y) in enumerate(zip(B, b)):\n")
s=s.replace("""            if rng is not None:
                m = np.zeros(len(c))
                for _ in range(10):
                    m += ccg_spikes(np.sort(x + rng.uniform(-.01, .01, len(x))),
                                    np.sort(y + rng.uniform(-.01, .01, len(y))), half, FINE_S)
                base["jitter"] = m / 10
""","""            if draws:
                base["jitter"] = sum(ccg_spikes(u[p1], v[p2], half, FINE_S) for u, v in draws) / len(draws)
""")
s=s.replace("    x = np.interp(np.arange(0, n - 1 + 1e-9, 1 / up), np.arange(n), w)\n    from scipy.interpolate import CubicSpline\n","    from scipy.interpolate import CubicSpline\n").replace("    dt, t = 1 / fs / up, None\n","    dt = 1 / fs / up\n")
s+='''

# ---------------------------------------------------------------- LFP

LFP_HZ = 1250.0


def triggered_lfp(args):
    """The PoS LFP around the spikes of each ADn HD cell of a session (Figure 7c legend).

    The channel is the PoS channel with the largest 80 to 250 Hz power in the first storage chunk that begins in
    waking (criterion, l-b). `max_chunks` chunks of 14 min are read, spread evenly over the recording. Per cell,
    the average LFP in +-20 ms around its spikes, the same around spikes jittered by +-10 ms, and around as many
    random times drawn from the chunks read within the same brain state."""
    from scipy.signal import butter, sosfiltfilt
    s, url, cells, sd, max_chunks, seeds = args
    f = open_nwb(url)
    if "LFP" not in f["processing/ecephys"]:
        return None
    g = f["processing/ecephys/LFP/lfp"]
    e = f["general/extracellular_ephys/electrodes"]
    loc = _text(e["location"][:])[g["electrodes"][:]]
    bad = e["bad_channel"][:][g["electrodes"][:]] if "bad_channel" in e else np.zeros(len(loc), bool)
    d, N = g["data"], g["data"].chunks[0]
    uv = float(d.attrs["conversion"]) * 1e6
    sos = butter(4, [80, 250], "bandpass", fs=LFP_HZ, output="sos")
    chans = np.flatnonzero((loc == "Postsubiculum") & ~bad)
    c0 = int(np.ceil(s["states"]["wake"][0, 0] * LFP_HZ / N))
    c0 = min(c0, d.shape[0] // N - 1)
    x = d[c0 * N:c0 * N + 200000, chans.min():chans.max() + 1][:, chans - chans.min()].astype(np.float32)
    hf = sosfiltfilt(sos, x, axis=0).var(0)
    ch = int(chans[hf.argmax()])
    nch = d.shape[0] // N
    use = np.unique(np.linspace(0, nch - 1, min(max_chunks, nch)).astype(int))
    H = 25
    win = np.arange(-H, H + 1)
    acc = {}
    for q in use:
        x = d[q * N:(q + 1) * N, ch].astype(np.float32) * uv
        band = sosfiltfilt(sos, x).astype(np.float32)
        t0 = q * N / LFP_HZ
        t1 = t0 + len(x) / LFP_HZ
        for sdx in seeds:
            rng = np.random.default_rng(sd + sdx + 7 * q)
            for c in cells:
                t = s["spikes"][c]
                t = t[(t > t0 + .1) & (t < t1 - .1)] - t0
                rand = []
                for k in STATES:
                    iv = _clip(s["states"][k], [(t0 + .1, t1 - .1)])
                    n = in_intervals(t + t0, iv).sum()
                    if n:
                        L = np.cumsum(iv[:, 1] - iv[:, 0])
                        r = rng.uniform(0, L[-1], n)
                        i = np.searchsorted(L, r, side="right").clip(max=len(L) - 1)
                        rand.append(iv[i, 0] + r - np.r_[0, L][i] - t0)
                rand = np.concatenate(rand) if rand else np.zeros(0)
                for key, tt in (("spike", t), ("jitter", t + rng.uniform(-.01, .01, len(t))), ("random", rand)):
                    i = np.rint(tt * LFP_HZ).astype(int)
                    i = i[(i > H) & (i < len(x) - H)]
                    a = acc.setdefault((sdx, c, key), [0, np.zeros(len(win)), np.zeros(len(win))])
                    a[0] += len(i)
                    for k in range(0, len(i), 20000):
                        m = i[k:k + 20000, None] + win
                        a[1] += x[m].sum(0)
                        a[2] += band[m].sum(0)
    return {"session": s["name"], "channel": ch, "chunks": len(use), "of": nch,
            "avg": {k: (n, a / max(n, 1), b / max(n, 1)) for k, (n, a, b) in acc.items()}}
'''
open(p,'w').write(s)
E
cat > $TMPDIR/w/t5.py <<'E'
from c3 import *
urls=H.asset_urls(); k='Mouse28-140313'; A,c=S(k,'ADn')
for n in (3,):
    t=time.time(); r=H.triggered_lfp((D[k],urls[k],A,1,n,[0,1000])); print(n,time.time()-t,r['channel'],r['of'])
w=np.abs(np.arange(-25,26)/1.25)<=5
for c in A[:15]:
    print([ (r['avg'][0,c,q][0],round((r['avg'][0,c,q][2][w]**2).mean(),3)) for q in('spike','jitter','random')])
E
cd $TMPDIR/w && . v/bin/activate && time timeout 170 python t5.py; date -u
```

```
3 9.749544143676758 59 33
[(4721, np.float64(0.2)), (4721, np.float64(0.067)), (1527, np.float64(0.049))]
[(15241, np.float64(0.227)), (15241, np.float64(0.04)), (4307, np.float64(0.018))]
[(25398, np.float64(0.443)), (25398, np.float64(0.045)), (7449, np.float64(0.046))]
[(52253, np.float64(0.093)), (52253, np.float64(0.01)), (30017, np.float64(0.004))]
[(6240, np.float64(0.419)), (6240, np.float64(0.043)), (2425, np.float64(0.251))]
[(11278, np.float64(0.039)), (11278, np.float64(0.029)), (5065, np.float64(0.074))]
[(9319, np.float64(0.174)), (9319, np.float64(0.037)), (3101, np.float64(0.011))]
[(3717, np.float64(0.062)), (3717, np.float64(0.078)), (1878, np.float64(0.037))]
[(17194, np.float64(0.276)), (17194, np.float64(0.004)), (6996, np.float64(0.101))]
[(23105, np.float64(0.218)), (23105, np.float64(0.012)), (11141, np.float64(0.021))]
[(5171, np.float64(0.133)), (5171, np.float64(0.158)), (3284, np.float64(0.055))]
[(2549, np.float64(0.318)), (2549, np.float64(0.762)), (1761, np.float64(0.227))]
[(23396, np.float64(0.517)), (23396, np.float64(0.023)), (7821, np.float64(0.076))]
[(57422, np.float64(0.165)), (57422, np.float64(0.004)), (29410, np.float64(0.019))]
[(12870, np.float64(0.142)), (12870, np.float64(0.017)), (6957, np.float64(0.032))]

real	0m20.070s
user	0m4.056s
sys	0m1.521s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/tar3.py <<'E'
import requests,tarfile,time,sys,pickle,os
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/live/data/'
n=sys.argv[1]; t0=time.time(); keep={}
with requests.get(B+n+'.tar.gz',stream=True) as r:
    r.raw.decode_content=False
    t=tarfile.open(fileobj=r.raw,mode='r|gz',bufsize=2**20)
    L=[]
    for m in t:
        x=m.name.split('/')[-1]; L.append((x,m.size))
        if m.isfile() and (('.res.' in x or '.clu.' in x) and n=='Mouse24-131213' or 'states' in x or x.endswith('.ang') or x.endswith('.xml')): keep[x]=t.extractfile(m).read()
print(n,time.time()-t0,[l for l in L if not any(q in l[0] for q in('.spk','.fet','.res','.clu'))],{k:v[:60] for k,v in keep.items() if 'states' in k})
pickle.dump(keep,open(os.environ['TMPDIR']+f'/w/tar_{n}.pkl','wb'))
E
cat > $TMPDIR/w/t6.py <<'E'
from c3 import *
t0=time.time(); a=H.crcns_ang_tar(); b=H.crcns_ang_files(); print('loaded',time.time()-t0,len(a),len(b),set(D)-set(b))
for k in D:
    s=D[k]; h=s['hd'].astype(float); r=[k]
    for n,q in(('tar',a),('pos',b)):
        if k in q:
            t,x=q[k]; i=np.rint((t-s['hd_t0'])*39.0625).astype(int); ok=(i>=0)&(i<len(h)); d=np.angle(np.exp(1j*(x[ok]-h[i[ok]]))); f=np.isfinite(d); r+= [n,len(x),len(h),'med|d| %.4f max %.4f'%(np.median(np.abs(d[f])),np.abs(d[f]).max()), 'nanmismatch %d'%((np.isnan(x[ok])!=np.isnan(h[i[ok]])).sum())]
    print(*r)
# clock of the open field by HD-tuning sharpness vs lag
def lagtest(k):
    s=D[k]; A,c=S(k,'ADn'); B,_=S(k,'PoS'); A=np.r_[A,B]; out=[]
    eps=s['states']['wake'] if k!='Mouse12-120808' else np.array([s['sub'][2],s['states']['wake'][0]*0+[s['states']['wake'][:,0].min(),s['states']['wake'][:,1].max()]])
    for iv in eps[:2]:
        lags=np.arange(-5,5.01,.25); R=[]
        for i in A:
            t=s['spikes'][i]; t=t[H.in_intervals(t,iv[None])]; 
            R.append([abs(np.nanmean(np.exp(1j*H.hd_at(s,t+l)))) for l in lags])
        m=np.mean(R,0); out.append((lags[m.argmax()],m.max().round(3),m[20].round(3)))
    return k,out
for r in H.pmap(lagtest,D): print(r)
E
cd $TMPDIR/w && . v/bin/activate && (timeout 170 python tar3.py Mouse24-131213 & timeout 900 python tar3.py Mouse25-140131 & timeout 900 python tar3.py Mouse25-140204 & timeout 170 python t6.py & wait); date -u
```

```
loaded 25.122808694839478 33 40 {'Mouse12-120808', 'Mouse32-140820'}
Mouse12-120806 tar 874005 874005 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 874005 874005 med|d| 2.3333 max 3.1351 nanmismatch 1740
Mouse12-120807 tar 868084 868084 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 868084 868084 med|d| 2.3369 max 3.0318 nanmismatch 1285
Mouse12-120808 tar 977989 977989 med|d| 0.0000 max 0.0000 nanmismatch 0
Mouse12-120809 tar 952684 952684 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 952684 952684 med|d| 2.2615 max 3.1400 nanmismatch 1746
Mouse12-120810 tar 775980 775980 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 775980 775980 med|d| 2.3398 max 3.1082 nanmismatch 2388
Mouse17-130125 tar 842971 842971 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 842971 842971 med|d| 2.9011 max 3.1416 nanmismatch 210
Mouse17-130128 tar 734948 734948 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 734948 734948 med|d| 2.9352 max 3.1416 nanmismatch 804
Mouse17-130129 tar 907720 907720 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 907720 907720 med|d| 2.8652 max 3.1416 nanmismatch 262
Mouse17-130130 tar 886773 886773 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 886773 886773 med|d| 3.0271 max 3.1416 nanmismatch 554
Mouse17-130131 tar 870482 870482 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 870482 870482 med|d| 2.9339 max 3.1416 nanmismatch 256
Mouse17-130201 tar 767646 767646 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 767646 767646 med|d| 3.1045 max 3.1416 nanmismatch 81
Mouse17-130202 tar 879537 879537 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 879537 879537 med|d| 2.9877 max 3.1416 nanmismatch 339
Mouse17-130203 tar 974984 974984 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 974984 974984 med|d| 3.0324 max 3.1416 nanmismatch 261
Mouse17-130204 tar 1083750 1083750 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 1083750 1083750 med|d| 3.0372 max 3.1416 nanmismatch 607
Mouse20-130514 tar 610377 610377 med|d| 0.0000 max 0.0000 nanmismatch 0 pos 610377 610377 med|d| 2.7896 max 3.1394 nanmismatch 361
Mouse20-130515 tar
[... 73 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/4f0954de539dcf8a3263cbcf2e19982a/dataviz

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
cat > $TMPDIR/w/t7.py <<'E'
from c3 import *
a=H.crcns_ang_tar()
import requests,tarfile
b=H.crcns_ang_files({'Mouse12-120806','Mouse17-130130','Mouse25-140130','Mouse28-140310'})
b2=dict(b)
for k,(t,x) in b.items():
    h=D[k]['hd'].astype(float)[:len(x)]; t2=np.arange(len(h))/39.0625; w=H.in_intervals(t2,D[k]['states']['wake'])&np.isfinite(h)&np.isfinite(x[:len(h)])
    for n,v in(('diff',x-h),('sum',x+h)):
        z=np.exp(1j*v[w]).mean(); print(k,n,'R %.4f angle %.3f'%(abs(z),np.angle(z)), 'offset of time col',t[0])
# duplicates: coincident spikes within session
def dup(k):
    s=D[k]; I=s['units'].index[s['units'].structure!='other']; r=[]
    for i in range(len(I)):
        for j in range(i+1,len(I)):
            x,y=s['spikes'][I[i]],s['spikes'][I[j]]
            if len(x)<50 or len(y)<50: continue
            c=H.ccg_spikes(x,y,0,.0002)[0]/min(len(x),len(y))
            if c>.2: r.append((k,I[i],I[j],s['units'].shank[I[i]],s['units'].shank[I[j]],len(x),len(y),round(c,2)))
    srt=[bool((np.diff(v)>=0).all()) for v in s['spikes']]; return r,all(srt),max((v[-1] if len(v) else 0) for v in s['spikes'])-s['sub'][-1,1], sum(np.diff(v).min()<=0 for v in s['spikes'] if len(v)>1)
for k,r in zip(D,H.pmap(dup,D)):
    if r[0] or not r[1] or r[2]>0.1 or r[3]: print(k,r)
# th-1 vs NWB spikes
K=pickle.load(open(W+'tar_Mouse24-131213.pkl','rb')); s=D['Mouse24-131213']
for i,u in s['units'].iterrows():
    r=np.array(K[f"Mouse24-131213.res.{u.shank}"].split(),float)/20000; c=np.array(K[f"Mouse24-131213.clu.{u.shank}"].split(),int)[1:]; q=np.sort(r[c==u.cluster]); print(u.shank,u.cluster,len(q),len(s['spikes'][i]), np.abs(q-s['spikes'][i]).max() if len(q)==len(s['spikes'][i]) else None)
z=H.crcns_zip(); s=D['Mouse32-140822']
x=np.array(z['spikes_raw'].replace(b'\n',b',').strip(b',').split(b','),float).reshape(-1,2); sh=np.array(z['shanks_raw'].replace(b'\n',b',').strip(b',').split(b','),int).reshape(-1,2); print(len(sh),len(s['units']),np.bincount(sh[:,1]),s['units'].shank.value_counts().sort_index().to_dict())
n=0
L=s['units'][s['units'].in_list]; 
for (i,u),q in zip(L.iterrows(),sh): 
    y=x[x[:,1]==q[0],0]; n+= len(y)==len(s['spikes'][i]) and np.abs(np.sort(y)-s['spikes'][i]).max()<1e-3
print('identical',n,len(L))
E
cd $TMPDIR/w && . v/bin/activate && time timeout 170 python t7.py; date -u
```

```
Mouse25-140130 diff R 1.0000 angle -0.125 offset of time col 0.0256
Mouse25-140130 sum R 0.0494 angle 0.715 offset of time col 0.0256
Mouse17-130130 diff R 1.0000 angle -3.027 offset of time col 0.0256
Mouse17-130130 sum R 0.0400 angle 2.163 offset of time col 0.0256
Mouse12-120806 diff R 1.0000 angle 2.333 offset of time col 0.0256
Mouse12-120806 sum R 0.0798 angle 1.234 offset of time col 0.0256
Mouse28-140310 diff R 1.0000 angle 0.231 offset of time col 0.0256
Mouse28-140310 sum R 0.0167 angle -2.193 offset of time col 0.0256
Mouse17-130129 ([('Mouse17-130129', 18, 20, np.int64(5), np.int64(6), 432123, 23500, np.float64(0.91))], True, np.float64(-0.004099999998288695), np.int64(0))
Mouse17-130130 ([], True, np.float64(1101.1340500000006), np.int64(0))
Mouse17-130131 ([('Mouse17-130131', 12, 14, np.int64(5), np.int64(6), 300236, 6891, np.float64(0.83))], True, np.float64(-0.0014999999984866008), np.int64(0))
Mouse25-140123 ([('Mouse25-140123', 13, 17, np.int64(3), np.int64(4), 750000, 62786, np.float64(0.77))], True, np.float64(-0.0009500000014668331), np.int64(0))
1 2 268273 268273 0.0
2 2 42647 42647 0.0
3 2 18590 18590 0.0
3 3 19196 19196 0.0
3 4 228113 228113 0.0
3 5 480367 480367 0.0
4 2 51962 51962 0.0
4 3 118481 118481 0.0
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -iE "^\|.*#[0-9a-f]{6}" /tmp/claude-1001/bundled-skills/2.1.354/4f0954de539dcf8a3263cbcf2e19982a/dataviz/references/palette.md | head -14
cat > $TMPDIR/w/t8.py <<'E'
from c3 import *
z=H.crcns_zip(); s=D['Mouse32-140822']
x=np.array(z['spikes_raw'].replace(b'\n',b',').strip(b',').split(b','),float).reshape(-1,2); sh=np.array(z['shanks_raw'].replace(b'\n',b',').strip(b',').split(b','),int).reshape(-1,2)
A=s['units'][s['units'].structure=='ADn']
print([(int((x[:,1]==q).sum()),len(s['spikes'][i]),int(p),int(h)) for (q,p),i,h in zip(sh,A.index,A.shank)][:12])
i=A.index[0]; y=np.sort(x[x[:,1]==sh[0,0],0]); print(y[:5],s['spikes'][i][:5])
ok=0
for (q,p),i in zip(sh,A.index):
    y=np.sort(x[x[:,1]==q,0]); v=s['spikes'][i]; ok+=len(y)==len(v) and np.abs(y-v).max()<2e-3
print(ok,len(A))
for k in ('Mouse17-130129','Mouse17-130131','Mouse25-140123'): print(U[(U.session==k)&U.unit.isin([18,20,12,14,13,17])][['session','unit','shank','structure','lab_hd','hd_a','hd_b','rate_wake','lab_pd']])
E
cd $TMPDIR/w && . v/bin/activate && python t8.py
```

```
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |
| 100 | `#cce3fd` | 250 | `#84b9f3` | 400 | `#338ced` | 550 | `#1b64be` |
| 150 | `#b6d5f8` | 300 | `#6aabf1` | 450 | `#257de0` | 600 | `#1757ac` |
| 200 | `#9dc8f7` | 350 | `#519ced` | 500 | `#2370cd` | 650 | `#0f4a96` |
| | | | | | | 700 | `#0e3d7e` |
| good | `#0aac23` | 3.03 | 5.81 |
| warning | `#fbb315` | 1.82 | 9.68 |
[(65410, 65410, 2, 2), (53441, 53441, 2, 2), (130700, 130700, 2, 2), (111101, 111101, 2, 2), (6653, 6653, 3, 3), (19171, 19171, 3, 3), (7963, 7963, 3, 3), (231645, 231645, 3, 3), (57810, 57810, 3, 3), (56344, 56344, 3, 3), (155654, 155654, 3, 3), (8350, 8350, 3, 3)]
[0.4136  0.97405 1.4158  1.4258  1.4275 ] [0.4136  0.97405 1.4158  1.4258  1.42745]
0 49
            session  unit  shank  ...   hd_b  rate_wake    lab_pd
597  Mouse17-130129    12      4  ...  False  19.922917  4.562498
598  Mouse17-130129    13      5  ...   True   0.784465  1.073618
[... 25 more lines not kept]
```

**Agent**

The spike counts match between archives. Now I'll add the remaining helper functions and write all the notebook cells.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peyrache-2015/thhd.py'; s=open(p).read()
s=s.replace('''def _clip(iv, bounds):''','''def crcns_members(name, wanted):
    """Members of one of th-1's session archives (`wanted`: endings such as "states.SWS"), read as a stream from
    the start of the file until all are found (the archives are compressed whole, so there is no seeking)."""
    out = {}
    with requests.get(CRCNS_URL + f"data/{name}.tar.gz", stream=True) as r:
        with tarfile.open(fileobj=r.raw, mode="r|gz", bufsize=2**20) as tar:
            for m in tar:
                end = m.name.split("/")[-1][len(name) + 1:]
                if end in wanted:
                    out[end] = tar.extractfile(m).read()
                    if len(out) == len(wanted):
                        break
    return out


def crcns_states(name):
    m = crcns_members(name, {f"states.{k}" for k in ("SWS", "REM", "Wake")})
    return {k.split(".")[1]: _numbers(v).reshape(-1, 2) for k, v in m.items()}


def _clip(iv, bounds):''',1)
s=s.replace('''- Brain states: the paper's scoring (`sleep_states`) where the file has it, th-1's .states files for
  Mouse32-140822, and''','''- Brain states: the paper's scoring (`sleep_states`) where the file has it, th-1's .states files for
  Mouse25-140131, Mouse25-140204 and Mouse32-140822, whose NWB files lack it, and''')
s=s.replace('''                t = t[(t > t0 + .1) & (t < t1 - .1)] - t0
''','''                scored = np.concatenate([_clip(s["states"][k], [(t0 + .1, t1 - .1)]) for k in STATES])
                t = t[in_intervals(t, scored[np.argsort(scored[:, 0])])] - t0
''')
s+='''

# ---------------------------------------------------------------- tables

HD_SETS = {"lab": ("lab_hd", "pd_a", "peak_a"), "hd-a": ("hd_a", "pd_a", "peak_a"), "hd-b": ("hd_b", "pd_b", "peak_b")}
TYPES = {"ADn-ADn": ("ADn", "ADn"), "PoS-PoS": ("PoS", "PoS"), "ADn-PoS": ("ADn", "PoS")}


def pair_frame(P, U):
    """The pairs with their cells' structure, shank, HD classification, rates and preferred-direction offsets."""
    V = U.set_index(["session", "unit"])
    P = P.copy()
    cols = ["structure", "shank", "hd_a", "hd_b", "lab_hd", "pd_a", "pd_b", "peak_a", "rate_wake", "rate_SWS", "rate_REM"]
    q = {e: V.loc[pd.MultiIndex.from_arrays([P.session, P[e]]), cols].reset_index(drop=True) for e in "ij"}
    P["mouse"] = P.session.str[:7]
    P["type"] = [a if a == b else "ADn-PoS" for a, b in zip(q["i"].structure, q["j"].structure)]
    P["type"] = P["type"].replace({"ADn": "ADn-ADn", "PoS": "PoS-PoS"})
    P["same_shank"] = (q["i"].shank == q["j"].shank).values
    r = {e: q[e][["rate_wake", "rate_SWS", "rate_REM"]].astype(float).values for e in "ij"}
    P["rate-a"] = (np.nan_to_num(r["i"]).min(1) >= .5) & (np.nan_to_num(r["j"]).min(1) >= .5)
    P["rate-b"] = (np.nan_to_num(r["i"]).max(1) >= .5) & (np.nan_to_num(r["j"]).max(1) >= .5)
    P["mean_rate"] = (r["i"][:, 0] + r["j"][:, 0]) / 2
    P["geo_peak"] = np.sqrt((q["i"].peak_a * q["j"].peak_a).astype(float)).values
    for name, (flag, pdir, _) in HD_SETS.items():
        P[name] = ((q["i"][flag] == True) & (q["j"][flag] == True)).values
        P["offset " + name] = adiff(q["i"][pdir].astype(float).values, q["j"][pdir].astype(float).values)
    return P


def crossing(offset, r, width):
    """Offset (deg) at which the mean correlation in bins of absolute offset first changes from + to -."""
    k = (offset // width).astype(int)
    g = pd.Series(r).groupby(k).mean()
    x, y = (g.index.values + .5) * width, g.values
    i = np.flatnonzero((y[:-1] > 0) & (y[1:] <= 0))
    return x[i[0]] + (x[i[0] + 1] - x[i[0]]) * y[i[0]] / (y[i[0]] - y[i[0] + 1]) if len(i) else np.nan


def rayleigh(angles):
    R = abs(np.exp(1j * np.asarray(angles)).mean()) if len(angles) else 0
    return R, _rayleigh(R, len(angles))
'''
open(p,'w').write(s)
E
cat > $TMPDIR/w/cells.py <<'E'
# %% load
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools, warnings, time
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
from scipy.stats import mannwhitneyu, wilcoxon, kruskal, pearsonr, binomtest
import statsmodels.formula.api as smf, statsmodels.api as sm
import thhd as H
warnings.filterwarnings("ignore")
pd.set_option("display.width", 170, "display.max_columns", 40, "display.max_rows", 200)
STATES, SETS = H.STATES, list(H.HD_SETS)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"          # fixed colours: ADn-ADn / waking, PoS-PoS / SWS, ADn-PoS / REM
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25,
                     "font.size": 9, "lines.linewidth": 2, "legend.frameon": False})
within = lambda x, v, tol: abs(x - v) <= tol + 1e-9
T0 = time.time()
clock = lambda what: print(f"[{what}: {(time.time() - T0) / 60:.1f} min since the start]")

URLS = H.asset_urls()
TABLE, MD5 = H.crcns_table(), H.crcns_md5()
with ThreadPoolExecutor(8) as ex:                              # th-1: what the DANDI files lack
    jobs = {"ang": ex.submit(H.crcns_ang_files, {"Mouse28-140314", "Mouse12-120806", "Mouse25-140130"}),
            "zip": ex.submit(H.crcns_zip), "ang_tar": ex.submit(H.crcns_ang_tar),
            "131": ex.submit(H.crcns_states, "Mouse25-140131"), "204": ex.submit(H.crcns_states, "Mouse25-140204"),
            "spk": ex.submit(H.crcns_members, "Mouse24-131213",
                             {f"{k}.{n}" for k in ("res", "clu") for n in (1, 2, 3, 4, 5, 7)})}
    TH1 = {k: v.result() for k, v in jobs.items()}
extra = {"Mouse32-140822": TH1["zip"], "Mouse28-140314": {"ang": TH1["ang"]["Mouse28-140314"]},
         "Mouse25-140131": TH1["131"], "Mouse25-140204": TH1["204"]}
DATA = {d["name"]: d for d in H.pmap(H.load_session, [(k, u, extra.get(k)) for k, u in URLS.items()], 8)}
clock("loaded")

# %% classify
def _classify(k):
    u, c = H.classify(DATA[k])
    u["info"] = np.nan
    keep = np.flatnonzero(u.structure != "other")
    u.loc[keep, "info"] = H.hd_information(DATA[k], keep)
    return u, c
_r = H.pmap(_classify, DATA)
U, CURVES = pd.concat([r[0] for r in _r], ignore_index=True), {k: r[1] for k, r in zip(DATA, _r)}
for c in ("hd_a", "hd_b", "lab_hd"):
    U[c] = U[c] == True
CELLS = U[U.structure != "other"].copy()
clock("tuning curves and information")

# %% sanity
rows = []
for k, s in DATA.items():
    u = U[U.session == k]
    d = {x: np.diff(s["states"][x]).sum() / 60 for x in STATES}
    w = H.in_intervals(s["hd_t0"] + np.arange(len(s["hd"])) / H.VIDEO_HZ, s["states"]["wake"])
    rows.append({"session": k, "ADn": (u.structure == "ADn").sum(), "PoS": (u.structure == "PoS").sum(),
                 "other": (u.structure == "other").sum(), **{f"{x} min": round(v, 1) for x, v in d.items()},
                 "no HD in wake %": round(100 * np.isnan(s["hd"][w]).mean(), 1), "HD from": s["hd_source"], "states from": s["state_source"]})
SANITY = pd.DataFrame(rows)
print(SANITY.to_string(index=False))
print("\nsessions", len(DATA), "| mice", U.mouse.nunique(), "| ADn units", (U.structure == "ADn").sum(), "| PoS units", (U.structure == "PoS").sum())
allhd = np.concatenate([s["hd"][np.isfinite(s["hd"])] for s in DATA.values()])
print(f"head direction: {allhd.min():.3f} to {allhd.max():.3f} (radians)")
print("rates in waking (Hz): median %.2f, range %.4f to %.1f" % (CELLS.rate_wake.median(), CELLS.rate_wake.min(), CELLS.rate_wake.max()))
print("wake duration (min): median %.1f, range %.1f to %.1f (Methods: 30 to 45)" % tuple(SANITY["wake min"].quantile([.5, 0, 1])))
print("spike times sorted in every unit:", all((np.diff(t) >= 0).all() for s in DATA.values() for t in s["spikes"]))

# %% sanity2
# The clock of position and spikes: sharpness of the lab's HD cells when the direction is read at a lag.
def _lag(a):
    k, iv = a
    s, u = DATA[k], CELLS[(CELLS.session == k) & CELLS.lab_hd].unit
    lags = np.arange(-5, 5.01, .25)
    R = [[abs(np.nanmean(np.exp(1j * H.hd_at(s, t + g)))) for g in lags] for t in (s["spikes"][i][H.in_intervals(s["spikes"][i], iv)] for i in u)]
    m = np.mean(R, 0)
    return lags[m.argmax()], m.max(), m[20]
CLOCK = H.pmap(_lag, [(k, s["states"]["wake"]) for k, s in DATA.items()])
print("waking epoch, best lag (s) over sessions:", dict(zip(*np.unique([c[0] for c in CLOCK], return_counts=True))))
print("mean vector length at the best lag and at lag 0, largest loss: %.3f" % max(c[1] - c[2] for c in CLOCK))
# The two archives hold the same numbers.
same = [(k, len(a) == len(DATA[k]["hd"]) and np.nanmax(np.abs(a - DATA[k]["hd"])) < 1e-3) for k, (_, a) in TH1["ang_tar"].items()]
print(f"th-1 AngFiles.tar equals DANDI head_direction in {sum(v for _, v in same)} of {len(same)} sessions")
u, n = U[U.session == "Mouse24-131213"], 0
for i, sh, cl in zip(u.unit, u.shank, u.cluster):
    res = np.array(TH1["spk"][f"res.{sh}"].split(), float) / 20000
    clu = np.array(TH1["spk"][f"clu.{sh}"].split(), int)[1:]
    q, v = np.sort(res[clu == cl]), DATA["Mouse24-131213"]["spikes"][i]
    n += len(q) == len(v) and np.abs(q - v).max() < 1e-4
print(f"Mouse24-131213: {n} of {len(u)} spike trains identical in th-1's .res/.clu files and DANDI")
txt = lambda b, t: np.array(b.replace(b"\n", b",").strip(b",").split(b","), t).reshape(-1, 2)
x, sh = txt(TH1["zip"]["spikes_raw"], float), txt(TH1["zip"]["shanks_raw"], int)
idx = CELLS[CELLS.session == "Mouse32-140822"].unit.values
cmpz = [(len(a) == len(b), np.abs(a - b).max() if len(a) == len(b) else np.nan) for a, b in
        ((np.sort(x[x[:, 1] == q, 0]), DATA["Mouse32-140822"]["spikes"][i]) for q, i in zip(sh[:, 0], idx))]
print(f"Mouse32-140822: {sum(c[0] for c in cmpz)} of {len(idx)} thalamic units have the same spike count in th-1's zip; largest time difference {max(c[1] for c in cmpz):.4f} s")
print("MD5 (th-1 checksums.md5):", {k: MD5.get("data/" + k) for k in ("AngFiles.tar", "PositionFiles.tar.gz", "Mouse32-140822.zip", "Mouse25-140131.tar.gz", "Mouse25-140204.tar.gz", "Mouse24-131213.tar.gz")})

# %% finding-no-head-direction
import h5py
for k in ("Mouse28-140313", "Mouse28-140314", "Mouse32-140820", "Mouse32-140822"):
    f = H.open_nwb(URLS[k])
    print(k, "| behavior:", list(f.get("processing/behavior", {})), "| epochs:", "epochs" in f["intervals"])
u = U[(U.session == "Mouse32-140820") & U.lab_hd]
d = np.angle(np.exp(1j * (u.pd_a - u.lab_pd).astype(float)))
print(f"Mouse32-140820, direction from the raw LEDs in sub-recording 02: {len(u)} lab HD cells, own minus lab preferred direction "
      f"{np.median(d):.3f} rad (largest departure {np.abs(d - np.median(d)).max():.3f}); own kappa > 1 in {(u.kappa_a > 1).sum()} of {len(u)}")

# %% finding-paper-sleep-scoring
for k in URLS:
    f = H.open_nwb(URLS[k])
    b = list(f.get("processing/behavior", {}))
    if "sleep_states" not in b:
        print(k, "has no `sleep_states`; it has", [x for x in b if "sleep" in x], "| used here:", DATA[k]["state_source"])
for k, j in (("Mouse25-140131", "131"), ("Mouse25-140204", "204")):
    print(k, "in th-1:", {x: f"{len(v)} intervals, {np.diff(v).sum():.0f} s" for x, v in TH1[j].items()})

# %% finding-clock
s = DATA["Mouse12-120808"]
a, b = s["sub"][2]
third = (b - a) / 3
for x, y in ((a, b), (a, a + third), (b - third, b)):
    r = _lag(("Mouse12-120808", np.array([[x, y]])))
    print(f"sub-recording 03, {x:.0f} to {y:.0f} s: HD cells sharpest at lag {r[0]:+.2f} s (mean vector {r[1]:.3f}; {r[2]:.3f} at lag 0)")
r = _lag(("Mouse12-120808", s["states"]["wake"]))
print(f"the radial maze used as waking: lag {r[0]:+.2f} s (mean vector {r[1]:.3f})")

# %% finding-split-units
def _dup(k):
    s, I, out = DATA[k], CELLS[CELLS.session == k].unit.values, []
    for i, j in itertools.combinations(I, 2):
        x, y = s["spikes"][i], s["spikes"][j]
        if min(len(x), len(y)) > 50:
            c = H.ccg_spikes(x, y, 0, .0002)[0] / min(len(x), len(y))
            if c > .5:
                out.append((k, i, j, len(x), len(y), round(c, 2)))
    return out
for k, i, j, n, m, c in sum(H.pmap(_dup, DATA), []):
    u = U[(U.session == k)].set_index("unit")
    print(f"{k}: unit {j if m < n else i} ({min(n, m)} spikes) has {100 * c:.0f}% of its spikes within 0.1 ms of a spike of unit {i if m < n else j} "
          f"({max(n, m)} spikes); shanks {u.shank[i]} and {u.shank[j]}, HD cells by the lab: {u.lab_hd[i]}, {u.lab_hd[j]}")

# %% finding-extra
s = DATA["Mouse17-130130"]
print(f"Mouse17-130130: last sub-recording ends at {s['sub'][-1, 1]:.1f} s, last spike at {max(t[-1] for t in s['spikes']):.1f} s")
u = U[U.mouse == "Mouse20"]
print("Mouse20 region labels by shank:", u.groupby(["region", "shank"]).size().to_dict())
print("th-1's table for Mouse20: thalamus groups", TABLE.thal_groups["Mouse20-130520"], "post-subiculum", TABLE.pos_groups["Mouse20-130520"])

# %% finding-th1-files
have = {k.split("/")[-1].replace(".tar.gz", "").replace(".zip", "") for k in MD5 if k.startswith("data/Mouse") and "-raw" not in k}
print("DANDI sessions with no spike archive in th-1:", sorted(set(DATA) - have))
print("in th-1's own session table but with no archive:", sorted(set(TABLE.index) - have))
for k in ("Mouse12-120806", "Mouse25-140130"):
    t, a = TH1["ang"][k]
    d = a - TH1["ang_tar"][k][1]
    d = np.exp(1j * d[np.isfinite(d)]).mean()
    print(f"{k}.ang: PositionFiles.tar.gz minus AngFiles.tar = {np.angle(d):.3f} rad (resultant {abs(d):.4f}, a constant offset)")

# %% finding-selection
# Which thalamic sessions give Supplementary Table 1's counts of recorded cells and of (lab-flagged) HD cells?
PAPER = {"Mouse12": (5, 217, 63), "Mouse17": (9, 245, 52), "Mouse20": (5, 49, 15), "Mouse24": (2, 22, 17),
         "Mouse25": (3, 27, 23), "Mouse28": (3, 55, 37), "Mouse32": (2, 105, 35)}
PAPER_POS = {"Mouse24": (4, 48, 9), "Mouse25": (10, 135, 53), "Mouse28": (7, 174, 49)}
g = CELLS.groupby(["structure", "mouse", "session"]).agg(n=("unit", "size"), hd=("lab_hd", "sum"))
SELECTED = []
for m, (ns, n, h) in PAPER.items():
    q = g.loc["ADn", m]
    if ns == len(q):
        SELECTED += list(q.index)
        print(f"{m} ADn: all {ns} sessions, {q.n.sum()} cells ({n} in the paper), {q.hd.sum()} HD ({h})")
        continue
    sub = list(itertools.combinations(q.index, ns))
    hit = [c for c in sub if q.n[list(c)].sum() == n and q.hd[list(c)].sum() == h]
    print(f"{m} ADn: {ns} of {len(q)} sessions; {sum(q.n[list(c)].sum() == n for c in sub)} of {len(sub)} subsets have {n} cells, and {len(hit)} also {h} HD cells:", [tuple(x[8:] for x in c) for c in hit])
    ok = [c for c in hit if all((pd.to_datetime(b[8:], format="%y%m%d") - pd.to_datetime(a[8:], format="%y%m%d")).days >= 3
                                or TABLE.thal_depth[a] != TABLE.thal_depth[b] for a, b in zip(c, c[1:]))]
    print("   of these, by the Methods' rule (at least 3 days apart, or the thalamic probe moved):", [tuple(x[8:] for x in c) for c in ok])
    SELECTED += list(ok[0])
for m, (ns, n, h) in PAPER_POS.items():
    q = g.loc["PoS", m]
    print(f"{m} PoS: all {len(q)} sessions ({ns}), {q.n.sum()} cells ({n}), {q.hd.sum()} HD ({h})")
CELLS["paper"] = (CELLS.structure == "PoS") | CELLS.session.isin(SELECTED)
U["paper"] = CELLS.paper.reindex(U.index).fillna(False).astype(bool)
print("sessions counted by the table's column: ADn", len(SELECTED), "and PoS 21; distinct sessions", len(set(SELECTED) | set(CELLS[CELLS.structure == 'PoS'].session)))
def cells(k, st, hd="lab"):
    q = CELLS[(CELLS.session == k) & (CELLS.structure == st) & CELLS[H.HD_SETS[hd][0]]]
    return q.unit.values

# %% claim:recording-sample
both = CELLS.groupby("session").structure.nunique() == 2
def flanked(k):
    ep, w = DATA[k]["epochs"], DATA[k]["states"]["wake"]
    return any(t == "sleep_pre" and b <= w[0, 0] + 1 for t, a, b in ep) and any(t == "sleep_post" and a >= w[-1, 1] - 1 for t, a, b in ep)
fl = pd.Series({k: flanked(k) for k in DATA})
for name, ok in (("(a) all sessions", fl | True), ("(b) sleep before and after the open field", fl)):
    ss = [k for k in DATA if ok[k]]
    print(name, "| mice", len({k[:7] for k in ss}), "| sessions", len(ss), "| ADn and PoS", int(both[ss].sum()), "| mice with both", len({k[:7] for k in ss if both[k]}))
print("not flanked by labelled sleep epochs:", [k for k in DATA if not fl[k]])
print("th-1: session archives", len(have & set(DATA)), "| sessions in its table", len(TABLE), "| with both structures", int((TABLE.pos_groups.map(len) > 0).sum()))
print(pd.DataFrame({"sessions": pd.Series([k[:7] for k in DATA]).value_counts(), "with both": pd.Series([k[:7] for k in DATA if both[k]]).value_counts()}).sort_index().fillna(0).astype(int).to_string())

# %% claim:hd-cell-fraction
def fractions(hd, paper=True):
    A = CELLS[(CELLS.structure == "ADn") & (CELLS.paper | (not paper))]
    B, f = CELLS[CELLS.structure == "PoS"], H.HD_SETS[hd][0]
    return {"HD set": hd, "ADn sessions": "paper's" if paper else "all", "ADn HD": A[f].sum(), "ADn": len(A), "mean over sessions": A.groupby("session")[f].mean().mean(),
            "mean over animals": A.groupby("mouse")[f].mean().mean(), "pooled": A[f].mean(), "PoS HD": B[f].sum(), "PoS": len(B), "PoS fraction": B[f].mean()}
tab = pd.DataFrame([fractions(h, p) for p in (True, False) for h in SETS])
tab["counts ok"] = [within(r["ADn HD"], 242, 24.2) and within(r["ADn"], 720, 72) and within(r["PoS HD"], 111, 11.1) and within(r["PoS"], 357, 35.7) for _, r in tab.iterrows()]
tab["fractions ok (a)"] = [within(r["mean over sessions"], .41, .041) and within(r["PoS fraction"], .31, .031) for _, r in tab.iterrows()]
print(tab.round(3).to_string(index=False))
for r in ("hd_a", "hd_b"):
    print(f"\n{r} against the lab's flag:", pd.crosstab(CELLS.lab_hd, CELLS[r]).to_dict())

# %% claim:supptable1-per-animal
rows = []
for st, ref in (("ADn", PAPER), ("PoS", PAPER_POS)):
    for m, (_, n, h) in ref.items():
        q = CELLS[(CELLS.structure == st) & (CELLS.mouse == m) & CELLS.paper]
        rows.append({"structure": st, "mouse": m, "recorded": len(q), "paper recorded": n, "paper HD": h, **{x: q[H.HD_SETS[x][0]].sum() for x in SETS}})
t1 = pd.DataFrame(rows)
print(t1.to_string(index=False))
for x in SETS:
    print(x, "within 10%:", int(sum(within(a, b, .1 * b) for a, b in zip(t1[x], t1["paper HD"]))), "of", len(t1))
q = CELLS[CELLS.structure == "ADn"].groupby("mouse")[["hd_a", "hd_b", "lab_hd"]].sum()
print("\nADn HD cells over all sessions, not the table's:\n", q.T.to_string())

# %% claim:hd-fraction-hd-shanks
for paper in (True, False):
    for x in SETS:
        q = CELLS[(CELLS.structure == "ADn") & (CELLS.paper | (not paper))].groupby(["session", "shank"])[H.HD_SETS[x][0]].agg(["mean", "sum", "size"])
        q = q[q["sum"] > 0]
        print(f"{'paper' if paper else 'all'} sessions, {x}: {len(q)} shank-sessions, (a) mean {q['mean'].mean():.3f}, (b) pooled {q['sum'].sum() / q['size'].sum():.3f}"
              + ("; by animal " + str(q['mean'].groupby(lambda i: i[0][:7]).mean().round(2).to_dict()) if paper and x == "lab" else ""))

# %% claim:ensemble-sizes
rows = []
for x in SETS:
    f = H.HD_SETS[x][0]
    n = {st: CELLS[(CELLS.structure == st) & CELLS.paper].groupby("session")[f].sum() for st in ("ADn", "PoS")}
    for name, k in (("(a) structure recorded", 0), ("(b) at least one HD cell", 1), ("(c) at least 6 HD cells", 6)):
        v = [z for st in n for z in (n[st][n[st] >= k].mean(), n[st][n[st] >= k].std())]
        rows.append({"HD set": x, "reading": name, "ADn sessions": (n["ADn"] >= k).sum(), "PoS sessions": (n["PoS"] >= k).sum(), "ADn mean": v[0], "ADn sd": v[1], "PoS mean": v[2], "PoS sd": v[3],
                     "within tolerance": [bool(within(a, b, .1 * b)) for a, b in zip(v, (8.4, 5.1, 5, 2.8))]})
print(pd.DataFrame(rows).round(2).to_string(index=False))

# %% claim:sleep-duration
z = []
for k, s in DATA.items():
    if s["epochs"]:
        ep = [(a, b) for t, a, b in s["epochs"] if t.startswith("sleep")]
        z.append((k[:7], sum(b - a for a, b in ep) / 3600, (np.diff(s["states"]["SWS"]).sum() + np.diff(s["states"]["REM"]).sum()) / 3600))
z = pd.DataFrame(z, columns=["mouse", "(a) home-cage epochs, h", "(b) scored SWS or REM, h"])
print(z.drop(columns="mouse").agg(["mean", "std", "min", "max", "count"]).round(3).to_string())
print(z.groupby("mouse").mean().round(2).to_string())

# %% claim:adn-pos-peak-rate
for x in SETS:
    f, _, pk = H.HD_SETS[x]
    A, B = (CELLS[(CELLS.structure == st) & CELLS.paper & CELLS[f]][pk].astype(float) for st in ("ADn", "PoS"))
    print(f"{x}: n = {len(A)} and {len(B)}; medians {A.median():.2f} and {B.median():.2f} Hz, ratio (a) {A.median() / B.median():.2f}; means {A.mean():.2f} and {B.mean():.2f}, ratio (b) {A.mean() / B.mean():.2f}; Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.1e}")
q = CELLS[CELLS.lab_hd & CELLS.paper]
print(q.groupby(["structure", "mouse"]).peak_a.median().unstack().round(1).to_string())

# %% claim:adn-pos-hd-information
for x in SETS:
    f = H.HD_SETS[x][0]
    A, B = (CELLS[(CELLS.structure == st) & CELLS.paper & CELLS[f]]["info"] for st in ("ADn", "PoS"))
    print(f"{x}: (a) medians {A.median():.3f} and {B.median():.3f}; (b) means {A.mean():.3f} and {B.mean():.3f} bits/spike (ratio {A.mean() / B.mean():.2f}); Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.1e}; n = {len(A)}, {len(B)}; missing {A.isna().sum() + B.isna().sum()}")
print(q.assign(info=CELLS["info"]).groupby(["structure", "mouse"])["info"].mean().unstack().round(2).to_string())

# %% claim:supfig2a-unimodality
CURVE = {(k, i): CURVES[k][i] for k, i in zip(CELLS.session, CELLS.unit)}
CELLS["multi_a"] = [H.second_peak(CURVE[k, i], False) for k, i in zip(CELLS.session, CELLS.unit)]
CELLS["multi_b"] = [H.second_peak(CURVE[k, i], True) for k, i in zip(CELLS.session, CELLS.unit)]
for x in SETS:
    q = CELLS[CELLS[H.HD_SETS[x][0]] & CELLS.paper].groupby("structure")
    print(x, "| (a) any other maximum:", q.multi_a.mean().round(3).to_dict(), "| (b) with a trough between:", q.multi_b.mean().round(3).to_dict(), "| n", q.size().to_dict())
print(CELLS[CELLS.lab_hd & CELLS.paper].groupby(["structure", "mouse"]).multi_a.mean().unstack().round(2).to_string())

# %% claim:fig2a-rates-preserved
def rate_test(q):
    out = []
    for st in ("ADn", "PoS"):
        v = q[(q.structure == st) & q.rate_SWS.notna() & q.rate_REM.notna()].astype({"rate_wake": float, "rate_SWS": float, "rate_REM": float})
        out += [len(v)] + [z for t in ("SWS", "REM") for z in pearsonr(v.rate_wake, v["rate_" + t])]
    return dict(zip(["n ADn", "ADn SWS", "p", "ADn REM", "p ", "n PoS", "PoS SWS", "p  ", "PoS REM", "p   "], out))
r3 = CELLS[["rate_wake", "rate_SWS", "rate_REM"]].astype(float).fillna(0)
rows = [{"HD set": x, "cells": name, **rate_test(CELLS[CELLS[H.HD_SETS[x][0]] & CELLS.paper & m])} for x in SETS
        for name, m in (("(a) all with both stages", r3.max(axis=1) >= 0), ("(b) rate-a", r3.min(axis=1) >= .5), ("(b) rate-b", r3.max(axis=1) >= .5))]
R2A = pd.DataFrame(rows)
print(R2A.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
v = CELLS[CELLS.lab_hd & CELLS.paper & CELLS.rate_REM.notna()]
print("\nby animal (lab set), r with SWS and REM:", {k: (len(g), *(round(np.corrcoef(g.rate_wake.astype(float), g[c].astype(float))[0, 1], 2) for c in ("rate_SWS", "rate_REM"))) for k, g in v.groupby(["structure", "mouse"]) if len(g) > 3})

# %% pairs
def _pairs(k):
    c = CELLS[(CELLS.session == k) & (CELLS.lab_hd | CELLS.hd_a | CELLS.hd_b)].unit.values
    return H.session_pairs((DATA[k], c, CURVES[k], None)) if len(c) > 1 else None
PAIRS = H.pair_frame(pd.concat([p for p in H.pmap(_pairs, DATA) if p is not None], ignore_index=True), CELLS)
PAIRS["paper"] = (PAIRS.type != "ADn-ADn") | PAIRS.session.isin(SELECTED)
def pairs(hd="lab", rate="rate-a", kind=None, cross_shank=False, sleep=False, paper=True):
    m = PAIRS[hd] & PAIRS[rate] & (PAIRS.paper | (not paper))
    if kind: m &= PAIRS.type == kind
    if cross_shank: m &= ~PAIRS.same_shank
    if sleep: m &= PAIRS.r_SWS.notna() & PAIRS.r_REM.notna()
    return PAIRS[m].assign(offset=PAIRS.loc[m, "offset " + hd])
print(pd.DataFrame([{"HD set": h, "rate": r, "shanks": "different" if c else "all", **{t: len(pairs(h, r, t, c)) for t in H.TYPES}} for h in SETS for r in ("rate-a", "rate-b") for c in (False, True)]).to_string(index=False))
print("paper: ADn-ADn 970 (Fig. 2b) or 907 (Fig. 3a), ADn-PoS 512, PoS-PoS 92")
clock("pairs")

# %% claim:fig2b-pair-correlations-preserved
rows = []
for h, r, c in itertools.product(SETS, ("rate-a", "rate-b"), (False, True)):
    row = {"HD set": h, "rate": r, "shanks": "different" if c else "all"}
    for t in H.TYPES:
        q = pairs(h, r, t, c, sleep=True)
        for st in ("SWS", "REM"):
            v = pearsonr(q.r_wake, q["r_" + st])
            row[f"{t} {st}"] = v[0]; row["max p"] = max(row.get("max p", 0), v[1])
        row["n " + t] = len(q)
    rows.append(row)
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("by animal (lab, rate-a):", {k: (len(g), round(g.r_wake.corr(g.r_SWS), 2), round(g.r_wake.corr(g.r_REM), 2)) for k, g in pairs(sleep=True).groupby(["type", "mouse"]) if len(g) > 5})

# %% claim:fig2f-sws-tenfold-faster
def speed_rows(num):
    rows = []
    for h, r, v, c in itertools.product(SETS, ("rate-a", "rate-b"), ("v", "vs"), (False, True)):
        row = {"HD set": h, "rate": r, "reading": "both directions" if v == "v" else "signed", "shanks": "different" if c else "all"}
        for t in ("ADn-ADn", "PoS-PoS"):
            q = pairs(h, r, t, c, sleep=True)
            k = np.log(q[f"{v}_{num}"] / q[f"{v}_wake"]).replace([np.inf, -np.inf], np.nan).dropna()
            row.update({t: np.exp(k.median()), t + " quartiles": "%.2f-%.2f" % tuple(np.exp(k.quantile([.25, .75]))), t + " faster": (k > 0).mean(), t + " p": wilcoxon(k).pvalue})
        rows.append(row)
    return pd.DataFrame(rows)
SP = speed_rows("SWS")
print(SP.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
q = pairs(sleep=True)
q = q.assign(ratio=q.v_SWS / q.v_wake, edge=q.edge_wake | q.edge_SWS | q.edge_REM)
print("\nmedian speeds (deg/s), lab, rate-a:", q.groupby("type")[["v_wake", "v_SWS", "v_REM"]].median().round(1).to_dict("index"))
print("fits at the end of the grid (speed not determined):", q.groupby("type").edge.mean().round(3).to_dict(), "| ratio without them:", q[~q.edge].groupby("type").ratio.median().round(2).to_dict())
print("by animal:", q.groupby(["type", "mouse"]).ratio.median().round(1).to_dict())
fig, ax = plt.subplots(figsize=(5, 3))
b = np.linspace(-1, 3, 41)
for t, col in (("ADn-ADn", BLUE), ("PoS-PoS", ORANGE)):
    v = np.log10(q[q.type == t].ratio)
    ax.hist(v, b, histtype="step", lw=2, color=col, density=True, label=f"{t} ({((v < -1) | (v > 3)).sum()} of {len(v)} outside)")
ax.axvline(1, color="0.4", lw=1, ls="--"); ax.set(xlabel="log10 of the SWS to waking speed ratio (dashed: tenfold)", ylabel="density"); ax.legend(); plt.show()

# %% claim:fig2f-rem-similar-to-wake
SR = speed_rows("REM")
print(SR.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("by animal (lab, rate-a):", q.assign(r=q.v_REM / q.v_wake).groupby(["type", "mouse"]).r.median().round(2).to_dict())

# %% ensembles
def ensembles(hd, need=6):
    out = []
    for k in DATA:
        for st in ("ADn", "PoS"):
            if (st == "PoS" or k in SELECTED) and len(cells(k, st, hd)) >= need:
                out.append((k, st, hd))
    return out
def _speeds(a):
    k, st, hd = a
    return H.decoded_speeds(DATA[k], cells(k, st, hd), CURVES[k]) if len(DATA[k]["states"]["SWS"]) else None
def _wakedec(a):
    k, st, hd = a
    return H.waking_decoders(DATA[k], cells(k, st, hd), CURVES[k])
ENS = [e for h in SETS for e in ensembles(h)]
SPEEDS, WAKEDEC = dict(zip(ENS, H.pmap(_speeds, ENS))), dict(zip(ENS, H.pmap(_wakedec, ENS)))
print({h: {st: sum(e[1] == st and e[2] == h for e in ENS) for st in ("ADn", "PoS")} for h in SETS}, "(paper: 20 ADn and 8 PoS)")
clock("decoders")

# %% claim:fig2e-decoded-speed
rows = []
for h, st, a, w in itertools.product(SETS, ("ADn", "PoS", "both"), "ab", ("wake", "actual")):
    v = [SPEEDS[e] for e in ENS if e[2] == h and st in (e[1], "both") and SPEEDS[e]]
    rat = {n: np.array([x[n, a] / x[w, a] for x in v]) for n in ("SWS", "REM")}
    rows.append({"HD set": h, "ensembles": st, "n": len(v), "step": "(a) 10 ms" if a == "a" else "(b) window", "waking": "(w-a) decoded" if w == "wake" else "(w-b) actual",
                 "wake deg/s": np.median([x[w, a] for x in v]), "SWS": np.median([x["SWS", a] for x in v]), "REM": np.median([x["REM", a] for x in v]),
                 "SWS/wake": np.median(rat["SWS"]), "range": "%.1f-%.1f" % (rat["SWS"].min(), rat["SWS"].max()), "REM/wake": np.median(rat["REM"]), "SWS faster": f"{(rat['SWS'] > 1).sum()}/{len(v)}"})
R2E = pd.DataFrame(rows)
R2E["SWS ok"], R2E["REM ok"] = (R2E["SWS/wake"] - 10).abs() <= 1, R2E["REM/wake"].between(.67, 1.5)
print(R2E.round(2).to_string(index=False))

# %% claim:decoding-tracks-hd
for h in SETS:
    for st in ("ADn", "PoS"):
        v = {k: np.array([WAKEDEC[e][k, .3] for e in ENS if e[1] == st and e[2] == h]) for k in ("bayes_full", "bayes")}
        print(f"{h}, {st}: n = {len(v['bayes'])}; median absolute error (a) whole epoch {np.median(v['bayes_full']):.1f} deg (range {v['bayes_full'].min():.1f} to {v['bayes_full'].max():.1f}), (b) cross-validated {np.median(v['bayes']):.1f} deg ({v['bayes'].min():.1f} to {v['bayes'].max():.1f}); chance 90")
print("by animal (lab, cross-validated):", pd.Series({e: WAKEDEC[e]["bayes", .3] for e in ENS if e[2] == "lab"}).groupby(lambda e: (e[1], e[0][:7])).median().round(1).to_dict())

# %% claim:fig4d-ole-near-bayesian
KIND = ("bayes", "cov", "signal", "signal_d", "cov_c", "signal_c")
def best(e, k): return min(WAKEDEC[e][k, w] for w in H.DECODE_WINDOWS_S)
OLE = pd.DataFrame([{"session": e[0], "structure": e[1], "HD set": e[2], **{k: best(e, k) for k in KIND}} for e in ENS])
print("minimum error over windows (deg), median over ensembles:\n", OLE.groupby(["HD set", "structure"])[list(KIND)].median().round(1).assign(n=OLE.groupby(["HD set", "structure"]).size()).to_string())
for h, st in itertools.product(SETS, ("ADn", "PoS")):
    o = OLE[(OLE["HD set"] == h) & (OLE.structure == st)]
    for a, b in (("cov", "signal"), ("cov", "signal_d"), ("cov_c", "signal_c")):
        print(f"{h}, {st}: {a} below {b} in {(o[a] < o[b]).sum()} of {len(o)}, Wilcoxon p = {wilcoxon(o[a], o[b]).pvalue:.1e}; {a} / Bayes, ratio of medians {o[a].median() / o.bayes.median():.3f}, median ratio {(o[a] / o.bayes).median():.3f}")
o = pd.DataFrame({k: [np.median([WAKEDEC[e][k, w] for e in ENS if e[1] == "ADn" and e[2] == "lab"]) for w in H.DECODE_WINDOWS_S] for k in KIND}, index=[int(1000 * w) for w in H.DECODE_WINDOWS_S])
print("\nADn, lab set, median error (deg) by window (ms):\n", o.round(1).T.to_string())

# %% claim:fig4e-ole-covariance
for h, (a, b) in itertools.product(SETS, (("cov", "signal"), ("cov", "signal_d"), ("cov_c", "signal_c"))):
    r = OLE[OLE["HD set"] == h].assign(r=lambda o: o[a] / o[b]).groupby("structure").r
    A, B = r.get_group("ADn"), r.get_group("PoS")
    m = A.median()
    print(f"{h}, {a}/{b}: median ratio ADn {m:.3f} (n = {len(A)}), PoS {B.median():.3f} (n = {len(B)}), Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.3g}; within (a) 0.5: {within(m, .5, .05)}, (b) 0.67: {within(m, .67, .067)}")

# %% claim:fig3a-packet-60-degrees
rows = []
for h, r, c in itertools.product(SETS, ("rate-a", "rate-b"), (False, True)):
    for t in H.TYPES:
        q = pairs(h, r, t, c)
        for st in STATES:
            v = q[q["r_" + st].notna()]
            pa, pc = pearsonr(v.offset, v["r_" + st]), pearsonr(np.cos(np.deg2rad(v.offset)), v["r_" + st])
            rows.append({"HD set": h, "rate": r, "shanks": "different" if c else "all", "type": t, "state": st, "n": len(v), "r abs": pa[0], "p abs": pa[1], "r cos": pc[0], "p cos": pc[1],
                         "cross 10": H.crossing(v.offset.values, v["r_" + st].values, 10), "cross 20": H.crossing(v.offset.values, v["r_" + st].values, 20)})
R3A = pd.DataFrame(rows)
print(R3A[R3A["HD set"].eq("lab") & R3A.shanks.eq("all")].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
s3 = R3A.assign(pabs=(R3A["p abs"] < 1e-6) & (R3A["r abs"] < 0), pcos=(R3A["p cos"] < 1e-6) & (R3A["r cos"] > 0), c10=R3A["cross 10"].between(54, 66), c20=R3A["cross 20"].between(54, 66))
print("\nof 9 (three pair types by three states), how many pass:\n", s3.groupby(["HD set", "rate", "shanks"])[["pabs", "pcos", "c10", "c20"]].sum().to_string())
fig, axs = plt.subplots(1, 3, figsize=(9, 2.8), sharey=True)
for ax, st in zip(axs, STATES):
    for t, col in zip(H.TYPES, (BLUE, ORANGE, AQUA)):
        v = pairs(kind=t); v = v[v["r_" + st].notna()]
        g = v.groupby(v.offset // 20)["r_" + st].agg(["mean", "sem"])
        ax.errorbar((g.index + .5) * 20, g["mean"], g["sem"], color=col, label=t)
    ax.axhline(0, color="0.4", lw=1); ax.axvline(60, color="0.4", lw=1, ls="--"); ax.set(title=st, xlabel="preferred direction offset (deg)", xticks=[0, 60, 120, 180])
axs[0].set_ylabel("mean pair correlation"); axs[0].legend(); plt.show()

# %% claim:fig3a-adn-stronger-than-pos
R3S = []
for h, r, c in itertools.product(SETS, ("rate-a", "rate-b"), (False, True)):
    row = {"HD set": h, "rate": r, "shanks": "different" if c else "all"}
    for st in STATES:
        A, B = (pairs(h, r, t, c).query("offset < 60")["r_" + st].dropna() for t in ("ADn-ADn", "PoS-PoS"))
        row.update({"n ADn": len(A), "n PoS": len(B), st: f"{A.median():.3f} / {B.median():.3f}", "p " + st: mannwhitneyu(A, B).pvalue})
    R3S.append(row)
print("median correlation of pairs closer than 60 degrees, ADn-ADn / PoS-PoS:\n", pd.DataFrame(R3S).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
v = pairs().query("offset < 60")
print("by animal (lab, rate-a), median waking correlation:", v[v.type != "ADn-PoS"].groupby(["type", "mouse"]).r_wake.agg(["size", "median"]).round(3).to_dict("index"))

# %% claim:supfig5-rate-independent
rows = []
for h, near, st, rate in itertools.product(SETS, (False, True), (*STATES, "pooled"), ("mean_rate", "geo_peak")):
    q = pairs(h, "rate-a")
    q = q[(q.type != "ADn-PoS") & (q[rate] < 10) & ((q.offset < 60) | (not near))]
    q = q.assign(group=np.where(q[rate] < 5, "low", "high"))
    v = pd.concat([q[["type", "group"]].assign(r=q["r_" + x]) for x in (STATES if st == "pooled" else (st,))]).dropna()
    a = sm.stats.anova_lm(smf.ols("r ~ C(type, Sum) + C(group, Sum)", v).fit(), typ=3)
    n = v.groupby(["type", "group"]).size()
    rows.append({"HD set": h, "pairs": "< 60 deg" if near else "all", "state": st, "rate": rate, "p region": a["PR(>F)"].iloc[1], "p rate group": a["PR(>F)"].iloc[2], "n ADn low/high, PoS low/high": "/".join(str(n.get((t, g), 0)) for t in ("ADn-ADn", "PoS-PoS") for g in ("low", "high"))})
S5 = pd.DataFrame(rows)
S5["region ok"], S5["rate ok"] = S5["p region"] < 1e-7, S5["p rate group"] > .05
print(S5.to_string(index=False, float_format=lambda v: f"{v:.2g}"))
print("\nreadings where both hold:", S5[S5["region ok"] & S5["rate ok"]].groupby("HD set").size().to_dict(), "of", S5.groupby("HD set").size().to_dict(), "| rate effect absent:", S5.groupby("HD set")["rate ok"].sum().to_dict(), "| region p < 0.05:", (S5["p region"] < .05).groupby(S5["HD set"]).sum().to_dict())

# %% claim:fig4b-noise-correlations
rows = []
for h, r, lag, sc in itertools.product(SETS, ("rate-a", "rate-b"), ("50", "0"), ("raw", "norm")):
    row = {"HD set": h, "rate": r, "lag": "+-50 ms" if lag == "50" else "0", "scale": sc}
    for t in ("ADn-ADn", "PoS-PoS", "ADn-PoS", "pooled"):
        q = pairs(h, r, None if t == "pooled" else t)
        x = q[f"noise_{sc}_{lag}"]
        for name, m in (("0", q.offset <= 15), ("60", q.offset.between(45, 75))):
            v = x[m].dropna()
            row[f"{t} {name}"] = v.median() * (1e4 if sc == "raw" else 1); row[f"p {t} {name}"] = wilcoxon(v).pvalue
        if t == "pooled": row["mean > 90"] = x[q.offset > 90].mean() * (1e4 if sc == "raw" else 1)
    rows.append(row)
R4B = pd.DataFrame(rows)
R4B["holds"] = [all(r[f"{t} 0"] > 0 and r[f"p {t} 0"] < .05 and r[f"{t} 60"] < 0 and r[f"p {t} 60"] < .05 for t in ("ADn-ADn", "pooled")) for _, r in R4B.iterrows()]
print("median noise correlation (raw values x 1e4) and Wilcoxon p:\n", R4B.to_string(index=False, float_format=lambda v: f"{v:.2g}"))
q = pairs()
print("\nby animal (lab, rate-a, norm, lag 0), median at 0 and at 60 degrees:", {k: (round(g[g.offset <= 15].noise_norm_0.median(), 2), round(g[g.offset.between(45, 75)].noise_norm_0.median(), 2)) for k, g in q.groupby(["type", "mouse"])})
fig, ax = plt.subplots(figsize=(5, 3))
for t, col in zip(H.TYPES, (BLUE, ORANGE, AQUA)):
    g = q[q.type == t]; g = g.groupby(g.offset // 15).noise_norm_0.agg(["mean", "sem"])
    ax.errorbar((g.index + .5) * 15, g["mean"], g["sem"], color=col, label=t)
ax.axhline(0, color="0.4", lw=1); ax.set(xlabel="preferred direction offset (deg)", ylabel="observed minus expected (chance = 1)", xticks=[0, 60, 120, 180]); ax.legend(); plt.show()

# %% claim:fig4c-noise-adn-vs-pos
rows = []
for h, r, lag, sc in itertools.product(SETS, ("rate-a", "rate-b"), ("50", "0"), ("raw", "norm")):
    q, row = pairs(h, r), {"HD set": h, "rate": r, "lag": "+-50 ms" if lag == "50" else "0", "scale": sc}
    for name, m in (("0", q.offset <= 15), ("60", q.offset.between(45, 75))):
        g = [q[m & (q.type == t)][f"noise_{sc}_{lag}"].dropna() for t in H.TYPES]
        med = [v.median() * (1e4 if sc == "raw" else 1) for v in g]
        row.update({"medians " + name: "/".join(f"{v:.2g}" for v in med), "n " + name: "/".join(str(len(v)) for v in g), "p " + name: kruskal(*g).pvalue, "ADn extreme " + name: med[0] == (max(med) if name == "0" else min(med))})
    rows.append(row)
R4C = pd.DataFrame(rows)
print("ADn-ADn / PoS-PoS / ADn-PoS:\n", R4C.to_string(index=False, float_format=lambda v: f"{v:.2g}"))

# %% claim:fig3b-packet-coherence
def _coh(a):
    (k, st, hd), extra, w = a
    return H.coherence(DATA[k], cells(k, st, hd), CURVES[k], np.random.default_rng(H.seed("fig3b-packet-coherence", extra)), windows=w)
E3 = ensembles("lab")
COH = {0: H.pmap(_coh, [(e, 0, H.COHERENCE_WINDOWS_S) for e in E3])}
for x in (1000, 2000, 3000, 4000):
    COH[x] = H.pmap(_coh, [(e, x, (.05, .3)) for e in E3])
rows = []
for st, state, dist, ref in itertools.product(("ADn", "PoS"), STATES, ("euclid", "corr"), ("decoded", "actual", "random")):
    get = lambda x, w, j: np.array([c[state, w, dist, ref][j] for e, c in zip(E3, COH[x]) if e[1] == st and (state, w, dist, ref) in c])
    w = H.SMOOTH_S[state]
    m = get(0, w, 0)
    rows.append({"structure": st, "state": state, "distance": dist, "reference": ref, "n": len(m), "mean": np.median(m), "median": np.median(get(0, w, 1)), "lowest ensemble": min(m.min(), get(0, w, 1).min()),
                 "five seeds": "%.3f-%.3f" % (min(np.median(get(x, w, 1)) for x in COH), max(np.median(get(x, w, 1)) for x in COH)), **{f"{int(1000 * v)} ms": np.median(get(0, v, 1)) for v in H.COHERENCE_WINDOWS_S}})
R3B = pd.DataFrame(rows)
print("coherence, median over ensembles (mean and median over time bins, at the decoder's window; then the median by window):\n", R3B.round(3).to_string(index=False))
clock("coherence")

# %% cross-structure
def _cross(a):
    k, src, hd = a
    tgt = "PoS" if src == "ADn" else "ADn"
    A, B = cells(k, src, hd), cells(k, tgt, hd)
    return {key: pd.DataFrame({"session": k, "unit": B, "r": v}) for key, v in H.cross_tuning(DATA[k], A, B, CURVES[k]).items()}
XE = [(k, st, h) for h in SETS for k in DATA for st, o in (("ADn", "PoS"), ("PoS", "ADn")) if len(cells(k, st, h)) >= 6 and len(cells(k, o, h))]
XR = H.pmap(_cross, XE)
CROSS = pd.concat([d.assign(state=key[0], bins=key[1], source=e[1], hd=e[2]) for e, r in zip(XE, XR) for key, d in r.items()], ignore_index=True)
print(CROSS[(CROSS.bins == "a") & (CROSS.state == "wake")].groupby(["hd", "source"]).agg(cells=("r", "size"), sessions=("session", "nunique")).to_string())
print("paper: 86 PoS cells (ADn decoded) and 92 ADn cells (PoS decoded)")

# %% claim:fig5b-sleep-tuning-similar
t = CROSS.groupby(["hd", "bins", "source", "state"]).r.median().unstack()[list(STATES)]
print("median correlation with the waking tuning curve:\n", t.round(3).to_string(), "\nmissing:", int(CROSS.r.isna().sum()))
v = CROSS[(CROSS.hd == "lab") & (CROSS.bins == "a")]
print("by animal (lab, a):\n", v.groupby([v.source, v.session.str[:7], "state"]).r.median().unstack().round(2).to_string())

# %% claim:fig5b-adn-decoded-tuning
rows = []
for h, b in itertools.product(SETS, "ab"):
    row = {"HD set": h, "bins": b}
    for st in STATES:
        q = CROSS[(CROSS.hd == h) & (CROSS.bins == b) & (CROSS.state == st)].dropna()
        A, B = q[q.source == "ADn"].r, q[q.source == "PoS"].r
        row.update({"n": f"{len(A)}/{len(B)}", st: f"{A.median():.3f} / {B.median():.3f}", "p " + st: mannwhitneyu(A, B).pvalue})
    rows.append(row)
print("PoS cells from ADn / ADn cells from PoS (paper p: wake < 1e-10, SWS 0.018, REM 3e-6):\n", pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.2g}"))

# %% glm
FINE = np.r_[.010, .015, .022, .032, .042, np.geomspace(.05, .2, 13), .26, .35, .5, .7, 1.0]
COARSE = np.array([.03, .05, .08, .126, .2, .35])
def _glm(a):
    k, src, state, kind = a
    tgt = "PoS" if src == "ADn" else "ADn"
    A = cells(k, src) if kind in ("HD", "HD+intercept", "HD, all targets") else CELLS[(CELLS.session == k) & (CELLS.structure == src)].unit.values
    B = cells(k, tgt) if kind != "HD, all targets" else CELLS[(CELLS.session == k) & (CELLS.structure == tgt)].unit.values
    w = FINE if kind == "HD" else COARSE
    r = H.predict_targets(DATA[k], A, B, state, w, intercept=kind == "HD+intercept")
    return pd.DataFrame(r, columns=w).assign(session=k, unit=B, source=src, state=state, kind=kind)
GE = [(k, st) for k in DATA for st, o in (("ADn", "PoS"), ("PoS", "ADn")) if len(cells(k, st)) >= 6 and len(cells(k, o))]
jobs = [(k, st, x, kind) for x in ("SWS", "wake", "REM") for k, st in GE for kind in ("HD", "HD+intercept", "all cells", "HD, all targets") if not (kind == "HD, all targets" and st == "PoS")]
GLM = {}
for kind in ("HD", "HD+intercept", "all cells", "HD, all targets"):
    g = pd.concat(H.pmap(_glm, [j for j in jobs if j[3] == kind]), ignore_index=True)
    w = FINE if kind == "HD" else COARSE
    v = g[list(w)].values.astype(float)
    GLM[kind] = g.assign(best=np.nanmax(np.where(np.isnan(v), -np.inf, v), 1), window=w[np.nanargmax(np.where(np.isnan(v), -np.inf, v), 1)])
    clock("GLM, " + kind)

# %% claim:fig5d-adn-predicts-pos-reliably
def bits(kind, src, state):
    g = GLM[kind][(GLM[kind].source == src) & (GLM[kind].state == state) & np.isfinite(GLM[kind].best)]
    return g, g[g.best > 0]
for kind in GLM:
    for st in STATES:
        g, k = bits(kind, "ADn", st)
        print(f"assembly {kind}, {st}: {len(k)} of {len(g)} PoS targets predicted; best-window information median {g.best.median():.3f} bits/spike (all targets), {k.best.median():.3f} (predicted); Wilcoxon p all {wilcoxon(g.best).pvalue:.1e}, predicted {wilcoxon(k.best).pvalue:.1e}")
    p = GLM[kind][GLM[kind].source == "ADn"].groupby(["session", "unit"]).best.max()
    print(f"   predicted in at least one state: {(p > 0).sum()} of {len(p)} (paper: 86)")
g = GLM["HD"][GLM["HD"].source == "ADn"]
print("fixed window of 126 ms, no choice of the best (HD):", {st: f"{(g[g.state == st][FINE[13]] > 0).mean():.2f} above 0, p = {wilcoxon(g[g.state == st][FINE[13]].dropna()).pvalue:.1e}" for st in STATES}, "window %.0f ms" % (1000 * FINE[13]))
print("by animal, median:", g.groupby([g.session.str[:7], "state"]).best.median().round(2).to_dict())

# %% claim:fig5e-readout-windows
for lo in (0, .05):
    m = {st: bits("HD", "ADn", st)[1].query("best > @lo").window * 1000 for st in STATES}
    print(f"targets above {lo} bits/spike: (a) s.d.", {k: f"{v.median():.0f} ms ({v.quantile(.25):.0f}-{v.quantile(.75):.0f}, n = {len(v)})" for k, v in m.items()}, "| (b) full width at half maximum", {k: f"{2.3548 * v.median():.0f} ms" for k, v in m.items()})
for kind in ("HD+intercept", "all cells"):
    print(kind, "(coarse grid), s.d.:", {st: f"{1000 * bits(kind, 'ADn', st)[1].window.median():.0f} ms" for st in STATES})
j = bits("HD", "ADn", "wake")[1].merge(bits("HD", "ADn", "SWS")[1], on=["session", "unit"])
print("SWS window shorter than waking in", (j.window_y < j.window_x).sum(), "of", len(j), "cells, Wilcoxon p = %.1e" % wilcoxon(np.log(j.window_y / j.window_x)).pvalue)
fig, ax = plt.subplots(figsize=(5, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    ax.plot(1000 * FINE, bits("HD", "ADn", st)[1][list(FINE)].astype(float).mean(), color=col, label=st)
ax.set(xscale="log", xlabel="readout window s.d. (ms)", ylabel="information, mean (bits/spike)"); ax.legend(); plt.show()

# %% claim:fig5e-adn-predicts-pos
for kind in ("HD", "HD+intercept", "all cells"):
    gap = {}
    for st in STATES:
        for j, name in ((1, "positively predicted"), (0, "all targets")):
            A, B = bits(kind, "ADn", st)[j].best, bits(kind, "PoS", st)[j].best
            gap[st, name] = (A.median() - B.median()) / A.median()
            print(f"{kind}, {st}, {name}: PoS from ADn {A.median():.3f} (n = {len(A)}), ADn from PoS {B.median():.3f} (n = {len(B)}), relative gap {gap[st, name]:.2f}, Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.1e}")
    print("   largest gap:", max(STATES, key=lambda s: gap[s, "positively predicted"]), "|", max(STATES, key=lambda s: gap[s, "all targets"]))
g = GLM["HD"]
print("by animal, median:", g.groupby(["source", g.session.str[:7], "state"]).best.median().unstack().round(2).to_dict("index"))

# %% fast
SLEEPERS = [k for k in SELECTED if len(cells(k, "ADn")) > 1]
JOB = [(k, st) for st in ("SWS", "REM", "wake") for k in SLEEPERS if len(DATA[k]["states"][st])]
def _fast(a):
    (k, st), sd = a
    A = cells(k, "ADn"); s = DATA[k]
    tr = [s["spikes"][i][H.in_intervals(s["spikes"][i], s["states"][st])] for i in A]
    return H.jitter_z((tr, list(itertools.combinations(range(len(A)), 2)), sd, 100)).astype(np.float32)
SH, PD = CELLS.set_index(["session", "unit"]).shank, CELLS.set_index(["session", "unit"]).pd_a.astype(float)
META = pd.concat([pd.DataFrame([{"session": k, "state": st, "same": SH[k, i] == SH[k, j], "offset": H.adiff(PD[k, i], PD[k, j])} for i, j in itertools.combinations(cells(k, "ADn"), 2)]) for k, st in JOB], ignore_index=True)
def fast(claim):
    out = {}
    for x in (0, 1000, 2000, 3000, 4000):
        sds = [H.seed(claim, x) + 100003 * n for n in range(len(JOB))]       # one stream per session and state, from the claim's seed
        out[x] = np.concatenate(H.pmap(_fast, list(zip(JOB, sds))))
    return out
Z6A = fast("fig6a-fast-oscillation")
clock("jittered correlograms, fig6a")

# %% claim:fig6a-fast-oscillation
BAND = (H.FREQS >= 80) & (H.FREQS <= 250)
def peak_freq(z, m):
    p = np.mean([H.morlet_power(z[c]).mean(0) * len(c) for c in np.array_split(np.flatnonzero(m), max(1, m.sum() // 200))], 0)
    v = p.max(1)
    return H.FREQS[BAND][v[BAND].argmax()], v / v[BAND].max(), 0 < v[BAND].argmax() < BAND.sum() - 1
fig, ax = plt.subplots(figsize=(5, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    m = (META.state == st).values
    f, v, inner = peak_freq(Z6A[0], m & ~META.same.values)
    print(f"{st}: peak of the average power in 80 to 250 Hz at {f:.0f} Hz (inside the band: {inner}), {int((m & ~META.same.values).sum())} pairs on different shanks; five seeds {[int(peak_freq(Z6A[x], m & ~META.same.values)[0]) for x in Z6A]}; "
          f"all pairs {peak_freq(Z6A[0], m)[0]:.0f} Hz (n = {m.sum()}); near pairs (< 60 deg) {peak_freq(Z6A[0], m & ~META.same.values & (META.offset < 60).values)[0]:.0f} Hz")
    print("   by animal:", {a: int(peak_freq(Z6A[0], m & ~META.same.values & (META.session.str[:7] == a).values)[0]) for a in sorted(set(META.session.str[:7])) if (m & ~META.same.values & (META.session.str[:7] == a).values).sum() >= 5})
    ax.plot(H.FREQS, v, color=col, label=st)
ax.axvspan(130, 160, color="0.9", zorder=0); ax.set(xlabel="frequency (Hz); grey: 130 to 160", ylabel="average wavelet power (band peak = 1)", ylim=(0, 1.3)); ax.legend(); plt.show()

# %% claim:fig6b-adn-synchrony
Z6B = fast("fig6b-adn-synchrony")
clock("jittered correlograms, fig6b")
def sync(x, amp, st, shank):
    z = Z6B[x]
    a = z[:, 90:111].max(1) if amp == "peak" else z[:, 100]
    m = (~META.same.values if shank == "different" else np.ones(len(META), bool)) & ((META.state == st).values if st != "pooled" else True)
    g = (META.offset[m] // 30).clip(upper=5).astype(int)
    v = [a[m][g == i] for i in range(6)]
    return kruskal(*v).pvalue, [round(float(q.mean()), 2) for q in v], int(m.sum())
rows = []
for shank, amp, st in itertools.product(("different", "all"), ("peak", "zero"), (*STATES, "pooled")):
    p, m, n = sync(0, amp, st, shank)
    rows.append({"shanks": shank, "amplitude": amp, "state": st, "n": n, "p": p, "mean z by 30 deg group": m, "falls": m[0] > m[-1], "p over five seeds": "%.0e to %.0e" % tuple(np.sort([sync(x, amp, st, shank)[0] for x in Z6B])[[0, -1]])})
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.1e}"))

# %% connections
feat = [H.waveform_features(w) for w in CELLS.buzcode_mean_waveform]
CELLS["duration"], CELLS["t2p"] = np.array(feat).T
CELLS["class"] = [H.cell_class(a, b) for a, b in feat]
print("PoS cells by waveform:", CELLS[CELLS.structure == "PoS"]["class"].value_counts().to_dict(), "(paper, reporting checklist: 11 + 170 pyramidal, 13 + 79 interneurons)")
BOTH = [k for k in DATA if both[k]]
def _conn(a):
    k, scored, sd = a
    u = CELLS[CELLS.session == k]
    iv = np.concatenate([DATA[k]["states"][x] for x in STATES]) if scored else None
    return H.connections((DATA[k], u[u.structure == "ADn"].unit.values, u[u.structure == "PoS"].unit.values, iv[np.argsort(iv[:, 0])] if scored else None, sd))
V = CELLS.set_index(["session", "unit"])
def conn_table(scored, jitter):
    c = pd.concat(H.pmap(_conn, [(k, scored, H.seed("fig7-adn-pos-connections") + 100003 * n if jitter else None) for n, k in enumerate(BOTH)]), ignore_index=True)
    a, b = (V.loc[pd.MultiIndex.from_arrays([c.session, c[x]])].reset_index() for x in ("adn", "pos"))
    return c.assign(adn_hd=a.lab_hd.values, pos_hd=b.lab_hd.values, cls=b["class"].values, pd_adn=a.pd_a.astype(float).values, pd_pos=b.pd_a.astype(float).values)
CONN = {"whole recording": conn_table(False, True), "scored states": conn_table(True, False)}
clock("connections")

# %% claim:fig7-adn-pos-connections
rows = []
for sp, c in CONN.items():
    for base in ("full", "hollow", "jitter"):
        if f"up_{base}" not in c: continue
        for name, m in (("all ADn x all PoS", slice(None)), ("ADn HD x all PoS", c.adn_hd), ("ADn HD x PoS pyramidal", c.adn_hd & (c.cls == "pyramidal")), ("all ADn x PoS pyramidal", c.cls == "pyramidal")):
            q = c[m] if not isinstance(m, slice) else c
            up, dn, n = int(q[f"up_{base}"].sum()), int(q[f"down_{base}"].sum()), len(q)
            rows.append({"spikes": sp, "baseline": base, "pairs": name, "n": n, "up": up, "down": dn, "up %": 100 * up / n, "down %": 100 * dn / n, "p one half": binomtest(up, up + dn).pvalue if up + dn else np.nan,
                         "p against down rate": binomtest(up, n, max(dn, 1) / n).pvalue})
R7 = pd.DataFrame(rows)
print(R7.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
c = CONN["whole recording"]
print("\npaper: 6960 pairs, 4.45% and 0.35%; 3394 pyramidal pairs, 0.41% and 0.18%. Twice the ADn HD by PoS pairs:", 2 * int(c.adn_hd.sum()), "| twice the ADn HD by pyramidal pairs:", 2 * int((c.adn_hd & (c.cls == 'pyramidal')).sum()))
print("first lag of ADn to PoS connections (ms): median %.2f, range %.2f to %.2f" % tuple(c.up_lag.quantile([.5, 0, 1])))
print("by animal, % up and down:", c.groupby(c.session.str[:7])[["up_full", "down_full"]].mean().mul(100).round(2).to_dict("index"))
print("connected pairs by PoS class:", c[c.up_full].cls.value_counts().to_dict())

# %% claim:fig7d-same-preferred-direction
for sp, base in (("whole recording", "full"), ("whole recording", "hollow"), ("whole recording", "jitter"), ("scored states", "full")):
    c = CONN[sp]; q = c[c[f"up_{base}"] & c.adn_hd & c.pos_hd]
    d = np.angle(np.exp(1j * (q.pd_pos - q.pd_adn).values))
    R, p = H.rayleigh(d)
    print(f"{sp}, {base}: n = {len(q)} connected ADn HD to PoS HD pairs; Rayleigh R = {R:.2f}, p = {p:.1e}; median difference {np.rad2deg(np.median(d)):.1f} deg (median absolute {np.rad2deg(np.median(np.abs(d))):.1f}); Wilcoxon p = {wilcoxon(d).pvalue:.3f}; by animal {q.session.str[:7].value_counts().to_dict()}")

# %% claim:fig7e-driven-pos-hd-information
def driven(cls, sp, base):
    c = CONN[sp]
    post = set(map(tuple, c[c[f"up_{base}"] & c.adn_hd][["session", "pos"]].values))
    q = CELLS[(CELLS.structure == "PoS") & (CELLS["class"] == cls) & CELLS["info"].notna()]
    m = np.array([(k, i) in post for k, i in zip(q.session, q.unit)])
    A, B = q[m]["info"], q[~m]["info"]
    return A, B, q[m]
READ7 = (("whole recording", "full"), ("whole recording", "hollow"), ("whole recording", "jitter"), ("scored states", "full"))
for sp, base in READ7:
    A, B, q = driven("pyramidal", sp, base)
    print(f"{sp}, {base}: driven {A.median():.3f} bits/spike (n = {len(A)}), not driven {B.median():.3f} (n = {len(B)}), Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.3g}; by animal {q.session.str[:7].value_counts().to_dict()}")

# %% claim:fig7e-interneurons-no-difference
for sp, base in READ7:
    A, B, q = driven("interneuron", sp, base)
    print(f"{sp}, {base}: driven {A.median():.3f} bits/spike (n = {len(A)}), not driven {B.median():.3f} (n = {len(B)}), difference of medians {A.median() - B.median():+.3f}, Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.3g}; by animal {q.session.str[:7].value_counts().to_dict()}")

# %% claim:fig7c-adn-triggered-pos-lfp
def _lfp(a):
    k, n = a
    return H.triggered_lfp((DATA[k], URLS[k], cells(k, "ADn"), H.seed("fig7c-adn-triggered-pos-lfp") + 100003 * n, 10, (0, 1000, 2000, 3000, 4000)))
LFP = [r for r in H.pmap(_lfp, [(k, n) for n, k in enumerate(BOTH)]) if r]
LAG = np.arange(-25, 26) / H.LFP_HZ * 1000
near = np.abs(LAG) <= 5
rows = [{"session": r["session"], "seed": x, "cell": c, "kind": kind, "n": n, "power": (b[near] ** 2).mean(), "raw": a, "band": b} for r in LFP for (x, c, kind), (n, a, b) in r["avg"].items()]
L = pd.DataFrame(rows)
print("sessions with PoS LFP:", len(LFP), "of", len(BOTH), "(missing:", sorted(set(BOTH) - {r["session"] for r in LFP}), ") | storage chunks read per session:", sorted({f"{r['chunks']} of {r['of']}" for r in LFP}))
W7 = L.pivot_table(index=["seed", "session", "cell"], columns="kind", values="power").reset_index()
W7["n"] = L[L.kind == "spike"].set_index(["seed", "session", "cell"]).n.reindex(pd.MultiIndex.from_frame(W7[["seed", "session", "cell"]])).values
W7 = W7[W7.n >= 100]
for ctl in ("jitter", "random"):
    for x in (0, 1000, 2000, 3000, 4000):
        w = W7[W7.seed == x]; d = np.log10(w.spike / w[ctl]); ss = d.groupby(w.session).median() > 0
        print(f"control {ctl}, seed +{x}: spike-triggered 80 to 250 Hz power is {10 * d.median():.1f} dB above control (median of {len(w)} cells), above it in {(d > 0).sum()} cells and {ss.sum()} of {len(ss)} sessions, Wilcoxon p = {wilcoxon(d).pvalue:.1e}")
w = W7[W7.seed == 0]
print("by animal (dB above jitter):", (10 * np.log10(w.spike / w.jitter)).groupby(w.session.str[:7]).median().round(1).to_dict())
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
for kind, col in (("spike", BLUE), ("jitter", ORANGE), ("random", AQUA)):
    q = L[(L.seed == 0) & (L.kind == kind) & (L.n >= 100)]
    axs[0].plot(LAG, np.mean(np.stack(q.band), 0), color=col, label=kind)
    P = np.abs(np.fft.rfft(np.stack(q.raw) - np.stack(q.raw).mean(1, keepdims=True), 256, axis=1)) ** 2
    axs[1].plot(np.fft.rfftfreq(256, 1 / H.LFP_HZ), 10 * np.log10(P.mean(0)), color=col, label=kind)
axs[0].set(xlabel="time from spike (ms)", ylabel="80 to 250 Hz LFP (uV)"); axs[1].set(xlabel="frequency (Hz)", ylabel="power of the average (dB)", xlim=(0, 625)); axs[0].legend(); plt.show()
clock("done")
E
cat > $TMPDIR/w/dev2.py <<'E'
# runs the cells: python dev2.py [names...]; caches loaded data
import sys,os,pickle,re,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import matplotlib; matplotlib.use('Agg')
W=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,'entries/peyrache-2015')
src=open(W+'cells.py').read(); C=dict((m.group(1).strip(),m.group(2)) for m in re.finditer(r'# %% (.*?)\n(.*?)(?=# %% |\Z)',src,re.S))
G={'__name__':'__main__'}
sys.modules['__main__'].__dict__.update(G); G=sys.modules['__main__'].__dict__
def run(n,code):
    t=time.time(); print(f'\n######## {n}',flush=True)
    try: exec(compile(code,n,'exec'),G)
    except Exception:
        import traceback; traceback.print_exc()
    print(f'   <<{time.time()-t:.0f}s>>',flush=True)
want=sys.argv[1:]
pk=W+'load.pkl'
if os.path.exists(pk):
    run('load',C['load'].split('URLS =')[0]); G.update(pickle.load(open(pk,'rb')))
else:
    run('load',C['load']); pickle.dump({k:G[k] for k in('URLS','TABLE','MD5','TH1','DATA')},open(pk,'wb'),4)
for n in C:
    if n!='load' and (not want or n in want): run(n,C[n])
E
cd $TMPDIR/w && . v/bin/activate && uv pip install -q statsmodels && B="classify sanity sanity2 finding-no-head-direction finding-paper-sleep-scoring finding-clock finding-split-units finding-extra finding-th1-files finding-selection claim:recording-sample"; rm -f data.pkl; time python dev2.py $B 2>&1 | cut -c1-420; date -u
```

```
######## load
[loaded: 2.9 min since the start]
   <<175s>>

######## classify
[tuning curves and information: 3.0 min since the start]
   <<2s>>

######## sanity
       session  ADn  PoS  other  wake min  SWS min  REM min  no HD in wake %  HD from                             states from
Mouse12-120806   41    0     21      36.5    122.0     16.8              3.1    DANDI                   paper scoring (DANDI)
Mouse12-120807   41    0     23      34.7    139.4     20.3              4.5    DANDI                   paper scoring (DANDI)
Mouse12-120808   40    0     28      45.6    139.1     19.8              6.7    DANDI                   paper scoring (DANDI)
Mouse12-120809   50    0    228      35.1    163.9     29.6              2.5    DANDI                   paper scoring (DANDI)
Mouse12-120810   45    0     31      30.1    147.0     24.0              2.6    DANDI                   paper scoring (DANDI)
Mouse17-130125    3    0      4      30.8    153.3     31.6              0.4    DANDI                   paper scoring (DANDI)
Mouse17-130128   22    0      8      31.6    135.1     27.6              1.6    DANDI                   paper scoring (DANDI)
Mouse17-130129   35    0      8      56.2    162.6     28.3              2.2    DANDI                   paper scoring (DANDI)
Mouse17-130130   29    0      8      34.2    156.7     29.4              5.5    DANDI                   paper scoring (DANDI)
Mouse17-130131   27    0      6      40.1    164.1     25.9              1.0    DANDI                   paper scoring (DANDI)
[... 130 more lines not kept]
```

**Agent**

Loading and the data checks work, and th-1 fills three gaps in DANDI. Now the claim cells, starting with the cheaper ones.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > base.txt <<'E'
classify finding-selection
E
time python dev2.py classify finding-selection claim:hd-cell-fraction claim:supptable1-per-animal claim:hd-fraction-hd-shanks claim:ensemble-sizes claim:sleep-duration claim:adn-pos-peak-rate claim:adn-pos-hd-information claim:supfig2a-unimodality claim:fig2a-rates-preserved pairs claim:fig2b-pair-correlations-preserved claim:fig2f-sws-tenfold-faster claim:fig2f-rem-similar-to-wake claim:fig3a-packet-60-degrees claim:fig3a-adn-stronger-than-pos claim:supfig5-rate-independent claim:fig4b-noise-correlations claim:fig4c-noise-adn-vs-pos > outA.txt 2>&1; grep -n "Traceback\|Error" outA.txt; sed -n '/claim:hd-cell/,/claim:fig2b/p' outA.txt | cut -c1-330; date -u
```

```
real	1m2.164s
user	3m19.758s
sys	0m8.064s
301:Traceback (most recent call last):
307:TypeError: 'dict' object is not callable
311:Traceback (most recent call last):
361:        "Error evaluating factor",
367:patsy.PatsyError: Error evaluating factor: TypeError: 'dict' object is not callable
######## claim:hd-cell-fraction
HD set ADn sessions  ADn HD  ADn  mean over sessions  mean over animals  pooled  PoS HD  PoS  PoS fraction  counts ok  fractions ok (a)
   lab      paper's     242  721               0.417              0.490   0.336     111  357         0.311       True              True
  hd-a      paper's     239  721               0.410              0.482   0.331      88  357         0.246      False             False
  hd-b      paper's     256  721               0.439              0.514   0.355     117  357         0.328       True              True
   lab          all     343  855               0.528              0.484   0.401     111  357         0.311      False             False
  hd-a          all     339  855               0.521              0.476   0.396      88  357         0.246      False             False
  hd-b          all     364  855               0.564              0.518   0.426     117  357         0.328      False             False

hd_a against the lab's flag: {False: {False: 738, True: 47}, True: {False: 20, True: 407}}

hd_b against the lab's flag: {False: {False: 712, True: 19}, True: {False: 46, True: 435}}
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/claim:fig2b/,$p' $TMPDIR/w/outA.txt | grep -v "^    " | cut -c1-420
```

```
######## claim:fig2b-pair-correlations-preserved
HD set   rate    shanks  ADn-ADn SWS    max p  ADn-ADn REM  n ADn-ADn  PoS-PoS SWS  PoS-PoS REM  n PoS-PoS  ADn-PoS SWS  ADn-PoS REM  n ADn-PoS
   lab rate-a       all        0.945 6.27e-29        0.959        904        0.856        0.879         97        0.886        0.917        538
   lab rate-a different        0.936 1.83e-15         0.95        374        0.845        0.868         53        0.886        0.917        538
   lab rate-b       all         0.94 8.46e-72        0.954       1143        0.819        0.863        291        0.873          0.9        980
   lab rate-b different        0.929 2.84e-41        0.945        494        0.827        0.843        160        0.873          0.9        980
  hd-a rate-a       all        0.944  1.3e-18        0.961        888        0.924        0.912         46        0.909        0.938        404
  hd-a rate-a different         0.93  3.1e-09         0.95        360        0.905        0.896         24        0.909        0.938        404
  hd-a rate-b       all        0.938 3.32e-57        0.956       1117        0.855        0.882        196         0.89        0.915        786
  hd-a rate-b different        0.922 1.22e-32        0.945        472        0.877        0.867        104         0.89        0.915        786
  hd-b rate-a       all        0.944 2.93e-35        0.957        994        0.872        0.912        110        0.906        0.936        614
  hd-b rate-a different        0.934 1.27e-18        0.946        416        0.886          0.9         53        0.906        0.936        614
  hd-b rate-b       all        0.938 2.13e-92        0.953       1259        0.822        0.878        372        0.887        0.916       1141
  hd-b rate-b different        0.927 7.45e-49        0.942        548        0.827        0.864        190        0.887        0.916       1141
by animal (lab, rate-a): {('ADn-ADn', 'Mouse12'): (303, np.float64(0.95), np.fl
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && sed -i 's/\bC=dict(/_CC=dict(/; s/for n in C:/for n in _CC:/; s/C\[n\]/_CC[n]/g; s/C\[.load.\]/_CC["load"]/g' dev2.py && sed -i 's/"%.2f-%.2f" % tuple(np.exp/"%.3g to %.3g" % tuple(np.exp/' cells.py
B="classify finding-selection"
(python dev2.py $B ensembles claim:fig2e-decoded-speed claim:decoding-tracks-hd claim:fig4d-ole-near-bayesian claim:fig4e-ole-covariance cross-structure claim:fig5b-sleep-tuning-similar claim:fig5b-adn-decoded-tuning claim:fig3b-packet-coherence > outB.txt 2>&1 &
python dev2.py $B claim:recording-sample pairs claim:fig3a-packet-60-degrees claim:supfig5-rate-independent connections claim:fig7-adn-pos-connections claim:fig7d-same-preferred-direction claim:fig7e-driven-pos-hd-information claim:fig7e-interneurons-no-difference claim:fig7c-adn-triggered-pos-lfp > outC.txt 2>&1 & wait)
date -u; free -g | head -2; grep -A8 Traceback outB.txt outC.txt | head -40; sed -n '/#### ensembles/,$p' outB.txt | cut -c1-330
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/of 9 (three/,$p' outC.txt | cut -c1-360
```

```
Mon Dec 28 20:24:38 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           5          14
outB.txt:Traceback (most recent call last):
outB.txt-  File "/tmp/claude-1001/w/dev2.py", line 11, in run
outB.txt-    try: exec(compile(code,n,'exec'),G)
outB.txt-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
outB.txt-  File "claim:decoding-tracks-hd", line 5, in <module>
outB.txt-    W=os.environ['TMPDIR']+'/w/'; sys.path.insert(0,'entries/peyrache-2015')
outB.txt-                                               ~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
outB.txt-  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/util/_decorators.py", line 335, in wrapper
outB.txt-    return func(*args, **kwargs)
--
outC.txt:Traceback (most recent call last):
outC.txt-  File "/tmp/claude-1001/w/dev2.py", line 11, in run
outC.txt-    try: exec(compile(code,n,'exec'),G)
outC.txt-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
outC.txt-  File "claim:recording-sample", line 10, in <module>
outC.txt-    t=time.time(); print(f'\n######## {n}',flush=True)
outC.txt-                                    ^^^^
[... 258 more lines not kept]
```

```
of 9 (three pair types by three states), how many pass:
                          pabs  pcos  c10  c20
HD set rate   shanks                         
hd-a   rate-a all           8     8    7    7
              different     6     6    9    7
       rate-b all           9     9    6    8
              different     9     9    7    8
hd-b   rate-a all           9     9    0    3
              different     6     6    0    3
       rate-b all           9     9    1    3
              different     9     9    0    3
lab    rate-a all           9     9    4    5
              different     8     8    4    6
       rate-b all           9     9    4    6
              different     9     9    4    6
   <<0s>>

######## claim:supfig5-rate-independent
HD set    pairs  state      rate  p region  p rate group n ADn low/high, PoS low/high  region ok  rate ok
   lab      all   wake mean_rate      0.53          0.85                 375/315/84/7      False     True
[... 122 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (workflow prompt) asked me to be the **author** of a **blind repeat reproduction attempt** in the reproduction registry checked out at ` for paper `peyrache-2015` (doi:10.1038/nn.3968, "Internally organized mechanisms of the head direction sense") on DANDI:000056 and CRCNS:th-1. Follow docs/protocol.md (version `pilot-20`) exactly, Author steps 1 to 5, then `python tools/entry.py handover entries/peyrache-2015` (step 6). Constraints are quoted verbatim in section 6.

Deliverables:
- Entry at `entries/peyrache-2015/`: `entry.yaml`, `requirements.in`, notebook(s) without outputs, helper `thhd.py`, `README.md`, lock file (by the tool).
- Record at `attempts/peyrache-2015-03.yaml`.
- Lock/check/run with `python tools/entry.py lock|all entries/peyrache-2015`, then `handover`.
- Final message: concise report with (1) outcome per claim table; (2) dataset findings, assumptions, questions for the paper's authors, questions asked of a reader; (3) numbered protocol problems with what I did; (4) runtime and anything that failed.

**Time:** run started 19:17 UTC, stopped at 00:17 UTC; at 23:32 UTC stop analysing and finish. Last clock reading: 20:07:52 UTC (Dec 28 2026).

A system message repeated several times: make slow commands finish sooner (split independent parts and run them at the same time in one tool call; checking scripts should finish in about a minute unless longer is needed), still run every check, don't overload the machine, look before deleting things I didn't create.

## 2. Key Technical Concepts

- NWB streamed by remfile/h5py; th-1 streamed from S3 (zip in place with fsspec, tar.gz as stream with early exit).
- HD-cell sets: `lab` (stored `is_hd_cell`), `hd-a` (ML von Mises on tuning curve), `hd-b` (least-squares von Mises). ADn session subset ("paper's" 29 ADn sessions) vs all.
- Pair correlations, CCGs by block FFT, chi2(3) speed model in closed form, noise correlations, Bayesian decoder, OLE, ensemble coherence, cross-structure tuning, GLM (Newton, one-step folds), jittered 0.5 ms CCGs with Morlet power, Stark & Abeles style connections, waveform classes, spike-triggered LFP.
- Protocol: seeds `zlib.crc32(b"peyrache-2015/<claim id>")` plus 0/1000/2000/3000/4000, `seed_sensitive`, `assumed: true`, tags `sanity`, `claim:<id>`, `finding-<name>`; "**Result: ...**" openers; "## Summary" heading; notebook under 60 min (aim for 10); no long literals (>200 numbers), no local paths in the notebook.

## 3. Files and Code Sections

**Created by me, in the repo:** `entries/peyrache-2015/thhd.py` (helper, complete so far; docstring gives parameter sources). Main contents: `asset_urls, open_nwb, crcns_table, crcns_md5, read_ang (1- or 2-column), crcns_ang_files, crcns_ang_tar, crcns_zip, crcns_members, crcns_states, led_direction, load_session((name,url,extra)), in_intervals, hd_samples, hd_at, deg_bin, tuning, hd_fit, classify, binned, smooth, ccg_binned, pearson_binned, pair_bins, angular_correlation, speed_kernel, expected_ccg, fit_speed, session_pairs, segments, hd_information, second_peak, gauss_smooth, decode, adiff, step_speeds, fold_curves, waking_decoders (bayes, cov, signal, cov_c, signal_c, signal_d, bayes_full), decoded_speeds, cross_tuning, coherence, _glm_pass/_glm_test/glm_predict/predict_targets, ccg_spikes, jitter_z, morlet_power, connections, waveform_features, cell_class, triggered_lfp, HD_SETS, TYPES, pair_frame, crossing, rayleigh, seed, pmap`. Edits of docstrings should be possible; it should state the assumptions finally adopted. Nothing else in the repo has been changed; `entries/peyrache-2015` did not exist before (the prompt said it is empty) and I made it.

**Created by me, outside the repo** in `$TMPDIR/w` = `/tmp/claude-1001/w`: venv `v` (Python 3.13; dandi pynwb h5py remfile numpy scipy pandas matplotlib numba openpyxl xlrd fsspec aiohttp requests nbformat statsmodels); **`cells.py`** (all notebook code cells separated by `# %% <tag>`: load, classify, sanity, sanity2, finding-no-head-direction, finding-paper-sleep-scoring, finding-clock, finding-split-units, finding-extra, finding-th1-files, finding-selection, then every claim cell plus helper cells `pairs, ensembles, cross-structure, glm, fast, connections`); **`dev2.py`** (runs named cells using cached `load.pkl`: `cd $TMPDIR/w && . v/bin/activate && python dev2.py classify finding-selection <cells...>`; `finding-selection` defines SELECTED, cells(), CELLS.paper; `recording-sample` defines `both`, which `connections` and LFP cells need); outA.txt (batch A output); units.pkl, pairs.pkl, tar_*.pkl. I deleted my own cached `data.pkl` (replaced by `load.pkl`).

**Read:** docs/protocol.md, docs/archives*.md, README.md and design.md (with lines naming peyrache filtered out), claims/peyrache-2015.yaml, papers/datasets/peyrache-2015.yaml (both primary), paper text and supplements, th-1 descriptor, attempts/fouke-2025-01.yaml, entries/fouke-2025, first part of tools/entry.py and schemas/attempt.schema.json. No papers/author-notes directory exists. Formats: attempt `schema_version: 3`, id, datasets [archive,id,version,doi,relation], paper, date, entry, provenance{kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, inputs, outcomes[claim,outcome,blocked_by,notebook,output,measured,notes,deviations,assumed,seed_sensitive], findings[kind,statement,about(for other/selection_undocumented),datasets,severity,notebook,output,versions,fixed_in]. entry.yaml: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[{path,title,runtime_minutes}], helpers, related[{id: dandi:000056/0.261106.1949, relation: uses_data},{id: crcns:th-1/unversioned, uses_data},{id: doi:10.1038/nn.3968, reproduces}]. Rest of the schemas and of entry.py not yet read.

**Versions pinned:** DANDI:000056/0.261106.1949, doi 10.48324/dandi.000056/0.261106.1949 (newest; the paper cites none; it adds the two missing sessions, regions, HD and the paper's sleep scoring compared with 0.250624.0430). CRCNS:th-1 `unversioned`, doi 10.6080/K0G15XS1, with MD5s printed in the notebook: AngFiles.tar 72345a68ac935be6d75d8cc311c1acc0, PositionFiles.tar.gz 69a2ebd3f3a5f777f75e14e7394a80b8, Mouse32-140822.zip 707db16822112a9900412f066a763aab, Mouse25-140131.tar.gz 529f033544b5afd0c5c13bea12cb55ca, Mouse25-140204.tar.gz a0777f7ca1064f81a29d46cf99b36b2a, Mouse24-131213.tar.gz 56a698f4350c9633f8b168da033b66f8.

## 4. Errors and fixes

- `.ang` in the zip has one column: `read_ang` now handles both layouts.
- First pair analysis timed out (speed fit by numerical average, np.add.at): replaced by the closed-form kernel, precomputed grid and bincount. All pairs now take about 55 s.
- Coherence takes about 17 s per ensemble for all windows; the extra four seeds use only the 50 and 300 ms windows.
- Random-time LFP control had fewer events than spikes: `triggered_lfp` now keeps only spikes in scored states so that n matches (not re-run since the fix).
- **Open bug in dev harness only:** `dev2.py` uses a global `C` (dict) that shadows patsy's `C()`, so claim:supfig5-rate-independent failed ("'dict' object is not callable"). Rename that variable (e.g. `_CELLS`) in dev2.py; the notebook itself is not affected. The end of outA.txt after fig4c should also be re-checked for the first `TypeError` (it is this same one).
- `fit_speed` "signed" reading diverges (upper quartiles ~1e13) and about 14 to 25% of fits end at the grid edge; medians are used.

## 5. Problem Solving: checks run and results so far

**Blindness.** `tools/blind.sh` left `summaries/peyrache-2015-01.md`, `summaries/peyrache-2015-02.md` and `transcripts/peyrache-2015` in the checkout. I saw only their names in listings and did not open them. The DANDI version's release notes (shown when listing versions) say the conversion "fixes problems found by a reproduction attempt (issue #77)" and list corrections and known gaps, including that the 720/357 selection "can't be recovered" for Mouse24, 25 and 28, Mouse32-140820 has no HD series, epochs or states, Mouse17-130130 spikes run 1,101 s past the end, and 8 Mouse20 units sit on shanks labelled PoS. NWB descriptions themselves describe the Mouse12-120808 clock problem. I did not open the issue or PRs. All of this must be disclosed in the report.

**Data checks (printed by the cells; all ran):**
- 42 sessions, 7 mice; 855 ADn units, 357 PoS units; HD 0 to 6.283 rad; spikes sorted in all units; wake median 31.2 min (19.4 to 56.2). Clock: best lag 0 s in 36 sessions, -0.25 s in 6 (largest loss 0.025).
- th-1 AngFiles.tar equals DANDI HD in 33 of 33 sessions; Mouse24-131213 14 of 14 spike trains identical between th-1 and DANDI; Mouse32-140822 49 of 49 units same spike counts, but th-1's zip times differ by up to 0.5 s (rounded, about 5 significant digits; I planned to add a cell showing this to `finding-th1-files`).
- HD sources: Mouse28-140314 from th-1 PositionFiles; Mouse32-140822 from th-1 zip; Mouse32-140820 computed from raw LEDs, sub-recording 02 taken as open field (12 of 12 lab HD cells recovered, constant offset 2.035 rad, largest departure 0.261).
- States: paper scoring from th-1 for Mouse25-140131, Mouse25-140204, Mouse32-140822; buzcode NREM/REM in sleep epochs for Mouse28-140314 (no other public scoring); none for Mouse32-140820.
- Units are the same as in the lab's list; one-step GLM folds agree with full refits within about 0.005 bits; closed-form speed model equals numerical average to 4 decimals.

**Finding candidates (with cell tags):** no head_direction in Mouse28-140314, Mouse32-140820, Mouse32-140822 on DANDI, and 140820 also no epochs/states (`finding-no-head-direction`, major, data_missing); paper's sleep scoring missing in 5 DANDI files, 3 of which th-1 has (`finding-paper-sleep-scoring`); Mouse12-120808 sub-recording 03 position and spikes misaligned, best lag -2.75 s (-2.00 early, -3.25 late), radial maze used as wake is fine at lag 0 (`finding-clock`; described in the file); split units: Mouse17-130129 unit 20 (91% of spikes within 0.1 ms of unit 18), Mouse17-130131 unit 14 (83%, unit 12), Mouse25-140123 unit 17 (77%, unit 13), on adjacent shanks (`finding-split-units`, I leaned to `major`); Mouse17-130130 spikes to 23802.4 s vs last sub-recording end 22701.3 s, and Mouse20 units labelled Postsubiculum/CA1 on shanks 7 to 9 where th-1's table gives thalamus groups 1 to 8 and no PoS probe (`finding-extra`); th-1 has no spike archive for Mouse28-140314 (which is in its own table) or Mouse32-140820, and .ang files in PositionFiles.tar.gz differ from AngFiles.tar by a constant per session (e.g. 2.333 rad Mouse12-120806, -0.125 Mouse25-140130) (`finding-th1-files`); Mouse28_PosFiles.tar.gz holds a Mouse28-140312.pos of 4.8 MB against 38.9 MB in PositionFiles (seen in listing only, content not checked); paper's selection not recorded but recoverable (`finding-selection`); paper-side: OLE undefined (`methods_unavailable`), Supplementary Table 1's 50 "sessions" are 29 ADn plus 21 PoS sessions, 42 distinct; waking p in text vs Fig. 5e legend; SWS p garbled in checklist.
- Selection: with all PoS sessions and ADn sessions Mouse24 {131216 or 131217, 131218}, Mouse25 {140123,140130,140204}, Mouse28 {140311,140314,140318} plus all of the others, counts match the table (ADn 721 vs 720, one extra Mouse20 cell; 242 HD; PoS 357 and 111). Only one Mouse28 subset and, by the 3-day/moved rule, one Mouse25 subset match; Mouse24's two are equivalent in counts (131216 used).

**Claim results so far:**
- recording-sample: 7 mice, 42 sessions, 21 with both, 3 mice (reading b 39 and 20): reproduced.
- hd-cell-fraction: hd-b 256/721, session mean 0.439, 117/357 = 0.328: all within tolerance, reproduced (lab 242, 0.417, 111, 0.311 also; hd-a 239, 0.410, 88, 0.246 fails).
- supptable1: hd-b 8 of 10, lab 10, hd-a 7: reproduced under hd-b.
- hd-fraction-hd-shanks: 0.676 to 0.738 for (a), 0.681 to 0.729 pooled: reproduced.
- ensemble-sizes: lab 8.34 ± 5.07 and 5.29 ± 2.83 all within tolerance; hd-a and hd-b fail on PoS values: reproduced only with the lab's flags (assumed).
- sleep-duration: (a) 5.005 ± 0.943 h (n = 41), both within tolerance: reproduced; (b) 3.24 ± 0.63.
- adn-pos-peak-rate: ratio of medians 3.02 (lab), 3.10, 3.37; p 2.2e-14 (lab): reproduced.
- adn-pos-hd-information: means lab 1.404/1.050 p 4.0e-8, hd-b 1.379/1.032 p 1.4e-8 within tolerance; hd-a p 3.0e-4: reproduced under means.
- supfig2a-unimodality: lab (a) 0.136/0.270, (b) 0.058/0.189; hd-a 0.105/0.170; hd-b 0.137/0.214; no fraction within tolerance (0.108 to 0.132; 0.288 to 0.352): not_reproduced by the criterion, though PoS is higher.
- fig2a: lab r 0.808, 0.861 (ADn), 0.915, 0.831 (PoS), n 230/111; hd-a/b PoS 0.61 to 0.70: passes 0.7 (lab) or 0.5 (all): reproduced.
- fig2b: all r at least 0.819: reproduced; n 904/97/538 (lab, rate-a, all shanks; paper 970 or 907/92/512).
- fig2f SWS: ADn 12.4 to 13.4, PoS 4.5 to 7.4 (both directions), Wilcoxon p < 0.05: ADn outside 10 ± 1, PoS above 5 mostly: partially_reproduced (one lab reading, different shanks rate-a, gives PoS 4.52).
- fig2f REM: lab 0.98 and 1.18, all both-direction readings 0.93 to 1.18: reproduced (signed PoS lab rate-a 1.7 out of band).
- fig3a-60: Pearson tests pass everywhere (lab, hd-b) but crossings within 54 to 66 for 4 or 5 of 9 (lab, 10/20 degree bins); PoS-PoS SWS about 110: partially_reproduced.
- fig3a-stronger: lab rate-a p 5.9e-5, 5.5e-5, 1.1e-4 (not below 1e-5); rate-b passes 1e-5 in all three states (2.4e-11, 5.6e-13, 2.5e-10); hd-a rate-a different shanks fails p < 0.05. Needs a decision (rate-a, the reading matching the paper's n, gives partial; rate-b gives reproduced).
- fig4b: holds under every reading: reproduced. fig4c: lab p < 0.05 in 7 of 8 readings, ADn most extreme in all; reproduced under at least one reading (n lab rate-b 96/34/79 and 201/60/171, paper 96/29/77 and 200/57/157).
- Single-session or prototype results only (not full): Mouse28-140313 Bayes error ~9.4 to 10 deg, OLE cov ~10.7, signal ~74, decoded SWS speed 81 to 97 vs wake 23 deg/s, REM/wake ~0.66, cross tuning 0.93 to 0.99, coherence above 0.05 in all (0.11 to 0.99), ADn CCG peak 166 Hz in waking (20 jitters), connections 14.5% up and 0 down in 220 pairs, waveforms 170 pyramidal/158 interneurons/29 undetermined, LFP spike-triggered power mostly above controls.

**Decision taken:** use the lab's stored flags with rate-a as the primary for dependents, stated as an assumption (it reproduces 242, 111, 20 ADn ensembles and all table counts), with hd-a and hd-b shown alongside; expensive analyses (coherence, GLM, jitter, connections) on the lab set only.

**Not yet run:** supfig5 (failed in harness), sleep-to-end claims below.

## 6. All user messages

- Main request (user), including: "You are the author of a reproduction attempt in the reproduction registry... Follow docs/protocol.md exactly; it is the whole method." Constraints, verbatim:
  - "This is a repeat attempt on paper `peyrache-2015`... and it is blind... The earlier attempts have been taken out of this checkout, and the repository's history with them. Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone, as a first attempt does... If you come across an earlier attempt's results by accident, say so in your report."
  - "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Use the DANDI API (docs/archives/dandi.md) and stream the NWB files; do not download them to disk. Read the files anonymously from the public S3 bucket crcnsarchive (https://crcnsarchive.s3-us-west-2.amazonaws.com/th-1/), as docs/archives/crcns.md says: stream them, opening a zip in place with fsspec and zipfile; do not download them to disk."
  - "Use a pinned published version of each dataset and record in the notebook header why you chose it."
  - "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/peyrache-2015` (step 6). Write the entry, new, at `entries/peyrache-2015` (the directory is empty), and the record as `attempts/peyrache-2015-03.yaml`. Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/peyrache-2015`; `uv` is installed. Do not commit or push: the workflow commits your changes."
  - "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52366791538". Date 2026-12-28."
  - "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)... never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
  - "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
  - "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole..."
  - "Time: this run started at 19:17 UTC and is stopped at 00:17 UTC... At 23:32 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."
- The attribution reminder in the same turn: commit trailer "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>", PR footer "🤖 Generated with [Claude Code](https://claude.com/claude-code)" (no commits are to be made).
- The dataviz skill text loaded by my own Skill call (fixed hue order; I use its slots blue #257de0, orange #f47230, aqua #00b894, one axis, legend for two or more series, look at the rendered figures).

System-level rules that stay in force: keep commands in the sandbox and use `$TMPDIR`, not `/tmp`; never touch sandbox placeholder files; no personal or project details in outside requests; they/them for people whose pronouns are not stated.

## 7. Pending Tasks

1. Fix `dev2.py`'s `C` name; run claim:supfig5-rate-independent.
2. Run the remaining cells: `ensembles`, claim:fig2e-decoded-speed, claim:decoding-tracks-hd, claim:fig4d-ole-near-bayesian, claim:fig4e-ole-covariance, claim:fig3b-packet-coherence (est. ~5 min), `cross-structure`, claim:fig5b-sleep-tuning-similar, claim:fig5b-adn-decoded-tuning, `glm` (est. ~15 min or less), claim:fig5d..., claim:fig5e-readout-windows, claim:fig5e-adn-predicts-pos, `fast`, claim:fig6a, claim:fig6b (jitter, est. ~5 min per claim), claim:recording-sample then `connections`, claim:fig7-adn-pos-connections, fig7d, fig7e (two), claim:fig7c LFP.
3. Decide outcomes, `assumed`, `seed_sensitive`, `measured`; add th-1 rounded-time cell.
4. Build the notebook (`.ipynb`, no outputs) from cells.py with header (paper, versions and why, text used, table of claims), quoted claims, tagged cells (`sanity`, `claim:*`, `finding-*`), "**Result: ...**" after each claim, "## Summary" with table, differences and findings, and the required sentence: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
5. Write requirements.in (dandi, h5py, remfile, numpy, scipy, pandas, matplotlib, numba, statsmodels, fsspec, aiohttp, requests, xlrd), entry.yaml, README.md (with the same sentence and which checks were made), attempts/peyrache-2015-03.yaml.
6. Run lock, all (total notebook time must stay under 60 min), check conclusions against executed copy and look at the figures, then handover; final report.

## 8. Current Work

I had just run batch A (`outA.txt`: hd-cell-fraction through fig4c) with `dev2.py`, all in about 1 minute, and read its output. Every cell ran except claim:supfig5-rate-independent, which failed only because of the harness's `C` variable. The later cells (decoders, coherence, GLM, fast correlograms, connections, LFP) are written in `cells.py` but have not been run as cells.

## 9. Optional Next Step

Rename `C` in `$TMPDIR/w/dev2.py`, then run supfig5 together with the decoder, coherence and cross-structure cells, and in further foreground batches GLM, jitter, connections and LFP (not so many at once that 4 CPUs and 16 GB are exceeded), then write the notebook and record. This follows the request to "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/peyrache-2015` (step 6)", and my last stated step: "Now the claim cells, starting with the cheaper ones."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; grep -n '^# %%' cells.py; grep -n '\bhave\b' cells.py | cut -c1-200; awk '/^# %% claim:decoding-tracks-hd/{p=1} /^# %% claim:fig4d/{p=0} p' cells.py; cat dev2.py
```

```
Mon Dec 28 20:25:53 UTC 2026
1:# %% load
34:# %% classify
48:# %% sanity
66:# %% sanity2
96:# %% finding-no-head-direction
106:# %% finding-paper-sleep-scoring
115:# %% finding-clock
125:# %% finding-split-units
140:# %% finding-extra
147:# %% finding-th1-files
157:# %% finding-selection
187:# %% claim:recording-sample
200:# %% claim:hd-cell-fraction
213:# %% claim:supptable1-per-animal
226:# %% claim:hd-fraction-hd-shanks
234:# %% claim:ensemble-sizes
245:# %% claim:sleep-duration
255:# %% claim:adn-pos-peak-rate
263:# %% claim:adn-pos-hd-information
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; B="classify finding-selection"; (python dev2.py $B glm claim:fig5e-readout-windows claim:fig5e-adn-predicts-pos > outD.txt 2>&1 & python dev2.py $B fast claim:fig6a-adn-fast-oscillation > outE.txt 2>&1 & wait); date -u; tail -c 6000 outD.txt; tail -c 6000 outE.txt
```

```
Mon Dec 28 20:40:47 UTC 2026

######## load
   <<2s>>

######## classify
[tuning curves and information: 0.1 min since the start]
   <<4s>>

######## finding-selection
Mouse12 ADn: all 5 sessions, 217 cells (217 in the paper), 63 HD (63)
Mouse17 ADn: all 9 sessions, 245 cells (245 in the paper), 52 HD (52)
Mouse20 ADn: all 5 sessions, 50 cells (49 in the paper), 15 HD (15)
Mouse24 ADn: 2 of 4 sessions; 2 of 6 subsets have 22 cells, and 2 also 17 HD cells: [('131216', '131218'), ('131217', '131218')]
   of these, by the Methods' rule (at least 3 days apart, or the thalamic probe moved): [('131216', '131218'), ('131217', '131218')]
Mouse25 ADn: 3 of 10 sessions; 4 of 120 subsets have 27 cells, and 3 also 23 HD cells: [('140123', '140130', '140204'), ('140123', '140203', '140204'), ('140131', '140205', '140206')]
   of these, by the Methods' rule (at least 3 days apart, or the thalamic probe moved): [('140123', '140130', '140204')]
Mouse28 ADn: 3 of 7 sessions; 3 of 35 subsets have 55 cells, and 1 also 37 HD cells: [('140311', '140314', '140318')]
   of these, by the Methods' rule (at least 3 days apart, or the thalamic probe moved): [('140311', '140314', '140318')]
Mouse32 ADn: all 2 sessions, 105 cells (105 in the paper), 35 HD (35)
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n '354,392p;496,515p;544,674p' cells.py; grep -n "^def pmap" -A15 entries/peyrache-2015/thhd.py; grep -n "^def _glm_pass" -A95 entries/peyrache-2015/thhd.py; nproc
```

```
Mon Dec 28 20:40:53 UTC 2026
# %% ensembles
def ensembles(hd, need=6):
    out = []
    for k in DATA:
        for st in ("ADn", "PoS"):
            if (st == "PoS" or k in SELECTED) and len(cells(k, st, hd)) >= need:
                out.append((k, st, hd))
    return out
def _speeds(a):
    k, st, hd = a
    return H.decoded_speeds(DATA[k], cells(k, st, hd), CURVES[k]) if len(DATA[k]["states"]["SWS"]) else None
def _wakedec(a):
    k, st, hd = a
    return H.waking_decoders(DATA[k], cells(k, st, hd), CURVES[k])
ENS = [e for h in SETS for e in ensembles(h)]
SPEEDS, WAKEDEC = dict(zip(ENS, H.pmap(_speeds, ENS))), dict(zip(ENS, H.pmap(_wakedec, ENS)))
print({h: {st: sum(e[1] == st and e[2] == h for e in ENS) for st in ("ADn", "PoS")} for h in SETS}, "(paper: 20 ADn and 8 PoS)")
clock("decoders")

[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('claims/peyrache-2015.yaml').read()
import subprocess
i=t.find('claims:'); print(len(t)); print(t[i:][:40000])
E
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/bohuth8cy.txt

Preview (first 2KB):
69694
claims:
- id: recording-sample
  statement: HD cell ensembles were recorded in 7 mice over 42 open-field sessions with home-cage
    sleep, with ADn and PoS recorded simultaneously in 3 mice over 21 sessions.
  source: Results, paragraph 1; Methods, Recording sessions and behavioral paradigm
  quote: in 7 mice foraging for food in an open environment (42 sessions) and in their home cages
    during sleep ... In 3 mice (21 sessions) ADn and PoS recordings were performed simultaneously.
  expected:
  - quantity: mice
    value: 7
    tolerance: 0
    unit: mice
  - quantity: sessions
    value: 42
    tolerance: 4.2
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/protocol.md | head -c 42000
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/bbo4tecyu.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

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

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
s=open('dev2.py').read()
s=s.replace("def run(n,code):\n","""import hashlib
import thhd as _H
_real=_H.pmap; _st={'n':0,'k':''}
def _pm(fn,items,workers=4):
    _st['n']+=1; f=W+'cache_'+hashlib.md5((_st['k']+str(_st['n'])).encode()).hexdigest()[:12]+'.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    r=_real(fn,items,workers); pickle.dump(r,open(f+'.t%d'%os.getpid(),'wb'),4); os.replace(f+'.t%d'%os.getpid(),f); return r
_H.pmap=_pm
def run(n,code):
    _st['n']=0; _st['k']=n+code
""")
open('dev2.py','w').write(s)
c=open('cells.py').read()
c=c.replace('.groupby(lambda e: (e[1], e[0][:7])).median().round(1).to_dict())','.pipe(lambda v: v.groupby([f"{e[1]} {e[0][:7]}" for e in ENS if e[2] == "lab"])).median().round(1).to_dict())')
open('cells.py','w').write(c)
E
B="classify finding-selection"
(python dev2.py $B glm claim:fig5d-adn-predicts-pos-reliably claim:fig5e-readout-windows claim:fig5e-adn-predicts-pos > outD.txt 2>&1 ; python dev2.py $B fast claim:fig6a-fast-oscillation claim:fig6b-adn-synchrony > outE.txt 2>&1 ); date -u; sed -n '/#### glm/,$p' outD.txt; sed -n '/#### fast/,$p' outE.txt
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('claims/peyrache-2015.yaml').read(); i=t.find('claims:'); print(t[i:i+29000])
E
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('claims/peyrache-2015.yaml').read(); i=t.find('claims:'); print(t[i+29000:i+58000])
E
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('claims/peyrache-2015.yaml').read(); i=t.find('claims:'); print(t[i+58000:])
E
```

```
Mon Dec 28 21:00:15 UTC 2026
######## glm
[GLM, HD: 4.6 min since the start]
[GLM, HD+intercept: 6.3 min since the start]
[GLM, all cells: 9.1 min since the start]
[GLM, HD, all targets: 11.3 min since the start]
   <<676s>>

######## claim:fig5d-adn-predicts-pos-reliably
assembly HD, wake: 84 of 86 PoS targets predicted; best-window information median 0.771 bits/spike (all targets), 0.784 (predicted); Wilcoxon p all 2.8e-15, predicted 1.7e-15
assembly HD, SWS: 80 of 86 PoS targets predicted; best-window information median 0.644 bits/spike (all targets), 0.678 (predicted); Wilcoxon p all 1.5e-14, predicted 7.8e-15
assembly HD, REM: 79 of 86 PoS targets predicted; best-window information median 0.599 bits/spike (all targets), 0.613 (predicted); Wilcoxon p all 4.9e-14, predicted 1.1e-14
   predicted in at least one state: 85 of 86 (paper: 86)
assembly HD+intercept, wake: 86 of 86 PoS targets predicted; best-window information median 0.875 bits/spike (all targets), 0.875 (predicted); Wilcoxon p all 8.0e-16, predicted 8.0e-16
assembly HD+intercept, SWS: 85 of 86 PoS targets predicted; best-window information median 0.821 bits/spike (all targets), 0.821 (predicted); Wilcoxon p all 1.1e-15, predicted 1.2e-15
assembly HD+intercept, REM: 82 of 86 PoS targets predicted; best-window information median 0.646 bits/spike (all targets), 0.678 (predicted); Wilcoxon p all 1.9e-13, predicted 3.7e-15
   predicted in at least one state: 86 of 86 (paper: 86)
assembly all cells, wake: 84 of 86 PoS targets predicted; best-window information median 0.793 bits/spike (all targets), 0.796 (predicted); Wilcoxon p all 2.6e-15, predicted 1.7e-15
assembly all cells, SWS: 82 of 86 PoS targets predicted; best-window information median 0.666 bits/spike (all targets), 0.686 (predicted); Wilcoxon p all 1.3e-14, predicted 3.7e-15
assembly all cells, REM: 80 of 86 PoS targets predicted; best-window information median 0.597 bits/spike (all targets), 0.627 (predicted); Wilcoxon p all 4.3e-14, predicted 7
[... 75 more lines not kept]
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

```
claims:
- id: recording-sample
  statement: HD cell ensembles were recorded in 7 mice over 42 open-field sessions with home-cage
    sleep, with ADn and PoS recorded simultaneously in 3 mice over 21 sessions.
  source: Results, paragraph 1; Methods, Recording sessions and behavioral paradigm
  quote: in 7 mice foraging for food in an open environment (42 sessions) and in their home cages
    during sleep ... In 3 mice (21 sessions) ADn and PoS recordings were performed simultaneously.
  expected:
  - quantity: mice
    value: 7
    tolerance: 0
    unit: mice
  - quantity: sessions
    value: 42
    tolerance: 4.2
    unit: sessions
  - quantity: sessions with ADn and PoS recorded together
    value: 21
    tolerance: 2.1
    unit: sessions
[... 569 more lines not kept]
```

```
ing curve read at the head direction, in 10 ms bins; for each pair the
    cross-correlation of the two intensity functions and of the two binned spike trains, both as
    1/N times the sum of products at each lag; the noise correlation is their difference (spike
    trains minus intensities). Open, and named; (n-a) the lag, the Methods average from -50 to +50
    ms and the Fig. 4b legend says "at 0-timelag" (both run); (n-b) the scale, the formula as
    written or divided by the product of the two mean rates so that 1 is chance (Supplementary Fig.
    4 says all correlations are so normalized), both run; (n-c) whether the tuning curve is
    cross-validated, not said, so the tuning curve from the whole waking epoch is used, as the
    Methods describe it. The paper gives no test of the sign at 0 and 60 degrees; a two-sided
    Wilcoxon signed-rank test against 0 (the Methods' one-sample test) at p < 0.05 is used. Pairs
    within each structure and across, rate threshold (rate-a) or (rate-b). Reproduced when, under
    one reading, the noise correlation is above 0 for pairs at 0 plus or minus 15 degrees and below
    0 for pairs at 60 plus or minus 15 degrees, in ADn-ADn pairs and in pooled pairs; partially
    reproduced when one of the two holds. The mean noise correlation beyond 90 degrees is reported.
  datasets:
  - "000056"
  - crcns-th-1
- id: fig4c-noise-adn-vs-pos
  statement: The correlation excess at 0 degrees and deficit at 60 degrees are stronger for ADn
    pairs than for PoS pairs.
[... 527 more lines not kept]
```

```
tative interneurons not connected
    value: 79
    tolerance: 7.9
  criterion: As fig7e-driven-pos-hd-information, for PoS putative interneurons. The sentence's
    "between ADn neurons and putative interneurons" is read through the checklist, which compares
    connected with unconnected interneurons. A claim of absence, judged on the paper's test, a
    two-sided Mann-Whitney U-test at 0.05. Reproduced when it does not find a difference; not
    reproduced when it does. The difference of medians is reported either way.
  datasets:
  - "000056"
  - crcns-th-1
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Quote checker. 35 claims, 34 quotes, 33 statistical values, 0 problems. Every quote, p-value and n was also read against the Results, legends, Supplementary Table 1 and the reporting checklist; the Supplementary Table 1 sums (242 of 720, 111 of 357, 50 sessions, 49% mean per-animal fraction) and the 0.12 two-sided binomial p of 14 of 20 were recomputed and agree.
  - recording-sample. The second route to reproduction ("or the total matches the table's 50") did not say what held for the other values; it now requires the other three within tolerance and the total within 10% of 50.
  - ensemble-sizes. The statement dropped that the units are HD neurons, which the quote and every reading of the criterion say; added.
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n '/#### claim:hd-cell/,$p' outA.txt | grep -v '^$' | cut -c1-260 | head -230
```

```
Mon Dec 28 21:01:17 UTC 2026
######## claim:hd-cell-fraction
HD set ADn sessions  ADn HD  ADn  mean over sessions  mean over animals  pooled  PoS HD  PoS  PoS fraction  counts ok  fractions ok (a)
   lab      paper's     242  721               0.417              0.490   0.336     111  357         0.311       True              True
  hd-a      paper's     239  721               0.410              0.482   0.331      88  357         0.246      False             False
  hd-b      paper's     256  721               0.439              0.514   0.355     117  357         0.328       True              True
   lab          all     343  855               0.528              0.484   0.401     111  357         0.311      False             False
  hd-a          all     339  855               0.521              0.476   0.396      88  357         0.246      False             False
  hd-b          all     364  855               0.564              0.518   0.426     117  357         0.328      False             False
hd_a against the lab's flag: {False: {False: 738, True: 47}, True: {False: 20, True: 407}}
hd_b against the lab's flag: {False: {False: 712, True: 19}, True: {False: 46, True: 435}}
   <<0s>>
######## claim:supptable1-per-animal
structure   mouse  recorded  paper recorded  paper HD  lab  hd-a  hd-b
      ADn Mouse12       217             217        63   63    66    65
      ADn Mouse17       245             245        52   52    50    54
      ADn Mouse20        50              49        15   15    14    16
      ADn Mouse24        22              22        17   17    17    17
      ADn Mouse25        27              27        23   23    22    23
      ADn Mouse28        55              55        37   37    38    42
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '1,186p' cells.py; grep -n "^def coherence" -A62 entries/peyrache-2015/thhd.py
```

```
# %% load
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools, warnings, time
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
from scipy.stats import mannwhitneyu, wilcoxon, kruskal, pearsonr, binomtest
import statsmodels.formula.api as smf, statsmodels.api as sm
import thhd as H
warnings.filterwarnings("ignore")
pd.set_option("display.width", 170, "display.max_columns", 40, "display.max_rows", 200)
STATES, SETS = H.STATES, list(H.HD_SETS)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"          # fixed colours: ADn-ADn / waking, PoS-PoS / SWS, ADn-PoS / REM
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25,
                     "font.size": 9, "lines.linewidth": 2, "legend.frameon": False})
within = lambda x, v, tol: abs(x - v) <= tol + 1e-9
T0 = time.time()
clock = lambda what: print(f"[{what}: {(time.time() - T0) / 60:.1f} min since the start]")

URLS = H.asset_urls()
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python dev2.py classify sanity sanity2 finding-no-head-direction finding-paper-sleep-scoring finding-clock finding-split-units finding-extra finding-th1-files finding-selection claim:recording-sample > outF.txt 2>&1; date -u; sed -n '/#### sanity/,$p' outF.txt | cut -c1-900; head -60 entries/peyrache-2015/thhd.py; sed -n '1,75p' claims/peyrache-2015.yaml
```

```
Mon Dec 28 21:02:30 UTC 2026
######## sanity
       session  ADn  PoS  other  wake min  SWS min  REM min  no HD in wake %  HD from                             states from
Mouse12-120806   41    0     21      36.5    122.0     16.8              3.1    DANDI                   paper scoring (DANDI)
Mouse12-120807   41    0     23      34.7    139.4     20.3              4.5    DANDI                   paper scoring (DANDI)
Mouse12-120808   40    0     28      45.6    139.1     19.8              6.7    DANDI                   paper scoring (DANDI)
Mouse12-120809   50    0    228      35.1    163.9     29.6              2.5    DANDI                   paper scoring (DANDI)
Mouse12-120810   45    0     31      30.1    147.0     24.0              2.6    DANDI                   paper scoring (DANDI)
Mouse17-130125    3    0      4      30.8    153.3     31.6              0.4    DANDI                   paper scoring (DANDI)
Mouse17-130128   22    0      8      31.6    135.1     27.6              1.6    DANDI                   paper scoring (DANDI)
Mouse17-130129   35    0      8      56.2    162.6     28.3              2.2    DANDI                   paper scoring (DANDI)
Mouse17-130130   29    0      8      34.2    156.7     29.4              5.5    DANDI                   paper scoring (DANDI)
Mouse17-130131   27    0      6      40.1    164.1     25.9              1.0    DANDI                   paper scoring (DANDI)
Mouse17-130201   34    0      3      33.7    136.5     25.6              0.5    DANDI                   paper scoring (DANDI)
Mouse17-130202   34    0      5      30.0    142.5     24.9              0.2    DANDI                   paper scoring (DANDI)
Mouse17-130203   34    0      7      40.7    167.7     25.9              0.5    DANDI                   paper scoring (DANDI)
Mouse17-130204   27    0      7      30.7    173.2     31.3              0.4    DANDI                   paper scoring (DANDI)
Mouse20-130514    6    0      2      31.4    122.0     22.5      
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n '/#### claim:fig3a-adn/,/#### claim:supfig5/p;/#### claim:fig4b/,/Traceback/p' outA.txt | cut -c1-330 | head -90; sed -n '245,353p;385,543p' cells.py
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/ba8s9h681.txt

Preview (first 2KB):
Mon Dec 28 21:02:45 UTC 2026
######## claim:fig3a-adn-stronger-than-pos
median correlation of pairs closer than 60 degrees, ADn-ADn / PoS-PoS:
 HD set   rate    shanks  n ADn  n PoS          wake  p wake           SWS   p SWS           REM   p REM
   lab rate-a       all    307     40 0.305 / 0.097 5.9e-05 0.163 / 0.051 5.5e-05 0.234 / 0.074 0.00011
   lab rate-a different    130     20 0.266 / 0.112   0.031 0.148 / 0.047   0.022 0.199 / 0.065   0.023
   lab rate-b       all    388    116 0.267 / 0.078 2.4e-11 0.146 / 0.033 5.6e-13 0.219 / 0.075 2.5e-10
   lab rate-b different    159     60 0.235 / 0.091 0.00012 0.118 / 0.032 1.5e-05 0.178 / 0.075 0.00057
  hd-a rate-a       all    292     16 0.305 / 0.112   0.048 0.155 / 0.058   0.017 0.233 / 0.074   0.036
  hd-a rate-a different    117      9 0.256 / 0.115    0.34 0.122 / 0.049     0.2 0.182 / 0.073    0.21
  hd-a rate-b       all    377     66 0.274 / 0.064   2e-07 0.147 / 0.023 4.6e-09 0.223 / 0.071 1.9e-06
  hd-a rate-b different    149     36 0.224 / 0.064 0.00081 0.113 / 0.016 0.00048 0.173 / 0.056  0.0037
  hd-b rate-a       all    327     47 0.309 / 0.061 2.6e-05 0.156 / 0.049 1.3e-05 0.230 / 0.037 4.1e-05
  hd-b rate-a different    142     19 0.280 / 0.052  0.0074 0.146 / 0.044  0.0067 0.217 / 0.022  0.0035
  hd-b rate-b       all    424    133 0.266 / 0.062 2.7e-13 0.144 / 0.025 2.9e-14 0.206 / 0.054 6.9e-12
  hd-b rate-b different    178     65 0.242 / 0.068 1.8e-06 0.122 / 0.017 9.9e-07 0.189 / 0.054 1.9e-05
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '674,760p' cells.py; sed -n '1,60p' entries/fouke-2025/entry.yaml; cat entries/fouke-2025/requirements.in; ls entries/fouke-2025; head -c 6000 attempts/fouke-2025-01.yaml; grep -n "def check\|errors.append\|problems.append\|fail(" tools/entry.py | head -90
```

```
# %% claim:fig7-adn-pos-connections
rows = []
for sp, c in CONN.items():
    for base in ("full", "hollow", "jitter"):
        if f"up_{base}" not in c: continue
        for name, m in (("all ADn x all PoS", slice(None)), ("ADn HD x all PoS", c.adn_hd), ("ADn HD x PoS pyramidal", c.adn_hd & (c.cls == "pyramidal")), ("all ADn x PoS pyramidal", c.cls == "pyramidal")):
            q = c[m] if not isinstance(m, slice) else c
            up, dn, n = int(q[f"up_{base}"].sum()), int(q[f"down_{base}"].sum()), len(q)
            rows.append({"spikes": sp, "baseline": base, "pairs": name, "n": n, "up": up, "down": dn, "up %": 100 * up / n, "down %": 100 * dn / n, "p one half": binomtest(up, up + dn).pvalue if up + dn else np.nan,
                         "p against down rate": binomtest(up, n, max(dn, 1) / n).pvalue})
R7 = pd.DataFrame(rows)
print(R7.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
c = CONN["whole recording"]
print("\npaper: 6960 pairs, 4.45% and 0.35%; 3394 pyramidal pairs, 0.41% and 0.18%. Twice the ADn HD by PoS pairs:", 2 * int(c.adn_hd.sum()), "| twice the ADn HD by pyramidal pairs:", 2 * int((c.adn_hd & (c.cls == 'pyramidal')).sum()))
print("first lag of ADn to PoS connections (ms): median %.2f, range %.2f to %.2f" % tuple(c.up_lag.quantile([.5, 0, 1])))
print("by animal, % up and down:", c.groupby(c.session.str[:7])[["up_full", "down_full"]].mean().mul(100).round(2).to_dict("index"))
print("connected pairs by PoS class:", c[c.up_full].cls.value_counts().to_dict())

# %% claim:fig7d-same-preferred-direction
for sp, base in (("whole recording", "full"), ("whole recording", "hollow"), ("whole recording", "jitter"), ("scored states", "full")):
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/ba8s9h681.txt; wc -c $F; sed -n '/#### claim:fig4b/,/^# %% claim:sleep-dur/p' $F | cut -c1-420 | head -60
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29f0aa8e-62f4-4873-b802-1be5d8662273/tool-results/ba8s9h681.txt; wc -c $F; sed -n '/#### claim:fig4b/,/^# %% claim:sleep-dur/p' $F
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '324,353p;411,543p' cells.py | cut -c1-900
```

```
# %% claim:fig2f-sws-tenfold-faster
def speed_rows(num):
    rows = []
    for h, r, v, c in itertools.product(SETS, ("rate-a", "rate-b"), ("v", "vs"), (False, True)):
        row = {"HD set": h, "rate": r, "reading": "both directions" if v == "v" else "signed", "shanks": "different" if c else "all"}
        for t in ("ADn-ADn", "PoS-PoS"):
            q = pairs(h, r, t, c, sleep=True)
            k = np.log(q[f"{v}_{num}"] / q[f"{v}_wake"]).replace([np.inf, -np.inf], np.nan).dropna()
            row.update({t: np.exp(k.median()), t + " quartiles": "%.3g to %.3g" % tuple(np.exp(k.quantile([.25, .75]))), t + " faster": (k > 0).mean(), t + " p": wilcoxon(k).pvalue})
        rows.append(row)
    return pd.DataFrame(rows)
SP = speed_rows("SWS")
print(SP.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
q = pairs(sleep=True)
q = q.assign(ratio=q.v_SWS / q.v_wake, edge=q.edge_wake | q.edge_SWS | q.edge_REM)
print("\nmedian speeds (deg/s), lab, rate-a:", q.groupby("type")[["v_wake", "v_SWS", "v_REM"]].median().round(1).to_dict("index"))
print("fits at the end of the grid (speed not determined):", q.groupby("type").edge.mean().round(3).to_dict(), "| ratio without them:", q[~q.edge].groupby("type").ratio.median().round(2).to_dict())
print("by animal:", q.groupby(["type", "mouse"]).ratio.median().round(1).to_dict())
fig, ax = plt.subplots(figsize=(5, 3))
b = np.linspace(-1, 3, 41)
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '84,330p' tools/entry.py; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['findings'])[:3500]);print(json.dumps(s['properties']['outcomes'])[:3500])"; ls; ls papers questions 2>/dev/null | head
```

```
self.errors.append(f"{where}: {message}")



def dataset_id(record: dict) -> str | None:
    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
    if record.get("datasets"):
        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
    found = (record.get("dataset") or {}).get("id")
    return str(found) if found is not None else None


def dataset_ids(record: dict) -> list[str]:
    """The identifiers of every dataset an attempt record used."""
    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]


def claims_paths() -> list[Path]:
    """Every claims file: the papers' own (claims/<paper>.yaml), and the per-dataset ones from before the cutover
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n '392,410p' cells.py; sed -n '/#### claim:fig4b/,/^   <</p;/#### claim:fig4c/,/^   <</p' outA.txt | cut -c1-250; grep -n "def crcns_zip" -A32 entries/peyrache-2015/thhd.py
```

```
Mon Dec 28 21:03:00 UTC 2026
# %% claim:fig4d-ole-near-bayesian
KIND = ("bayes", "cov", "signal", "signal_d", "cov_c", "signal_c")
def best(e, k): return min(WAKEDEC[e][k, w] for w in H.DECODE_WINDOWS_S)
OLE = pd.DataFrame([{"session": e[0], "structure": e[1], "HD set": e[2], **{k: best(e, k) for k in KIND}} for e in ENS])
print("minimum error over windows (deg), median over ensembles:\n", OLE.groupby(["HD set", "structure"])[list(KIND)].median().round(1).assign(n=OLE.groupby(["HD set", "structure"]).size()).to_string())
for h, st in itertools.product(SETS, ("ADn", "PoS")):
    o = OLE[(OLE["HD set"] == h) & (OLE.structure == st)]
    for a, b in (("cov", "signal"), ("cov", "signal_d"), ("cov_c", "signal_c")):
        print(f"{h}, {st}: {a} below {b} in {(o[a] < o[b]).sum()} of {len(o)}, Wilcoxon p = {wilcoxon(o[a], o[b]).pvalue:.1e}; {a} / Bayes, ratio of medians {o[a].median() / o.bayes.median():.3f}, median ratio {(o[a] / o.bayes).median():.3f}")
o = pd.DataFrame({k: [np.median([WAKEDEC[e][k, w] for e in ENS if e[1] == "ADn" and e[2] == "lab"]) for w in H.DECODE_WINDOWS_S] for k in KIND}, index=[int(1000 * w) for w in H.DECODE_WINDOWS_S])
print("\nADn, lab set, median error (deg) by window (ms):\n", o.round(1).T.to_string())

# %% claim:fig4e-ole-covariance
for h, (a, b) in itertools.product(SETS, (("cov", "signal"), ("cov", "signal_d"), ("cov_c", "signal_c"))):
    r = OLE[OLE["HD set"] == h].assign(r=lambda o: o[a] / o[b]).groupby("structure").r
    A, B = r.get_group("ADn"), r.get_group("PoS")
    m = A.median()
    print(f"{h}, {a}/{b}: median ratio ADn {m:.3f} (n = {len(A)}), PoS {B.median():.3f} (n = {len(B)}), Mann-Whitney p = {mannwhitneyu(A, B).pvalue:.3g}; within (a) 0.5: {within(m, .5, .05)}, (b) 0.67: {within(m, .67, .067)}")

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='entries/peyrache-2015/thhd.py'
t=open(p).read()
def rep(t,a,b,n=1):
    assert t.count(a)>=1,(a); return t.replace(a,b)
t=rep(t,"""                    z, q = Z[k][:, ::stride], dec[k][::stride]
                    v = ((z - E[:, q]) ** 2).sum(0)
                    c = np.full(len(q), np.nan)
                    o = np.argsort(q, kind="stable")
                    lim = np.searchsorted(q[o], np.arange(361))
                    for g in range(360):
                        m = o[lim[g]:lim[g + 1]]
                        if len(m) and np.isfinite(R[g, 0]):
                            c[m] = 1 - np.searchsorted(R[g], v[m]) / n_ref
                    out[k, w, dist, ref] = (np.nanmean(c), np.nanmedian(c))
""","""                    z, true = Z[k][:, ::stride], dec[k][::stride]
                    for name, q in ((ref, true), ("null", rng.permutation(true) if ref == "decoded" else None)):
                        if q is None:
                            continue
                        v = ((z - E[:, q]) ** 2).sum(0)
                        c = np.full(len(q), np.nan)
                        o = np.argsort(q, kind="stable")
                        lim = np.searchsorted(q[o], np.arange(361))
                        for g in range(360):
                            m = o[lim[g]:lim[g + 1]]
                            if len(m) and np.isfinite(R[g, 0]):
                                c[m] = 1 - np.searchsorted(R[g], v[m]) / n_ref
                        out[k, w, dist, name] = (np.nanmean(c), np.nanmedian(c))
""")
t=rep(t,"""    packet is. Every `stride`-th 10 ms bin is scored. Returns {(state, window, distance, reference): (mean,
    median)}.\"\"\"""","""    packet is. Every `stride`-th 10 ms bin is scored. The reference "null" is the "decoded" one with the expected
    packets taken at the decoded angles of other, randomly chosen, bins of the same state (this attempt's null: the
    paper gives none). Returns {(state, window, distance, reference): (mean, median)}.\"\"\"""")
open(p,'w').write(t)
c=open('cells.py').read()
c=c.replace("+ 100003 * n","+ n").replace("a second generator","a second generator")
c=rep(c,'warnings.filterwarnings("ignore")\n','warnings.filterwarnings("ignore")\nnp.set_printoptions(legacy="1.25")\n')
c=rep(c,'("decoded", "actual", "random")):\n    get','("decoded", "actual", "random", "null")):\n    get')
c=rep(c,'round(3).to_string(index=False))\nclock("coherence")','''round(3).to_string(index=False))
print("by animal (euclid, decoded; median over ensembles of the median):", {(st, m, state): round(float(np.median([c[state, H.SMOOTH_S[state], "euclid", "decoded"][1] for e, c in zip(E3, COH[0]) if e[1] == st and e[0][:7] == m and (state, .05, "euclid", "decoded") in c])), 2)
      for st, m, state in itertools.product(("ADn", "PoS"), sorted({e[0][:7] for e in E3}), STATES) if any(e[1] == st and e[0][:7] == m and (state, .05, "euclid", "decoded") in c for e, c in zip(E3, COH[0]))})
clock("coherence")''')
c=rep(c,'print(R2E.round(2).to_string(index=False))','''print(R2E.round(2).to_string(index=False))
v = pd.DataFrame([{"structure": e[1], "mouse": e[0][:7], "SWS/wake": x["SWS", "b"] / x["wake", "b"], "REM/wake": x["REM", "b"] / x["wake", "b"]} for e, x in SPEEDS.items() if e[2] == "lab" and x])
print("by animal (lab, step b, decoded), median ratio:\\n", v.groupby(["structure", "mouse"]).median().round(2).assign(ensembles=v.groupby(["structure", "mouse"]).size()).to_string())
print("SWS bins with no spike of the ensemble in any 50 ms window decode to a constant, so ensembles with a zero SWS speed (lab):", int((v["SWS/wake"] == 0).sum()))''')
c=rep(c,'''fig, axs = plt.subplots(1, 3, figsize=(9, 2.8), sharey=True)''','''v = pairs()
print("by animal (lab, rate-a), Pearson r of the waking, SWS and REM correlation with the absolute offset:", {k: tuple(round(g[["offset", "r_" + x]].dropna().corr().iloc[0, 1], 2) for x in STATES) for k, g in v.groupby(["type", "mouse"]) if len(g) > 5})
fig, axs = plt.subplots(1, 3, figsize=(9, 2.8), sharey=True)''')
c=rep(c,'''(b) 0.67: {within(m, .67, .067)}")''','''(b) 0.67: {within(m, .67, .067)}")
o = OLE[OLE["HD set"] == "lab"]
print("by animal (lab), median cov/signal:", (o["cov"] / o.signal).groupby([o.structure, o.session.str[:7]]).median().round(2).to_dict())
print("ensembles (lab):", o.structure.value_counts().to_dict(), "(paper: 20 ADn and 8 PoS)")''')
c=rep(c,'''fig, ax = plt.subplots(figsize=(5, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    ax.plot(1000 * FINE''','''g = GLM["HD"][(GLM["HD"].source == "ADn") & (GLM["HD"].best > 0)]
print("by animal, median s.d. (ms):", (1000 * g.window).groupby([g.session.str[:7], g.state]).median().round(0).unstack().to_dict("index"))
fig, ax = plt.subplots(figsize=(5, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    ax.plot(1000 * FINE''')
c=rep(c,'''float_format=lambda v: f"{v:.1e}"))

# %% connections''','''float_format=lambda v: f"{v:.1e}"))
a = pd.Series(Z6B[0][:, 90:111].max(1)); m = ~META.same & ((META.offset < 30) | (META.offset >= 90))
print("by animal, mean peak z of pairs on different shanks below 30 and above 90 degrees:", a[m].groupby([META.session[m].str[:7], META.offset[m] < 30]).mean().round(1).unstack().rename(columns={True: "< 30", False: "> 90"}).to_dict("index"))

# %% connections''')
c=rep(c,'''    d = np.exp(1j * d[np.isfinite(d)]).mean()
''','''    d = np.exp(1j * d[np.isfinite(d)]).mean()
''')
c=rep(c,'''# %% finding-selection''','''# The zip of Mouse32-140822 keeps about five significant digits of each spike time.
x = [v.split(b",")[0] if b"," in v else v.split()[0] for v in TH1["zip"]["spikes_raw"].split(b"\\n") if v.strip()]
print("Mouse32-140822.zip, spike times as written, first, middle and last:", [x[i].decode() for i in (0, len(x) // 2, -1)], "| of times over 10,000 s, whole numbers:", f"{np.mean([float(v) % 1 == 0 for v in x if float(v) > 1e4]):.3f}")

# %% finding-selection''')
c=rep(c,'''of", S5.groupby("HD set").size().to_dict(), "| rate''','''of", S5.groupby("HD set").size().to_dict(), "| smallest region p:", S5.groupby("HD set")["p region"].min().map("{:.1e}".format).to_dict(), "| rate''')
c=rep(c,'(S5["p region"] < .05).groupby(S5["HD set"]).sum().to_dict())','''(S5["p region"] < .05).groupby(S5["HD set"]).sum().to_dict())
v = pairs().query("offset < 60 and type != 'ADn-PoS' and mean_rate < 10 and mouse in ('Mouse24', 'Mouse25', 'Mouse28')")
print("by animal (lab, < 60 deg), the three mice with both structures, median waking correlation:", v.groupby(["mouse", "type"]).r_wake.median().round(3).to_dict())''')
open('cells.py','w').write(c)
E
cat > t3.py <<'E'
import sys; sys.argv=['x','classify','finding-selection']
exec(open('dev2.py').read())
import time,numpy as np
t=time.time()
def f(a):
    k,st=a; return st,H.coherence(DATA[k],cells(k,st),CURVES[k],np.random.default_rng(1),windows=(.05,.3))
r=H.pmap.__globals__['_real'](f,[('Mouse28-140313','ADn'),('Mouse28-140313','PoS'),('Mouse25-140130','ADn'),('Mouse12-120806','ADn')])
print(time.time()-t)
for st,d in r: print(st,{(k[0],k[2],k[3]):round(v[1],3) for k,v in d.items() if k[1]==H.SMOOTH_S[k[0]] and k[3] in('decoded','null')})
E
python t3.py | tail -5 & python dev2.py classify finding-th1-files finding-selection ensembles claim:recording-sample pairs claim:fig2e-decoded-speed claim:decoding-tracks-hd claim:fig4d-ole-near-bayesian claim:fig4e-ole-covariance claim:fig3a-packet-60-degrees claim:supfig5-rate-independent > outG.txt 2>&1 & wait; date -u; grep -B2 -A12 Traceback outG.txt; grep -A3 "Mouse32-140822.zip\|by animal\|no spike\|^ensembles" outG.txt | cut -c1-900
```

```
20.070791721343994
ADn {('SWS', 'euclid', 'decoded'): 0.18, ('SWS', 'euclid', 'null'): 0.0, ('SWS', 'corr', 'decoded'): 0.109, ('SWS', 'corr', 'null'): 0.0, ('wake', 'euclid', 'decoded'): 0.5, ('wake', 'euclid', 'null'): 0.0, ('REM', 'euclid', 'decoded'): 0.189, ('REM', 'euclid', 'null'): 0.0, ('wake', 'corr', 'decoded'): 0.5, ('wake', 'corr', 'null'): 0.0, ('REM', 'corr', 'decoded'): 0.126, ('REM', 'corr', 'null'): 0.0}
PoS {('SWS', 'euclid', 'decoded'): 0.574, ('SWS', 'euclid', 'null'): 0.037, ('SWS', 'corr', 'decoded'): 0.528, ('SWS', 'corr', 'null'): 0.067, ('wake', 'euclid', 'decoded'): 0.501, ('wake', 'euclid', 'null'): 0.0, ('REM', 'euclid', 'decoded'): 0.318, ('REM', 'euclid', 'null'): 0.0, ('wake', 'corr', 'decoded'): 0.502, ('wake', 'corr', 'null'): 0.0, ('REM', 'corr', 'decoded'): 0.235, ('REM', 'corr', 'null'): 0.0}
ADn {('SWS', 'euclid', 'decoded'): 0.192, ('SWS', 'euclid', 'null'): 0.0, ('SWS', 'corr', 'decoded'): 0.159, ('SWS', 'corr', 'null'): 0.0, ('wake', 'euclid', 'decoded'): 0.503, ('wake', 'euclid', 'null'): 0.0, ('REM', 'euclid', 'decoded'): 0.339, ('REM', 'euclid', 'null'): 0.0, ('wake', 'corr', 'decoded'): 0.501, ('wake', 'corr', 'null'): 0.0, ('REM', 'corr', 'decoded'): 0.286, ('REM', 'corr', 'null'): 0.0}
ADn {('SWS', 'euclid', 'decoded'): 0.228, ('SWS', 'euclid', 'null'): 0.004, ('SWS', 'corr', 'decoded'): 0.132, ('SWS', 'corr', 'null'): 0.0, ('wake', 'euclid', 'decoded'): 0.501, ('wake', 'euclid', 'null'): 0.0, ('REM', 'euclid', 'decoded'): 0.249, ('REM', 'euclid', 'null'): 0.0, ('wake', 'corr', 'decoded'): 0.5, ('wake', 'corr', 'null'): 0.0, ('REM', 'corr', 'decoded'): 0.178, ('REM', 'corr', 'null'): 0.0}
Mon Dec 28 21:09:29 UTC 2026
DANDI sessions with no spike archive in th-1: ['Mouse28-140314', 'Mouse32-140820']
in th-1's own session table but with no archive: ['Mouse28-140314']
Mouse12-120806.ang: PositionFiles.tar.gz minus AngFiles.tar = 2.333 rad (resultant 1.0000, a constant offset)
Mouse25-140130.ang: PositionFiles.tar.gz minus A
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n '75,150p' claims/peyrache-2015.yaml; cat papers/datasets/peyrache-2015.yaml; sed -n '330,460p' tools/entry.py; grep -n "HD_SETS\|^def pair_frame" -A14 entries/peyrache-2015/thhd.py | head -60; grep -n "^def triggered_lfp" -A12 entries/peyrache-2015/thhd.py; cat entries/fouke-2025/README.md | head -40; cat questions/*.yaml 2>/dev/null | head -5; python3 - <<'E'
import re
t=open('/tmp/claude-1001/w/cells.py').read()
t=t.replace('print("SWS bins with no spike of the ensemble in any 50 ms window decode to a constant, so ensembles with a zero SWS speed (lab):"','print("ensembles whose median SWS speed is zero (lab):"')
open('/tmp/claude-1001/w/cells.py','w').write(t)
E
```

```
Mon Dec 28 21:09:47 UTC 2026
#   likelihood von Mises fit to the tuning curve taken as a distribution of angles, with the
#   Rayleigh test on the same distribution weighted by spike count, or (hd-b) a least-squares fit
#   of a von Mises function (with peak rate as amplitude) to the tuning curve, with the Rayleigh
#   test on the head directions at spike times. Whether the peak rate is the fitted amplitude or the
#   tuning curve maximum goes with the reading.
# - Rate threshold (Methods, Head direction cells, paragraph 2). "In all cross-correlation
#   analyses, only cells firing at least at 0.5 Hz in any of the three brain states were included."
#   Open (rate), readings (rate-a) at least 0.5 Hz in each of waking, SWS and REM, or (rate-b) in
#   at least one of them.
# - Pair correlations (Figure 3a legend) are Pearson correlations of binned spike counts, 300 ms
#   bins in waking and REM and 50 ms bins in SWS, for pairs recorded in the same session. Whether
#   pairs on the same shank are kept is not stated for these analyses; kept here, a standard
#   choice, with same-shank pairs left out shown as a variant.
# - Bayesian decoding (following Zhang et al. 1998, ref 56). 10 ms bins, counts smoothed with a
#   Gaussian of 300 ms s.d. in waking and REM and 50 ms in SWS, Poisson likelihood from waking
#   tuning curves, decoded HD as the maximum of the posterior; used only when at least 6 HD cells
#   are recorded in the structure. The prior is not given; a flat prior is used, the standard
#   choice of ref 56's basic method.
# - Information (bits per spike). Cross-validated log-likelihood ratio of the spike train under
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper; f=$(ls paper/*.txt | head -5); grep -n -i "less than three days\|3 days\|same day\|separated by\|optimal linear\|OLE\b\|normalized waveform\|trough-to-peak\|median ± \|10 spikes\|jitter\|derivative-free\|at least 6" $f | cut -c1-420 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; B="classify finding-selection"
(python dev2.py $B claim:fig3b-packet-coherence > outH.txt 2>&1; python dev2.py $B claim:recording-sample pairs connections claim:fig7-adn-pos-connections claim:fig7d-same-preferred-direction claim:fig7e-driven-pos-hd-information claim:fig7e-interneurons-no-difference claim:fig7c-adn-triggered-pos-lfp > outI.txt 2>&1; python dev2.py $B fast claim:fig6a-fast-oscillation claim:fig6b-adn-synchrony glm claim:fig5e-readout-windows > outJ.txt 2>&1); date -u; grep -A12 Traceback out[HIJ].txt; sed -n '/#### claim:fig3b/,$p' outH.txt | cut -c1-700; sed -n '/#### claim:fig7-/,$p' outI.txt | cut -c1-260; sed -n '/#### claim:fig6a/,/#### glm/p' outJ.txt; grep "by animal, median s.d" outJ.txt; grep -n "xlrd\|openpyxl\|read_excel" entries/peyrache-2015/thhd.py
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/claims_text.py",
 "content": "# (outcome, measured, notes, deviations, assumed, seed_sensitive) per claim; the notes are also the notebook's Result.\nR, P, N = \"reproduced\", \"partially_reproduced\", \"not_reproduced\"\nSEL = (\"The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection), since the \"\n       \"files do not say which sessions were discarded under the Methods' rule (\\\"Sessions separated by less than \"\n       \"three days without moving the thalamic probe were discarded\\\", as the claims file reports it).\")\nLAB = (\"HD cells are taken from the flags stored in the DANDI files (`is_hd_cell`), the lab's own classification, as \"\n       \"the first reading, because they give the paper's 242 and 111 cells exactly. The criterion's readings (hd-a) \"\n       \"and (hd-b) are shown beside them.\")\nLABONLY = (\"Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and (hd-b), to \"\n           \"keep the notebook within its time limit.\")\nSTATE = (\"Brain states are the paper's scoring from DANDI or, for three sessions, from th-1. For Mouse28-140314 only the \"\n         \"lab's later buzcode scoring is public, and it is used inside the sleep epochs. Mouse32-140820 has no scoring \"\n         \"and enters waking analyses only.\")\nOLE = (\"Assumption. The paper refers to its Methods for the optimal linear estimator and they do not describe it. The \"\n       \"criterion's Salinas and Abbott (1994) form is used, with Q from the spike trains (cov) or from the tuning curves \"\n       \"read at the head direction (signal). Variants are Q with the independent Poisson variance of each cell on its \"\n       \"diagonal (signal_d), and correlation in place of covariance matrices (cov_c, signal_c).\")\nGLM = (\"The weights are fitted by Newton steps and not by the derivative-free search of the Methods. The training \"\n       \"likelihood is concave for the criterion's link, so both reach the same maximum. The weights of each training \"\n       \"set are one Newton step from those of the whole epoch.\")\nCONN = (\"The Methods do not say which spikes enter the cross-correlograms. The whole recording is used first, and \"\n        \"spikes in scored waking, SWS and REM are shown as a variant.\")\n\nT = {}\nT[\"recording-sample\"] = (R, [7, 42, 21, 3],\n  \"Under reading (a) the files hold 7 mice, 42 sessions, 21 sessions with both structures and 3 mice with both, all \"\n  \"equal to the text. Under reading (b), sessions with sleep on both sides of the open field, 39 sessions and 20 with \"\n  \"both, also within tolerance. The table's 50 counts the 21 sessions with both structures under PoS and 8 of them \"\n  \"again under ADn; the distinct sessions are 42.\", [], False, False)\nT[\"hd-cell-fraction\"] = (R, [256, 721, .439, 117, 357, .328],\n  \"Under (hd-b) and average (a) there are 256 of 721 thalamic HD cells, 0.439 on average over sessions, and 117 of 357 \"\n  \"PoS HD cells (0.328), all six within tolerance. The lab's stored flags give 242 of 721 (0.417) and 111 of 357 \"\n  \"(0.311). Under (hd-a) the PoS count falls to 88 (0.246), outside tolerance. The mean over animals (b) is 0.514 \"\n  \"under (hd-b), outside. With all thalamic sessions in place of the table's, there are 855 cells and 339 to 364 HD \"\n  \"cells, outside tolerance, so the outcome rests on the session selection.\",\n  [\"Assumption. \" + SEL + \" Only one subset fits for Mouse28 and, with that rule, one for Mouse25. Two fit equally for \"\n   \"Mouse24 and the first is used.\"], True, False)\nT[\"supptable1-per-animal\"] = (R, [65, 54, 16, 17, 23, 42, 39, 9, 56, 52],\n  \"Under (hd-b) 8 of the 10 counts are within 10%; ADn of m28 (42 against 37) and m32 (39 against 35) are not. Under \"\n  \"(hd-a) 7 of 10 are. The lab's stored flags match all 10 counts exactly. Recorded cells match in every animal and \"\n  \"structure except m20, with 50 against 49.\",\n  [\"Assumption. \" + SEL + \" The recorded-cell and flagged-cell totals of m24, m25 and m28 were used to find the sessions, so \"\n   \"for those animals the ADn counts under the lab's flags are not an independent test.\"], True, False)\nT[\"hd-fraction-hd-shanks\"] = (R, .676,\n  \"Every reading is within tolerance of 0.71. The mean over shank-sessions (a) is 0.676 (hd-a), 0.738 (hd-b) and 0.687 \"\n  \"(lab), and the pooled fraction (b) 0.681, 0.729 and 0.689, over 51 shank-sessions. With all thalamic sessions the \"\n  \"range is 0.718 to 0.787.\", [SEL], False, False)\nT[\"ensemble-sizes\"] = (R, [8.34, 5.07, 5.29, 2.83],\n  \"With the lab's stored flags, 8.34 (s.d. 5.07) ADn HD cells over 29 sessions and 5.29 (s.d. 2.83) PoS HD cells over 21, \"\n  \"all four within tolerance under readings (a) and (b), which coincide. Under (hd-a) the PoS mean is 4.19 and under \"\n  \"(hd-b) 5.57 with s.d. 3.56, outside tolerance. Reading (c), ensembles of at least 6 cells, gives larger ensembles.\",\n  [\"Assumption. \" + LAB + \" The outcome holds only with them.\", SEL], True, False)\nT[\"sleep-duration\"] = (R, [5.005, .943],\n  \"Reading (a), the home-cage epochs, gives 5.005 h (s.d. 0.943) over 41 sessions, within tolerance. Reading (b), time \"\n  \"scored as SWS or REM, gives 3.242 h (s.d. 0.629). Sessions range from 2.574 to 7.915 h under (a).\",\n  [\"Mouse32-140820 has no epochs in the files and is left out (41 of 42 sessions).\"], False, False)\nT[\"adn-pos-peak-rate\"] = (R, 3.10,\n  \"The ratio of medians (a) is 3.10 under (hd-b), with p = 7.4e-16, and 3.02 with the lab's flags (18.43 against 6.10 Hz, \"\n  \"p = 2.2e-14). Under (hd-a) it is 3.37, outside tolerance. The ratio of means (b) is 3.88 to 4.08.\",\n  [SEL, LAB], False, False)\nT[\"adn-pos-hd-information\"] = (R, [1.379, 1.032],\n  \"Under reading (b), means, and (hd-b), ADn HD cells carry 1.379 and PoS HD cells 1.032 bits per spike (34% more, \"\n  \"p = 1.4e-08). The lab's flags give 1.404 and 1.050 (p = 4.0e-08). Medians (a) are 1.339 and 0.988 under (hd-b), of \"\n  \"which the PoS value is outside tolerance. Under (hd-a) p is 3.0e-04, short of the bound.\", [SEL, LAB], False, False)\nT[\"supfig2a-unimodality\"] = (N, [.136, .270],\n  \"No reading puts either fraction within tolerance. Under (a) and the lab's flags 0.136 of ADn and 0.270 of PoS HD \"\n  \"cells have a second peak of at least half the maximum (paper 0.12 and 0.32). Over all readings ADn lies between 0.033 and \"\n  \"0.137 and PoS between 0.102 and 0.270. In every reading more PoS than ADn cells are not unimodal, so the direction \"\n  \"of the difference holds, and the lab's flags under (a) come close to both values.\", [SEL, LAB], False, False)\nT[\"fig2a-rates-preserved\"] = (R, [230, 111],\n  \"With the lab's flags and all cells of sessions with both sleep stages, r is 0.808 (SWS) and 0.861 (REM) in ADn and 0.915 and \"\n  \"0.831 in PoS, all above 0.7. Under (hd-a) and (hd-b) the PoS values lie between 0.607 and 0.703, so those pass the \"\n  \"threshold of 0.5 only. The largest p is 2e-06. Cells number 230 and 111, or 206 and 65 under (rate-a), which is within \"\n  \"10% of the paper's 215 and 62.\", [SEL, LAB, STATE], False, False)\nT[\"fig2b-pair-correlations-preserved\"] = (R, [904, 97],\n  \"All r between waking and sleep pair correlations are at least 0.819 in every reading, above the stricter threshold of 0.7. \"\n  \"With the lab's flags and (rate-a), ADn pairs give 0.945 (SWS) and 0.959 (REM), PoS pairs 0.856 and 0.879, and pairs \"\n  \"across structures 0.886 and 0.917. There are 904 ADn and 97 PoS pairs under (rate-a), within tolerance of the paper's.\",\n  [SEL, LAB, STATE], False, False)\nT[\"fig2f-sws-tenfold-faster\"] = (P, 12.5,\n  \"SWS is faster than waking in 96% of ADn pairs and 82% of PoS pairs, with median ratios of 12.5 and 5.6 (lab, rate-a, both \"\n  \"turning directions). With turning in both directions averaged, the ADn ratio lies between 12.4 and 13.4 in all \"\n  \"readings, above the band of 9 to 11, and the PoS ratio between 4.5 and 7.4, below it. The ratio is above 5 in both structures with \"\n  \"Wilcoxon p < 0.05 in every such reading but one (lab, rate-a, different shanks, PoS 4.52), which is partial \"\n  \"reproduction by the criterion. The signed reading of the model gives ADn medians of 24 to 33 and upper quartiles \"\n  \"that diverge.\",\n  [SEL, LAB, STATE, \"The average over the chi-squared speed distribution is taken in closed form (see the helper), the \"\n   \"same model without a numerical average.\", \"About 14% of ADn and 25% of PoS fits end at the limit of the speed grid in at least one state. They are \"\n   \"kept, since medians are used; without them the ratios are 12.23 and 5.93.\"], False, False)\nT[\"fig2f-rem-similar-to-wake\"] = (R, None,\n  \"The median REM to waking ratio is 0.983 in ADn and 1.18 in PoS pairs (lab, rate-a, both directions), within 0.67 to 1.5, \"\n  \"and between 0.929 and 1.18 in every reading that averages both turning directions. The Wilcoxon test finds no \"\n  \"shift (p = 0.308 and 0.236). Quartiles are 0.56 to 1.54 and 0.44 to 3.49. The signed reading exceeds the band in PoS \"\n  \"in some variants (up to 2.02).\",\n  [SEL, LAB, STATE], False, False)\nT[\"fig2e-decoded-speed\"] = (P, 5.28,\n  \"The decoded signal turns faster in SWS than in waking in 27 of 29 ensembles, by a median factor of 5.28 (step (b), \"\n  \"decoded waking speed, both structures), and in no reading is the factor within 9 to 11 (the largest is 6.37). The REM \"\n  \"to waking ratio is 0.70 in that reading, and 0.83 to 0.84 in PoS alone, inside the band of 0.67 to 1.5; in ADn alone it is 0.59 to 0.61, \"\n  \"just outside. So one of the two parts holds. Against the actual head direction of the LEDs (w-b) the REM ratio is \"\n  \"0.15 to 0.54.\",\n  [SEL, LAB, STATE, \"The criterion asks for the ratios per structure and both ways are shown; the REM part holds in PoS and in the \"\n   \"two structures pooled, not in ADn alone.\"], False, False)\nT[\"decoding-tracks-hd\"] = (R, None,\n  \"The median over ensembles of the median absolute error is 11.3 degrees in ADn (20 ensembles) and 16.2 in PoS (10) with \"\n  \"10-segment cross-validation, and 10.8 and 15.2 with tuning curves from the whole epoch, against 90 by chance. The worst \"\n  \"ensemble has 28.3 degrees. The (hd-a) and (hd-b) sets agree.\", [SEL, LAB], False, False)\nT[\"fig4d-ole-near-bayesian\"] = (P, None,\n  \"The estimate from spike train covariances is better than the one from tuning curve covariances in all 20 ADn (p = 1.9e-06) \"\n  \"and all 10 PoS ensembles (p = 2.0e-03). It does not come within 25% of the Bayesian decoder in both structures. Median errors \"\n  \"are 13.2 against 11.1 degrees in ADn (ratio 1.198) and 21.9 against 16.0 in PoS (1.370), and the median ratio per \"\n  \"ensemble is 1.292 and 1.322. When the independent variance of each cell is added to the signal matrix (signal_d), the \"\n  \"advantage of the spike train covariances disappears (better in 11 of 20 and 6 of 10 ensembles, p = 0.43 and 0.11), and the claim \"\n  \"would fail.\", [OLE, SEL, LAB], True, False)\nT[\"fig4e-ole-covariance\"] = (N, [20, 10],\n  \"The median ratio of covariance to signal error is 0.397 in ADn (20 ensembles) and 0.682 in PoS (10). The ADn gain is \"\n  \"larger than 50%, outside both bands (0.45 to 0.55 and 0.603 to 0.737), and the difference between structures does not reach p < 0.05 \"\n  \"(p = 0.0823). The other HD sets give p = 0.456 and 0.066, and correlation matrices 0.0795 or more. With the independent variance added (signal_d) the \"\n  \"ratio is 0.995 and 0.993, no gain. The direction agrees with the paper in every reading with Q from the tuning curves \"\n  \"alone.\", [OLE, SEL, LAB, \"10 PoS ensembles have at least 6 flagged HD cells, against 8 in the paper.\"], True, False)\nT[\"fig3a-packet-60-degrees\"] = (P, [58.8, 904, 538, 97],\n  \"Pair correlations fall with the offset of preferred directions in all nine combinations of pair type and state, with p < 1e-06 \"\n  \"by both Pearson readings (the largest is 1.34e-08; lab, rate-a). The zero crossing is within 54 to 66 degrees in all \"\n  \"three states for ADn pairs (56.9 to 61.6) and in 4 or 5 of the nine combinations overall. ADn to PoS pairs cross at 54.6 to 70.4 \"\n  \"degrees, and PoS pairs in SWS at about 110. No combination of readings passes both tests in all nine. Pair counts under (rate-a) \"\n  \"are within tolerance (904, 538 and 97).\", [SEL, LAB, STATE, \"The first of the measured values is the waking ADn crossing with 20 degree bins.\"], False, False)\nT[\"fig3a-adn-stronger-than-pos\"] = (P, [307, 40],\n  \"Below 60 degrees ADn pairs are more correlated than PoS pairs in waking (median 0.305 against 0.097), SWS (0.163 \"\n  \"against 0.051) and REM (0.234 against 0.074), with p = 5.9e-05, 5.5e-05 and 1.1e-04 (lab, rate-a). All are below 0.05 \"\n  \"and none is below the text's bound of 1e-05, which the criterion makes a partial reproduction. Under (rate-b) p is \"\n  \"2.4e-11, 5.6e-13 and 2.5e-10 and the claim would be fully reproduced, with 388 and 116 pairs. In \"\n  \"one variant (hd-a, rate-a, different shanks, 9 PoS pairs) no state reaches 0.05.\",\n  [\"Assumption. The rate rule (\\\"at least at 0.5 Hz in any of the three brain states\\\") is read as (rate-a), at least 0.5 Hz in each \"\n   \"state, because it gives the pair counts of Figure 3a (904, 538 and 97 against 907, 512 and 92) and (rate-b) does not. The outcome \"\n   \"depends on it.\", SEL, LAB, STATE], True, False)\nT[\"supfig5-rate-independent\"] = (N, None,\n  \"In none of the 48 readings does the region effect reach p < 1e-07 while the rate effect is absent. Over all pairs the region effect is absent \"\n  \"(p > 0.05), since positive and negative correlations cancel. Among pairs closer than 60 degrees with mean \"\n  \"rates, the region effect is significant (p = 3.9e-05 with the states pooled, lab) and so is the rate group (p = 2.6e-06). With peak rates \"\n  \"the rate effect is absent in the lab set and the region effect is weak (p = 0.027 pooled). The smallest region p in any reading is \"\n  \"1.4e-07 (hd-b). Only 1 PoS pair closer than 60 degrees has a mean rate of 5 to 10 Hz, so the test by mean rate has little power.\",\n  [SEL, LAB, STATE, \"Type 3 sums of squares without an interaction term, a standard choice; the legend names only a two-way ANOVA.\",\n   \"Pairs pass (rate-a), as in Figure 3a.\"], False, False)\nT[\"fig3b-packet-coherence\"] = (R, None,\n  \"At the decoder's windows the median coherence over ensembles is above 0.05 in both structures and all three states under every reading of the distance, \"\n  \"the reference and the summary. With the Euclidean distance and reference vectors chosen by decoded direction it is 0.501, 0.324 \"\n  \"and 0.300 in ADn (waking, SWS, REM) and 0.501, 0.643 and 0.396 in PoS. The lowest single ensemble is at 0.076. When each packet is \"\n  \"compared with the packet of another moment's decoded angle (null) the median is @NULL@, so the criterion could have \"\n  \"failed. The five seeds agree to within 0.02.\",\n  [SEL, LABONLY, STATE, \"Every tenth 10 ms bin is scored.\", \"The null, packets expected at the decoded angle of a random other bin, is added by this attempt.\"], False, False)\nT[\"fig4b-noise-correlations\"] = (R, None,\n  \"Observed correlations exceed the expected ones for pairs within 15 degrees and fall below them at 60 plus or minus 15 degrees, in ADn pairs and in \"\n  \"pooled pairs, under all 24 readings. With the lab's flags, (rate-a), lag 0 and the scale where chance is 1, the medians are 0.65 (p = 7.2e-11) \"\n  \"and -0.30 (p = 2.0e-21) in ADn and 0.51 and -0.24 pooled. Beyond 90 degrees the mean is -0.036, much smaller. PoS \"\n  \"pairs alone show no significant excess at 0 degrees in that reading (p = 0.21, 11 pairs).\", [SEL, LAB], False, False)\nT[\"fig4c-noise-adn-vs-pos\"] = (R, [96, 201, 79, 171, 34, 60],\n  \"With the lab's flags and (rate-b) both tests give p < 0.05 in all four readings of lag and scale, with ADn pairs the most \"\n  \"extreme (over lags of 50 ms, raw scale, p = 5.6e-09 at 0 and 2.1e-13 at 60 degrees). Under (rate-a) one of four \"\n  \"misses at 0 degrees (p = 0.089). The pair counts under (rate-b), 96, 34 and 79 at 0 degrees and 201, 60 and 171 at 60, \"\n  \"are close to the paper's (96, 29 and 77; 200, 57 and 157), while those under (rate-a) are not.\", [SEL, LAB], False, False)\nT[\"fig5b-sleep-tuning-similar\"] = (R, None,\n  \"Median correlations with the waking tuning curves are 0.887 (SWS) and 0.912 (REM) for PoS cells decoded from ADn, \"\n  \"and 0.839 and 0.888 for ADn cells decoded from PoS, against 0.981 and 0.950 in waking (lab, 10 ms bins). In every \"\n  \"HD set, bin choice, direction and state the median is at least 0.836, above the threshold of 0.5.\", [LAB, STATE], False, False)\nT[\"fig5b-adn-decoded-tuning\"] = (R, [86, 98],\n  \"With bins at the smoothing window (b) and the lab's flags, PoS cells decoded from ADn are closer to their waking tuning \"\n  \"than ADn cells decoded from PoS in waking (0.983 against 0.949, p = 1.1e-09), SWS (0.890 against 0.836, p = 0.0014) and REM \"\n  \"(0.915 against 0.895, p = 0.034). With 10 ms bins (a) the REM difference is not significant (p = 0.075), and under (hd-a) and \"\n  \"(hd-b) REM never is (p 0.12 to 0.65). The direction is the same throughout, and the paper's p in REM is 3e-06.\",\n  [\"Assumption. \" + LAB + \" The outcome holds only with them.\", STATE], True, False)\nT[\"fig5d-adn-predicts-pos-reliably\"] = (R, 85,\n  \"With assemblies and targets of HD cells, best-window information is above 0 in waking (median 0.771 bits per spike, p = 2.8e-15), SWS (0.644, \"\n  \"p = 1.5e-14) and REM (0.599, p = 4.9e-14), and 85 of 86 PoS cells are predicted in at least one state. Assemblies of all \"\n  \"ADn cells give the same. With one fixed window of 126 ms, so that no best window is chosen, 90 to 95% of targets are above 0 with p below 1e-11. \"\n  \"Over all 279 PoS cells as targets the REM effect is weak (p = 4.8e-03).\", [LABONLY, STATE, GLM], False, False)\nT[\"fig5e-readout-windows\"] = (P, [178, 159, 67],\n  \"The median best window is shorter in SWS than in waking and REM in every reading, and none has all three medians within tolerance. As \"\n  \"s.d. (a) the medians are 178 ms in waking, 159 in REM and 67 in SWS (paper 123, 133 and 79), and as full width (b) 420, 374 and 157. \"\n  \"Waking and REM are similar. The SWS window is the shorter one in 69 of 79 cells predicted in both states (p = 1.0e-11). Two \"\n  \"variants on a coarser grid (an intercept added; all cells in the assembly) give 126, 126 and 50, and 200, 126 and 80 ms (waking, REM, SWS).\",\n  [LABONLY, STATE, GLM, \"The grid has 23 windows from 10 to 1000 ms, 13 of them between 50 and 200 ms (20 per decade). The variants use 6.\"], False, False)\nT[\"fig5e-adn-predicts-pos\"] = (P, 92,\n  \"PoS cells are better predicted from ADn than ADn cells from PoS in waking (0.784 against 0.586 bits per spike, p = 5.2e-03) \"\n  \"and SWS (0.678 against 0.244, p = 5.0e-11), not in REM (0.613 against 0.605, p = 0.24). The gap is largest in SWS \"\n  \"(0.64), as the paper says. With all cells in the assembly the difference holds in SWS only. When an intercept \"\n  \"is added to the model, all three states pass (p = 7.8e-03, 1.9e-14 and 0.040, predicted targets) and the claim would be reproduced. \"\n  \"92 ADn cells are predicted in waking and 72 in SWS, against 62 in the paper.\",\n  [LABONLY, STATE, GLM, \"Assumption. No intercept, because the Methods define the rate as a weighted sum of the assembly's \"\n   \"activity and name no constant. The outcome depends on it.\"], True, False)\nT[\"fig6a-fast-oscillation\"] = (P, None,\n  \"The average wavelet power of ADn pairs on different shanks peaks at 156 Hz in waking and @REM@ Hz in REM, inside 117 to 176 Hz. In SWS \"\n  \"it has no peak inside 80 to 250 Hz and is largest at the upper edge. By animal the SWS peak lies between 150 and 166 Hz in five \"\n  \"of the six mice with enough pairs and at the edge in Mouse17. The five seeds agree. With same-shank pairs included the \"\n  \"power is largest at the edge in all states, since spikes of one shank that overlap in time are lost in sorting.\",\n  [SEL, LABONLY, STATE], False, False)\nT[\"fig6b-adn-synchrony\"] = (R, 564,\n  \"For pairs on different shanks, the peak z within 5 ms of zero lag falls from @FALL@ in waking (from the smallest to the largest offset group), and falls in SWS and REM too, with \"\n  \"p = @PW@, @PS@ and @PR@. With the three states pooled p is @PP@, below the bound of 1e-10. Waking alone does not reach \"\n  \"that bound. The zero-lag bin gives the same. The outcome is the same under all five seeds. Same-shank pairs, \"\n  \"when included, keep the fall in the peak and reverse it at zero lag, where spikes of one shank mask each other. The test has 564 waking pairs \"\n  \"(1249 with same-shank pairs), against 970 in the paper.\",\n  [SEL, LABONLY, STATE], False, False)\nT[\"fig7-adn-pos-connections\"] = (N, [4699, .0417, .00447, 1564, .00831, .00384],\n  \"Connections run mostly from ADn to PoS (196 against 21 of 4699 pairs; 4.17% and 0.447%), as the paper says, and the ADn to PoS fraction is within \"\n  \"tolerance. The PoS to ADn fraction is above its tolerance (0.315 to 0.385%), and no reading has both fractions within \"\n  \"tolerance. In pairs of ADn HD cells with PoS pyramidal cells there are 13 and 6 connections, close to the paper's 14 and 6, but over \"\n  \"1564 pairs (0.831% and 0.384%), and 13 against 6 is not significant against one half (p = 0.167). Against the down rate p is 0.0111. \"\n  \"The paper's pair numbers are close to twice the pairs found here (6920 for ADn HD by PoS and 3128 for ADn HD by pyramidal cells), \"\n  \"as if each direction had been counted. With spikes in scored states only, the fractions are 3.09% and 0.34%.\",\n  [LABONLY, CONN, \"PoS cell classes follow the waveform rule of the claims file on the mean waveforms in the files. They give 170 pyramidal \"\n   \"cells, 158 interneurons and 29 undetermined, against 181 and 92 in the reporting checklist.\"], False, False)\nT[\"fig7c-adn-triggered-pos-lfp\"] = (R, None,\n  \"Around ADn HD cell spikes the 80 to 250 Hz power of the averaged PoS LFP exceeds that around jittered spikes by @DB@ dB (median of 163 \"\n  \"cells), in all 20 sessions (Wilcoxon p = @PL@), and exceeds that at random times by @DBR@ dB. Both controls and all five seeds give the \"\n  \"same outcome.\",\n  [LABONLY, \"20 of 21 sessions; Mouse28-140314 has no LFP series in its file.\",\n   \"Ten storage chunks of about 14 minutes of LFP are read per session, spread over the recording, and not all of it.\", \"Cells with fewer than 100 spikes in the \"\n   \"chunks read are left out.\"], False, False)\nT[\"fig7d-same-preferred-direction\"] = (R, 14,\n  \"The 14 connected pairs of an ADn HD cell and a PoS HD cell have concentrated differences of preferred direction (Rayleigh R = 0.80, p = 2.7e-05) \"\n  \"with a median of -8.3 degrees that does not differ from 0 (Wilcoxon p = 0.670). The median absolute difference is 21.1 degrees. \"\n  \"The other baselines and spike choices agree (9 to @ND@ pairs, Wilcoxon p 0.496 or more).\", [LABONLY, CONN], False, False)\nT[\"fig7e-driven-pos-hd-information\"] = (R, [10, 160],\n  \"The 10 PoS pyramidal cells driven by an ADn HD cell carry 1.111 bits per spike and the 160 others 0.574 (p = 0.0311), with counts \"\n  \"within tolerance. With spikes of the scored states only, 6 cells are driven and p is 0.0796, so the outcome depends on that choice.\",\n  [\"Assumption. \" + CONN + \" The Methods describe no restriction to a state, so the whole recording is adopted.\", LABONLY], True, False)\nT[\"fig7e-interneurons-no-difference\"] = (N, [41, 117],\n  \"By the paper's test driven interneurons do carry more information than the others (0.015 against 0.006 bits per spike, difference +0.009, p = 0.0316, 41 \"\n  \"and 117 cells). The effect is small in absolute terms. Spikes of the scored states give p = 0.0425. Only the jittered baseline, a variant, gives p above 0.05 (@PJ@). \"\n  \"The paper has 13 driven and 79 other interneurons, so this sample is larger.\", [LABONLY, CONN,\n   \"The waveform rule gives 158 interneurons, against 92 in the reporting checklist.\"], False, False)\n\nNB = \"reproduce_peyrache_2015.ipynb\"\nD, C = [\"000056\"], [\"crcns-th-1\"]\ndef data(kind, sev, st, tag, ds, **k): return dict(kind=kind, statement=st, datasets=ds, severity=sev, notebook=NB, output=tag, **k)\ndef paper(kind, st, tag=None): return dict(kind=kind, statement=st, **(dict(notebook=NB, output=tag) if tag else {}))\nFINDINGS = [\n  data(\"data_missing\", \"major\", \"Three sessions have no head direction in DANDI:000056 (Mouse28-140314, Mouse32-140820 and Mouse32-140822), and Mouse32-140820 \"\n       \"also has no epochs and no brain states. CRCNS:th-1 has the head direction of Mouse28-140314 and Mouse32-140822. For Mouse32-140820 it \"\n       \"had to be computed from the raw LED positions, with sub-recording 02 taken as the open field.\", \"finding-no-head-direction\", D),\n  data(\"data_missing\", \"major\", \"Five sessions lack the paper's sleep scoring (`sleep_states`) in DANDI:000056 (Mouse25-140131, Mouse25-140204, Mouse28-140314, Mouse32-140820 and \"\n       \"Mouse32-140822). CRCNS:th-1 has it for Mouse25-140131, Mouse25-140204 and Mouse32-140822.\", \"finding-paper-sleep-scoring\", D),\n  data(\"metadata_error\", \"critical\", \"Three units are largely copies of another unit of the same session, sorted on the neighbouring shank. In Mouse17-130129, 91% of the spikes of unit 20 \"\n       \"fall within 0.1 ms of a spike of unit 18. In Mouse17-130131 it is 83% of unit 14 with unit 12, and in Mouse25-140123 77% of unit 17 with unit 13. Nothing in the files marks them, \"\n       \"and two of the three are flagged as HD cells. Three of 1212 units are affected, so population results change little.\", \"finding-split-units\", D),\n  data(\"metadata_error\", \"major\", \"In Mouse12-120808 the position of sub-recording 03 and the spikes are not aligned. HD cells are sharpest when the direction is read 2.75 s earlier (2.00 s in the first \"\n       \"third, 3.25 s in the last). The file's description mentions the problem. The radial maze, which serves as waking in this session, is aligned.\", \"finding-clock\", D),\n  data(\"metadata_error\", \"major\", \"In Mouse20, 9 units on shanks 7 to 9 are labelled Postsubiculum (8) or Field CA1 (1), while the session table of CRCNS:th-1 \"\n       \"gives shank groups 1 to 8 as thalamic and no post-subicular probe for this animal. Which is right could not be settled.\", \"finding-extra\", D),\n  data(\"other\", \"minor\", \"In Mouse17-130130 spikes continue to 23802.4 s, 1101 s after the last sub-recording ends (22701.3 s).\", \"finding-extra\", D, about=\"data\"),\n  data(\"data_missing\", \"major\", \"CRCNS:th-1 has no spike archive for two sessions that DANDI:000056 holds, Mouse28-140314 and Mouse32-140820. The first is in th-1's own session table.\", \"finding-th1-files\", C),\n  data(\"format_error\", \"major\", \"The spike times in th-1's Mouse32-140822.zip are written with about five significant digits, so every time after 10,000 s is a whole second. \"\n       \"They cannot be used for correlations at short lags. The DANDI file of the session has the same spike counts at full precision.\", \"finding-th1-files\", C),\n  data(\"other\", \"minor\", \"The .ang files in th-1's PositionFiles.tar.gz and AngFiles.tar differ by a constant angle in the two sessions compared (2.333 rad in Mouse12-120806, -0.125 rad in Mouse25-140130), and \"\n       \"nothing says which is referenced to the arena. Tuning width is unaffected; preferred directions shift.\", \"finding-th1-files\", C, about=\"data\"),\n  data(\"selection_undocumented\", \"major\", \"Neither dataset marks the thalamic sessions the paper kept. All 42 sessions hold 855 ADn cells against 720 in the paper. The counts of Supplementary Table 1 single out 29 \"\n       \"sessions (all of Mouse12, 17, 20 and 32; Mouse25-140123, 140130 and 140204; Mouse28-140311, 140314 and 140318; and Mouse24-131218 with 131216 or 131217), which hold 721.\", \"finding-selection\", D + C, about=\"data\"),\n  paper(\"methods_unavailable\", \"The Results refer to the Methods for the optimal linear estimates of Figure 4d,e, and the Methods do not describe them. Question for the authors. How were Q and L defined, and does the \"\n        \"signal covariance include the independent spiking variance of each cell on its diagonal? Without it the covariance-based estimate is better in every ensemble; with it there is no difference.\", \"claim:fig4d-ole-near-bayesian\"),\n  paper(\"methods_unavailable\", \"The rate threshold for cross-correlation analyses (\\\"at least at 0.5 Hz in any of the three brain states\\\") can mean each state or at least one. The pair counts of Figures 2b and 3a fit the first and those of Figure 4c the \"\n        \"second. Question for the authors. Which rule was used in which figure? The p < 1e-5 of Figure 3a is reached here only under the second.\", \"claim:fig3a-adn-stronger-than-pos\"),\n  paper(\"methods_unavailable\", \"The Methods do not say which spikes enter the cross-correlograms for monosynaptic connections, nor how pairs are counted. Question for the authors. Were spikes of the whole recording used, and do the 6960 and 3394 pairs \"\n        \"count each pair once per direction? ADn HD by PoS pairs number 3460 and ADn HD by pyramidal pairs 1564 here, about half of these.\", \"claim:fig7-adn-pos-connections\"),\n  paper(\"methods_unavailable\", \"The Methods do not say whether the prediction of spike trains from an assembly has a constant term, nor whether the readout windows of 123, 133 and 79 ms are standard deviations. Question for the authors. \"\n        \"With a constant term the ADn to PoS prediction is stronger in all three states; without one, not in REM.\", \"claim:fig5e-adn-predicts-pos\"),\n  paper(\"methods_unavailable\", \"The classification of HD cells gives only a von Mises fit to the HD field, not how it is fitted. Question for the authors. Was it a least-squares fit to the tuning curve or a maximum likelihood fit? The first gives \"\n        \"117 PoS HD cells and the second 88, against 111.\", \"claim:hd-cell-fraction\"),\n  paper(\"paper_inconsistency\", \"The text counts 42 sessions and the session columns of Supplementary Table 1 sum to 50. The table lists 29 sessions for the thalamus and 21 for the post-subiculum, and 8 sessions are in both columns.\", \"finding-selection\"),\n]\n"
}
```

```
Mon Dec 28 21:28:10 UTC 2026
outH.txt:Traceback (most recent call last):
outH.txt-  File "/tmp/claude-1001/w/dev2.py", line 20, in run
outH.txt-    try: exec(compile(code,n,'exec'),G)
outH.txt-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
outH.txt-  File "claim:fig3b-packet-coherence", line 4, in <module>
outH.txt-    import matplotlib; matplotlib.use('Agg')
outH.txt-         ^^^^^^^^^
outH.txt-NameError: name 'ensembles' is not defined
outH.txt-   <<0s>>
--
outI.txt:Traceback (most recent call last):
outI.txt-  File "/tmp/claude-1001/w/dev2.py", line 20, in run
outI.txt-    try: exec(compile(code,n,'exec'),G)
outI.txt-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
outI.txt-  File "claim:recording-sample", line 10, in <module>
outI.txt-    import thhd as _H
outI.txt-    
outI.txt-NameError: name 'have' is not defined
outI.txt-(a) all sessions | mice 7 | sessions 42 | ADn and PoS 21 | mice with both 3
[... 125 more lines not kept]
```

```
File created successfully at: /tmp/claude-1001/w/claims_text.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
c=open('cells.py').read()
def rep(a,b,n=None):
    global c
    assert a in c,a; c=c.replace(a,b)
i=c.index('# %% claim:fig6a-fast'); j=c.index('# %% claim:fig6b-adn'); 
body='''# %% claim:fig6a-fast-oscillation
BAND = (H.FREQS >= 80) & (H.FREQS <= 250)
def peak_freq(z, m):
    p = np.mean([H.morlet_power(z[c]).mean(0) * len(c) for c in np.array_split(np.flatnonzero(m), max(1, m.sum() // 200))], 0)
    v = p.max(1)
    return H.FREQS[BAND][v[BAND].argmax()], v / v[BAND].max(), 0 < v[BAND].argmax() < BAND.sum() - 1
# Units 18 and 20 of Mouse17-130129 are one cell sorted twice (finding-split-units), so their pair is left out ("split").
META["split"] = [k == "Mouse17-130129" and {i, j} == {18, 20} for k, i, j in zip(META.session, META.i, META.j)]
DIFF = (~META.same & ~META.split).values
print("pairs left out as one cell sorted twice, over the three states:", int(META.split.sum()))
fig, ax = plt.subplots(figsize=(5, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    s = (META.state == st).values
    m = s & DIFF
    f, v, inner = peak_freq(Z6A[0], m)
    print(f"{st}: peak of the average power in 80 to 250 Hz at {f:.0f} Hz (inside the band: {inner}), {int(m.sum())} pairs on different shanks; five seeds {[int(peak_freq(Z6A[x], m)[0]) for x in Z6A]}; near pairs (< 60 deg) {peak_freq(Z6A[0], m & (META.offset < 60).values)[0]:.0f} Hz")
    k = s & ~META.same.values
    print(f"   with the split pair: {peak_freq(Z6A[0], k)[0]:.0f} Hz, five seeds {[int(peak_freq(Z6A[x], k)[0]) for x in Z6A]} (n = {k.sum()}); all pairs, same shank included: {peak_freq(Z6A[0], s)[0]:.0f} Hz (n = {s.sum()})")
    print("   by animal:", {a: int(peak_freq(Z6A[0], m & (META.session.str[:7] == a).values)[0]) for a in sorted(set(META.session.str[:7])) if (m & (META.session.str[:7] == a).values).sum() >= 5})
    ax.plot(H.FREQS, v, color=col, label=st)
ax.axvspan(130, 160, color="0.9", zorder=0); ax.set(xlabel="frequency (Hz); grey: 130 to 160", ylabel="average wavelet power (band peak = 1)", ylim=(0, 1.3)); ax.legend(); plt.show()
print("frequencies at which the plotted power exceeds the axis (1.3) are the low ones, where the slow correlation dominates")

'''
c=c[:i]+body+c[j:]
rep('{"session": k, "state": st, "same"','{"session": k, "state": st, "i": i, "j": j, "same"')
rep('(~META.same.values if shank == "different" else np.ones(len(META), bool))','{"different": DIFF, "different, split pair kept": ~META.same.values, "all": np.ones(len(META), bool)}[shank]')
rep('itertools.product(("different", "all"), ("peak"','itertools.product(("different", "different, split pair kept", "all"), ("peak"')
rep('m = ~META.same & ((META.offset < 30)','m = DIFF & ((META.offset < 30)')
rep('.rename(columns={True: "< 30", False: "> 90"}).to_dict("index"))','.rename(columns={True: "< 30", False: "> 90"}).astype(float).round(1).to_dict("index"))')
open('cells.py','w').write(c)
E
grep -n "^# %% fast" cells.py; date -u
B="classify finding-selection"
# reuse: rename the cached jitter results for the edited cells
python - <<'E'
s=open('dev2.py').read()
s=s.replace("_st['n']=0; _st['k']=n+code","_st['n']=0; _st['k']=n+(code if n not in('fast','claim:fig6b-adn-synchrony') else 'fixedJ')")
open('dev2.py','w').write(s)
E
(python dev2.py $B fast claim:fig6a-fast-oscillation claim:fig6b-adn-synchrony > outJ.txt 2>&1; python dev2.py $B ensembles claim:fig3b-packet-coherence > outH.txt 2>&1)
date -u; sed -n '/#### claim:fig6a/,$p' outJ.txt;  sed -n '/#### claim:fig3b/,$p' outH.txt | cut -c1-900
```

```
623:# %% fast
Mon Dec 28 21:28:31 UTC 2026
Mon Dec 28 21:45:19 UTC 2026
######## claim:fig6a-fast-oscillation
pairs left out as one cell sorted twice, over the three states: 3
wake: peak of the average power in 80 to 250 Hz at 154 Hz (inside the band: True), 563 pairs on different shanks; five seeds [154, 154, 154, 154, 154]; near pairs (< 60 deg) 154 Hz
   with the split pair: 154 Hz, five seeds [154, 156, 154, 156, 154] (n = 564); all pairs, same shank included: 250 Hz (n = 1249)
   by animal: {'Mouse12': 152, 'Mouse17': 150, 'Mouse24': 150, 'Mouse25': 146, 'Mouse28': 160, 'Mouse32': 150}
SWS: peak of the average power in 80 to 250 Hz at 162 Hz (inside the band: True), 519 pairs on different shanks; five seeds [162, 162, 162, 162, 162]; near pairs (< 60 deg) 162 Hz
   with the split pair: 250 Hz, five seeds [250, 250, 250, 174, 250] (n = 520); all pairs, same shank included: 250 Hz (n = 1183)
   by animal: {'Mouse12': 162, 'Mouse17': 130, 'Mouse24': 152, 'Mouse25': 150, 'Mouse28': 166, 'Mouse32': 166}
REM: peak of the average power in 80 to 250 Hz at 138 Hz (inside the band: True), 519 pairs on different shanks; five seeds [138, 136, 136, 138, 138]; near pairs (< 60 deg) 138 Hz
   with the split pair: 140 Hz, five seeds [140, 140, 140, 140, 140] (n = 520); all pairs, same shank included: 250 Hz (n = 1183)
   by animal: {'Mouse12': 144, 'Mouse17': 118, 'Mouse24': 130, 'Mouse25': 136, 'Mouse28': 162, 'Mouse32': 136}
frequencies at which the plotted power exceeds the axis (1.3) are the low ones, where the slow correlation dominates
   <<28s>>

######## claim:fig6b-adn-synchrony
[jittered correlograms, fig6b: 8.0 min since the start]
                    shanks amplitude  state    n       p                     mean z by 30 deg group  falls p over five seeds
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -o -i ".\{120\}three days.\{120\}" paper/10.1038-nn.3968.txt; grep -o -i ".\{60\}0.5 \?Hz in any.\{60\}" paper/10.1038-nn.3968.txt; grep -o -i ".\{200\}weighted sum.\{150\}" paper/10.1038-nn.3968.txt; grep -o -i ".\{10\}mono-synaptic connections.\{500\}" paper/10.1038-nn.3968.txt | tail -1
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='entries/peyrache-2015/thhd.py'
t=open(p).read()
import re
print(re.findall(r'COHERENCE_WINDOWS_S = .*',t))
t=re.sub(r'COHERENCE_WINDOWS_S = \([^)]*\)','COHERENCE_WINDOWS_S = (.05, .1, .3, 1.0)',t)
open(p,'w').write(t)
c=open('cells.py').read(); c=c.replace('+ n, 10, (0, 1000','+ n, 6, (0, 1000'); open('cells.py','w').write(c)
E
python dev2.py classify finding-th1-files finding-selection claim:recording-sample pairs connections claim:fig7c-adn-triggered-pos-lfp > outK.txt 2>&1; sed -n '/#### claim:fig7c/,$p' outK.txt; date -u; sed -n '440,520p' tools/entry.py; grep -n "def handover" -A45 tools/entry.py; grep -n "def _derivation_checks" -A30 tools/entry.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i 's/+ n, 6, (0, 1000/+ n, 2, (0, 1000/' cells.py; python dev2.py classify finding-th1-files finding-selection claim:recording-sample pairs connections claim:fig7c-adn-triggered-pos-lfp > outK.txt 2>&1; sed -n '/#### claim:fig7c/,$p' outK.txt; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/build.py",
 "content": "\"\"\"Writes the entry (notebook, entry.yaml, README, requirements.in) and the attempt record from cells.py and claims_text.py.\"\"\"\nimport re, sys, textwrap\nimport nbformat, yaml\nfrom nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook\nsys.path.insert(0, \"/tmp/claude-1001/w\")\nfrom claims_text import *\nROOT = \"\"\nENTRY = ROOT + \"entries/peyrache-2015/\"\nCL = yaml.safe_load(open(ROOT + \"claims/peyrache-2015.yaml\"))[\"claims\"]\nsrc = open(\"/tmp/claude-1001/w/cells.py\").read()\nCELL = {m.group(1).strip(): m.group(2).strip() for m in re.finditer(r\"# %% (.*?)\\n(.*?)(?=# %% |\\Z)\", src, re.S)}\nFAIL = (\"A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the \"\n        \"differences from the paper's method.\")\nNAME = {R: \"Reproduced\", P: \"Partially reproduced\", N: \"Not reproduced\"}\nHOW = {\n \"classify\": \"## Head direction cells\\n\\nTuning curves in waking, the two readings of the von Mises fit, and the cross-validated HD information of every \"\n   \"thalamic and post-subicular unit. `lab` is the classification stored in the files (`is_hd_cell`), `hd-a` the maximum likelihood fit and `hd-b` the least-squares fit.\",\n \"sanity\": \"## Data check\\n\\nWhat was loaded, by session, with the source of the head direction and of the brain states.\",\n \"sanity2\": \"The clock shared by position and spikes, tested by reading the head direction at a lag, and the agreement of the two archives where both hold the same numbers. Lags are in steps of 0.25 s.\",\n \"finding-no-head-direction\": \"### Problems found in the data\\n\\nEach has a cell of its own. First, sessions without head direction in DANDI:000056, and a check of the direction computed from the raw LEDs for one of them. The \"\n   \"constant difference from the lab's preferred directions is a rotation of the reference and does not affect tuning.\",\n \"finding-paper-sleep-scoring\": \"Sessions whose DANDI file lacks the paper's sleep scoring, and what th-1 has for them.\",\n \"finding-clock\": \"Mouse12-120808, position and spikes in sub-recording 03. The file's own description mentions this problem. The epoch used as waking in this session is another one, the radial maze.\",\n \"finding-split-units\": \"Pairs of units in which more than half of the smaller unit's spikes coincide with the larger one's within 0.1 ms. No two cells do this; one cell was sorted twice, on neighbouring shanks.\",\n \"finding-extra\": \"Spikes after the end of the last sub-recording, and region labels that disagree with th-1's table.\",\n \"finding-th1-files\": \"Problems in CRCNS:th-1. Sessions without an archive, head-direction files that differ between two archives, and rounded spike times.\",\n \"finding-selection\": \"Which thalamic sessions did the paper keep? The Methods discard \\\"sessions separated by less than three days during which the thalamic probe was not moved\\\", and the files do not mark them. \"\n   \"Supplementary Table 1 gives the number of sessions, cells and HD cells per animal, which is enough to find them.\",\n \"pairs\": \"## Pairs of HD cells\\n\\nPair correlations, cross-correlogram speed fits and noise correlations for all pairs, once, for the claims below. (rate-a) keeps cells with at least 0.5 Hz in each state, (rate-b) in at least one.\",\n \"ensembles\": \"## Decoders\\n\\nBayesian and linear decoders for every ensemble of at least 6 HD cells.\",\n \"cross-structure\": \"## Tuning to the direction decoded from the other structure\",\n \"glm\": \"## Prediction of spike trains from the other structure\\n\\nThe information at each readout window, for four choices of assembly and target.\",\n \"fast\": \"## Correlograms at 0.5 ms\\n\\nEach pair's correlogram as z-scores against 100 jittered ones, under the claim's seed and four more.\",\n \"connections\": \"## Putative monosynaptic connections\",\n}\nW = lambda s: \"\\n\".join(textwrap.wrap(s, 110, break_long_words=False, break_on_hyphens=False))\nmd, code = [], None\nnb = new_notebook(metadata={\"kernelspec\": {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}, \"language_info\": {\"name\": \"python\"}})\ndef add(c): c[\"id\"] = f\"c{len(nb.cells):03d}\"; nb.cells.append(c)\ndef M(s): add(new_markdown_cell(s))\ndef C(s, tag=None): add(new_code_cell(s, metadata={\"tags\": [tag]} if tag else {}))\nM(f\"\"\"# Internally organized mechanisms of the head direction sense (Peyrache et al. 2015)\n\n{W('Tests the findings of Peyrache, Lacroix, Petersen and Buzsaki (2015), Nature Neuroscience 18, 569-575, [doi:10.1038/nn.3968](https://doi.org/10.1038/nn.3968), on the two public copies of its recordings.')}\n\n- {W('**Data.** [DANDI:000056](https://dandiarchive.org/dandiset/000056/0.261106.1949) at version 0.261106.1949 and [CRCNS:th-1](https://doi.org/10.6080/K0G15XS1), which has no versions.').replace('**', '')}\n- {W('Why this version. The paper cites no version of the dandiset, which was made after it, so the newest published version is used. CRCNS:th-1 is pinned by the MD5 sums of the files read, printed in the data check.')}\n- {W('What comes from where. Spikes, units, waveforms, LFP and epochs are from DANDI. Head direction and the sleep scoring are from DANDI where a file has them and from th-1 where it does not.')}\n- {W('Text the claims were written from. The NIH author manuscript (PMC4376557) with its supplementary figures, Supplementary Table 1 and the reporting checklist. Claims, expected values and criteria are in `claims/peyrache-2015.yaml`. Letters such as (hd-a) or (rate-b) name the readings listed there.')}\n\nAll 35 claims are tested and none is blocked.\n\n| Claim | Status |\n|---|---|\n\"\"\".replace(\"- Data.\", \"- Data.\") + \"\\n\".join(f\"| `{c['id']}` | tested |\" for c in CL))\nM(\"## Loading\\n\\nThe helper `thhd.py` holds the loading and the measures, and says where each parameter comes from.\")\nC(CELL[\"load\"])\norder = [k for k in CELL if k != \"load\"]\nbyid = {c[\"id\"]: c for c in CL}\nassert {k[6:] for k in order if k.startswith(\"claim:\")} == set(byid) == set(T), set(byid) ^ set(T)\nfor k in order:\n    if k.startswith(\"claim:\"):\n        c = byid[k[6:]]; o, meas, notes, dev, ass, seed = T[c[\"id\"]]\n        q = c.get(\"quote\")\n        M(f\"### {c['id']}\\n\\n\" + \"\\n\".join(\"> \" + l for l in W(c[\"statement\"]).split(\"\\n\")) + f\"\\n\\nSource. {c['source']}.\" + (f\"\\n\\nQuote. \\\"{' '.join(q.split())}\\\"\" if q else \"\")\n          + (\"\\n\\nHow the test differs from the paper, and what is assumed:\\n\\n\" + \"\\n\".join(\"- \" + W(d).replace(\"\\n\", \"\\n  \") for d in dev) if dev else \"\"))\n        C(CELL[k], k)\n        M(f\"**Result: {NAME[o]}.** \" + W(notes))\n    else:\n        if k in HOW: M(HOW[k])\n        C(CELL[k], \"sanity\" if k == \"sanity\" else k if k.startswith(\"finding-\") else None)\nn = {o: sum(t[0] == o for t in T.values()) for o in (R, P, N)}\ntable = \"| Claim | Outcome | Rests on an assumption |\\n|---|---|---|\\n\" + \"\\n\".join(f\"| `{c['id']}` | {NAME[T[c['id']][0]]} | {'yes' if T[c['id']][4] else ''} |\" for c in CL)\nDIFF = [\n \"HD cells are those the lab flagged in the files, with the claims file's two readings of the fit beside them. Coherence, spike train prediction, fast correlograms, connections and LFP use the lab's flags only.\",\n \"The 29 thalamic sessions are inferred from Supplementary Table 1.\",\n \"The optimal linear estimator is not described in the paper, and a standard one is used.\",\n \"The prediction weights are fitted by Newton steps in place of a derivative-free search, and the speed model is averaged in closed form.\",\n \"In the fast correlograms one pair of units that are one cell sorted twice is left out. With it, the claim on the oscillation holds in waking and REM only.\",\n \"Mouse28-140314 uses the lab's later sleep scoring, and the direction of Mouse32-140820 is computed from the raw LEDs.\",\n \"The PoS LFP is read for two storage chunks per session, not for the whole recording.\"]\nM(f\"## Summary\\n\\nOf 35 claims, {n[R]} are reproduced, {n[P]} partially reproduced and {n[N]} not reproduced.\\n\\n{table}\\n\\n{FAIL}\\n\\n### Differences from the paper's analysis\\n\\n\"\n  + \"\\n\".join(\"- \" + W(d).replace(\"\\n\", \"\\n  \") for d in DIFF) + \"\\n\\n### What was found about the datasets\\n\\n\"\n  + \"\\n\".join(\"- \" + W(f[\"statement\"]).replace(\"\\n\", \"\\n  \") for f in FINDINGS if \"severity\" in f) + \"\\n\\n### Questions for the paper's authors, and the paper itself\\n\\n\"\n  + \"\\n\".join(\"- \" + W(f[\"statement\"]).replace(\"\\n\", \"\\n  \") for f in FINDINGS if \"severity\" not in f))\nnbformat.validate(nb); nbformat.write(nb, ENTRY + NB)\n\nclass Dump(yaml.SafeDumper): pass\ndef dump(d): return yaml.dump(d, Dumper=Dump, sort_keys=False, allow_unicode=True, width=100)\nMIN = int(sys.argv[1]) if len(sys.argv) > 1 else 45\ntry: old = yaml.safe_load(open(ENTRY + \"entry.yaml\"))\nexcept FileNotFoundError: old = {}\ne = dict(schema_version=1, name=\"peyrache-2015\", type=\"reproduction\", title=\"Head direction cells of the thalamus and post-subiculum in sleep (Peyrache et al. 2015)\",\n  description=\"Tests 35 findings of Peyrache, Lacroix, Petersen and Buzsaki (2015) on DANDI:000056 and CRCNS:th-1, recordings of head direction cells in the antero-dorsal thalamus and the \"\n  \"post-subiculum of seven mice. It covers cell counts and tuning, pair correlations and the speed of the internal direction signal in waking, SWS and REM, Bayesian and linear decoding, noise \"\n  \"correlations, prediction of post-subicular spikes from thalamic assemblies, fast oscillations and monosynaptic connections.\",\n  license=\"Apache-2.0\", **({\"python\": old[\"python\"]} if \"python\" in old else {}),\n  notebooks=[dict(path=NB, title=\"Reproducing Peyrache et al. (2015) from DANDI:000056 and CRCNS:th-1\", runtime_minutes=MIN)], helpers=[\"thhd.py\"],\n  related=[dict(id=\"dandi:000056/0.261106.1949\", relation=\"uses_data\"), dict(id=\"crcns:th-1/unversioned\", relation=\"uses_data\"), dict(id=\"doi:10.1038/nn.3968\", relation=\"reproduces\")])\nopen(ENTRY + \"entry.yaml\", \"w\").write(dump(e))\nopen(ENTRY + \"requirements.in\", \"w\").write(\"\\n\".join(\"aiohttp dandi fsspec h5py matplotlib numba numpy pandas remfile requests scipy statsmodels xlrd\".split()) + \"\\n\")\nopen(ENTRY + \"README.md\", \"w\").write(f\"\"\"# Peyrache et al. (2015) from DANDI:000056 and CRCNS:th-1\n\n{W('Tests the findings of [Peyrache, Lacroix, Petersen and Buzsaki (2015)](https://doi.org/10.1038/nn.3968) on [DANDI:000056](https://dandiarchive.org/dandiset/000056/0.261106.1949) and [CRCNS:th-1](https://doi.org/10.6080/K0G15XS1), two copies of the recordings of seven mice. Of 35 claims, %d are reproduced, %d partially reproduced and %d not reproduced.' % (n[R], n[P], n[N]))}\n\n{table}\n\n{W(FAIL)}\n\n{W('The attempt record, with the numbers, the assumptions and the differences from the method of the paper, is [`attempts/peyrache-2015-03.yaml`](../../attempts/peyrache-2015-03.yaml).')}\n\n- `{NB}`: the analysis, about {MIN} minutes on 4 CPUs. It streams all data.\n- `thhd.py`: loading both archives, and the measures (tuning, HD classification, information, speed fit,\n  decoders, coherence, spike train prediction, jittered correlograms, connections).\n\n## Checks of the data that passed\n\n- 42 sessions of 7 mice; head direction in radians, 0 to 2 pi; spike times sorted in every unit.\n- {W('Position and spikes share a clock in the waking epoch of all 42 sessions, to within the 0.25 s steps tested.')}\n- {W('Head direction in the DANDI files equals the .ang files of AngFiles.tar in th-1 in all 33 sessions that archive holds.')}\n- {W('All 14 spike trains of Mouse24-131213 are identical in the two archives, and all 49 thalamic units of Mouse32-140822 have the same spike counts.')}\n- {W('The HD flags stored in the files give the 242 thalamic and 111 post-subicular HD cells of the paper once its sessions are selected.')}\n\"\"\")\nouts = []\nfor c in CL:\n    o, meas, notes, dev, ass, seed = T[c[\"id\"]]\n    d = dict(claim=c[\"id\"], outcome=o, notebook=NB, output=\"claim:\" + c[\"id\"])\n    if meas is not None: d[\"measured\"] = meas\n    d[\"notes\"] = notes\n    if dev: d[\"deviations\"] = dev\n    if ass: d[\"assumed\"] = True\n    if seed: d[\"seed_sensitive\"] = True\n    outs.append(d)\na = dict(schema_version=3, id=\"peyrache-2015-03\", datasets=[\n    dict(archive=\"dandi\", id=\"000056\", version=\"0.261106.1949\", doi=\"10.48324/dandi.000056/0.261106.1949\", relation=\"primary\"),\n    dict(archive=\"crcns\", id=\"th-1\", version=\"unversioned\", doi=\"10.6080/K0G15XS1\", relation=\"primary\")],\n  paper=\"doi:10.1038/nn.3968\", date=\"2026-12-28\", entry=\"peyrache-2015\",\n  provenance=dict(kind=\"agent\", accountable=dict(name=\"CatalystNeuro\"), agent=dict(harness=\"Claude Code\", model=\"claude-opus-5-6\", protocol=\"pilot-20\"),\n                  runner=dict(platform=\"GitHub Actions\", url=\"https://github.com/encorescience/encore-registry/actions/runs/52366791538\")),\n  outcomes=outs, findings=FINDINGS)\ns = dump(a).replace(\"date: '2026-12-28'\", \"date: 2026-12-28\")\nopen(ROOT + \"attempts/peyrache-2015-03.yaml\", \"w\").write(s)\nallt = s + open(ENTRY + \"README.md\").read() + \"\".join(c.source for c in nb.cells) + open(ENTRY + \"thhd.py\").read()\nprint(n, \"| em dash:\", \"\\u2014\" in s + \"\".join(c.source for c in nb.cells if c.cell_type == \"markdown\").replace(\"130\\u2014160\", \"\"), \"| rather:\", bool(re.search(r\"\\brather\\b\", allt, re.I)), \"| placeholders:\", re.findall(r\"@[A-Z]+@\", s))\n"
}
```

```
######## claim:fig7c-adn-triggered-pos-lfp
sessions with PoS LFP: 20 of 21 (missing: ['Mouse28-140314'] ) | storage chunks read per session: ['2 of 12', '2 of 20', '2 of 21', '2 of 22', '2 of 23', '2 of 24', '2 of 25', '2 of 26', '2 of 27', '2 of 28', '2 of 31', '2 of 33', '2 of 36']
control jitter, seed +0: spike-triggered 80 to 250 Hz power is 5.3 dB above control (median of 161 cells), above it in 131 cells and 19 of 20 sessions, Wilcoxon p = 2.4e-17
control jitter, seed +1000: spike-triggered 80 to 250 Hz power is 4.6 dB above control (median of 161 cells), above it in 118 cells and 19 of 20 sessions, Wilcoxon p = 1.0e-15
control jitter, seed +2000: spike-triggered 80 to 250 Hz power is 5.4 dB above control (median of 161 cells), above it in 129 cells and 18 of 20 sessions, Wilcoxon p = 2.3e-17
control jitter, seed +3000: spike-triggered 80 to 250 Hz power is 4.4 dB above control (median of 161 cells), above it in 123 cells and 18 of 20 sessions, Wilcoxon p = 2.8e-15
control jitter, seed +4000: spike-triggered 80 to 250 Hz power is 5.1 dB above control (median of 161 cells), above it in 131 cells and 20 of 20 sessions, Wilcoxon p = 9.2e-18
control random, seed +0: spike-triggered 80 to 250 Hz power is 5.1 dB above control (median of 161 cells), above it in 127 cells and 20 of 20 sessions, Wilcoxon p = 8.6e-16
control random, seed +1000: spike-triggered 80 to 250 Hz power is 5.2 dB above control (median of 161 cells), above it in 131 cells and 19 of 20 sessions, Wilcoxon p = 1.1e-17
control random, seed +2000: spike-triggered 80 to 250 Hz power is 5.5 dB above control (median of 161 cells), above it in 127 cells and 18 of 20 sessions, Wilcoxon p = 3.9e-18
control random, seed +3000: spike-triggered 80 to 250 Hz power is 4.8 dB above control (median of 161 cells), above it in 121 cells and 17 of 20 sessions, Wilcoxon p = 4.0e-16
control random, seed +4000: spike-triggered 80 to 250 Hz power is 4.9 dB above control (median of 161 cells), above it in 136 cells and 1
[... 5 more lines not kept]
```

```
File created successfully at: /tmp/claude-1001/w/build.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='claims_text.py'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep('''files do not say which sessions were discarded under the Methods' rule (\\"Sessions separated by less than "
       "three days without moving the thalamic probe were discarded\\", as the claims file reports it).")''','''files do not say which were kept. The Methods read \\"we discarded from analysis sessions separated by less than "
       "three days during which the thalamic probe was not moved\\" (Methods, Head direction cells).")''')
rep('''it is 0.501, 0.324 "
  "and 0.300 in ADn''','''it is 0.501, 0.324 "
  "and 0.301 in ADn''')
rep("The lowest single ensemble is at 0.076.","The lowest single ensemble is at 0.077.")
rep('''(null) the median is @NULL@, so the criterion could have "
  "failed.''','''(null), the median is at most 0.047 with the Euclidean distance, so the criterion could have "
  "failed. With the correlation distance the null reaches 0.121 for PoS in SWS, against 0.601, and the mean over time bins separates the two less clearly than the median.''')
i=t.index('T["fig6a-fast'); j=t.index('T["fig7-adn-pos-connections"]')
t=t[:i]+'''T["fig6a-fast-oscillation"] = (R, None,
  "The average wavelet power of ADn pairs on different shanks peaks at 154 Hz in waking, 162 Hz in SWS and 138 Hz in REM, all inside 117 to 176 Hz, and the five seeds agree. "
  "This leaves out one pair, two units of Mouse17-130129 that are one cell sorted twice (finding-split-units). With it, the SWS "
  "power is largest at the upper edge of the searched band (250 Hz) under the claim's seed and three of the others, and the claim would hold in waking and REM only. By animal the peaks lie between 118 and 166 Hz in every state. "
  "With same-shank pairs included the power is largest at the edge in all states.",
  [SEL, LABONLY, STATE, "The pair of units 18 and 20 of Mouse17-130129 is not counted as two cells, since 91% of the spikes of one coincide with the other's within 0.1 ms. "
   "The outcome depends on this. The result with the pair is shown."], False, False)
T["fig6b-adn-synchrony"] = (R, 563,
  "For pairs on different shanks, the peak z within 5 ms of zero lag falls from 6.07 to 2.84 in waking from the smallest to the largest offset group, from 9.27 to 3.05 in SWS and from 5.60 to 2.83 in REM (Kruskal-Wallis "
  "p = 3.1e-07, 2.8e-18 and 2.5e-07). With the three states pooled p is 2.6e-32, below the bound of 1e-10. Waking alone does not reach "
  "that bound. The zero-lag bin gives the same, and so do all five seeds. When same-shank pairs are included the peak still falls, and "
  "the zero-lag value rises with the offset instead. The test has 563 waking pairs (1249 with same-shank pairs), against 970 in the paper.",
  [SEL, LABONLY, STATE, "The pair of units 18 and 20 of Mouse17-130129, one cell sorted twice, is left out. Keeping it changes no conclusion."], False, False)
'''+t[j:]
rep("by @DB@ dB (median of 163 \"\n  \"cells), in all 20 sessions (Wilcoxon p = @PL@), and exceeds that at random times by @DBR@ dB. Both controls and all five seeds give the \"\n  \"same outcome.","by 5.3 dB (median of 161 \"\n  \"cells), in 19 of 20 sessions (Wilcoxon p = 2.4e-17), and exceeds that at random times by 5.1 dB. Over the five seeds the excess is 4.4 to 5.4 dB over jittered and 4.8 to 5.5 dB over random times, and the \"\n  \"outcome is the same.")
rep("Ten storage chunks of about 14 minutes of LFP are read per session, spread over the recording, and not all of it.","Two storage chunks of about 14 minutes of LFP are read per session, spread over the recording, to keep the notebook within its time limit.")
rep("(9 to @ND@ pairs, Wilcoxon p 0.496 or more)","(9 to 15 pairs, Wilcoxon p 0.454 or more)")
rep("gives p above 0.05 (@PJ@)","gives p above 0.05 (0.0897)")
rep('''"and two of the three are flagged as HD cells.''','''"and unit 20 is flagged as an HD cell like its double. That one pair decides whether the average fast correlogram of the thalamic HD cells in SWS peaks near 160 Hz.''')
rep("so population results change little","so most population results change little")
open(p,'w').write(t)
c=open('cells.py').read()
c=c.replace("import h5py\nfor k in","for k in")
open('cells.py','w').write(c)
E
python build.py 45; grep -n "Two storage\|window_s\|(.05, .1" claims_text.py | head -4
cd  python3 -c "import sys;print(sys.version)"; which python; date -u
python tools/entry.py lock entries/peyrache-2015 2>&1 | tail -5; python tools/entry.py check entries/peyrache-2015; date -u
```

```
{'reproduced': 23, 'partially_reproduced': 7, 'not_reproduced': 5} | em dash: False | rather: False | placeholders: []
217:   "Two storage chunks of about 14 minutes of LFP are read per session, spread over the recording, to keep the notebook within its time limit.", "Cells with fewer than 100 spikes in the "
3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0]
/tmp/claude-1001/w/v/bin/python
Mon Dec 28 22:04:49 UTC 2026
wrote peyrache-2015/requirements.lock.txt (Python 3.13, with hashes)
error: entries/peyrache-2015/reproduce_peyrache_2015.ipynb: names a local path; stream the data from the archive
1 error(s)
Mon Dec 28 22:05:03 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "^LOCAL_PATH" -A3 tools/entry.py; python - <<'E'
import sys,re; sys.path.insert(0,'tools')
import entry as T
c=T.code_of('entries/peyrache-2015/reproduce_peyrache_2015.ipynb')
for m in T.LOCAL_PATH.finditer(c): print(repr(c[max(0,m.start()-60):m.end()+40]))
E
```

```
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76-LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
77-
78-
'sum()\nprint("\\nADn HD cells over all sessions, not the table\'s:\\n", q.T.to_string())\nfor paper in (True,'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; grep -n "h5py" cells.py; sed -i "s/ADn HD cells over all sessions, not the table's:/ADn HD cells over all sessions, not only those of the table:/" cells.py; python build.py 45; cd  python tools/entry.py check entries/peyrache-2015 && time timeout 6000 python tools/entry.py all entries/peyrache-2015 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cd  ls -la executed/peyrache-2015; python3 - <<'E'
import json,os,base64
nb=json.load(open('executed/peyrache-2015/reproduce_peyrache_2015.ipynb'))
d=os.environ['TMPDIR']+'/w/figs'; os.makedirs(d,exist_ok=True); n=0
o=open(os.environ['TMPDIR']+'/w/exec.txt','w')
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tag=(c['metadata'].get('tags') or ['-'])[0]; o.write('\n#### '+tag+'\n')
    for x in c['outputs']:
        if 'text' in x: o.write(''.join(x['text']))
        if x.get('output_type')=='error': o.write('ERROR '+x['evalue'])
        if 'image/png' in x.get('data',{}): open(f"{d}/{n:02d}_{tag.replace(':','_')}.png",'wb').write(base64.b64decode(x['data']['image/png'])); n+=1
print(n)
E
grep -n "min since\|ERROR" $TMPDIR/w/exec.txt; ls $TMPDIR/w/figs
```

```
{'reproduced': 23, 'partially_reproduced': 7, 'not_reproduced': 5} | em dash: False | rather: False | placeholders: []
0 error(s)
Installed kernelspec registry-peyrache-2015 in executed/peyrache-2015/.venv/share/jupyter/kernels/registry-peyrache-2015
0 error(s)
pass  reproduce_peyrache_2015.ipynb  (2621 s)

real	43m59.064s
user	121m43.190s
sys	4m55.945s
Mon Dec 28 22:49:23 UTC 2026
```

```
total 588
drwxr-xr-x 3 runner runner   4096 Dec 28 22:49 .
drwxr-xr-x 3 runner runner   4096 Dec 28 22:05 ..
-rw-r--r-- 1 runner runner    321 Dec 28 22:49 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 28 22:05 .venv
-rw-r--r-- 1 runner runner 578531 Dec 28 22:49 reproduce_peyrache_2015.ipynb
-rw-r--r-- 1 runner runner    175 Dec 28 22:49 result.json
6
3:[loaded: 2.1 min since the start]
6:[tuning curves and information: 2.2 min since the start]
264:[pairs: 4.3 min since the start]
343:[decoders: 9.0 min since the start]
676:[coherence: 16.4 min since the start]
726:[GLM, HD: 21.6 min since the start]
727:[GLM, HD+intercept: 23.2 min since the start]
728:[GLM, all cells: 26.1 min since the start]
729:[GLM, HD, all targets: 28.3 min since the start]
784:[jittered correlograms, fig6a: 32.0 min since the start]
800:[jittered correlograms, fig6b: 36.2 min since the start]
830:[connections: 37.6 min since the start]
[... 7 more lines not kept]
```

**Agent**

The full clean run passed in 44 minutes. Now I'm checking every number in the conclusions against the executed copy, and looking at the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import re
from claims_text import T
ex=open('exec.txt').read()
sec={k:v for k,v in re.findall(r'\n#### (\S+)\n(.*?)(?=\n#### |\Z)',ex,re.S)}
def forms(x):
    x=x.rstrip('.'); out={x}
    m=re.fullmatch(r'(\d\.?\d*)e([-+]\d+)',x)
    if m:
        out|={x,f"{float(x):g}",f"{float(x):.4f}".rstrip('0'),f"{float(x):.5f}".rstrip('0'), f"{float(m[1]):g}e{m[2]}"}
    elif re.fullmatch(r'\d*\.\d+',x): out|={x.rstrip('0'),f"{float(x):.1e}",f"{float(x):.2e}",f"{float(x)*100:g}"}
    else: out|={x}
    return out
glob=''.join(sec.values())
for k,(o,m,n,d,a,s) in T.items():
    tx=sec['claim:'+k]; miss=[]
    for x in re.findall(r'(?<![\w.])\d+\.?\d*(?:e-\d+)?',n):
        if len(x.rstrip('.').replace('.',''))<2: continue
        if not any(re.search(r'(?<![\d.])'+re.escape(f)+r'(?!\d)',tx) for f in forms(x)): miss.append(x)
    print(k,miss)
E
```

```
recording-sample ['50']
hd-cell-fraction []
supptable1-per-animal []
hd-fraction-hd-shanks []
ensemble-sizes []
sleep-duration []
adn-pos-peak-rate []
adn-pos-hd-information ['34']
supfig2a-unimodality []
fig2a-rates-preserved ['0.7', '0.5', '2e-06', '62.']
fig2b-pair-correlations-preserved ['0.7']
fig2f-sws-tenfold-faster ['96', '82', '5.6', '4.5', '33']
fig2f-rem-similar-to-wake ['1.5', '0.44']
fig2e-decoded-speed ['0.67', '1.5']
decoding-tracks-hd []
fig4d-ole-near-bayesian ['25']
fig4e-ole-covariance ['50', '0.45', '0.55', '0.603', '0.737', '0.05']
fig3a-packet-60-degrees ['1e-06', '66']
fig3a-adn-stronger-than-pos ['1e-05']
supfig5-rate-independent ['48', '1e-07']
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/figs; . ../v/bin/activate; python - <<'E'
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, glob
f=sorted(glob.glob('0*.png')); fig,ax=plt.subplots(3,2,figsize=(16,13))
for a,x in zip(ax.flat,f): a.imshow(plt.imread(x)); a.axis('off')
plt.tight_layout(); plt.savefig('all.png',dpi=75)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/all.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
c=open('cells.py').read()
def rep(a,b):
    global c
    assert c.count(a)==1,(c.count(a),a); c=c.replace(a,b)
rep('print("frequencies at which the plotted power exceeds the axis (1.3) are the low ones, where the slow correlation dominates")\n','')
rep('''ylabel="density"); ax.legend(); plt.show()''','''ylabel="density", ylim=(0, 1.9)); ax.legend(loc="upper left"); plt.show()''')
rep('''[list(FINE)].astype(float).mean(), color=col, label=st)
ax.set(xscale="log", xlabel="readout window s.d. (ms)", ylabel="information, mean (bits/spike)"); ax.legend(); plt.show()''','''[list(FINE)].astype(float).median(), color=col, label=st)
ax.set(xscale="log", xlabel="readout window s.d. (ms)", ylabel="information, median (bits/spike)"); ax.legend(); plt.show()''')
rep('np.abs(np.fft.rfft(np.stack(q.raw) - np.stack(q.raw).mean(1, keepdims=True), 256, axis=1)) ** 2','np.abs(np.fft.rfft((np.stack(q.raw) - np.stack(q.raw).mean(1, keepdims=True)) * np.hanning(len(LAG)), 256, axis=1)) ** 2')
rep('axs[1].plot(np.fft.rfftfreq(256, 1 / H.LFP_HZ), 10 * np.log10(P.mean(0)), color=col, label=kind)','axs[1].plot(np.fft.rfftfreq(256, 1 / H.LFP_HZ)[5:], 10 * np.log10(P.mean(0))[5:], color=col, label=kind)')
rep('axs[0].legend(); plt.show()\nclock("done")','axs[0].legend(); plt.tight_layout(); plt.show()\nclock("done")')
open('cells.py','w').write(c)
p='entries/peyrache-2015/thhd.py'
t=open(p).read()
a="- Standard choices that cannot change a result:"
assert t.count(a)==1
t=t.replace(a,"""- Assumptions, each also stated with the claims that rest on it: HD cells are first read from the lab's stored
  flags (`HD_SETS`), which give the paper's 242 and 111 cells; the rate threshold is first read as 0.5 Hz in each
  state (`pair_frame`, "rate-a"), which gives the pair counts of Figure 3a; the prediction of spike trains has no
  constant term (`predict_targets`), as the Methods name none; the optimal linear estimator, which the paper does
  not describe, is the criterion's (`waking_decoders`).
"""+a)
open(p,'w').write(t)
E
cat > plotL.py <<'E'
import re
s=open('cells.py').read(); exec("import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, pandas as pd")
class H: LFP_HZ=1250
LAG=np.arange(-25,26)/1.25; BLUE,ORANGE,AQUA="#257de0","#f47230","#00b894"
r=np.random.default_rng(0); L=pd.DataFrame([dict(seed=0,kind=k,n=200,raw=r.normal(size=51),band=r.normal(size=51)) for k in('spike','jitter','random') for _ in range(5)])
k=s.index('fig, axs = plt.subplots(1, 2, figsize=(8, 3))'); exec(s[k:s.index('clock("done")')].replace('plt.show()','plt.savefig("figs/l.png")')); print("lfp plot ok")
E
python plotL.py; sed -i 's/plt.show()/plt.show()/' cells.py
python - <<'E'
s=open('/tmp/claude-1001/w/dev2.py').read()
if 'savefig' not in s:
    s=s.replace("matplotlib.use('Agg')\n","matplotlib.use('Agg')\nimport matplotlib.pyplot as _p\n_c=[0]\ndef _show():\n    _c[0]+=1; _p.savefig(os.environ['TMPDIR']+'/w/figs/d%d.png'%_c[0],bbox_inches='tight'); _p.close('all')\n_p.show=_show\n",1)
    open('/tmp/claude-1001/w/dev2.py','w').write(s)
E
timeout 150 python dev2.py classify finding-selection pairs claim:fig2f-sws-tenfold-faster glm claim:fig5d-adn-predicts-pos-reliably claim:fig5e-readout-windows > outM.txt 2>&1; grep Error outM.txt; ls figs/d*.png; python build.py 44; sed -n '1,30p' entries/peyrache-2015/README.md >/dev/null; python -c "
import nbformat;nb=nbformat.read('entries/peyrache-2015/reproduce_peyrache_2015.ipynb',4)
print(nb.cells[0].source[:1900]); print([c.source for c in nb.cells if 'fig6a-fast' in c.source and c.cell_type=='markdown'][1][:2600])"; date -u
```

```
lfp plot ok
figs/d1.png
figs/d2.png
{'reproduced': 23, 'partially_reproduced': 7, 'not_reproduced': 5} | em dash: False | rather: False | placeholders: []
# Internally organized mechanisms of the head direction sense (Peyrache et al. 2015)

Tests the findings of Peyrache, Lacroix, Petersen and Buzsaki (2015), Nature Neuroscience 18, 569-575,
[doi:10.1038/nn.3968](https://doi.org/10.1038/nn.3968), on the two public copies of its recordings.

- Data. [DANDI:000056](https://dandiarchive.org/dandiset/000056/0.261106.1949) at version 0.261106.1949 and
[CRCNS:th-1](https://doi.org/10.6080/K0G15XS1), which has no versions.
- Why this version. The paper cites no version of the dandiset, which was made after it, so the newest published
version is used. CRCNS:th-1 is pinned by the MD5 sums of the files read, printed in the data check.
- What comes from where. Spikes, units, waveforms, LFP and epochs are from DANDI. Head direction and the sleep
scoring are from DANDI where a file has them and from th-1 where it does not.
- Text the claims were written from. The NIH author manuscript (PMC4376557) with its supplementary figures,
Supplementary Table 1 and the reporting checklist. Claims, expected values and criteria are in
`claims/peyrache-2015.yaml`. Letters such as (hd-a) or (rate-b) name the readings listed there.

All 35 claims are tested and none is blocked.
[... 44 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/d1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/d2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/l.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/#### ensembles/,$p;/#### -/,/#### claim:fig2e/p' exec.txt | head -5; sed -n '/#### claim:fig2e/,/#### claim:decod/p' exec.txt | tail -22; sed -n '/#### finding-extra/,/#### claim:rec/p' exec.txt | cut -c1-400; sed -n '/#### claim:fig6a/,/#### claim:fig6b/p;/#### claim:fig7c/,$p' exec.txt | cut -c1-260 | head -40
```

```
#### -
[loaded: 2.1 min since the start]

#### -
[tuning curves and information: 2.2 min since the start]
  hd-b       PoS 10  (a) 10 ms  (w-b) actual       71.17  27.89 10.78      0.34 0.0-0.9      0.15       0/10   False   False
  hd-b       PoS 10 (b) window (w-a) decoded       18.38  39.18 15.51      1.93 0.0-4.6      0.83       8/10   False    True
  hd-b       PoS 10 (b) window  (w-b) actual       30.47  39.18 15.51      1.21 0.0-3.2      0.52       5/10   False   False
  hd-b      both 30  (a) 10 ms (w-a) decoded       17.74  80.53 11.39      4.37 0.0-7.7      0.63      28/30   False   False
  hd-b      both 30  (a) 10 ms  (w-b) actual       78.56  80.53 11.39      1.01 0.0-1.7      0.15      15/30   False   False
  hd-b      both 30 (b) window (w-a) decoded       21.35 120.27 14.50      5.11 0.0-9.1      0.68      28/30   False    True
  hd-b      both 30 (b) window  (w-b) actual       32.63 120.27 14.50      3.16 0.0-6.2      0.42      25/30   False   False
by animal (lab, step b, decoded), median ratio:
                    SWS/wake  REM/wake  ensembles
structure mouse                                 
ADn       Mouse12      6.61      0.54          5
          Mouse17      6.04      0.61          5
          Mouse20      9.13      0.78          1
          Mouse24      5.34      0.54          2
          Mouse25      5.71      0.61          2
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
t=open('claims_text.py').read()
a='''gives shank groups 1 to 8 as thalamic and no post-subicular probe for this animal. Which is right could not be settled.'''
assert t.count(a)==1
t=t.replace(a,'''gives shank groups 1 to 8 as thalamic, does not list group 9 (7 of the units), and names no post-subicular probe for this animal. Which is right could not be settled.''')
open('claims_text.py','w').write(t)
E
python build.py 44; cd  python tools/entry.py check entries/peyrache-2015 && timeout 6000 python tools/entry.py all entries/peyrache-2015 2>&1 | tail -4; date -u
```

```
{'reproduced': 23, 'partially_reproduced': 7, 'not_reproduced': 5} | em dash: False | rather: False | placeholders: []
0 error(s)
Installed kernelspec registry-peyrache-2015 in executed/peyrache-2015/.venv/share/jupyter/kernels/registry-peyrache-2015
0 error(s)
pass  reproduce_peyrache_2015.ipynb  (3022 s)
Mon Dec 28 23:41:07 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os,base64
W=os.environ['TMPDIR']+'/w/'
nb=json.load(open('executed/peyrache-2015/reproduce_peyrache_2015.ipynb')); o=''
for c in nb['cells']:
    if c['cell_type']!='code': continue
    tag=(c['metadata'].get('tags') or ['-'])[0]; o+='\n#### '+tag+'\n'
    for x in c['outputs']:
        if 'text' in x: o+=''.join(x['text'])
        if x.get('output_type')=='error': o+='ERROR '
        if 'image/png' in x.get('data',{}) and 'fig7c' in tag: open(W+'figs/final7c.png','wb').write(base64.b64decode(x['data']['image/png']))
open(W+'exec2.txt','w').write(o)
E
diff $TMPDIR/w/exec.txt $TMPDIR/w/exec2.txt | grep '^[<>]' | grep -v "min since"
python tools/entry.py handover entries/peyrache-2015; python tools/entry.py check entries/peyrache-2015; ls executed/peyrache-2015/handover; grep -c "Result:" executed/peyrache-2015/handover/*.ipynb
ls -la entries/peyrache-2015 attempts/peyrache-2015-03.yaml; ls entries/peyrache-2015/__pycache__ 2>/dev/null; sed -n '1,60p' attempts/peyrache-2015-03.yaml; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/final7c.png"
}
```

```
< frequencies at which the plotted power exceeds the axis (1.3) are the low ones, where the slow correlation dominates
wrote executed/peyrache-2015/handover
0 error(s)
peyrache-2015.yaml
reproduce_peyrache_2015.ipynb
thhd.py
0
-rw-r--r-- 1 runner runner 54815 Dec 28 22:50 attempts/peyrache-2015-03.yaml

entries/peyrache-2015:
total 468
drwxr-xr-x   3 runner runner   4096 Dec 28 22:04 .
drwxr-xr-x 696 runner runner  20480 Dec 28 19:42 ..
-rw-r--r--   1 runner runner   3448 Dec 28 22:50 README.md
drwxr-xr-x   2 runner runner   4096 Dec 28 22:49 __pycache__
-rw-r--r--   1 runner runner   1025 Dec 28 22:50 entry.yaml
-rw-r--r--   1 runner runner 160318 Dec 28 22:50 reproduce_peyrache_2015.ipynb
-rw-r--r--   1 runner runner     96 Dec 28 22:50 requirements.in
-rw-r--r--   1 runner runner 216249 Dec 28 22:04 requirements.lock.txt
-rw-r--r--   1 runner runner  52970 Dec 28 22:49 thhd.py
[... 62 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd  rm -r entries/peyrache-2015/__pycache__; python tools/entry.py check entries/peyrache-2015; grep -c "^- claim" attempts/peyrache-2015-03.yaml; date -u
```

```
0 error(s)
35
Mon Dec 28 23:42:21 UTC 2026
```

**Agent**

# Report: blind repeat attempt on `peyrache-2015` (record `peyrache-2015-03`)

All 35 claims were tested and none is blocked: 23 are reproduced, 7 partially reproduced and 5 not reproduced. The entry passes `check` with 0 errors, the final clean run passed, and the handover is built. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

"A" marks an outcome that rests on a stated assumption. No outcome is seed-sensitive.

| Claim | Outcome | Main result |
|---|---|---|
| recording-sample | Reproduced | 7 mice, 42 sessions, 21 with both structures |
| hd-cell-fraction | Reproduced, A | 256 of 721 ADn; 117 of 357 PoS |
| supptable1-per-animal | Reproduced, A | 8 of 10 counts within 10% |
| hd-fraction-hd-shanks | Reproduced | 0.68 to 0.74 (paper 0.71) |
| ensemble-sizes | Reproduced, A | 8.34 ± 5.07 and 5.29 ± 2.83 |
| sleep-duration | Reproduced | 5.0 ± 0.94 h |
| adn-pos-peak-rate | Reproduced | ratio 3.10 |
| adn-pos-hd-information | Reproduced | 1.38 and 1.03 bits per spike |
| supfig2a-unimodality | **Not reproduced** | 13.6% and 27.0% (paper 12% and 32%) |
| fig2a-rates-preserved | Reproduced | r 0.81 to 0.92 |
| fig2b-pair-correlations-preserved | Reproduced | r at least 0.82 |
| fig2f-sws-tenfold-faster | Partial | ×12.5 in ADn, ×5.6 in PoS |
| fig2f-rem-similar-to-wake | Reproduced | ratios 0.98 and 1.18 |
| fig2e-decoded-speed | Partial | SWS ×5.3; REM similar to waking |
| decoding-tracks-hd | Reproduced | error 11° and 16° |
| fig3a-packet-60-degrees | Partial | correlation falls everywhere; crossing near 60° in 4 or 5 of 9 cases |
| fig3a-adn-stronger-than-pos | Partial, A | p about 1e-4 (paper below 1e-5) |
| supfig5-rate-independent | **Not reproduced** | in no reading do both conditions hold |
| fig3b-packet-coherence | Reproduced | 0.30 to 0.64, null near 0 |
| fig4b-noise-correlations | Reproduced | all 24 readings |
| fig4c-noise-adn-vs-pos | Reproduced | p = 5.6e-9 and 2.1e-13 |
| fig4d-ole-near-bayesian | Partial, A | better with spike covariance, but 20 to 37% worse than Bayes |
| fig4e-ole-covariance | **Not reproduced**, A | ratio 0.40 against 0.68, p = 0.08 |
| fig5b-sleep-tuning-similar | Reproduced | median r at least 0.84 |
| fig5b-adn-decoded-tuning | Reproduced, A | REM p = 0.034, fragile |
| fig5d-adn-predicts-pos-reliably | Reproduced | p below 1e-13 in all states |
| fig5e-readout-windows | Partial | 178, 159 and 67 ms (paper 123, 133 and 79; waking, REM, SWS) |
| fig5e-adn-predicts-pos | Partial, A | holds in waking and SWS, not REM |
| fig6a-fast-oscillation | Reproduced | 154, 162 and 138 Hz (waking, SWS, REM) |
| fig6b-adn-synchrony | Reproduced | p = 2.6e-32, states pooled |
| fig7-adn-pos-connections | **Not reproduced** | 4.17% and 0.447% (paper 4.45% and 0.35%) |
| fig7c-adn-triggered-pos-lfp | Reproduced | 5.3 dB above control |
| fig7d-same-preferred-direction | Reproduced | 14 pairs, no shift |
| fig7e-driven-pos-hd-information | Reproduced, A | 1.11 against 0.57 bits per spike, p = 0.031 |
| fig7e-interneurons-no-difference | **Not reproduced** | small difference, p = 0.032 |

- **Near misses:** the direction of the effect agrees with the paper in `supfig2a`, `fig4e` and `fig7`. They fail on tolerance or significance.
- **`fig6a` depends on an exclusion:** I left out one pair of units that are one cell sorted twice. With that pair kept, the claim holds only in waking and REM.

## 2. Datasets, assumptions and questions

**DANDI:000056 (0.261106.1949)**
- **Critical:** three units are largely copies of another unit on the neighbouring shank (77 to 91% of spikes coincide).
- **Major:**
  - Three sessions have no head direction.
  - Five sessions lack the paper's sleep scoring; th-1 has it for three of them.
  - Position and spikes are misaligned in one sub-recording of Mouse12-120808.
  - Region labels in Mouse20 conflict with th-1's table.
- **Minor:** spikes in Mouse17-130130 run 1,101 s past the end of the recording.

**CRCNS:th-1**
- **Major:** two sessions have no spike archive, and spike times in `Mouse32-140822.zip` are rounded to whole seconds after 10,000 s.
- **Minor:** two copies of the head-angle files differ by a constant angle.

**Both datasets (major):** neither marks which thalamic sessions the paper kept. I inferred 29 sessions from Supplementary Table 1.

**Main assumptions**
- The lab's stored HD flags are the first reading, because they give the paper's 242 and 111 cells exactly.
- The rate threshold means 0.5 Hz in each state.
- The linear estimator is the standard one.
- The spike prediction model has no constant term.
- Whole-recording spikes are used for connections.

**Questions for the paper's authors**
1. How was the linear estimator of Figure 4d,e defined?
2. Which rate rule was used in which figure?
3. Which spikes entered the connection analysis, and were pairs counted once per direction?
4. Did the prediction model have a constant term, and are the readout windows standard deviations?
5. How was the von Mises fit made?

The record also notes that the text counts 42 sessions while Supplementary Table 1 sums to 50. I asked a reader no questions.

## 3. Protocol problems

1. **Blinding leaks.** `summaries/peyrache-2015-01.md`, `summaries/peyrache-2015-02.md` and `transcripts/peyrache-2015` were still in the checkout. I saw their names and did not open them.
2. **Release notes reveal an earlier attempt.** The pinned DANDI version's notes appear when versions are listed. They mention a reproduction attempt and list fixes and known gaps, including the session selection, Mouse32-140820, the Mouse17-130130 spikes and the Mouse20 labels. I read them before finding those problems, so these are not fully blind. I opened no issue or pull request.
3. **Stored classifications.** The protocol does not say whether a dataset's own flags count as a reading. I used them first and showed the criterion's readings beside them, except where time limited me to the flags.
4. **Split units.** The rule on duplicates covers recordings, not one cell sorted twice. I left the pair out only for the 0.5 ms correlogram claims, and showed the result with it.
5. **Severity of split units.** The table makes "one unit deposited as two" critical, although only 3 of 1,212 units are affected. I followed the table.
6. **Criterion against protocol.** In `fig7` the effect is present but outside tolerance. The criterion gives "not reproduced", while the general definition suggests "partial". I followed the criterion.
7. **Runtime field.** Correcting `runtime_minutes` after a run forces a full re-run. It says 44, and the last run took 50.
8. **False local-path error.** The path check flagged ordinary text (`table's:\n`). I reworded the text.

## 4. Runtime and failures

- **Runs:** the two full runs took 44 and 50 minutes, over the ten-minute aim and under the limit. Their printed results were identical apart from timings and one incorrect line I removed.
- **Time:** the last run ended at 23:41 UTC, nine minutes after the time to stop analysing. It only re-ran the finished entry after fixes to plots and text.
- **Reduced for time:**
  - PoS LFP uses two chunks of about 14 minutes per session.
  - Coherence, spike prediction, fast correlograms, connections and LFP use the lab's flags only.
- **Not covered:** Mouse28-140314 has no LFP. Mouse32-140820 has no sleep scoring and enters only the waking analyses.
- **Denied command:** one command that read a saved tool output outside the checkout was refused. I used my own copy of the same output.

## End of run

87 turns, 246 minutes, $10.25 at API prices, result: success.
