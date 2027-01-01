The round 1 revision of `lerousseau-2022-01` is finished and no outcome changed. The full run passes in 55 minutes, `entry.py check` gives 0 errors, and I checked the text against the new outputs. Nothing is committed.

**Outcomes**
- The verifier's outcome matches mine on all 36 claims.
- The one disagreement is the reason for blocking three source localization claims. The verifier says `other`. I kept `not_runnable`, which the protocol gives to software that cannot be installed in the locked environment. This is recorded in the round.

**Corrected**
- **Unscaled signals (problem 1):** the verifier was right that this variant was an artefact. The corrected fit matches the base, and the MCD_CORR clusters of 91 and 92 sensors are gone and no longer cited.
- **Epoch rejection:** it now uses the window about the first event. 20 epochs are rejected instead of 18, and all MEG numbers were updated.
- **Wording:**
  - The temporal response function settings are now stated as assumptions. For MCD_A and MCD_V in the two tasks they decide between partial and full reproduction.
  - A posterior place for MCD_V is no longer implied.
  - The text now says that the larger absolute field in causality blocks fails on the right side.
- **Loading the recordings:** my first full run hung while loading the data and timed out. The likely cause is a deadlock in how worker processes were started. I changed that, and the two participants I compared gave identical data.

**Added**
- **Finger analysis:** the early finger clusters disappear when sequences are balanced, so they probably come from the stimuli. A late finger cluster remains at 1248 to 1284 ms, so the claim stays not reproduced. I added a question for the authors as the last finding.
- **Other checks the verifier asked for:**
  - wider search bounds for the time constants
  - sequences 2 and 6 exchanged throughout
  - unisensory removal per run
  - a left-out-sequence fit
  - scoring by half
  - ICA maps, and a check of the signal space separation (SSS) step
  - a listing of the MRI files in the archive

**New weakness I found**
- Blink removal is doubtful in four participants. Without them, the left first cluster is no longer significant (p = 0.27).
- Activity then also predicts the temporal order response (p = 0.006), which would reverse that claim.
- Both are stated in the notes. I kept the cleaning as it was, because changing it after seeing results would bias the choice.

**Not done**
- No source localization was run, and no template brain was tried, because that departs from the Methods.
- No reader question was filed, because neither of us found a misreading in the claims file that changes an outcome.
