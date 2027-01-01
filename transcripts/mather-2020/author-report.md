The reproduction attempt for `mather-2020` is finished: of 36 claims, 31 are reproduced (8 of them on an assumption), 2 partially reproduced, 1 not reproduced and 2 blocked. The final clean run and the registry check both pass, and the handover is built. Nothing is committed or pushed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `oddball-accuracy-group`, `fig3a-rt-group`, `fig3a-rt-handgrip`, `rt-handgrip-older`, `rt-no-interaction` | reproduced |
| `estradiol-group`, `progesterone-group`, `saa-concentration-group`, `saa-concentration-timing`, `saa-secretion-timing`, `saa-secretion-group`, `saa-no-condition-effect` | reproduced |
| `handgrip-pupil-increase`, `tonic-pupil-no-hormone-group`, `fig5-phasic-tone-type`, `fig5-phasic-oddball-handgrip`, `fig5-phasic-novel-standard-null` | reproduced |
| `fig3b-lc-contrast-group`, `fig7b-lc-contrast-rt`, `fig8-pupil-rt` | reproduced |
| `fpn-younger-groups-similar`, `fpn-no-condition-by-group`, `fpn-older-handgrip-like-young-control` | reproduced |
| `tonic-pupil-overall-null`, `tonic-pupil-first-segment`, `fig5-phasic-tone-by-grip`, `phasic-grip-main-effect`, `fig7c-lc-contrast-pupil` | reproduced, on an assumption |
| `fpn-responds-to-oddball-and-novel`, `fig6b-handgrip-increases-fpn` | reproduced, on an assumption |
| `fig6b-older-lower-fpn` | reproduced, on an assumption, seed sensitive (p = .0018 in four seeds, .075 in one) |
| `fig6a-component-matches-fpn` | partially reproduced, on an assumption (r = .415 and .136; paper .47 and .20) |
| `fpn-oddball-over-novel-over-standard` | partially reproduced, on an assumption (oddball > novel fails in all 18 readings) |
| `fig7a-lc-contrast-fpn-connectivity` | not reproduced, on an assumption |
| `lc-fpn-connectivity-no-group-effects` | blocked, `methods_underspecified` |
| `fig2-handgrip-pupil-divergence` | blocked, `other` (traces not deposited) |

- **Repeated statistics only:** the saliva, LC contrast and handgrip-pupil tests use the authors' deposited values, so they repeat the statistics and not the measurements.
- **Figure 7A:** the authors' deposited connectivity scores give the printed correlations exactly. The scores I rebuilt from the scans correlate with theirs at .35 or less.
- **First-segment pupil effect:** it does not appear in the raw traces with automatic cleaning (p = .45).

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** the second oddball run of sub-108 is a byte-for-byte copy of the first.
- **Major:**
  - sub-230 is Control in `participants.tsv` but handgrip in the authors' table. Only the authors' label gives the printed statistics.
  - The neuromelanin scans of sub-115 and sub-119 are blank where the LC lies.
  - The handgrip-task and dark-screen pupil recordings are not deposited.
- **Minor:**
  - sub-331 has no files.
  - The scan parameters differ from the Methods.
  - Tone onsets differ between participants by up to 3.3 s.

**Paper findings**
- The progesterone p = .38 belongs to contraception against postmenopausal women.
- The handgrip pupil analysis includes two participants the paper says it excluded.
- The printed p = .33 for LC contrast in the two younger groups does not come out of the authors' values (.057 or .12).

**Assumptions, each recorded as a question for the paper's authors**
- **BOLD preprocessing:** no smoothing.
- **Choice of component:** matched to network 15 inside a brain mask. This and the preprocessing were chosen by agreement with the authors' deposited loadings, so the loading tests are not fully independent of theirs.
- **The 12 regressors:** three event types, their temporal derivatives and six motion parameters.
- **Rater LC positions and group mask:** replaced by an automatic search.
- **"Oddball-evoked" dilation:** the response to oddballs minus that to standards.
- **Sums of squares:** type III.
- **sub-230:** the authors' label. This question is in the metadata finding.

I asked a reader nothing. The paper should also be listed on OSF `2y47s`.

## 3. Protocol points

1. **`data_missing` on `elsewhere` claims:** the checker rejects it, but the Figure 2 traces are not on OSF either. I used `other` and gave the reason.
2. **Handover stripping:** it removes every cell containing a "Result", including any methods text in the same cell. The protocol does not say so. I gave each result its own cell.
3. **Choosing a reading by the authors' deposited results:** the protocol does not say whether this is allowed. I did it, and stated the circularity.
4. **Equally supported readings with different outcomes:** two LC slice heights fit equally well, but only one shows a group effect (p = .18 and .045). I blocked the claim.
5. **Seeds for claims that share one computation:** not covered. All network claims use the seed of `fig6a-component-matches-fpn`.
6. **Findings about a companion deposit:** there is no clear place for them. The OSF trial table stores unflagged zeros for participants without pupil data; I noted this under `inputs`.
7. **`data: dataset` claims that need companion data:** saliva and LC contrast are only on OSF. I tested them there and said so.
8. **Severity of an unresolved label conflict:** for sub-230 I applied the "at most major" rule.

## 4. Runtime and failures

- **Runtime:** the notebook takes 33 minutes, within the 60-minute limit but over the ten-minute aim. About 29 of those are streaming and preprocessing 86 participants.
- **Development numbers replaced:** the first full run gave different network numbers from my development copy, because the package versions differed. I rewrote the network text from the locked environment. The last two full runs agree except for timing lines.
- **Sensitivity:** the ICA solution can shift with small numerical changes, so the network numbers may differ slightly on other hardware.
- **ICA convergence:** it stopped at MELODIC's 500-step limit without meeting its tolerance.
- **FSL:** it cannot be installed from a Python lock file, so the ICA is my reimplementation from MELODIC's source.
