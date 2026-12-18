I tested 14 of the 44 claims: 12 reproduced and 2 did not. The other 30 are blocked as too large, because the dataset holds only raw reads and making gene counts from them does not fit the run. The entry is in `entries/reichmann-2022/`, the record is `attempts/reichmann-2022-01.yaml`, `entry.py check` reports 0 errors, the full run passes (101 s), and the handover is built in `executed/reichmann-2022/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sequencing-depth | blocked, too_large (the 48 samples are confirmed; reads not counted) |
| 29 claims that need gene counts: f0-few-degs, fig3a/b/c/d/g/h/ef, figs4, fig4a/bc/de, figs6-s7, fig4f, fig4ghi, fig5, mirror-induced-degs, figs8, fig6, fig7, fig67, david-sex-none, immune-genes-up-in-haz, fig8a, fig8b, magenta-deg-overlap, fig8cd, wgcna-duration-modules, fig8el | blocked, too_large |
| figs3-cohort1-similar-aggression | reproduced |
| figs5-cohort2-behaviour | reproduced (F = 110.487, HAZ mean 1117.95 s, LAZ mean 3.93 s, 6 LAZ at 0 s) |
| fig1b-f0-variation | not reproduced: range matches, but the Mann-Whitney test finds a sex difference, P = 0.040 |
| fig1c, fig1dg, fig1hk, fig1ln, fig2ad, figs1 | reproduced |
| fig1-haz-increase-over-generations | reproduced under reading (b), resting on an assumption (the claims file's 25% band for "stable") |
| fig2el-aggression-anxiety-correlation | not reproduced: the HAZ correlations in F3 and F4 are significant but positive (r = 0.649 and 0.601) |
| fig9ab, fig9df, figs9 | reproduced (every F matches the paper to three decimals) |

## 2. The dataset, assumptions and questions

- **Contents:** EBRAINS VTP5-8J9 v1 is the only published version, so it is pinned. It holds 96 FASTQ files (181.5 GB for 48 samples), four sample sheets and the descriptor. There are no count tables, alignments or logs.
- **Checks that passed:** 150 bp reads, read 1 and read 2 headers pair up, one flowcell lane per batch, no two samples share reads at the start of their files, and every sample-sheet row has a FASTQ pair.
- **Findings recorded, all minor:**
  - Only raw reads are deposited.
  - The batch 2 sample sheets give no sex for the F0 and F4 baseline samples and no behaviour for any batch 2 sample. Three sample names repeat across experiments.
  - The descriptor's trimmed read count and mapping rate (51.2 million, 70.3%) differ from the paper's (42.9 million, 67.5%).
- **Findings about the paper:**
  - Additional file 2 has 39 F0 fish, not the 40 the paper states.
  - The paper calls the HAZ correlation "negative", but its own values are positive, which matches its conclusion that aggressive HAZ are less anxious.
- **Behavioural data:** the paper's Additional file 2 is public at the publisher, so it is streamed and listed under `inputs`. The cohort 2 mirror times are also in the dataset's own sample sheet, with identical values.
- **Assumption:** the 25% band for "stable" in fig1-haz-increase comes from the claims file. I marked that outcome `assumed` and added a `methods_unavailable` question for the authors asking what "stable" means.
- **Questions to a reader:** none.

## 3. Where the protocol was unclear, wrong or missing something

1. Claim fig2el follows the paper's text, but the paper's own supplement contradicts that text. The protocol does not cover this case. Since the claims file does not misread the paper, I asked no reader question; I recorded the claim as not reproduced and added a `paper_inconsistency` finding.
2. A claim marked `data: elsewhere` can have data the dataset also holds (figs5). I tested it as the claim says, on Additional file 2, and showed that the dataset's sample sheet gives the same values.
3. Additional file 2 also contains DESeq2 tables and normalised counts for cohort 2. The rule that "outside data supplies only what the dataset lacks" does not say whether counts can stand in for unprocessed reads. I did not use them, because the analysis must run on the dataset's data.
4. There is no guidance for a dataset that is raw reads only, where the paper's aligner (STAR) cannot be installed with pip. I used too_large as the main reason and gave not_runnable in the notes.
5. It was unclear whether "raw reads only" is a major or minor finding. I rated it minor, because it is a standard deposit and a user can reprocess the reads.
6. It was unclear whether a mismatch between the descriptor and the paper is about the data or the paper. I recorded it as about the data (`other`).
7. `assumed` is defined for the author's own choices, but here the choice was made in the claims file. I set it anyway and asked the authors.
8. On estimates: the notebook prints a rough read-count estimate (2.54e9 reads) from compressed size. It is labelled as deciding nothing.

## 4. Runtime and failures

- **Runtime:** the run took about 1 h 30 min (16:52 to 18:21 UTC). The notebook runs in about 100 s, using 0.32 GB of memory at peak.
- **Failure:** one exploratory command that read eight byte ranges of one FASTQ file in parallel hung until the shell timeout killed it. After that I used only short sequential reads and small file heads.
- **Streaming rate:** about 4.2 MB/s per stream from the data proxy, so reading all 181.5 GB would take about 12 h with one stream, or about 3 h with four at best. This is the basis for the too_large blocks.
- **Repo state:** `git status` lists some untracked dotfiles and a `scripts` entry at the repo root. They are sandbox device mounts created before this run, and I left them alone.
