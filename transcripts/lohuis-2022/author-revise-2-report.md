No outcome changed in this round. The verifier agreed with all 25 outcomes and nothing called for a `proposed` change. I re-ran the entry with `python tools/entry.py all entries/lohuis-2022`: the check gives 0 errors, the notebook runs through in 825 s, and every number that was already in the record came out the same.

**Corrections to text the numbers did not support:**
- **Cells 14 and 16:** these now say the dataset holds the trained mice's ChangeDetectionConflict sessions, some with spike data and some without, and not the BehaviorConflict sessions. They used to say it held only the recording sessions.
- **Cell 19:** now reads "no psychometric sessions of trained mice".
- **Cell 43 (fig5):** at the seed plus 3000, only the mean threshold meets the criterion. With the 10% threshold, visual components are in 42% of sessions.
- **fig7a-v1:** the notes and cell 34 now say the visual threshold d result holds only for maximum likelihood with response rates clamped. Under selection (ii), least squares gives 1.126 (clamped) and 1.137 (not clamped), both within tolerance.
- **Finding 1:** eight claims are blocked by missing data, not eleven.
- **Finding 3:** mice 2037, 2044 and 2045 have 23 sessions, 16 with spikes, not 31 and 25.
- **Runtime (fig3 notes and README):** now taken from what the notebook prints. That was 10.3 minutes in the round-2 notebook and 13.6 minutes in this revision's runs, so one seed of the encoding model still pushes it past 60 minutes. The 10.5 minutes in my round-1 response was never printed; the round-2 response says these numbers replace it.

**Output the verifier asked for:**
- **fig9b, reading (b):** cell 36 now prints the range over all five seeds for this reading too. Sensory history stays below BF 3 there (0.40 to 1.17, d 0.25 to 0.49). Under reading (b), trial number, reward history and choice history are above 3 under every seed. Cell 37 and the notes give both ranges.
- **Pupil video:** cell 45 now counts the MST PPC recording sessions that have it, 14 of 22, and the fig3 notes point to that output.

**Recorded:** round 2 is under `verifications`. For each claim it has whether the verifier agreed, the outcome it would give, its reason in close paraphrase of the report, and my response. No finding is rated critical, so the round has no `findings` list. Its `reviewed` text notes the verifier's remark that finding 1 is correctly rated major.

**Not done:**
- **No reader question:** the verifier said the fig9b claims file leaves out the paper's contradiction on sensory history but does not misread it. So I added no question to `questions/lohuis-2022.yaml`. That contradiction is already a finding about the paper.
- **Unexplained unit shortfall:** we still have 25 fewer MST and 4 fewer NE units than the paper, and I have not found why. The record already says so.
- **Not committed:** the workflow commits the changes, as instructed.
