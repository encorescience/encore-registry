I've written the reconciliation of padilla-coreano-2022-02 against padilla-coreano-2022-01. `python tools/entry.py check entries/padilla-coreano-2022` reports 0 errors, and both notebooks ran cleanly: the main one in 531 s and the new `earlier_findings.ipynb` in 232 s. The record only gained lines; none of the blind attempt's outcomes, statements or notes changed. Nothing is committed.

**1. Blind: yes.** The audit found six lines, and none of them points at the earlier attempt. Five are links in the protocol docs to the public site and pilot notes. The sixth is this attempt's own GitHub Actions runner URL, inside the script that wrote the record.

**2. Earlier findings**

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1 spike times on a 2/3 scale | still_present | 2 | reported again |
| 2 spikes vs raw voltage offset in the chrimson files | still_present | 14 (on_prompt) | rechecked: same 18 files at -28.361 to -5.948 s, ephys3-4-2v4 at 4.897 s, same 3 files with no match |
| 3 neural vs behaviour offset (video_gap) missing | still_present | 1 | reported again |
| 4 all units unsorted | still_present | 3 | reported again |
| 5 missing data | still_present | 7 | reported again |
| 6 ephys files without behaviour, BLA pose missing | still_present | 4 | also new finding 13 |
| 7 pose identity unknown | still_present | 6 | reported again; the missing nose is not mentioned |
| 8 delivery at 0.49 s | still_present | 8 | reported again |
| 9 pair_in_dataset wrong | still_present | 9 | reported again |
| 10 session start, swapped mouse numbers | still_present | 10 | also new finding 11 |
| 11 one recording deposited in two files | still_present | 15 (on_prompt) | rechecked: identical samples at 4 points |
| 12 label mirror below 1 in two sessions | still_present | 5 | rechecked: same two sessions, 0.675 and 0.756 |
| 13 counts match the paper | not_checked | | a check that passed (rated none); counts confirmed anyway |
| 14 which tones were scored is unknown | still_present | 5 | reported again |
| 15 paper's input gives the offset | not_checked | | a check that passed (rated none), not repeated |
| 16 14 animals vs 13 mice in the paper | still_present | 16 (on_prompt) | rechecked |
| 17 threshold direction not given | still_present | 17 (on_prompt) | paper text |
| 18 ED 5d latency source not given | still_present | 18 (on_prompt) | paper text; the tone question is finding 5 |

**3. New findings:** 12 (electrode metadata) is the only finding of padilla-coreano-2022-02 that no earlier finding points at. Numbers 14 to 18 are earlier findings I re-added with `found: on_prompt`.

**4. Outcomes that differ**
- **fig1i, ed5j, ed5k** (earlier reproduced, not_reproduced, reproduced; now blocked): cause `reading`, medium confidence. Neither attempt found the neural-to-behaviour offset in the files.
  - The earlier attempt estimated it per file from port-entry responses, on 17 of the 34 labelled files.
  - Its estimates agreed with the paper's processed input within 1 s in 16 of those 17.
  - This attempt tested only tone-locked firing, judged the offset unrecoverable and blocked all three claims.
  - I gave no `supports` for these three.
- **ed5b** (earlier reproduced, now partially_reproduced): cause `reading`, supports partially_reproduced, medium confidence. Both attempts find rank 1 highest (90.9% with ties left out). The difference is in what was counted as competitions per rank:
  - The earlier attempt counted all 53 files (12, 11, 15, 15, within tolerance), though its percentages rest on only the 36 decided competitions.
  - This attempt counted the 20 labelled competitions (12, 9, 11, 8), three outside tolerance.
- **ed5c** (earlier partially_reproduced, now blocked): cause `label`, supports partially_reproduced, high confidence. Both find rewards do not differ (p = 0.498 and p = 0.880) and that no file holds body weights. This attempt kept `blocked` even though its own verifier would give partially_reproduced.

**5. What did not fit the protocol**
- **Pilot notes:** `docs/pilot-notes.md` has only one heading after pilot-13, for pilot-14, so pilot-15 to pilot-20 are not described there. I filled the `protocol` field from the version notes in `docs/protocol.md` (pilot-18, 19 and 20). None of those changes explains an outcome difference.
- **Findings 13 and 15:** these are checks that passed, rated none. None of the allowed statuses fits them, so I used `not_checked` and explained why in the note. Under pilot-20 a check that passed is not a finding, so I did not re-add them.
- **Stray files:** untracked dotfiles (`.bashrc`, `.zshrc`, `.gitconfig`, `.vscode` and others) and a `scripts` directory sit in the repository root. I didn't create them and left them alone, but the commit step should not pick them up.
