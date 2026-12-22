# Meijer et al. (2020) from EBRAINS HT6M-VF

Tests the findings of [Meijer et al. (2020)](https://doi.org/10.1016/j.celrep.2020.107636) on
[EBRAINS HT6M-VF](https://doi.org/10.25493/HT6M-VF), version v1, two-photon imaging of V1 and AL in mice
that detect visual, auditory and audiovisual stimuli. The dataset holds 6 of the paper's 9 mice, with
5 V1 and 4 AL recordings. The network model of Figure 3 is run from its code on ModelDB.

| Claim | Outcome |
|---|---|
| Mice respond more often to audiovisual than to visual or auditory staircase stimuli; the response rate rises by 16.8% from visual to audiovisual stimuli | Reproduced |
| Mice lick seldom in blank trials (false alarm rate 21.0%) and seldom miss high intensity stimuli (lapse rates 4.0% visual, 8.0% auditory, 2.1% audiovisual) | Not reproduced |
| Response rates to high intensity visual, auditory and audiovisual stimuli do not differ | Reproduced |
| The mean perceptual threshold is 1.3% contrast for visual and 72.9 dB for auditory stimuli | Partially reproduced (assumed) |
| A subthreshold sound given with the visual stimulus lowers the visual detection threshold and steepens the psychometric curve | Partially reproduced (assumed) |
| A subthreshold visual stimulus given with the sound lowers the auditory detection threshold and steepens the psychometric curve | Partially reproduced (assumed) |
| Reaction times are shorter for more intense stimuli whatever the modality, and longer for visual-only than for auditory-only and audiovisual stimuli, which do not differ | Not reproduced |
| About a third of neurons respond to at least one stimulus modality, 29.3% in V1 and 34.5% in AL | Reproduced |
| The percentage of responsive neurons does not differ between V1 and AL | Reproduced |
| The proportions of neurons responsive to visual, to audiovisual and to auditory stimuli are similar in V1 and AL | Not reproduced (assumed) |
| Few neurons respond to sound alone (2.7% in V1, 2.5% in AL), and about half of these also respond to a visual stimulus | Not reproduced (assumed) |
| The preferred direction of neurons is stable over recording days | Not reproduced (assumed) |
| At low visual contrast (2 to 4%) AL neurons respond more strongly than V1 neurons | Partially reproduced |
| At 100% visual contrast V1 neurons respond more strongly than AL neurons | Partially reproduced |
| AL neurons have lower neurometric thresholds for visual contrast than V1 neurons | Reproduced (assumed) |
| Visual hit rates are the same in V1 and AL recording sessions (0.69 against 0.68) | Reproduced |
| AL neurons are also more sensitive than V1 neurons to audiovisual stimuli, with stronger responses at low contrast, weaker responses at 100% contrast and lower neurometric thresholds | Not reproduced (assumed) |
| Decoders of population activity detect the visual stimulus at much lower contrasts than single neurons | Reproduced |
| Decoding stimulus presence from AL populations gives lower detection thresholds than decoding from V1 populations | Partially reproduced (assumed) |
| The decoder thresholds of V1 and of AL do not shift between visual and audiovisual stimuli | Reproduced |
| The behavioural threshold for contrast is lower in the audiovisual than in the visual condition | Reproduced (assumed) |
| V1 decoder thresholds, visual and audiovisual, are higher than the audiovisual behavioural threshold, while AL decoder thresholds do not differ from it | Reproduced (assumed) |
| Stimulus presence is decoded less well from trials the mouse missed than from hit trials, in V1 and AL and for visual and audiovisual stimuli | Reproduced |
| Decoding the presence of sound-only stimuli from V1 or AL activity does not resemble the behaviour of the mouse | Reproduced |
| In the network model, weak input (5 mV) gives a larger fluorescence response in AL than in V1 | Reproduced |
| In the network model, strong input (12 mV) gives a larger fluorescence response in V1 than in AL, which the paper takes to show that short-term depression may account for the weaker AL response at high contrast | Reproduced |
| Neurons whose visual response a tone modulates at low contrast and those it modulates at high contrast are largely different neurons; 1.6% are modulated at both, which does not differ from chance | Not reproduced (assumed, seed sensitive) |
| The strength of cross-modal modulation does not differ between V1 and AL, at high or at low contrast | Reproduced (assumed) |
| Cross-modal modulation is weaker for low-contrast than for high-contrast stimuli | Reproduced (assumed) |
| In AL, the modulation of both the low-contrast-modulated and the high-contrast-modulated neurons varies with visual contrast | Reproduced (assumed) |
| In AL, low-contrast-modulated neurons are more strongly modulated than high-contrast-modulated neurons at 2 to 4% and 4 to 12% contrast, and less at 100% | Partially reproduced (assumed) |
| V1 shows the same two populations; low-contrast-modulated neurons are more modulated at 0 to 2% and 2 to 4% contrast, high-contrast-modulated neurons at 100%, and both vary with contrast | Partially reproduced (assumed, seed sensitive) |
| Whether a stimulus was visual or audiovisual is decoded above chance from AL only with low-contrast-modulated neurons for low-contrast trials and only with high-contrast-modulated neurons for 100% contrast trials | Not reproduced (assumed) |
| In V1 too, stimulus type is decoded above chance only with low-contrast-modulated neurons for low-contrast trials and only with high-contrast-modulated neurons for 100% contrast trials | Not reproduced (assumed) |
| In visual threshold trials neurons respond more in hits than in misses, by a similar amount in V1 and AL | Reproduced (assumed) |
| In audiovisual trials the hit-miss difference is larger in AL than in V1 neurons | Partially reproduced (assumed) |
| Similar numbers of responsive neurons signal hits against misses in V1 (81 of 264) and AL (84 of 253) | Reproduced (assumed, seed sensitive) |
| Neurons that signal hits only for audiovisual stimuli are a larger share of the hit neurons in AL (46%) than in V1 (32%) | Partially reproduced (assumed) |
| Neurons that signal hits for both visual and audiovisual stimuli are a larger share of the hit neurons in AL (30%) than in V1 (12%) | Not reproduced (assumed) |
| Neurons that signal hits only for visual stimuli are a smaller share of the hit neurons in AL (24%) than in V1 (56%) | Partially reproduced (assumed) |
| In visual-only trials the hit-miss reportability of hit neurons is higher in V1 than in AL | Not reproduced (assumed) |
| In audiovisual trials the hit-miss reportability of hit neurons is higher in AL than in V1 | Reproduced (assumed, seed sensitive) |
| In AL, the hit-miss reportability of hit neurons is higher for audiovisual than for visual stimuli | Not reproduced (assumed) |
| The V1-AL differences in reportability come mostly from neurons whose visual response the tone enhances; suppressed neurons do not show the pattern | Not reproduced (assumed, seed sensitive) |
| The ratio of audiovisual to visual reportability of hit neurons is larger in AL than in V1 | Reproduced (assumed, seed sensitive) |
| In visual trials, hits and misses are decoded better from V1 than from AL population activity, already before stimulus onset | Reproduced (assumed) |
| In audiovisual trials hits and misses are decoded better from V1 before the stimulus and better from AL during it | Reproduced (assumed) |
| After stimulus offset, during reward consumption, hits and misses are decoded better from AL than from V1 | Reproduced |
| The V1-AL differences in hit-miss decoding during and after the stimulus hold for other decoders, another score and other group sizes, while the differences before the stimulus do not | Reproduced (assumed) |
| Pupil size in the 500 ms after stimulus onset does not differ between visual, auditory and audiovisual trials, for high intensity hits, threshold hits or misses | Reproduced |
| Pupil size in the 500 ms after stimulus onset does not differ between hits and misses for visual-only or audiovisual threshold stimuli, but does for auditory-only stimuli | Partially reproduced |
| The main results hold with a 0 to 300 ms response window that precludes almost all licks, except that V1 and AL no longer differ in reportability for visual-only stimuli | Not reproduced (assumed, seed sensitive) |

"Assumed" marks an outcome that rests on a choice the paper leaves open. The notebooks show the
result under the other readings. "Seed sensitive" marks an outcome that random draws can change: it is the
one under the claim's own seed, and at least one of four other seeds gives another. For the audiovisual
reportability of hit neurons in AL against V1 most other draws give "partially reproduced", which is
also what the verifier would call it.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made on the data: counts of mice, recordings, neurons and trials; ranges of contrast, sound level,
direction and dF/F0; that each hit has a lick and no miss has one; that responses follow the stimulus in
every file, so traces and trials share a clock; and that no recording is deposited twice. The recording
days are not marked in the files and are inferred, which is an assumption. The attempt record, with
the reasons, the differences from the paper's method and the problems found in the dataset, is
[`attempts/meijer-2020-01.yaml`](../../attempts/meijer-2020-01.yaml).

- `reproduce_meijer_2020.ipynb`: data checks, behaviour, tuning, decoding of stimuli, modulation, hit
  neurons and pupil. It takes about 6 minutes.
- `decoding_and_model.ipynb`: hit-miss decoding over time (Figure 5H and S5) and the network model
  (Figure 3). It takes about 31 minutes.
- `staircase.py`: loading the files and the measures. Other notebooks on this dataset can import it.
