I judged the one paper the archive names as **primary**, and the match file passes validation.

- **doi:10.3390/s22010215**, "Infrared Thermography for Measuring Elevated Body Temperature: Clinical Accuracy, Calibration, and Evaluation" (`by: agent`).
  - **Deciding evidence:** the Methods say "Data were acquired and analyzed from a total of 1020 subjects for IRT-1 and 1010 subjects for IRT-2", split by room temperature into Group 1 and Group 2: "both Group 1 and Group 2 data were used in the current paper." The dataset's files match that split: one CSV per camera for Group 1, Group 2 and both groups, for the two cameras (FLIR, which the paper calls IRT-1, and ICI, IRT-2). Its description names the same study, with facial thermal images and oral temperatures from more than a thousand subjects.
  - **Caveat for whoever writes the claims:** the paper's comparison with non-contact (handheld) thermometers is copied from another paper (its reference 45). Those claims can't be tested on this dataset. The data statement says "Not applicable", so the paper names no dataset of its own.

I only edited `papers/match/physionet-face-oral-temp-data.yaml`, and did not commit it.
