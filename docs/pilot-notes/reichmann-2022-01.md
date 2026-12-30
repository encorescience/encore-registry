# reichmann-2022, Reichmann et al. 2022

No claim was tested on the dataset: the 23 claims on it are blocked as too
large, and the seven that also use the paper's Additional file 2
(`with_inputs`), the qPCR correlation and the WGCNA claims, are counted apart
and are blocked as well. The 14 claims on the paper's Additional file 2
(`data: elsewhere`) are counted apart, with 11 reproduced and three not
reproduced. Two outcomes rest on an assumption:
`fig1-haz-increase-over-generations`, on the claims file's 25% band for
"stable", and `fig9df-stripes`, on lower grayscale values being darker. The
first verification round agreed with 43 of the 44 outcomes and gave
`fig9df-stripes` as not reproduced where the record had reproduced; the author
took it. The second round agreed with all 44, and nothing was proposed after
it, so there was no third round. It pins version v1, the only published
version. The paper, Reichmann, Pilic, Trajanoski and Norton, "Transcriptomic
underpinnings of high and low mirror aggression zebrafish behaviours" (BMC
Biology), breeds zebrafish for high and low mirror aggression (HAZ and LAZ)
from F0 to F4, and reports that HAZ are more aggressive than LAZ, are less
anxious from F3 on, are slightly bigger and differ in stripes, and that the
brain transcriptomes of 48 samples separate HAZ from LAZ, with 549 and 494
differentially expressed genes in cohort 2 females and males, as3mt first,
enriched immune, oxidoreductase and membrane clusters, and WGCNA modules tied
to aggression duration. The claims were written from the version of record and
Additional files 1 and 3 to 8; the paper links no code, and Additional file 2
was not supplied to the claims writer. Every RNAseq claim needs gene counts,
and the dataset holds only raw reads: streaming them was timed at 13.5 h for
one stream and 3.4 h for four at the 3.7 MB/s per stream of the recorded run,
beyond the 60 minute limit, and STAR cannot be installed in the entry's pip
environment. The behaviour, body size and morphology claims were tested on
Additional file 2, streamed from the publisher; the cohort 2 mirror times in
the dataset's sample sheet give the same values. Heritability of aggression,
the extremes of F0, the 1 h mirror test, anxiety in F3 and F4, the other
behaviours, body size and the sex differences in morphology reproduce, many
with the paper's F to three decimals. `fig1b-f0-variation` is not reproduced:
the range matches, but the Mann-Whitney test finds a sex difference (P =
0.040) on the 39 fish of the sheet, and with the missing male added at 14.5 s
or less it is no longer significant. `fig2el-aggression-anxiety-correlation`
is not reproduced on the claim as written: the HAZ correlations in F3 and F4
are significant but positive (r = 0.649 and 0.601), which is what the paper's
interpretation implies. In `fig9df-stripes` the F values match, but HAZ have
the higher 2D grayscale values (57.76 against 35.44). Round 1 found that the
notebook never listed the sheets of Additional file 2, which hold the paper's
normalised counts for the 24 cohort 2 samples and its DESeq2 tables, that the
stripe direction was never tested, that the fig1b outcome depended on the
missing fish, and that whether the reads were raw or trimmed was undetermined;
in reply the sheets were listed, the stripe direction was tested, which
changed that outcome, a sensitivity check and a full read of the smallest
sample were added, and two questions went to a reader in
`questions/reichmann-2022.yaml`: whether fig2el should follow the word
"negative" or the paper's interpretation, and whether the cohort 2 claims
should be tested on the tables of Additional file 2. Round 2 found sentences
the outputs did not support, among them the streaming rate and the agreement
of exact and asymptotic P, which were corrected, and held that finding 1
should be major, which the author took. The author's run took about 1 h 30 min
(16:52 to 18:21 UTC), and the notebook ran in about 100 s with peak memory
0.32 GB, and in about 4 min at the end. One exploratory command that read
eight byte ranges of a FASTQ file in parallel hung until the shell timeout
killed it.

The dataset holds only the raw FASTQ files of the 48 samples (96 files, 181.5
GB) and four sample sheets, with no count table, alignment or mapping log, so
every RNAseq analysis needs all reads aligned first (major); normalised counts
for the 24 cohort 2 samples are in the paper's Additional file 2, not in the
dataset. The descriptor gives a trimmed mean of 51.2 million reads and 70.3%
uniquely mapped, where the paper gives 42.9 million and 67.5%, and the
smallest sample, F0_LAZ7, has 16.0 million reads before trimming (8,008,421 in
each of read 1 and read 2, all 150 bp), below the descriptor's minimum of 19.8
million after trimming, so the descriptor's numbers cannot describe its files
(minor). The batch 2 sample sheets give no sex for the 6 F0 and 6 F4 baseline
samples and no behaviour for any batch 2 sample, so the cohort 1 mirror times
cannot be linked to the sequenced fish, and three sample names repeat across
experiments with nothing saying whether the numbers identify fish (minor). In
the paper, Additional file 2 holds 39 F0 fish (17 males) where the text and
the descriptor state 40 (18 males), the HAZ correlation called negative is
positive in the paper's own values, and the 2D stripes said to be darker in
HAZ have the higher grayscale values, while the dorsal stripes score far below
the whole body (2D 46.60, 1D 49.07, whole body 114.34), though the 2V stripe
panel (130.00) scores above it. The cohort 2 DESeq2 tables of Additional file 2
share `baseMean`, so the paper ran one DESeq2 model per
experiment. Two questions are put to the paper's authors: whether a trend test
was used and what "stable" means for juvenile LAZ, whose means are 290, 555,
535 and 310 s from F1 to F4, and which way the Fiji grayscale scale runs.

The author's points on the protocol: it does not cover a claim whose paper
text is contradicted by the paper's own supplement, and fig2el was recorded as
not reproduced with a finding; a claim on data elsewhere can have data the
dataset also holds, and figs5 was tested as written with the sample sheet
shown to match; the rule that outside data supply only what the dataset lacks
does not say whether the paper's counts can stand in for raw reads, and they
were not used; there is no guidance for a dataset of raw reads only whose
aligner cannot be installed with pip, and `too_large` was given with not
runnable in the notes; it is unclear whether raw reads only is a major or
minor finding; it is unclear whether a mismatch between the descriptor and the
paper is about the data or the paper; `assumed` is defined for the author's
own choices where this one was made in the claims file; and a rough read-count
estimate was printed and labelled as deciding nothing.
