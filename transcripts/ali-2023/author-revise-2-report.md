The round-2 revision of `ali-2023-01` is finished. The verifier agreed with all 25 outcomes, so none changed and nothing is under `proposed`. The final `python tools/entry.py all entries/ali-2023` passed with 0 errors, its numbers are unchanged from the run I checked the conclusions against, and nothing is committed.

**Outcomes:** 10 reproduced, 8 partially reproduced, 6 not reproduced, 1 blocked.

**Whose recording is `07-E-2.wav`?**
- **The question:** the verifier asked whether this file, stored under 1007-E, is really the missing distension ECG of 1008-E.
- **The evidence for a mix-up:** both case report forms name the same two files. The barostat logs date both visits to 30 April 2022, not a day apart as their file names suggest.
- **The answer:** the recording is patient 1007's. Its heart rate is 65.5 per min and its beat shape matches that patient's other files, while patient 1008 runs at 94 to 106 per min. The file stays where it is.
- **The record:** a new notebook cell shows this, and it is finding 19 (minor). No critical finding is needed.

**Corrected**
- **Visit 2, SD2:** the record wrongly said only the test misses. The change also misses its tolerance, by 0.06 points (-13.20% against a limit of -13.26%).
- **Finding 1 and the summary:** they no longer say all three forms name their own missing file. Only those of 1003-E and 1020-A do.
- **Finding 9:** it no longer claims settings were changed per file.
- **README and summary:**
  - They now list the two least settled outcomes: the visit 2 fall of SD2 and SD2/SD1, and the visit 1 rise of SI.
  - They say which choices the combined readings leave out.
  - They say the visit 1 rise of SI is not significant against the first part of the baseline.

**Added**
- The visit 1 SI outcome changes when any one of 11 of 16 patients is left out.
- Both sets of 24 combined readings that use inflations only are now listed.
- A table shows which outcomes change with the R peak threshold, artifact rule or SI bin alone.
- The rule for "rests on an assumption" is stated in full. The four conclusions marked only because of a variant now name that variant.
- Round 1's cell numbers are noted as belonging to the older notebook.

**Not done, and why**
- Finding 16 (the noisy 1010-D recording) stays minor. The verifier accepted that but called major arguable; the noise is plain in the trace. The finding now names the outcome that depends on it.
- There is no `questions/ali-2023.yaml`, because the verifier found no misreading in the claims file.
- What became of the 1008-E distension ECG can't be told from these data. Finding 19 asks about it.
