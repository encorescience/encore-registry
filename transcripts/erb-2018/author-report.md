I ran the author steps for erb-2018. **None of the 34 claims could be tested; all are blocked.** The deciding fact: the EBRAINS dataset has no record of which sound was played when in each fMRI run, so no response to a sound can be estimated. The entry passed `python tools/entry.py all` (0 errors, notebook ran in 138 s), and the handover is built in `executed/erb-2018/handover/`. Nothing is committed.

## 1. Outcomes

| Claims | Data | Outcome |
|---|---|---|
| 28 macaque claims: encoding, maps, decoding profiles, correlations, cross-species ANOVAs and rho, `maps-homologous-to-human`, `macaque-modulations-decodable` | with_inputs | blocked: `metadata_insufficient` |
| `figs4-myelin-a1` | dataset | blocked: `data_missing` |
| 5 human-only claims (`figs6b-human-temporal-peak`, `fig3b-human-roi-low-frequency-temporal`, `fig3-high-frequency-highpass-human`, `figs8a-human-spectral-lowpass`, `figs8b-human-frequency-profile`) | elsewhere | blocked: `not_runnable` |

## 2. The dataset, assumptions, questions

**Version.** v1 is the only version, and the paper cites none.

**Contents.** The dataset holds a two-page data descriptor and three zips with 187 functional NIfTI runs (53, 77 and 57 runs; 30.5 GB uncompressed). Each file name gives the stimulus sequence (train1 to train6, test1, test2), and each sequence has a single run length. There are no stimulation protocols or onsets, no sounds, no anatomy, and no masks or ROIs. The NIfTI headers have no extensions and an empty description field.

**Findings recorded.** Each has its own tagged cell in the notebook.
1. No stimulation protocols, so the runs cannot be linked to the sounds. `metadata_insufficient`, major.
2. No T1-weighted anatomy, although the paper and the descriptor describe it, and no auditory-cortex mask or ROIs. The T2-weighted images Fig. S4 needs are described nowhere. `data_missing`, major.
3. Run counts differ from the paper, and nothing marks which runs were analysed. M1 has 53 runs against 60 in the paper. M2 has 77 against 80 collected and 60 analysed, and the 20 excluded runs are not marked. The paper says each monkey was scanned on "4 consecutive days"; the file names give M1 4 days spread over 11 days, and M3 3 days. `selection_undocumented`, major.
4. Every header says the echo time is 18 ms (the field reads "TE:18"); the paper and descriptor say 30 ms. `metadata_error`, minor.

**Checks that passed.** No run is deposited twice (CRC-32 and first-volume comparison). The volume count in each file name equals the header's. TR, slice count and voxel size match the paper. One whole run per monkey reads completely (temporal SNR about 12). The check that stimuli and volumes share a clock could not be made, because there are no stimulus events.

**Dryad deposit.** Dryad doi:10.5061/dryad.np4hs (version 9827) is the deposit the paper cites for its stimuli. Besides the sounds, it holds the human stimulation protocols and the Santoro et al. 2017 human 7 T runs that this paper reanalyses. Downloads answered HTTP 401 without a token, so I could read only its file list. The paper's authors' group deposited it, and this paper reuses it, so **the paper should be listed on DRYAD:np4hs as `reuses`**. I put it under `missing_datasets` in the record.

**Assumptions:** none, because no analysis ran. **Questions for the paper's authors:** none filed. The open point for them is whether the macaque runs used the same protocol files as the human runs; finding 1 records it. **Questions to a reader:** none. The claims file's `where` says the paper names no archive for the human data, and that is a correct reading of the paper.

## 3. Where the protocol was unclear, wrong or missing something

1. **Archive behind credentials.** An `elsewhere` or `with_inputs` source that is public but needs credentials (Dryad) gets no staging when the target is on another archive. None of `not_runnable`, `data_unreadable` or `dataset_missing` fits cleanly. I chose `not_runnable` and showed the 401 response in the notebook.
2. **Reused dataset not yet listed.** `missing_datasets` is defined for "the paper's datasets", but the human data are a reused deposit not in `papers/datasets/erb-2018.yaml`. I listed it anyway, saying why, so a later attempt can add it.
3. **The `where` field.** The protocol gives the author the job of filling `where` with an archive and pinned identifier, but the author may not edit the claims file. I left `where` as written and named Dryad in the outcome notes.
4. **Nothing tested.** The notebook layout assumes some claims are tested. I gave the blocked outcomes `output` tags that point to the cells showing why they are blocked.
5. **Clock check.** The protocol asks for a clock check between data streams and trial tables, and allows for none only implicitly when there are no events. I stated that it could not be done for any run.

## 4. Runtime and failures

The run took about 30 minutes in all (07:24 to about 07:54 UTC); the notebook itself takes about 2.3 minutes and peaks at 1.1 GB of memory. Nothing failed in the final run. Two bugs while developing (an int16 overflow in reading headers, and Dryad's file list being paged) were fixed before it.

The sandbox shows some untracked entries in the repository root (`.bashrc`, `.gitconfig`, `scripts`, and others). They are device files the sandbox mounted at 07:11, before this run started, not files I made; I left them alone, so check that the workflow's commit does not pick them up.
