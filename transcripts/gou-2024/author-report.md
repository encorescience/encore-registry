I finished steps 1 to 6 for gou-2024 (handover is built in `executed/gou-2024/handover/`), with nothing committed. The main result is that the dandiset cannot test any of the paper's findings on its recordings: every file holds only a raw two-photon movie, with no stimulus, epochs, regions of interest or traces. Only the two model claims, which need no data, were tested.

## 1. Outcomes (42 claims)

| Claim | Data | Outcome |
|---|---|---|
| figs1e-ln-model-no-change | elsewhere (simulation) | reproduced, rests on an assumption (`assumed: true`); measured 0.016 against the 0.05 criterion |
| figs3-lnl-model | elsewhere (simulation) | reproduced, `seed_sensitive: true` |
| fig1b-natural-sparsity-varies | elsewhere | blocked, `other`: the image database's site (pub.uni-bielefeld.de) shows scripts a bot-check page, and the 44 images used are not listed |
| stim-sparsity-index-values and the other 38 claims on the recordings | dataset | blocked, `dataset_missing` |

## 2. The dataset, assumptions and questions

**Version:** 0.250602.0251, pinned because it is the only published version and the draft has the same 282 blobs. The paper links the dandiset without a version.

**Problems found in the data:**
- **Nothing but the movie (major):** all 282 files have empty stimulus, intervals, processing, analysis and optogenetics groups. There is no stimulus record, no probe stimuli, no laser timing and no ROIs.
- **Wrong frame rate (major):** the movie's own rate is 3 Hz, but the imaging plane says 13 Hz. The data fit 13 Hz: the 123 recordings of 11994 frames last 15.4 min, matching the paper's "~15 minutes", and the flash probe repeats every 27 frames (2.1 s). Times computed from the movie's rate are 4.3 times too long.
- **Experiments not labelled (major):** nothing says which experiment a file belongs to or which flies the paper analysed. Frame counts fall into 11 values, the only hint. Most cell types have more files than the paper's fly counts (for example L3: 16 files against 8 flies); Tm2 has 19 against 8 + 12.
- **Wrong unit (minor):** the movies are labelled dF/F but hold raw integers from -29 to 16394.
- **Empty last frame (minor):** 9 of the 11 sampled movies end with an all-zero frame.
- **No duplicates:** two chunks of every movie and all start times were compared, and no recording was deposited twice.

**The paper's Dryad deposit** (DRYAD:t1g1jwtbs, "all experimental data necessary to create figures") needs credentials and was not staged for this run, so I recorded it under `missing_datasets`. The paper should be listed on DRYAD:t1g1jwtbs so a later attempt gets it.

**Assumptions:**
- **LN model, stimulus length:** with the experiments' length (N = 3600 per fill fraction) the claim fails; the normalized filters differ by 0.15 to 0.22 of their norm. I adopted a long stimulus (N = 360000), because the Figure S1E legend says the filters "fall exactly on top of one another".
- **LNL model:** the time unit of the time constants (seconds or milliseconds) and the stimulus length were both run both ways. All four combinations pass with the claim's seed. At N = 3600, some of the other seeds fail every reading.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
- Which time unit and simulated stimulus length the models used.
- What the second filter (f2) of the LNL model is, since the extracted formula is garbled.
- The linked model code returns 404.

I also recorded a `paper_inconsistency` finding (the Quantification section swaps signed-rank and rank-sum tests) and a `selection_undocumented` finding (the 44 natural images are not listed).

I asked a reader no questions.

## 3. Where the protocol was unclear or missing something

1. **Which block reason** when the missing data may sit in the paper's other deposit, which could not be read. `data_missing` excludes data that is public elsewhere; I used `dataset_missing` and wrote in the notes that it would be `data_missing` on the dandiset alone.
2. **No way to get a Dryad deposit staged.** Step 1.4 says to use the authors' deposits in archives the registry reads, but an author run cannot ask for Dryad files to be staged. I recorded it under `missing_datasets` and flagged it for listing.
3. **"Elsewhere" claims that are simulations.** The protocol does not cover them, and `entry.py check` requires `inputs` for them. I listed the paper's STAR Methods as the input.
4. **No block reason for outside data behind a bot check.** "Never `data_missing`" applies, and `not_runnable` covers software or time limits. I used `other`.
5. **The clock check** ("every stream shares the clock") cannot be done with a single stream and no stimulus. I reported the rate checks as consistent with the data and named the gap.
6. **How far to go when checking for duplicates** on 139 GB is not said. I compared two chunks per file plus start times, and stated what this would miss.
7. **Seed sensitivity when a claim is judged under several readings** is unclear: which reading's result counts per seed? I set `seed_sensitive` because some seeds fail at one stimulus length.

## 4. Runtime and failures

- The notebook runs in 887 s (about 15 min). `lock`, `all` and `check` pass with 0 errors, and `handover` is built.
- Total work took about 1 h 15 min, ending at 15:30 UTC.
- Nothing failed. The data that could not be reached were the Dryad deposit (401 without credentials), the model code on GitHub (404) and the Bielefeld image site (bot check).
