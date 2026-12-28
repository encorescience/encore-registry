The `reconciliation` block is in `attempts/chen-2026-03.yaml`, and the record passes the entry check with 0 errors. The new notebook `entries/chen-2026/earlier_findings.ipynb` is in `entry.yaml`. Both notebooks passed a clean run (503 s and 79 s). The blind attempt's outcomes, notes, findings, claims file and notebook are unchanged, and I did not commit or push.

## 1. Was the author blind?

I recorded `blind: false`. The author saw no record, entry, question or transcript of `chen-2026-02`, and none of its outcomes or test results. Two inputs it was given carried some of what the earlier attempts found:
- **Claims file header:** it mentions the duplicated wild-type sections of Figures 5D and 5E, the odd 0.0766 value in Figure 4D, and the matching traces of mouse 4885.
- **Release notes of 0.261203.1325:** they list the fixes to the power labels, zero-length pulses, dF/F unit and epochs table description.

Findings 2, 4 and 12 of `chen-2026-03` are therefore not independent of the earlier work. Earlier repeat attempts in the same situation were also marked `false`.

## 2. Earlier findings

Five are fixed and 18 are still present. None is partly fixed or unchecked.

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | Published Calb1 traces not in the files | still present | 1 |
| 2 | Paper's other deposits not named | fixed | |
| 3 | Recording of mouse 4398 cut short | still present | 3 |
| 4 | Epochs table description wrong | fixed | |
| 5 | Mice 3742 and 4885 with 0.33 s trains (wrong power labels) | fixed | |
| 6 | dF/F unit given as a.u. | fixed | |
| 7 | Archive summary lists only behaviour | still present | 14 (on prompt) |
| 8 | Excluded mice not mentioned | fixed | |
| 9 | Code's window starts 1 s after onset | still present | 7 |
| 10 | Code plots 4 mW for Figure 6E | still present | 7 |
| 11 | Spontaneous integrals divided by number of samples | still present | 6 |
| 12 | Welch or two-sample test, Figure 6 | still present | 15 (on prompt) |
| 13 | Paper does not cite the dandiset | still present | 16 (on prompt) |
| 14 | Figure 2B direction against sample labels | still present | 8 |
| 15 | 254 phosphopeptides against 289 | still present | 10 |
| 16 | 69 and 16 proteins are adjusted-p counts | still present | 17 (on prompt) |
| 17 | Test named in the Figure 1D legend | still present | 11 |
| 18 | Section of mouse 1723 entered twice | still present | 12 |
| 19 | Figure 4 and 5 legends against source data | still present | 13, rest in 18 (on prompt) |
| 20 | G2019S mice not identified | still present | 19 (on prompt) |
| 21 | Images used not stated | still present | 20 (on prompt) |
| 22 | Imaris thresholds and blot quantification missing | still present | 21 (on prompt) |
| 23 | Wrong excitation in three images' metadata | still present | 22 (on prompt) |

For finding 23 I read the metadata of nine images, not all 168.

## 3. New findings

Findings 2, 4, 5 and 9 of `chen-2026-03` are new, in that no earlier finding points at them. Finding 2 (wrong power labels in the older version) explains earlier finding 5. Finding 4 covers what still differs between the files and the paper's Methods.

## 4. Outcomes that changed

One of the 18 claims changed: `fig2b-rab3-phosphorylation`, from not reproduced to partially reproduced.
- **Cause:** `reading`, with high confidence. Neither the paper nor the criterion says whether abundances were normalised between samples.
- **Numbers:** both attempts have the same ones: 1694 and 1810 altered peptides as deposited, and 243 and 282 after median centring, against 289 in the paper.
- **Difference:** the earlier attempt let the deposited values decide; this one used the centred values, as a stated assumption made after both results were known.
- **Best supported:** partially reproduced, because the published differences fit centred values. RAB3 T86 goes against the claim either way, unless the sample labels are the side that is reversed.

## 5. Where the protocol did not fit

1. **Earlier entry:** this checkout's history is a single commit, so the prescribed `git show` returns the new entry. I used `earlier-entry/` and could not compare it with the history.
2. **Findings with several parts:** `now` takes one number. Earlier finding 19 points at 13, and its other parts are in the added finding 18, which nothing points at.
3. **Blindness:** the protocol lets the author keep the claims file and read the release notes, but does not say whether what they reveal makes an attempt not blind.
4. **Problems in the paper's other deposits:** findings about Zenodo, PRIDE or BioImage Archive files have no place of their own. I recorded them as `about: paper`, as the blind author did.
5. **Pilot notes:** `docs/pilot-notes.md` has no headings for pilot-11 or pilot-15 to pilot-20. I took those changes from the protocol and the schema.
