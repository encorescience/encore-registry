**doi:10.1073/pnas.2503629122** ("Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception"): **primary**, set `by: agent`.

- **What decided it:** the paper's Data, Materials, and Software Availability section says "The data along with custom code can be accessed through the Open Science Framework (https://osf.io/fm96c/)". The OSF project also has the paper's exact title and the same authors (Lanfranco, Ehrsson). Its folders match the paper's experiments: Experiment 1, 2 and 3, Control Experiment, and Inclusion Test.
- **The other dataset the checks found:** the checks also listed OSF:6uzga. It is not data. It is the dockerHDDM software preprint, which the paper cites as reference 28.
- **Caveats for the attempt:** the files are summary measures, such as `body_ownership_sensitivity.csv` and `vratio.csv`, not trial-level data. Also, the paper describes two control experiments, but the dataset has only one "Control Experiment" folder. Some findings may therefore not be testable from these files.

`papers/match/osf-fm96c.yaml` passes `python tools/paper_match.py validate` (exit code 0). Nothing was committed.
