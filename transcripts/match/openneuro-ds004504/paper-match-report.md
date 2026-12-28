The one paper the archive links to ds004504 is `partial`: it can be used for an attempt, with a caveat about the control recordings. The match file passes validation.

**doi:10.3390/diagnostics11081437** (Miltiadous et al. 2021, classifying Alzheimer's disease and frontotemporal dementia from EEG): `partial`

- **Deciding evidence:** the dataset's own data descriptor (doi:10.3390/data8060095), from the same group, cites this paper as one of two earlier studies "using a subset of participants". The archive also lists it as an associated paper. The hospital, EEG device, 19 electrodes, 500 Hz sampling rate, eyes-closed rest and three groups all match.
- **Which subjects:** the paper used 28 participants (10 Alzheimer's, 10 frontotemporal dementia, 8 controls), and the dataset has 88 (36, 23 and 29). The archive metadata I read does not say which 28 they are.
- **Control recordings differ:** the paper says its control recordings lasted 20 to 23 minutes, but the dataset's longest is 16.5 minutes. They are not held as the paper describes them, whether because they were trimmed or because they are different recordings.
- **What an attempt can test:** the classification method and the comparison of validation methods can be tested on the dataset. The exact accuracies may not be recoverable.

The paper names no other dataset, and its data statement reads "Not applicable", so I left out `data_in`.

I did not open or download any data files. The current version (1.0.9) no longer lists this paper in its references. It asks users to cite the data descriptor and calls a 2023 paper, DICE-net (doi:10.1109/ACCESS.2023.3294618), the "first study on this dataset". A person may want to consider DICE-net as a better target, though I did not judge it.
