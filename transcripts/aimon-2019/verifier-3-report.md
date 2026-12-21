**Verifier report, round 3: aimon-2019-01 (CRCNS fly-1)**

The claims file has 27 claims and the attempt record has 27 outcomes. Only one outcome carries a `proposed` field: methods-photobleaching, which goes from blocked (too_large) to reproduced. The README's statement that "the verifier would rate it partially reproduced" for fig5-v-precedes-lag is not a proposed change in the record, so I did not review it.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| methods-photobleaching | reproduced | Yes, with one correction to the stated reason | — | See below |

**Reason (cell indices are in photobleaching.ipynb):**

- **The numbers come from the data.**
  - Cell 3 lists the files and the frame rates from the Renaming notes.
  - Cell 5 reads 26 recordings, leaving out TGSB1 and TGSB2, which have no rate.
  - Cell 7 gives each fly's mean intensity over the volume in 1 s windows at 0–1, 5–6, 30–31 and 35–36 s, using `fly1.raw_window_means`. That helper sums every voxel of each frame taken from the decompressed raw stream, before any detrending, as the criterion requires.
  - Cell 8 averages over flies. I recomputed the a_1s means from the per-fly values in cell 7:
    - ArcLight: (13.63 + 11.34 + 12.28 + 10.20 + 11.22) / 5 = 11.73%.
    - All 18 GCaMP6 flies: 260.46 / 18 = 14.47%.
  - Both match the record (14.5% and 11.7%), and so does the 20x set at 19.42%.
- **The criterion is applied as written.**
  - Reading (a) with 1 s means is one of the four readings the claims file lists in advance.
  - "All GCaMP6 recordings" is one of the N options the claims file names.
  - Under that reading, GCaMP6 at 14.5% is within 13 ± 9 and ArcLight at 11.7% is within 20 ± 13. The claims file asks for both means within tolerance "under one reading", so the claim passes (cell 8: "GCaMP6, all: readings with both within: ['a_1s']").
  - The pass does not depend on treating GSB1–7 as 20x: the all-GCaMP6 set passes on its own.
  - ArcLight fails the other three readings (−2.7%, 6.2%, 5.7%), and the 20x-by-folder set fails a_1s (22.6%). All of this is reported openly.
- **The choices were not made to reach the result.**
  - The only choice outside the criterion is leaving out AOL1, GOL5 and GOL7 from reading (a). They start with the excitation light off: 200, 86 and 100 dark frames in the first second (cell 7). For these flies the first-second mean is about 0 (AOL1 −0.012, GOL7 −0.000), so a decrease measured from there means nothing.
  - The result holds if GOL5 is put back with its light-on value of −32.8% (cell 7):
    - all GCaMP6 becomes about 12.0%;
    - the 20x set becomes about 15.1%;
    - both are still inside.
  - AOL1 and GOL7 have no light-on frame in the first second, so their effect on reading (a) cannot be checked. ArcLight would leave tolerance only if AOL1's decrease were below about −16.7%. AOL1's 5 s readings are +8.6% and +9.5%, so that is unlikely.
  - The cut-off of 0.5 × the 5–6 s mean is far from the values it separates (GOL5: 0.154 against 1.042), so its exact value does not matter.
- **Correction to the reason.** The reason says "Both halves now run in about ten minutes". The re-executed notebook does not show this:
  - cell 5: ArcLight took 4.3 min (124 MB/s);
  - cell 6: GCaMP6 took 69.0 min (48 MB/s);
  - cell 10: the whole notebook took 73.4 min.
  
  The README ("about ten minutes"), the outcome notes ("ArcLight 32 GB in 1.6 min, GCaMP6 197 GB in 8.2 min") and cell 9 all repeat the unsupported times. They should give the time this run took and say that it depends on download speed.

  I still agree with reproduced, because the full run finished and produced every value the criterion needs: the claim was in fact measured. However, if the protocol's 60-minute limit applies to the re-execution itself, this run went over it.
- **Caveats to keep in the record, none of which changes the outcome:**
  - The N here (18 GCaMP6 and 5 ArcLight) differs from the paper's 12 and 6.
  - ArcLight passes under only one of the four readings, at about half the paper's value (11.7% against 20%).

**Places where the claims file misreads the paper:** none found for this claim. Its quote and its expected values match the Methods, Imaging setup, paragraph 1.
