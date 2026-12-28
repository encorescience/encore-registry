**Checker:** `claims/wajdan-2025.yaml: 14 claims, 11 quotes, 7 statistical values, 0 problems`. I got the same result before and after my edits.

**Changes, by claim**
- **fig5-micor-validation**
  - I lowered the tolerance on the MVO SD from 1 to 0.5 ms. The file's own reason was "printing precision", and a value printed in whole ms is only precise to 0.5 ms.
  - I added an open detail: MVO could be matched to the pressure of the MVC that starts the beat or of the next MVC. The paper only says "the pressure at MVC".
- **table1-canine-detection, table2-pig-detection:** I removed an extra 2 percentage point allowance on the false detection rates. No reason was given for it and the paper doesn't support it, so the protocol's default 10% applies.
- **poor-detection-few-cases:** I swapped pig Unloading MVC (56.6%) for pig Dobutamine MVO (67.0%). Unloading has 9 animals and 18 sequences, so it isn't "few cases". Pig Dobutamine has 3 animals and was left out. The criterion now spells out how "few" (3 or fewer animals) and "poor" (below 70%) are read. It no longer requires these rows to be the lowest, which the paper's sentence doesn't say.
- **fig8-lvp-estimate-agreement:** I added an open detail on what counts as a "subject" in the repeated-measures limits of agreement: the animal or the recording.
- **fig10-indices-track-stroke-work:** The criterion used mean arterial pressure and LV end-diastolic pressure without defining them. It now points to the readings given in table3-hemodynamics.
- **table3-hemodynamics:** The paper doesn't define EDV or LV end-diastolic pressure, so I named them as open. EDV is read as either the volume at MVC or the beat's maximum volume. LV end-diastolic pressure is read as LV pressure at MVC.
- **Opening comment:** I added two more open network details: how the labels are encoded as training targets, and the input length (the Methods say 3 s, the Discussion says 3 to 5 s).

**Still open (recorded under `checks`)**
- The r range of 0.67 to 0.84 for fig10 appears only in the abstract. There is no PDF, so I couldn't read Figure 10 to see which index has which r.
- The paper contradicts itself on esmolol's efficiency index: Table 3 marks the drop as significant, the text says it isn't. The claim judges it on its mean only.
- The network's architecture is described in the authors' earlier paper (reference 8), not this one. Every detection claim therefore rests on the author's assumptions about it.

Every main finding has a claim, and all claims come from this paper.

**Ready:** yes (`ready: true`). Only the claims file was changed; nothing is committed.
