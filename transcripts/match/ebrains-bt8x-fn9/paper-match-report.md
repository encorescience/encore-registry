**doi:10.1016/j.isci.2020.101906** (Bjerke et al., "Densities and numbers of calbindin and parvalbumin positive neurons across the rat and mouse brain"): `partial`

- **Deciding evidence:** the paper's Data and code availability section names this dataset by title, "Brain-wide quantitative data on parvalbumin-positive neurons in the mouse". It is one of three derived datasets that hold the "final quantitative results per region of interest as presented in this paper".
- **Subjects match:** the paper reports n = 4 mice for parvalbumin, and the archive describes four sets of parvalbumin stained sections.
- **What can be tested here:** parvalbumin neuron numbers and densities across the mouse brain, including the mouse hippocampal regions.
- **What cannot be tested from this dataset alone:** the calbindin mouse results, the parvalbumin rat results, and any comparison that needs either.

`data_in` lists three other datasets:

| Dataset | Holds |
|---|---|
| EBRAINS:tt2y-23n | derived calbindin data, mouse |
| EBRAINS:kr92-c33 | derived parvalbumin data, rat |
| EBRAINS:bxgx-wm4 | raw parvalbumin images, mouse |

The paper also names raw image datasets for mouse calbindin and rat parvalbumin. I left those out of `data_in` because I did not confirm which DOIs the paper cites for them.

I could not read the supplementary Methods PDF because `pdftotext` is not installed here. The verdict rests on the main text and the archive metadata. No data file was opened.

The match file passes validation.
