The attempt on FIGSHARE:6739514 is finished: 1 of the paper's 34 claims could be tested, and it was not reproduced. The other 33 are blocked because the deposit does not hold the data they need. The entry passes its check with 0 errors, runs from a clean environment and is handed over. Nothing was committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `pyr-resting-potential-in-vivo` (-70.2 ± 1.8 mV) | **Not reproduced**, resting on assumptions: -57.2 mV under reading (a), -63.5 mV under reading (b), 4 cells |
| In vivo synaptic currents: `fig1c` to `fig1f`, `fig1ab-2ab`, `fig2c` to `fig2f`, `pipsc-saturated`, `fig3`, `figs4` (12) | Blocked, `data_missing` |
| Slices: `fig4c` to `fig4f`, `fig4ab-5ab`, `fig5cf`, `fig5-pipsc-not-different`, `fig6`, `figs3`, `figs5`, `pyr-resting-potential-slices` (11) | Blocked, `data_missing` |
| Light responses and histology: `figs1`, `figs1l`, `figs2ef` (3) | Blocked, `data_missing` |
| Visual responses under manipulation: `fig7`, `fig8a`, four `fig8c`, `fig8-pv-solo-som-chorus` (7) | Blocked, `data_missing` |

The resting-potential test is weak. With the paper's spread, a mean of 4 cells would land within 1.8 mV of the true mean only 38% of the time. The 5th percentile of the traces averages -70.4 mV, so the result depends on what is called rest.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Content:** the deposit has 36 in vivo membrane-potential traces (7 PV, 10 SST, 19 pyramidal) and nothing else recorded for the paper. There are no currents, stimulus times, condition labels, cell identifiers or series resistance.
- **Scale:** six of the 19 pyramidal recordings are not in mV as stated, and one factor does not repair them all.
- **Cell counts:** the authors' own table counts 8 pyramidal, 4 PV and 5 SST neurons, fewer than the paper reports.
- **Pairs:** four pyramidal recordings are consistent with being simultaneous with the interneuron recording of the same name. The deposit does not say so, and none shows a manipulation.
- **Visual cycle:** responses recur every 4 s, where the Methods describe 6 s.
- **Unmarked events:** two SST recordings contain unlabelled paired-pulse events. One other recording falls silent partway, and another's spikes shrink.

**Finding about the paper:** the Discussion says slice light-evoked currents did not differ between PV and SOM, but the Results' means and SEMs differ widely.

**Assumptions**
- Recordings of one date are one cell.
- The start of a recording is its first 1 s.
- Grating times are inferred from the traces.
- No current was injected into the pyramidal cells.

**Question for the paper's authors:** how was the resting potential measured, was it corrected for the junction potential, and which 16 cells does it cover?

I asked the readers no questions.

## 3. Points where the protocol was unclear

1. It does not say when a test on a small, unidentified subset should be blocked and when it should be judged. I applied the criterion and recorded the weakness.
2. Step 1.6 covers assumptions about the paper's methods, not about undocumented data such as cell identity or stimulus times. I treated both the same way, with `assumed: true`.
3. It does not say what to do with partial evidence for a blocked claim. For `figs1-light-selective-spikes` I kept a tagged cell showing 3 to 5 spikes per event and left the claim blocked.
4. `measured` takes one value per expected value, but no rule covers the case where no reading matches. I gave the first reading listed.
5. The deposit was made for a later study that reuses this paper's recordings, and `relation` has no value for that. I kept `primary`, as the paper's dataset file has it.
6. The finding kinds have none for a stimulus protocol that differs from the Methods. I used `other` with `about: data`.

## 4. Runtime and failures

The notebook runs in about 20 s, and the whole attempt was done by 08:50 UTC. No run failed. My first draft gave the number of claims as 31. I corrected it to 34 and re-ran the entry.

The files are `entries/safari-2017/` and `attempts/safari-2017-01.yaml`. `git status` also lists sandbox placeholders in the repository root (`.bashrc`, `.mcp.json`, `scripts` and others). They are not part of the entry and should not be committed.
