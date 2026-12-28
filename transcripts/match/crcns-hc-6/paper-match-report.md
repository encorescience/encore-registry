All four papers are `primary` for CRCNS hc-6, and `papers/match/crcns-hc-6.yaml` passes validation.

- **doi:10.1038/nn.2344** (Karlsson & Frank 2009): `primary` (`by: checks`, kept). The Methods say "Three male Long-Evans rats… implanted with a microdrive array containing 30 independently movable tetrodes targeting CA3 and CA1". That is the dataset's Frank-lab W-track recording.
- **doi:10.1016/j.neuron.2013.01.027** (Singer et al. 2013): `primary` (`by: checks`, kept). Of its five rats, the Methods say "Data from animals 1 and 2 were reported previously… in Karlsson and Frank (2008)", so these are the same animals.
- **doi:10.1016/j.neuron.2012.06.014** (Carr et al. 2012): `primary` (`by: checks`, kept). The Methods say "We recorded bilaterally from dorsal CA3 and CA1… in two initially novel W-shaped environments".
- **doi:10.1523/jneurosci.4261-08.2008** (Karlsson & Frank 2008): `primary` (`by: agent`, newly written). There was no copy of this paper in `paper/`, so I read the Methods on PMC (PMC2632980). They describe "Seven male Long–Evans rats" recorded in CA3/CA1 on "two geometrically identical but visually distinct tracks". The hc-6 page also lists this paper among those the data were used for.

One thing is uncertain. The dataset holds nine rats and this paper used seven, so the dataset probably holds its animals plus later ones. I did not check that against the file list. The dataset's MEC-and-CA1 recordings are not clearly tied to any of the four papers, and that does not change any verdict.
