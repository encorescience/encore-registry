The round-2 revision is finished. The verifier agreed with all 22 outcomes, so none changed and none is under `proposed`: 1 reproduced, 4 partially reproduced, 17 blocked. The final `tools/entry.py all` run passed in 93 s, and every result printed before is the same. The record validates against its schema.

**Outputs added** (in existing cells, so the verifier's cell numbers still hold)
- **Cell 25, HPC power at onset:** it now shows which comparison fails when Dunnett's test is run on values. In all 14 partial readings it is only 1-7 Hz in NHP 2.
- **Cell 28, HPC power at offset:** the same breakdown. In all 10 readings that do not reproduce the claim, it is 13-25 Hz in NHP 2.
- **Cell 8, finding 6:** it now also prints each file's subject and its empty session description.

**Text corrected** in the notebook, with the record, README and helper changed where they said the same
- **Start marks:** the sentence saying the marks are not late by whole seconds is gone. The summary now says starts in NHP 1 may be late, by a median of 1.5 s and up to 4.5 s.
- **HPC power at offset:** a new deviation says the NHP 1 rises are partly built into the marks, because its seizures are marked on an HPC contact. The two results the verifier found missing are now stated.
- **SN power at onset:** the cases where the NHP 1 rise fails now include a marking threshold of 6 and keeping all contacts.
- **SN power at offset:** the text now says the NHP 2 half holds only when the test is run on ranks.
- **Coherence at onset:** the missing 1-7 Hz difference in NHP 2 at offset is added. The "not reproduced with all contacts" statement is now limited to the 12-contact electrode.
- **chan5:** the text no longer says it is the one contact that clearly grows during seizures, because chan3 grows more in recording 001.

**Record:** round 2 is entered for all 22 claims, with no `findings` entries because no finding is rated critical. Two of my round-1 responses are corrected, and a note maps the round-1 cell numbers to the current notebook.

**Not done**
- No question was added for a reader, since the verifier found no misreading that changes a test.
- Three things stay open because only the paper's authors can settle them: which contacts were left out, how signals were normalized, and what chan5 is.
- Part of the post-ictal fall in NHP 1 HPC power is still unexplained.

I did not touch the changes to `tools/build_site.py` and `tools/site_assets/` that were already in the working tree, and I committed nothing.
