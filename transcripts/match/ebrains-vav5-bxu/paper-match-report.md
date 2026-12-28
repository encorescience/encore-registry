I wrote a verdict for the one paper. The match file passes `python tools/paper_match.py validate`.

**doi:10.1016/j.bpj.2022.01.002** (Bianchi et al. 2022, "Membrane electrical properties of mouse hippocampal CA1 pyramidal neurons during strong inputs"): **partial**.
- **What decided it:** the dataset's description says "This dataset entails the experiments generated in laboratory 2." The paper pools whole-cell recordings of CA1 cells from two labs. Lab 1 used 400 ms current steps and lab 2 used 500 ms steps; the paper says the recordings "were obtained independently in two labs".
- **What can be tested:** the lab 2 results, including the example cell 170518_4e that the model is fitted to (Figs. 1 to 4 and the parameter table). The dataset's file names start with 170518, which matches that cell.
- **What cannot:** the lab 1 cells, such as 203030003_R, and the comparisons across both labs.
- **Lab 1 data:** the paper names no deposit for these recordings, so I left `data_in` empty. A web search turned up a related EBRAINS dataset, "Excitability profile of CA1 pyramidal neurons in APPPS1 Alzheimer disease mice and control littermates" (10.25493/YJFW-HPY). It uses 400 ms steps, but I have not confirmed that it holds the lab 1 recordings, so it is not in the file.

Sources:
- [EBRAINS APPPS1 CA1 excitability dataset](https://search.kg.ebrains.eu/instances/Dataset/bd5f91ff-e829-4b85-92eb-fc56991541f1)
- [PMC8873947](https://pmc.ncbi.nlm.nih.gov/articles/PMC8873947)
