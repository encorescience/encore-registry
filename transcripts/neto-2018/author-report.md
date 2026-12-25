I finished steps 1 to 6 of the Author section for neto-2018 on CRCNS evi-1. `tools/entry.py all` reports 0 errors, the notebook ran in 588 s, and the handover is in `executed/neto-2018/handover/`. Nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| fig1d-gold-impedance-unstable | blocked (data_missing) |
| fig1e-pedot-impedance-stable | blocked (data_missing) |
| fig2b-impedance-values | blocked (data_missing) |
| fig2c-saline-noise | reproduced: 5.61 / 3.82 uV, 32.0% lower, p = 6.8e-17 |
| fig2c-saline-rms-median-similar | reproduced: ratios 1.002 and 1.007 |
| fig2d-thermal-noise | blocked (data_missing) |
| electronic-noise | reproduced: 1.98 uV (sigma_Median), 2.05 uV (sigma_RMS) |
| fig2h-urethane-noise-reduced | reproduced: 8.39 / 5.81 uV, 30.7% lower, p = 3.4e-17 |
| fig2h-ketamine-noise | reproduced: 15.52 / 15.00 uV |
| fig2h-ketamine-noisier-than-urethane | reproduced |
| fig2h-rms-exceeds-median-in-vivo | reproduced: 4 of 4 groups |
| units-sorted | blocked (too_large) |
| fig2i-largest-p2p-electrode-type | blocked (too_large, depends on units-sorted) |
| fig2i-p2p-similar | blocked (too_large, depends on units-sorted) |
| voltage-divider-loss | reproduced: 7.14%, 0.76% (rounds to the printed 1%), 18.75% |

**(2) What I found about the dataset**
- **Checks that passed:** every file read matches `checksums.md5`. DataSummary.xlsx matches Table S1, and its neuron counts sum to 103. ElectrodePattern.xlsx matches the channel lists in the authors' code. No recording or channel is deposited twice.
- **Spreads:** the paper's "±" values match the standard deviation over channels (urethane 0.39 and 0.47 against the printed 0.4 and 0.5), not the standard error the code prints.
- **Findings:**
  1. No impedance measurements in the dataset (major).
  2. No spike sorting in the dataset (major).
  3. Channel 3 on probe P2 is listed as PEDOT-coated but has the noise of an uncoated channel, in saline and in the urethane recordings (minor).
  4. The paper's data page, kampff-lab.org/polytrode-impedance, returns 404, and the paper does not cite evi-1.
- **One ReadMe differs:** the P3 saline recording's ReadMe gives np.int16 and no offset. Its values and its loading script agree with that, so I read it as signed.
- **Sampling rates:** the saline recordings' rates are consistent with the amplifier's 7.5 kHz band edge. The in vivo rates rest on their ReadMes, since the brain signal hides the edge.
- **Version:** CRCNS is unversioned, so I recorded `unversioned` with doi 10.6080/K07M064M and the MD5 sums. The notebook header says why: the bucket holds one copy of the data, and its description is the October 2018 initial version.
- **Assumptions:** none needed. Where a criterion named two readings, both gave the same outcome.
- **Question for the paper's authors** (a methods_unavailable finding): what thresholds were used for well-isolated units, and could the Kilosort output and Phy labels be deposited?
- **Questions to a reader:** none.

**(3) Where the protocol was unclear or did not fit**
1. The clock check assumes trials or events, but this dataset is single continuous streams. I said so in the notebook and checked the sampling rate from the spectrum instead.
2. My first sampling-rate check used 50 Hz mains interference and produced misleading 33 to 35 Hz peaks in the in vivo data. Over 60 s of the 20 kHz recordings there was no mains line at all, so the peaks were brain activity. I replaced it with the band-edge check.
3. For units-sorted, criterion reading (a) is blocked by missing data and reading (b) by compute. I chose `too_large` as the main reason because (b) is admitted and compute is what stopped it, and put `data_missing` in the notes.
4. The `too_large` estimate came from a Kilosort4 timing run while preparing: 174 s for 120 s of data, and the 11 recordings hold 8,594 s, so about 3.5 h. That timing is not in the notebook. The protocol allows citing preparation runs but does not say how a block estimate should be shown.
5. `entry.py check` requires `inputs` for a `data: elsewhere` claim even when the only input is numbers printed in the paper. I listed the paper's DOI.
6. The CRCNS notes describe zip files, but evi-1 is tar.gz. I streamed it sequentially with tarfile in "r|gz" mode, which keeps it off disk but means each archive must be read to the end.

**(4) Runtime and failures**
- The notebook takes 588 s at a peak of 4.3 GB; the whole run took about 1 h.
- I ran the full notebook twice. The first lock-and-check failed because no code named the version; I fixed that with a constant in the helper.
- My first full reduction crashed on the int16 recording; I fixed it in the helper.
- The only other failed attempts were small edit scripts while generating the notebook. Nothing is left unfinished.

Files are in `entries/neto-2018/`:
- reproduce_neto_2018.ipynb
- evi1.py
- entry.yaml
- requirements.in
- requirements.lock.txt
- README.md

The attempt record is `attempts/neto-2018-01.yaml`.
