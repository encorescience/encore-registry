**A. Outcomes**

The claims file has 22 claims. The notebook tests 11 and blocks 11. There was no attempt record in my materials. Most tested claims rest on judgement by eye, so I judged them from the notebook's figures.

| Claim | My outcome | Reason |
|---|---|---|
| fig1-bimodal-paired-histology | reproduced | Cell 29: Cadaver 1 shows a ventral row of small dark profiles over a separate deeper cluster, and the slide has the same layout. In Cadaver 2 (frame 744) the split is fainter, but the traced ends match histology in direction (4° apart, cell 23). |
| bimodal-along-cervical-vagus | partially_reproduced | Two groupings are visible at several planes in Cadaver 1, Cadaver 2 and Live 1 (cell 26). I see no dividing line in Cadaver 3 or Live 2, and Live 3 is ambiguous. The criterion needs all six. |
| trace-afferents-to-cuff | partially_reproduced | Reading (a) holds for Cadavers 1 and 2. In Cadaver 3 the trace ends outside the nerve (problem 1). Reading (b) fails: Live 2's trace sits on the nerve's lower edge and Live 3 has no starting region. The criterion defines no partial result; "partial" is my reading of two of three cadavers. |
| fig1ij-3d-reconstruction | partially_reproduced | Cell 33 shows the nodose ganglion, a medial branch, the vagal trunk and streaks running from the cell region into the trunk. The sympathetic trunk is never identified, marked or followed. |
| fig2-nodose-hypoechoic | reproduced | Cell 18: one large dark region in Live 1 (inside/ring 0.13), Live 2 (0.61) and Cadaver 1 (0.68). Live 2 is the weakest, because the region is deep and partly in shadow. Live 3 shows none, but two live subjects are enough. |
| fig2cd-nodose-histology | reproduced | Cell 20: one 1.86 mm region filled with large cell bodies, with separate small fascicles (up to about 0.22 mm) along its ventrolateral edge. This matches the ultrasound layout in Cadaver 1, the only cadaver with a nodose slide. |
| resolution-independent-of-state | partially_reproduced | Fascicles are visible in both states, and groupings can be followed in Cadavers 1 and 2 and Live 1. That the poorer subjects are not all of one state is not shown (problem 3). |
| fig4a-sln-visible | reproduced, low confidence | Cell 35: Live 3 has a thinner branch (about 37 px, against 136 × 116 px for the vagus) with at least two dark profiles. Live 2 has a branch at the ganglion level. "Ventromedially" and "off the ganglion" are not established (problem 4). |
| table1-best-location | reproduced under reading (b) only | (b) gives 6:18, 5:13 and 10:12, all within 0.5 h, and (b') also passes. Reading (a) misses subject 3 (9:15, −1.00 h), and (a') misses subjects 1 and 2 (cell 39). If every reading must hold, this is partially_reproduced. |
| fig7-undissected-tissue | reproduced | Cell 42: bright tissue adjoins the face at 10:15 (68% of pixels) and little lies outside it at 7:00 (3%). See problem 5 for what that tissue is. |
| fig567-bimodal-confirmed-histology | partially_reproduced | Holds in Cadavers 1 and 2. In Cadaver 3 the slide shows two groupings but the ultrasound (planes 225 to 262, cell 31) shows no visible division. |
| fig3-live-cadaver-fascicles | blocked, data_missing | No subject has both a live and a post-mortem scan. |
| fig4b-rln-visible | blocked, data_missing | No file is labelled as an RLN or esophageal-groove scan. See problem 6. |
| fig4-fewer-fascicles-in-branches | blocked, data_missing | The RLN half cannot be tested. The SLN half was tested and its order holds (3 to 7 against 18 to 34 profiles, cell 35). |
| fiducial-distances | blocked, metadata_insufficient | There are no photographs and no plane spacing in the files the notebook searched. |
| table1-average-subjects-1-2, table1-average-subject-3 | blocked, data_missing | The volunteers' responses are not deposited. |
| fig56-five-of-six-traced, fig56-average-in-sensory-region, fig56-clustered-one-outlier | blocked, data_missing | Same reason. |
| fig7-four-of-six-correct, fig7-average-in-sensory-region | blocked, data_missing | Same reason. |

**Archive check.** I listed every file of version 1 through the Pennsieve API and read the readme and four metadata tables.
- There are six volumes, three cadaver videos, four slides, and spreadsheets and metadata. There are no volunteer responses, photographs, paired live/post-mortem scans or RLN-labelled files.
- The readme and the tables I read give no plane spacing.
- The only testable part I found among the blocked claims is the SLN half of fig4-fewer-fascicles-in-branches, which the notebook ran. Using the printed responses would test the paper against itself, so I agree with those blocks.

**B. Problems**

1. **[affects a conclusion] Cadaver 3 trace, cells 22, 23 and 31.**
   - The sensory trace ends at (496, 356). That is 1.19 times the radius of the notebook's own clock face, so it is outside the nerve, in dark background (contrast 0.61).
   - The lowest step correlation is 0.549, and the direction is 52° off histology.
   - Cell 23 prints this angle with no pass rule, so it must not be read as agreement.
2. **[affects a conclusion] The tracer can follow edges instead of fascicles, `trace`, cells 22 and 24.**
   - It recovers a synthetic drifting texture correctly. In a synthetic test with a point on a bright boundary, it gave a median correlation of 0.998 while missing the true position by 67 px.
   - Cadaver 1's motor mark (median 0.994, nearly motionless) and both Live 2 marks sit on the nerve surface. High correlations there are not evidence of tracing.
   - In Live 1 the tracer ends 66 px from the hand marks, so that trace rests on the marks alone.
3. **[affects a conclusion] Resolution against state, cell 37.**
   - The notebook's own contrast measure ranks all three cadavers (0.121 to 0.162) below all three live subjects (0.174 to 0.305). This is complete separation by state, the opposite of the claim. The gap between Cadaver 2 and Live 2 is small.
   - The measure is not the paper's and cannot decide the claim, but the conflict should be stated.
   - State is also confounded with scanner (Vevo 2100 or 3100) and coupling fluid, and the live pixel scales are approximate.
4. **[affects a conclusion] Orientation of the live scans is never checked, cell 35.**
   - Cell 14 sets "medial left" for the panels. In Lives 2 and 3 the branch leaves to the upper right, which would be lateral under that convention.
   - If the live scans are mirrored, the notebook should say so and show why.
   - Live 3 is also the subject in which no ganglion region was found, so "leaves the ganglion" is not shown there.
5. **[does not affect a conclusion] Tissue at 10:15, cell 42.**
   - The helper's own `TRUNK` position for Cadaver 3 lies at about 10:02 on the slide's clock face. The bright tissue near 10:15 may therefore include the sympathetic trunk, not only fat and connective tissue.
   - The measure covers only 1.05 to 1.6 times the face radius. It misses the fat inside the face near 7 to 8 o'clock that is visible on the slide.
6. **[affects a conclusion] RLN search not shown, cell 43.** The notebook says no structure in the live volumes could be identified as the RLN, but shows no search. Live 3 planes 500 and 750 (cell 26) contain unlabelled structures beside the vagus. The block is plausible but not demonstrated.
7. **[affects a conclusion] Sympathetic trunk missing, cell 33.** The criterion names it, but it gets no mark or comment. The "3-D" view is a depth-shaded surface, which is acceptable as a standard choice.
8. **[does not affect a conclusion] Cuff planes, `CUFF`.**
   - The criterion pairs planes by the wire artifact. The notebook picks the plane that best matches the printed panels, and the correlations (0.97, 0.82, 0.92) appear only in a docstring.
   - In Cadaver 2, a streak that looks like the wire is clear at frames 662 and 702 but not at the chosen frame 744. No wire is evident at Cadaver 1 plane 203.
9. **[does not affect a conclusion] Best location depends on the paper's own figures, cells 39 and 40.**
   - The clock face, dividing line and orientation come from the figures that also show the answer. This is disclosed and allowed by the claims file, but it is not an independent test.
   - Reading (b) passes for all three subjects in only 5 of 9 segmentations. The four failures are all in Cadaver 1, by at most 8 minutes.
10. **[does not affect a conclusion] False fascicles, `fascicles`, cells 29, 31 and 39.** Many dots lie in fat or on the slide edge, so the printed counts and median diameters are unreliable. In a rough check with hand-read centres, removing the specks did not move reading (a) for Cadaver 3 (9:26 both ways).
11. **[does not affect a conclusion] Reflected slides, cells 13 and 14.** Reflection is supported by ultrasound only for Cadaver 1. For Cadaver 3 it comes from the printed panel, so left/right agreement there is partly built in.
12. **[does not affect a conclusion] Dark-profile detector, `dark_profiles`, cell 35.** On synthetic speckle with no fascicles it found 15 profiles at depth 0.08, 1 at 0.12 and 0 at 0.16. Counts at 0.08 are weak evidence. The branch is also cut obliquely and truncated by the image edge.
13. **[does not affect a conclusion] Swapped dates, cell 10.** That the two sets of dates were "exchanged" is a guess. The dates in the slide names could be slide-imaging dates.

I found no misreading of the paper's text in the claims file. The clock functions and the tracer's basic tracking passed my synthetic tests. No reported result is typed in, but the hand-placed marks and figure-derived coordinates are fixed inputs, and the notebook says so.

**C. What I could not check**

- **Figure-derived inputs:** I did not have the paper's figures or the Table 1 image, so I could not check the clock faces, dividing lines, slide registration or printed values. An overlay of registered slide and panel, or the match residuals, would help.
- **Cuff planes:** a plot of correlation against plane, with the wire artifact marked, would settle problem 8.
- **Cadaver 3 and Live 2 groupings:** hand marks on closely spaced planes, as done for Live 1, would show whether a grouping can be followed.
- **RLN and sympathetic trunk:** a montage of the full live volumes, and Cadaver 1 planes with the sympathetic trunk marked from the superior cervical ganglion, would settle problems 6 and 7.
- **Live orientation:** an output showing which side is medial in the live scans.
- **Plane spacing:** I could not read the steps of the linked protocol (protocols.io bp2l61m4zvqe), so the notebook's statement that it gives no spacing is unconfirmed. The notebook displays only the top-left corner of the video screens. A full frame and the video file's metadata would show whether a step size is recorded there.
