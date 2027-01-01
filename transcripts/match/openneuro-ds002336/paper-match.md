# openneuro-ds002336 · paper-match · run 52882124297

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds002336.yaml; ls -la paper/; grep -n -i -A60 "step 1\|^## 1" docs/pipeline.md | head -120; grep -n -B3 -A60 'ds002336' targets/openneuro.json | head -120; ls papers/match | head; grep -rl "ds002338\|ds002336" papers targets | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds002336\",tag:\"2.0.2\"){description{Name Authors ReferencesAndLinks DatasetDOI HowToAcknowledge} readme summary{subjects sessions tasks modalities size totalFiles} files{filename directory}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Grep**

```json
{
 "pattern": "subjects|participants|motor loc|localizer|MIpre|MI_pre|64|Verio|available|questionnaire|exclu|randomi|counterbal",
 "path": "paper/10.3389-fnhum.2017.00193.txt",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 6000 paper/10.3389-fnhum.2017.00193.txt; echo; echo =====; grep -n -i "match" docs/pipeline.md | head -40; sed -n 1,80p tools/paper_match.py; grep -l "by: agent" papers/match/*.yaml | head -3 | xargs -n1 cat | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.3389-fnhum.2017.00193.txt; grep -n -o -i -E ".{150}(Verio|TR ?=|repetition time|questionnaire|openneuro|supplementary material|data avail|shanoir).{0,250}" $P | head -20; sed -n 185,215p $P | cut -c1-700
q(){ curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d "{\"query\":\"{snapshot(datasetId:\\\"ds002336\\\",tag:\\\"2.0.2\\\"){files$1{id filename directory}}}\"}"; }
q "" > $TMPDIR/root.json
for s in $(jq -r '.data.snapshot.files[]|select(.filename|startswith("sub-"))|.id' $TMPDIR/root.json); do
 for d in $(q "(tree:\\\"$s\\\")" | jq -r '.data.snapshot.files[]|select(.directory)|.id'); do q "(tree:\\\"$d\\\")" | jq -r '.data.snapshot.files[].filename'; done; done | grep -E "bold.nii|\.eeg$" | sed 's/.*sub/sub/' | sort | awk -F_ '{a[$1]=a[$1]" "$2"_"$3} END{for(i in a)print i,a[i]}' | sort
```

Result: the fetched text is not kept.

**Agent**

The file list shows the paper's own recording gaps, so this is settled. I'll write the verdict now and check the one unexpected missing file, the EEG-NF BOLD run for sub-xp102.

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds002336.yaml <<'E'
  verdict: primary
  by: agent
  reason: The paper names no dataset, but its ten subjects, six simultaneous EEG-fMRI runs, scanner and EEG settings are those the archive describes, and the archive cites it for the acquisition methods. The file list also shows the paper's own gaps, with no MIpre or MIpost runs for two subjects and no EEG for those runs in one more.
  evidence:
  - source: Methods
    quote: "Ten right-handed NF-naïve healthy volunteers with no prior MI-NF experience"
  - source: Methods
    quote: "For two participants out of the 10, MI_pre and MI_post could not be acquired due to technical"
  - source: Methods
    quote: "EEG data of MI_pre and MI_post runs from one subject was accidentally lost."
  - source: archive metadata
    quote: "Data acquisition methods have been described in Perronnet et al. (2017, Frontiers in Human Neuroscience)."
  - source: archive metadata
    quote: "For this study, 10 subjects performed three types of NF runs (bimodal EEG-fMRI NF, unimodal EEG-NF and fMRI-NF)."
E
python tools/paper_match.py validate papers/match/openneuro-ds002336.yaml
for q in "Ten right-handed NF-naïve healthy volunteers with no prior MI-NF experience" "For two participants out of the 10, MI_pre and MI_post could not be acquired due to technical" "EEG data of MI_pre and MI_post runs from one subject was accidentally lost."; do grep -cF "$q" paper/*.txt; done
q(){ curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d "{\"query\":\"{snapshot(datasetId:\\\"ds002336\\\",tag:\\\"2.0.2\\\"){files$1{id filename directory}}}\"}"; }
s=$(jq -r '.data.snapshot.files[]|select(.filename=="sub-xp102")|.id' $TMPDIR/root.json)
for d in $(q "(tree:\\\"$s\\\")" | jq -r '.data.snapshot.files[]|select(.directory)|.id'); do q "(tree:\\\"$d\\\")" | jq -r '.data.snapshot.files[].filename'; done | grep -v "eeg$\|vhdr\|vmrk"
git status --short
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds002336.yaml; echo "exit $?"; python tools/paper_match.py status openneuro-ds002336; grep -n "^#" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

**10.3389/fnhum.2017.00193** (Perronnet et al. 2017, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task"): `primary`.

**Deciding evidence:** the dataset's file list shows the same recording gaps the paper reports.
- The paper says MI_pre and MI_post could not be acquired for two of its ten participants. The dataset has no such runs for sub-xp101 and sub-xp104.
- The paper says the EEG of those runs was accidentally lost for one more subject. The dataset has only the BOLD files for sub-xp109.

**Supporting evidence:** the paper itself names no dataset. The archive's README says the acquisition methods "have been described in Perronnet et al. (2017, Frontiers in Human Neuroscience)". The ten subjects, six-run protocol, 3T Verio scanner and 64-channel EEG sampled at 5 kHz also match.

**For whoever attempts it:**
- **Missing run:** version 2.0.2 lists no BOLD file for the EEG-NF run of sub-xp102, a gap the paper does not mention. The paper's comparison of bimodal with EEG-only neurofeedback may therefore have one subject fewer. This is not recorded in the match file.
- **Excluded participant:** the paper drops one participant for motion artifacts, one of the two without MI_pre and MI_post, so sub-xp101 or sub-xp104.
- **Questionnaire:** the paper also reports questionnaire results. The README does not mention them, and I did not look for them elsewhere in the dataset.

`papers/match/openneuro-ds002336.yaml` passes validation and its status is `matched`. I opened no data files.

## End of run

8 turns, 1 minutes, $0.34 at API prices, result: success.
