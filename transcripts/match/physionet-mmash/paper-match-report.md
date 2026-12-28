I gave the one paper on PHYSIONET:mmash a verdict of **primary**, and the match file passes validation.

- **doi:10.3390/s20247122**, "Error Estimation of Ultra-Short Heart Rate Variability Parameters": **primary** (`by: agent`).
  - **Deciding evidence:** in its Data section (2.1) the paper names this dataset as its own data: "In this paper, we used the Multilevel Monitoring of Activity and Sleep in Healthy people (MMASH) dataset".
  - **Supporting evidence:** it uses only the 24 h inter-beat interval recordings of the 22 participants. The archive says the dataset holds these ("24 hours of continu ous beat-to-beat heart data … for 22 healthy participants").

The checks marked `names_this: false`, which is a false negative: the paper does name MMASH, in its Data section. Since the checks gave no verdict, there was nothing to correct.

The paper says the dataset's full description is in a data descriptor paper by Rossi et al. (MDPI Data, 2020). The archive does not list that paper, so it has no verdict here.
