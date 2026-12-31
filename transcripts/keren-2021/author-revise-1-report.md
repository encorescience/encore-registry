I've answered the round-1 report: one outcome changed, and all 32 now match the verifier's. The final clean run passed (behavior 3 minutes, brain 45), and the entry's checks give 0 errors. Nothing is committed.

## Outcome changed
**`depressed-primacy-beats-recency`: reproduced → partially reproduced.** My first version let each claim use whichever scale for the lab mood ratings matched its medians. All claims now use one assumed scale, (x − 72) / 880. The tests still hold, but the medians no longer match the paper's.

For the two CESD claims the verifier agrees they are blocked but gives `data_missing`. I kept `other`, because the claims file says those scores are held elsewhere.

## Errors I found that the report did not mention
- **Registration seed:** the seed I passed to the brain registration had no effect in this version of the software, so earlier runs were not seeded as the text said. It is now applied; brain numbers moved slightly and no outcome changed.
- **Another reading of the adolescent row:** ratings divided by 1000, counting only the healthy adolescents, also match the printed medians. The test fails under that reading. I disclosed it and gave my reasons for not using it.

## Added at the verifier's request
- **Fit:** my weights correlate at 0.98 or more with those the authors' notebooks print, when I use their code's penalty.
- **Power of the brain tests:** an effect as large as the paper's expectation-weight effect would be found in only about 56% of simulated samples. Those null results are now called weak evidence. For negative mood encoding it is 93%, for an effect as strong as the printed positive one.
- **Structured task, one file per participant number:** with the first files, Primacy still beats Recency under every reading. With the later files, or only the numbers used once, some tests fail.
- **Brain checks:** I added registration images, other candidate input maps, and group tests without the two participants whose clock is unclear. No outcome changed.
- **Caveats beside the outcomes:** the text now says which matches depend on an unstated pairing, on the random seed, or on a very narrow margin.

I also added one finding: the authors' preprocessing notebook uses different mood targets from their online tables.

## Not done
- **Five seeds for the whole brain analysis:** this would exceed the time limit, so it uses two.
- **The authors' exact scan alignment method (lpc+ZZ):** I used mutual information instead.
- **The paper's 56 brain participants:** nothing deposited identifies them.
- **Questions for a reader:** none, since the report found no place where the claims file misreads the paper.
