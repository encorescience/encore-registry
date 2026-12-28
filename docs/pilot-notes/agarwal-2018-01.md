# agarwal-2018, Agarwal et al. 2018

No claim reproduced on the dataset, none partially, none not reproduced and 23
blocked, 20 for missing data and three for insufficient metadata; the three
cAMP concentration claims, which also use constants from Agarwal et al. 2014
(`with_inputs`), are counted apart and are blocked for missing data as well.
The link claim `link-figs3-example-traces`, which the author added after a
first look at the match, is left out of these counts and reproduced. No
outcome rests on an assumption. Both verification rounds agreed with all 27
outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 1, the only published version. The paper, Agarwal,
Gratwohl, Cozad, Yang, Clancy and Harvey, "Compartmentalized cAMP Signaling
Associated With Lipid Raft and Non-raft Membrane Domains in Adult Ventricular
Myocytes" (Frontiers in Pharmacology, doi:10.3389/fphar.2018.00332), expresses
three FRET biosensors in cultured rat ventricular myocytes, one in the cytosol
(Epac2-camps), one in non-raft membrane (Epac2-CAAX) and one in lipid rafts
(Epac2-MyrPalm), and reports that the responses to isoproterenol (Iso) are
similar at all three, that those to PGE1, to the adenylyl cyclase inhibitor
MDL12330A and to a low dose of forskolin are largest in non-raft membrane,
that basal cAMP is higher there, and that PDE2 and PDE4 inhibition act more
strongly near the membrane than in the cytosol. The claims were written from
the full text and the supplement, and a check of the claims file against the
figures corrected nine of the 26 before the attempt; the paper links no code.
The dataset holds 116 FRET recordings, 45 of them from the 3 nM Iso experiment
of Supplementary Figure 3 and 71 with acetylcholine, which the paper does not
report, so only the three claims on that figure had recordings to test, and
they are blocked because the cells treated with methyl-beta-cyclodextrin
(MbCD) are not labelled. The link claim shows that the deposit is the paper's
own data for that figure: the two example traces, read from the vector drawing
in the supplement, match recordings 2017_05_25_0004 (control) and
2017_05_15_0005 (MbCD) with a correlation of at least 0.999999, and the next
best recording leaves a residual over 100 times larger. Over all 45 cells the
responses to 3 nM Iso do not differ across probes (p = 0.155 to 0.361), but
this mixes treated and untreated cells and decides nothing. Round 1 found that
the bars of Supplementary Figure 3C and 3D were an untried route to the
labels, that the shares of label choices with p below 0.05 are close to what
random labels give and support no claim of absence, that leaving out two
Epac2-camps cells was not stated as an assumption and that the text search for
the treatment was incomplete; in reply the bars were compared with every
allowed choice of cells under 192 ways of reading a response, none of which
gives them back within the precision of the drawing, and the search was
extended to every byte of the 45 recordings, with no label found. Round 2
found that the 5 percent benchmark does not apply to the test across probes
and that some statements had no printed output behind them, which were
corrected; in reply the author also found that the word search had skipped the
copy of the paper deposited with the dataset, which names the treatment but no
recording, and corrected the statement that no document mentions it. The
author asked a reader no questions. The author's session took about 25
minutes, and the notebook ran in 141 s at first and 133 s at the end. During
development a check with ranged reads took nearly 7 minutes and two loads
failed on a second image layout, both fixed, and `tools/claims_check.py`
printed only its usage text, so the quote check was not run after the link
claim, which has no quote, was added.

Cells treated with MbCD are in the 3 nM Iso group with no label (critical):
the recording the paper shows as treated is described exactly as the one it
shows as control, no text in the 45 recordings mentions the treatment, and an
analysis that takes the group as one condition mixes the two. The counts of
Epac2-camps and Epac2-CAAX recordings are consistent with more treated cells
among the 45, but which they are cannot be told; a column giving the treatment
of each recording would fix this. Most of the paper's experiments are not in
the dataset (major): the confocal images, the FRAP recordings and the FRET
recordings with 1 uM Iso alone, PGE1, MDL12330A, the two doses of forskolin
and the PDE2, PDE3 and PDE4 inhibitors are missing, and so are at least 8 of
the 23 Epac2-MyrPalm cells of Supplementary Figure 3. The other findings on
the data are minor. Samples sam-2017_05_08_0001a and sam-2017_05_08_0001b hold
the same images in the three frames compared, with measured regions that share
no pixel, consistent with two cells of one field of view, which the dataset
does not say. The manifest describes all 116 recordings as measuring cytosolic
cAMP with the freely diffusible probe, while `samples.xlsx` gives a membrane
probe for 67 of them, and ten more have the undefined probe label MPE. Sex is
not given for 21 of the 48 subjects, including all 14 of the 3 nM Iso group,
and eleven subjects of the acetylcholine groups are female, where the paper
reports male rats only. 47 recordings store the bleed-through corrected ratio
and 69 only the uncorrected one, the stored measures are not described, and
the correction constant of 0.25 is stated in neither the dataset nor the
paper. In the paper, the legend of Supplementary Figure 3 gives p < 0.001 for
the effect of MbCD on Epac2-MyrPalm in Iso plus IBMX, while the means and SEMs
drawn, with the legend's 8 and 15 cells, give 0.02; the baseline window and
the moment at which a response is read are not stated. Three questions are put
to the paper's authors: which recordings were treated with MbCD, which frames
give the baseline ratio and whether a response is the peak or a steady level,
and whether the asterisk of Supplementary Figure 3D means p < 0.05 or the bars
or counts differ from the data tested.

The author's points on the protocol: it does not say what to do when labels
are shown to be missing but most possible labellings agree with a claim, and
the claims were blocked with the spread of results shown; neither the rule
against reading figures from files nor the outside-data rules cover reading
plotted points from the paper's PDF, which was listed under `inputs` and used
only to identify recordings; link claims are described for matching outside
data, not for showing that a deposit is the paper's own; only one of two
blocking reasons can be recorded, so the other went in the notes; the severity
guide lists one recording deposited as two as critical, but two cells from one
field are a milder case, rated minor; 116 SHA-256 values do not fit in the
notebook's header, so the first code cell prints them; reading only what is
needed was much slower than reading whole files into memory, as the small data
streams are scattered through each file; and the supplement's bucket gives no
object version, so it was pinned by hash.
