The round-2 revision of `mittag-2022-01` is finished and no outcome changed. The final clean re-run passed in 758 s, the entry check reports 0 errors, and the key numbers in the conclusion and record match it. Nothing is committed.

## Outcomes
- **`sec32-reliable-assr`:** still reproduced on an assumption, for the one deposited infant only.
- **The other 20 claims:** still blocked as `data_missing`.
- The verifier agreed with all 21. I proposed no changes, so no third round is needed.

## The "stale" numbers
The numbers the verifier called stale came back in both of my new runs, for example 7 of 12 locking values with p below 0.05. The copy the verifier read had 6 of 12.

The seeds are the same, so the likely cause is the processor. On a 32 s piece, one computer repeated exactly, while a different linear algebra kernel moved the head positions by up to 0.01 mm. I quote the new run and state in the summary and record how the two runs differ. The main results hold in both.

## Corrected or added
- **Uneven response:** the conclusion and notes now name the bands that do not exceed noise. They also say that theta, the paper's main band, passes the false-trigger check with only one of the two baselines.
- **Empty-room control:** the notebook now shows that the 10 sets overlap heavily and that the recording has no triggers. The text says it cannot rule out equipment interference.
- **Snapshots:** a checksum comparison shows the recording and the files behind findings 1 to 5 and 9 are identical in all four versions, so those findings keep them.
- **Early signal before tSSS:** its removal is now credited to tSSS and movement compensation together. A new row shows the cardiac projectors do not explain it.
- **Smaller fixes:**
  - The "one of 53" wording is gone.
  - Finding 9's two z values are printed in the cell it names.
  - Memory use is now printed.
  - The record says that round-1 cell numbers refer to the old notebook.

## Not done
- **tSSS alone:** I did not run it apart from movement compensation, so I changed the wording instead.
- **Processor differences:** I disclosed them but did not remove them, because I could not test a fix on a second machine.
- **Rule fixed on faulty code:** this cannot be checked after the fact and stays disclosed.
- **For the paper's authors:** how reliability was judged, and whether `sub-102` is in the final sample.
- **Reader questions and critical findings:** there were none to record.

`git status` also lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`. They look like sandbox placeholders, so the commit should include only the five modified files: the attempt record and four files in the entry.
