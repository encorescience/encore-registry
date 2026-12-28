One paper is `primary` and the other is `partial`. `papers/match/openneuro-ds005169.yaml` passes validation; I did not commit it or open any data files.

- **doi:10.1016/j.brs.2025.05.138: `primary`.** The abstract and the dataset README describe the same data: visual hallucinations evoked in 22 patients by high-frequency stimulation, sorted into 14 clinical categories. The README also mentions a "companion manuscript" with the same number of patients.
  - **Full text not read:** the publisher returned 403, so this verdict rests on the abstract and the archive metadata. A web search summary said the paper's data sharing section names ds005169. I could not check that, so it is not in the file.
  - **Counts differ:** the paper reports 130 hallucinations, while the README lists 115 stimulations. The README says patients who did not qualify for the network analysis have no recordings in the dataset. An attempt should expect some values not to match exactly.

- **doi:10.1002/hbm.25749: `partial`, and uncertain.** Its data statement puts the data at http://epi.fizica.unibuc.ro/apstim, not in this dataset. It maps all clinical effects in 26 patients, and the README cites it for the stimulation method.
  - **What can be tested:** at most its visual threshold and activation maps, because ds005169 holds only stimulations that evoked visual effects.
  - **Why it is uncertain:** neither source says the two share patients. I inferred an overlap from the shared protocol, authors and hospital. If a person finds there is none, the verdict should be `other_data`.

An attempt should use the 2025 paper. Its full text is not in the paper store, so someone will need to supply it before the claims step.
