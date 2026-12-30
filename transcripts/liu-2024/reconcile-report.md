The `reconciliation` block is written in `attempts/liu-2024-02.yaml`, and `entry.py check` gives 0 errors. I did not get one uninterrupted run of the entry. `entry.py run` hit the 2-hour command limit after three of the six notebooks. I ran the other three separately with the same `nbconvert` command in the same locked environment. All six passed, but there is no clean-run stamp, and a complete run took about 3 hours at this machine's speed. Nothing is committed.

## 1. Was the author blind?

I set `blind: false`. The author saw no earlier record, entry, question, transcript or note, and the audit lines are harmless. It did read the header of the claims file, which the first attempt's author wrote. That header says:
- some sessions duplicate others;
- the file labelled m542 holds mouse 543's data;
- the rSLDS claims were blocked.

It saw no outcome or measured value. Earlier reconciliations recorded the same case as `false`.

## 2. Earlier findings

Both attempts used the same dataset version, and all 11 findings are still present.

| Earlier | Subject | Now |
|---|---|---|
| 1 | Latent factors promised, only weights deposited | 16 (on prompt) |
| 2 | No sessions with inhibition of the female's VMHvl | 14 |
| 3 | File labelled m542 holds mouse 543 | 4 |
| 4 | One mouse named both 543 and m543 | 17 (on prompt) |
| 5 | Five recordings filed under two experiments | 1 (also 2, and 18 on prompt) |
| 6 | Per-mouse traces processed differently | 19 (on prompt) |
| 7 | Receptive day not recorded | 7 |
| 8 | Animals and trials used are not identified | 11 |
| 9 | Pencil-cup period and labels undescribed | 6 (also 15) |
| 10 | Placeholder or wrong metadata | 9 (also 8) |
| 11 | Public code is demonstration code only | 20 (on prompt) |

## 3. New findings

Findings 3, 5, 10, 12 and 13 are new. Findings 2, 8 and 15 have no pointer either, but they cover parts of earlier findings 5, 10 and 9.

## 4. Outcomes that changed

Twelve outcomes differ.

| Claim | Earlier | Now | Cause |
|---|---|---|---|
| fig2e | not reproduced | partially | `reading` |
| ed3b | blocked | partially | `reading` |
| fig3c, fig4b, fig4d, ed9j, fig5k | blocked | partially | `error` in the earlier attempt |
| fig3a, ed3s, ed4b, fig4h, fig5c | blocked | not reproduced | `error` in the earlier attempt |

- **fig2e:** the paper does not say how the GLM penalty is chosen, and that choice decides whether the ordering holds. The evidence supports partially reproduced, by a thin margin.
- **ed3b:** both attempts saw the same pattern in the same 544 cells. Only this one assumed that the unlabelled end of the recording is the pencil-cup period.
- **The ten rSLDS claims:** the earlier record says `ssm` could not be built, but its own transcript shows it installed and fitting. My confidence is medium, because the time limit also rose from 30 to 60 minutes.
- **Supported outcome:** among the ten, I named one only for ed4b (not reproduced). The others rest on assumptions about the model or on which mice the paper used.

## 5. What did not fit in the protocol

- **Claims header:** the blind author keeps a claims file whose header carries earlier findings.
- **Unhidden summary:** `tools/blind.sh` does not hide `summaries/liu-2024-01.md`, which states earlier results. I found no sign that the author opened it.
- **One pointer per finding:** `now` takes a single number, so the site will label findings 2, 8, 15 and 18 "New" although they cover parts of earlier ones.
- **Unverified critical rating:** I rated finding 18 critical, for three ovariectomy recordings deposited twice. No verifier reviews findings added at this step.
- **Pilot notes:** they have no sections for pilot-11 or pilot-15 to pilot-20, so I took those changes from the protocol and `tools/entry.py`.
- **Missing criteria:** the twelve claims the first attempt blocked still have no criterion, so this attempt judged eleven of them by its own rules.
- **Run time:** `entry.py run` cannot run a single notebook, so adding one 3-minute notebook means re-running everything. `rslds.ipynb` took 59 minutes here, against a limit of 60.
