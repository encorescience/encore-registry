**doi:10.1093/scan/nsab123: `primary`** ("EEG alpha and theta signatures of socially and non-socially cued working memory in virtual reality")

**Deciding evidence:** the paper's time-frequency analysis section says "analysis scripts and data are available from OpenNeuro ( https://openneuro.org/datasets/ds003702 )". The archive's README describes the same virtual reality memory task with avatar and stick cues, and its authors are the paper's authors.

Three limits matter for the claims:
- **Subject count:** the archive lists 47 subjects, while the paper recruited 49 and its behavioural tests use all 49 (F(1,48)). The passages I read do not explain the gap, so exact values may differ slightly.
- **Online follow-up (Experiment 2, 60 participants):** the archive metadata does not mention it, so claims from it probably cannot be tested on this dataset.
- **OSF projects:** s4rm9 is the preregistration. s9xmu holds the study materials, and the supplement says its ERP amplitude data are there too.

The verdict, reason and quotes are in `papers/match/openneuro-ds003702.yaml`, and the file passes validation. I opened no data files and committed nothing.
