I wrote `claims/kim-2020-mapping.yaml`, and the quote checker reports 0 problems. A second reader still has to check it.

**Text read**
- I read the Europe PMC full text (PMC7294455): main text, Methods, all legends and the published review synthesis.
- The text mentions no supplement and links no code, so I read neither.
- From the archive I read only SPARC:381's title and description. Its page also listed summary counts and two protocols.io links. The paper does not cite those protocols, so I did not use them.

**Claims**
- There are 63 claims, all with quotes and criteria.
- 20 have expected values.
- 6 have statistics (7 entries). All are the ANOVA with Sidak's test on neuron diameters in Fig. 3, the only statistical test the paper reports.

**Details the paper leaves open** (O1 to O8 in the file header)

| | Open detail | Readings named |
|---|---|---|
| O1 | How counts are pooled | All neurons pooled, or the mean of the animals |
| O2 | What counts as a labelled neuron | By eye, or an intensity threshold; the authors' own counts first if deposited |
| O3 | Nodose or jugular boundary | The authors' labels, otherwise blinded assignment by gross anatomy; assigned subjectively in the paper |
| O4 | ANOVA form | One-way with all pairs, one-way with the claimed pairs, or two-way |
| O5 | Intensity measure | Raw, or background-subtracted |
| O6 | When a structure counts as innervated | By inspection, or intensity above an unlabelled area |
| O7 | Which mice are behind the tracing figures | All labelled mice, or only those shown |
| O8 | How obex was located | The authors' labels, otherwise section order and the atlas; tolerance is at least one 40 µm section |

Some criteria name their own readings, such as which ganglion a percentage covers, which subnuclei are "medial", and what "limited overlap" means. The 8% limit for "very little" TRKA/TRKB overlap is an assumption, marked as one.

**Missing from the paper's text**
- No PDF or figure images were supplied. Values shown only in Figs. 2, 3, 6, 14 and 15 were not read, and I expect no numbers for them.
- Most anatomical findings were judged by eye, with no measure or threshold, so their outcomes will rest on assumptions.

**Inconsistencies in the paper** (also in the header)
- **AAV counts in TRPV1-tdT:** the printed numbers leave 18 GFP-positive neurons without tdTomato, but the text says 9 lacked "either" marker. The 9 fits neurons lacking both, and the criterion names the readings.
- **Fig. 20 legend:** it describes a panel F that seems to be carried over from Fig. 19.
