I judged the one paper the archive names as **primary**. The match file `papers/match/crcns-sim-1.yaml` passes validation.

- **doi:10.7554/elife.18566** (Bezaire et al., eLife 2016, a full-scale model of rodent CA1 theta) → **primary**, `by: agent`.
  - **Deciding evidence:** in the Figure 3 source data, the paper says "spike times of every single cell in the network are available in the CRCNS repository entry for Bezaire et al. [2016b]".
  - **Supporting evidence:** sim-1 holds the results of 48 simulations of the same CA1 model. Its contributors are the paper's authors (Bezaire, Raikov, Burk, Vyas, Soltesz), and its title nearly matches the paper's "Simulation results" dataset.
  - **The OSF entries the checks found:** v4ceh is the paper's own deposit of its simulation results, so the same results sit in a second place. ra8mw and m5edm are in vitro cell recordings that were only used to tune the model. The findings themselves rest on the simulation outputs.
  - **One uncertainty:** CRCNS cites the results under an "In Preparation" title that adds "rationally reduced" models. I did not check that all 48 simulations correspond to the ones in the paper.
