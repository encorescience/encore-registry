No outcome changed in this round, but I propose changing one: `fig3a-pressure-dependence`, from partially reproduced to not reproduced. The counts stay at 14 reproduced, 5 partially reproduced, 3 not reproduced and 17 blocked. The entry re-ran with 0 errors, and round 2 is recorded in `attempts/elfers-2023-01.yaml`. A third verification round is needed for the proposal.

**Proposed change:** the verifier is right that the criterion gives a partial result only when both tests hold. With each tissue counted once, 20 against 10 mmHg has p = 0.12, so one test fails. The notebook now prints what the criterion gives under every reading. Only counting every distension meets it in full.

**Corrected or added**
- **Porcine claims:** the notes now say no porcine distension recordings were found, and they name SPARC dataset 124, which is porcine neuron imaging. The notebook also searches all 881 file paths and finds no mention of pig tissue.
- **TTX after neostigmine:** the notebook and record now say that using another tissue of the same patient as control would reverse the outcome (p = 0.23).
- **"On an assumption":** the label is now defined, and readings the criterion fixes are exempt. By the same rule I also marked `human-pmuc-peak-time`, which the verifier had not asked for. One of its medians falls outside tolerance when the depositors' marks are not used.
- **Repeated distensions:** five of 19 sigma/rectum tissues are left out for lack of a "max" mark. With all 19, p = 0.85, which supports the outcome.
- **Filter recordings:** about half of any unlabelled ones would lie above the 2 uA/cm2 cut-off, so they cannot be excluded.
- **Smaller fixes:** the wording on pressures below 10 mmHg, a check that the readme never mentions pressure from two sides, and the run time.

**Not done**
- **Severity of finding 3 (unit of Isc):** I kept it at major, where the verifier would say minor. The protocol lists a small scale error that cannot be read off the values as major. The disagreement is recorded.
- **Critical findings and reader questions:** there were none to record. No finding is rated critical, and the verifier found no misreading of the paper that changes an outcome.

One command to view saved tool output was denied, so I read the same results from the executed notebook. Nothing is committed.
