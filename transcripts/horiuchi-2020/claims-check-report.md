**Checker result**, after my edits: `claims/horiuchi-2020.yaml: 18 claims, 18 quotes, 3 statistical values, 0 problems`

The file is **ready for an attempt** (`ready: true`). All expected values, p-values and the F value match the paper. Every main finding has a claim, and none comes from another source. I added no claims, removed none and changed no ids.

**Changes by claim**
- **`suppfig1d`**: the criterion no longer says ± may be an SD or SEM. At pH 4.01, ± 0.0117 is impossible as either, given the whiskers in the figure (about 0.011 to 0.022).
- **`suppfig2`**: the brain border in the figure is oblique, so I added readings for where along it the depth is taken.
- **`fig2c`**: the criterion now says how the sign is judged and that the outcome rests on an assumption.
- **`fig2d`**: this claim of absence had two readings and no rule for which decides. The one-sample t-test now decides, and the 95% interval is a variant. I removed a wrong remark that the interval implies 5% by chance.
- **`fig3-more-large-changes`**: the statement now says the pH changes depend on direction, not the excess of pixels. The paper's "inside of red lines" wording is noted.
- **`fig3b`**: this claim of absence is now judged on one interval reading, with the others as variants.
- **`fig4`**: I completed a quote that was cut without a mark. The criterion now says "higher" is inferred, and names three more open details.
- **`fig5a`**: I added the missing fourth description of the test (stimulus against interval, Results) and its source.
- **`fig5b`, `fig5c`**: the criteria now say the paper reports a difference without stating its direction. For `fig5b`, the form of the ANOVA model is named as open.
- **`suppfig4a`**: I added the order of the group sizes shown in the figure.
- **`suppfig4b`**: "within less than a second" is now "sub-second order", as in the paper, and the claim is limited to pixels in the brain.
- **Header**: the conflicting descriptions of the Fig. 5a test are now listed.

**Still open** (recorded under `checks`)
- Figs. 1 to 5 were not supplied as images, so I could not confirm the direction of the differences in Figs. 4, 5b and 5c, or the red lines in Fig. 3.
- Eqs. 1 to 7 are missing from the supplied text. The header's versions agree with the Methods sentences around them.
- The pH 4.01 tolerance in `suppfig1d` is 68% of the value, so that part is a weak test.
- Several pass limits (5% of pixels, number of directions, median inside the interval) are the file's own assumptions and are marked so. The one in `fig3b` is lenient.
