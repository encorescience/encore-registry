I've done steps 1 to 6 for moeinzadeh-2020 on wctecgdb 1.0.1: the notebook runs in 53 s in a clean environment, `entry.py check` reports no errors, and the handover is built. Of the 16 claims, 6 are reproduced, 5 partially reproduced, 5 not reproduced and none blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| dataset-composition | reproduced |
| table1-signals | reproduced |
| table2-diagnoses | not reproduced (NSTEMI 22 against 23, SVT 3 against 2) |
| table3-reconstructed-precordials | reproduced |
| table4-correlation | not reproduced (V1 to V6 average 0.74 to 0.87) |
| table4-sprague-geers | not reproduced |
| fig7a-wct-amplitude | not reproduced (assumed) |
| fig7b-ra-amplitude | partially reproduced (assumed) |
| fig7c-la-amplitude | partially reproduced (assumed) |
| fig7d-ll-not-negligible | not reproduced (assumed) |
| limb-mean-order | reproduced (assumed) |
| fig6-ra-above-la | reproduced, 29 patients (assumed) |
| fig5-patient13-ra-dominant | partially reproduced (assumed) |
| fig3-patient32-large-wct | partially reproduced (assumed) |
| fig4-wct-polarity | partially reproduced (assumed) |
| wct-p-and-t-waves | reproduced (assumed) |

## 2. What was found

**About the dataset**
- **Critical.** In 1.0.1 the stored WCT signal is not the mean of the LA, RA and LL signals stored beside it (median r 0.62; below 0.9 in 440 of 540 records). The recorded V1 to V6 do equal UVi minus that mean (V4 median r 1.000). The 1.0.1 WCT follows the 1.0.0 WCT, so it was apparently not rebuilt when 1.0.1 re-cleaned the limb and chest signals. In 1.0.0 the WCT is exactly the mean. This is what makes Table 4 fail on 1.0.1.
- **The paper's tables match the older version.** On 1.0.0, Table 2 matches on all 32 rows and the nine Table 4 correlations are within 0.005. Yet the paper's description of the cleaning (0.05 to 149 Hz) matches 1.0.1, and it names no version. The Table 2 difference is one patient whose diagnosis changed between versions. The release notes name patient061, but the header that changed is patient060's.
- **Minor.**
  - 144 of the 1.0.1 headers contain a byte that is not valid UTF-8 (all of 1.0.0's are valid).
  - Diagnoses are free text: 43 labels, some misspelt, for Table 2's 32 rows.
  - Table 4 prints a phase error of 0 for every lead, which the cited metric cannot give with correlations below 1.

**Assumptions.** The QRS window is R ± 60 ms (the paper gives no width). R peaks come from my own detector on lead II; it agrees with wfdb's GQRS on 975 of 977 beats. The PR baseline window and the P/T windows are standard choices. In the cleaned Table 4 reading I used the stored WCT, citing Section 2, paragraph 6; the mean of the limbs is shown only as a variant.

**Questions for the paper's authors** (recorded as two `methods_unavailable` findings): which segments, beats, window and ratio give Figures 3 to 7; the neutral threshold for Figure 4; how P and T waves were judged; how Table 4 was averaged; and which version and which WCT were used.

**Questions for a reader:** none.

## 3. Where the protocol was unclear, wrong or missing something
1. physionet.org timed out from the runner, sandboxed or not. I read the `physionet-open` S3 bucket at the same versioned paths and pointed wfdb's index URL there, then recorded this as a deviation.
2. The protocol gives no way to learn version dates when the archive's page cannot be reached. I read the project page from the Internet Archive and listed it under `inputs`.
3. `entry.py check` rejects a second version of the same dataset under `related`. I removed 1.0.0 from entry.yaml and listed it under `inputs` as a variant.
4. A finding seen in the pinned version but absent from an *earlier* one has no field: `fixed_in` is only for later versions. I gave `versions: [1.0.1]` and said so in the statement.
5. The "measured" rule covers several readings that match, not the case where none matches. I recorded the first listed reading, or the one a partial outcome rests on, and said which in the notes.
6. Table 2's criterion says spelling differences don't count, but not how combined diagnosis labels map to rows. I ran a spelling-only and a grouped reading; neither matches on 1.0.1.

## 4. Runtime and failures
The work took about 28 minutes (22:46 to 23:14 UTC). The notebook runs in 53 s with a peak memory of 1.6 GB, reading both versions (1080 files each). Nothing failed besides the physionet.org connection. Some untracked dotfiles (`.bashrc`, `.idea`, `scripts` and others) appeared in the repository root, I believe from the environment; I did not create or touch them, and the workflow should leave them out of the commit.

Files are in `entries/moeinzadeh-2020/`:
- `reproduce_moeinzadeh_2020.ipynb`
- `wct.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/moeinzadeh-2020-01.yaml`.
