**DANDI:001035 holds part of its one linked paper's data, so I judged that paper `partial`.** The match file passes validation.

**doi:10.1016/j.xcrp.2025.102660: `partial`**
- **Deciding evidence:** the paper's Data and code availability section names this dataset among ten deposits: "DANDI: 001030, 001031, 001032, 001033, 001034, 001035, 001271, 001272, 001273, and 001274". The automatic check recorded `names_this: false`, probably because the paper lists the bare number without its own "DANDI:" prefix.
- **Supporting evidence:** the archive metadata matches the paper on cells (E18 Sprague Dawley rat hippocampal neurons from BrainBits) and dye (FluoVolt). Three of the paper's authors are the dataset's contributors. Session names include 2 kHz and 20 kHz sine stimulation at stepped voltages.
- **Why not `primary`:** this is part 4 of a four-part action potential series. Going by their titles, the tetrodotoxin, Di-8-ANEPPS and membrane charging experiments are in sibling datasets. The other nine deposits are listed in `data_in`.

**Still uncertain:**
- The paper does not say which figure panels or neurons this part covers.
- Many sessions are labelled only "20Hz-sine-stimulation". They could be plain 20 Hz sine waves or the 20 Hz modulated waves the paper reports. This affects whether the modulated versus unmodulated comparisons can be tested here.

I read only the paper, the archive metadata and the file paths, and opened no data files.
