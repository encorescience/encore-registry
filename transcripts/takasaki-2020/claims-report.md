I wrote `claims/takasaki-2020.yaml`, and the quote checker passes on it: 22 claims, 22 quotes, 0 statistical values, 0 problems. Nothing is committed.

**Text read**
- I read the version of record (PMC6984806, open access, flattened from JATS XML): Methods, Results, Discussion and the legends of Figures 1 to 4 and Movie 1.
- The only supplement is Movie 1, and no claim rests on it. No PDF was supplied.
- The paper links no code, so every method in the criteria cites the Methods, the Results or a legend.
- I read the data descriptor only to know what the dataset holds; no claim comes from it.

**Claims**
- 22 findings, all with quotes; none needed an `inferred` note.
- 0 claims carry `statistics`, because the paper reports no tests or intervals.
- 22 have criteria, and 13 have expected values.
- The numbers tested are: 1145 ROIs; 50 to 90 ROIs per image; more than 80% of three-photon neurons matched in the two-photon image; trace correlations of 0.8 to 0.9; motion-correction SD below 2 µm near the surface, below 3 µm above 400 µm, and about 25 µm for two-photon at 650 µm; 83% (305 of 368) of neurons with the same preferred direction; in-focus and out-of-focus light equal at 400 to 450 µm; and the model's 600 to 700 µm.
- Ranges are judged widened by 10% of each bound. Other tolerances are 10% of the reported value.
- Several criteria use thresholds I had to set myself for "near zero", "few", "changed little", "declined", "≪50%" and "substantial variability", because the paper gives none. Each criterion labels these as "fixed here", so an outcome on them rests on that choice.

**Details the paper leaves open, and the readings named**
- **Which depths count as superficial:** below 350 µm, or up to and including 350 µm (the Results use both).
- **Pixel size:** not given for these movies. The paper's Suite2p setting (maxregshift 0.2 for about 70 µm) implies 0.68 µm per pixel; the data descriptor implies 0.78.
- **Which ROIs count:** all Suite2p ROIs, or only those its classifier calls cells. The Suite2p version is not given.
- **Neuron matching:** the paper matched three-photon and two-photon ROIs by eye. The readings are mask overlap of at least 0.5, or a two-photon centroid inside the three-photon mask.
- **Registration:** the two-photon movie registered on its own, or with the three-photon shifts, before the three-photon ROIs are applied.
- **ΔF/F baseline:** the 1 s of gray before each grating, or a whole-trace 10th percentile.
- **Spatial frequencies:** the two pooled, or kept apart for direction preference.
- **Contrast blocks:** the 22.5-pixel blocks taken as 22 or 23 pixels, or the image resampled; and the projection taken from the raw or the motion-corrected movie.
- **Per-depth summary:** mean or median over ROIs.
- **Equal-fluorescence depth:** where the in-focus fraction crosses 0.5, interpolated on the pooled values or per experiment.
- **Refractive index** in the model: 1.33 or 1.36.
- **Mice:** which of the three experiments come from the same mouse.

**Missing from the text**
- **Model claims:** the extraction lost Equation 1, the light-intensity profiles and the three-photon equations, so the two model claims cannot be rebuilt from the text. The author will need the PDF or Theer and Denk (2006).
- **Reference list:** absent from the extraction.
- **Figure 1 and the cubic finding:** these use an Emx1;CaMK2a-tTA;Ai94 mouse and power series that the data descriptor does not list, so they may have no data.
- **Stimulus times and dark frames:** whether the dataset holds these is the author's to find. They are needed for the direction-preference claims and for dark-current subtraction.
- **Frame rate:** the paper says about 8 Hz and the descriptor about 3.6 Hz. I noted this in the file's opening comment.
