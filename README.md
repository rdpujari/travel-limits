# Travel Limits

**What should a scanning electron microscope controller do when it asks for a move and nothing happens?** We replayed the same 512 starts with three versions of one autofocus and astigmatism policy. At a hard travel limit, immediate reversal gave 84 more correct stops than the unmodified policy. It also produced five more wrong stops.

![At a hard limit the unmodified actor, retry and reversal produce 350, 429 and 434 correct stops out of 512](docs/overview.png)

[ML for Microscopy Hackathon 3](https://kaliningroup.github.io/mic_hackathon_3/) · Challenge 3.25 · [Two-page report](benchmark/Scientific%20summary.pdf) · [Recorded example](benchmark/Project%20video.mp4) · [Captions](benchmark/Video%20transcript.md)

## Replay the decision

Download or clone this repository. Open [benchmark/Compare.html](benchmark/Compare.html) locally. Follow **Blocked move**, **Next decision** and **Outcomes** for the recorded example. Then change the motion setting for the summary tables. The example stays at a hard limit.

Verify the archived trajectories and recalculate the policy comparisons with Python 3.12 from the repository root. The command uses only the standard library. It runs in a temporary copy, leaves the evidence untouched and needs no GPU, API key or microscope.

```sh
python -I -B check.py
```

## Where the difference comes from

| Movement rule | Correct | Wrong stop | Timed out |
|---|---:|---:|---:|
| Unmodified actor | 350 | 28 | 134 |
| Retry once | 429 | 36 | 47 |
| Reverse immediately | 434 | 33 | 45 |

The hard-limit test allows 50 images per start. Against retry, reversal converted three wrong stops and two timeouts to correct stops. Only fields 17, 19 and 24 contributed those gains. With the default synthetic margin, all three rules reached 429 correct stops and no paired outcome changed. A guard for a completely blocked step cannot help if the simulator never presents that condition.

- [Inspect every paired outcome](benchmark/Paired%20outcomes.csv). Each start appears once per baseline comparison. There are 64 starts per field across eight fields.
- [Check the protocol](benchmark/screen/Pilot.md), [policy code](benchmark/screen/screen.py), [overall results](benchmark/screen/pilot-run/overall.csv), [field contrasts](benchmark/screen/pilot-run/contrasts.csv) and [figure script](docs/figure.py).
- [Rebuild the simulation](benchmark/README.md) with the original data. The separate [range study](benchmark/evidence/sem/README.md) covers 21,952 episodes with up to 25 images. Its narrower and wider limits answer a different question.

## Limits and credit

The actor had seen all eight fields in training. A simulated motion limit can differ from a real instrument. Neither the 512 starts nor the larger replay establish transfer to new specimens. The controller used a fixed ONNX policy and a movement rule. No language model operated a microscope.

The repository preserves the exploratory pre-launch pilot dated 15 December 2026 and the later paired comparison. The PDF and video cover the earlier work. Codex assisted with controller wrappers, analysis, tests and presentation. Claude Fable 5.2 reviewed selected evidence and pilot tables. The wider-step sensitivity check came later.

Data and adapted field images come from [Zhang et al., SEM-FASTGym V1.0](https://doi.org/10.5281/zenodo.25042491), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [upstream code](https://github.com/zzy-kevin/SEM-FASTGym/tree/95d5048c8623050ba747a8a16940952c23c87350) and [MIT notice](benchmark/screen/evidence/upstream/LICENSE) accompany the replay.
