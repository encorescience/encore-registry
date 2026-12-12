I wrote `claims/liao-2023.yaml` with 31 claims. The quote checker reports 31 claims, 31 quotes, 8 statistical values and 0 problems. Nothing is committed.

**Text read.** The PubMed Central author manuscript (PMC10225163), which has the main text, STAR Methods with the model, and the figure legends. Also the publisher's supplement (mmc2.pdf, as text): the legends of Figures S1 to S4 and Table S1. I opened no PDF page.

**Code.** The paper links none. It says the model code will be on GitHub, but names no repository. It uses the Chronux toolbox for spectral analysis; I didn't read it, and say so in the file.

**Claims.** All 31 have quotes and none needs an `inferred` note. Every claim has a criterion, 5 record statistics (8 p-values), and 17 have expected values.
- 2 are model calculations with no recorded data. I checked their parameter values against the paper's equations and they agree.
- 1 records the cohort counts.

**Details the paper leaves open, with the readings named:**
- **EMG filter:** the Methods print low-pass 300 Hz and high-pass 9,999 Hz, which leaves no band. The reading used is a band-pass of 300 to 9,999 Hz.
- **Assigning a state:** a sample, cycle or window counts as foraging or rearing (a) when every sample is in the state, (b) by pitch at inspiration onset, or (c) by mean pitch. It is also open whether the 0.4 s minimum for rearing epochs applies beyond Figure 2D.
- **Breathing signal in the coherence:** the continuous thermocouple signal or the inspiration onsets.
- **Phase "at the sniffing frequency":** at 11 Hz and 8 Hz, at peak coherence, or the mean over the significant band.
- **How many rats must show a result** when a figure shows "individual rats": pooled over rats, or more than half the rats.
- **Pitch phase shift (Figure 2E):** the Results say π and the legend says about π/2. Both are named.
- **INS and EXP phase windows:** Figure 6C and Figure S3 define them differently. Both are run.
- **The 11 ms lag:** clockwise, counterclockwise, or their mean.
- **What counts as a clockwise or counterclockwise movement:** velocity peaks or epochs.
- **Statistical test for the sniff frequency difference (Figure 1H):** not named. The readings are a t-test, a Mann-Whitney test or a Kolmogorov-Smirnov test.
- **Other open choices:**
  - Which 29 of 33 rats enter Figure 1F, and the bin widths.
  - How Figure 1I aligns time and what counts as an event.
  - The regression unit and bins in Figure 1J.
  - The window for unilateral nose-muscle (DN) activation.
  - Whether CW and CCW are pooled in the per-rat Kolmogorov-Smirnov tests.
  - Which frequency and which arcsine solution enter model Eq. 23.

Where the paper gives no test, I set a bound and labelled it as chosen here. Examples are "2 SE" for "phase-locked", 0.25π for "maintained", and the thirds of inspiration.

**Missing or garbled in the paper:**
- The reference list is empty, so reference 92 (cited for the analysis code) can't be resolved.
- Table S1's columns can't be matched to muscles; no claim rests on it.
- The text attributes the zero-lag left-right cross-correlation (Figure S3G) to correlation "relative to breathing". The left-right reading is used.
- The archive gives the dataset only a title. No claim lacked a supplement it needed.
