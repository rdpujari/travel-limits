# How to reproduce Travel Limits

For a one-minute tour download or clone the project and open [Compare.html](../benchmark/Compare.html) locally. The fixed example uses a hard travel limit. The setting changes the two summary tables underneath it. Switching the baseline selects the same 512 starts again.

## Read a single start

The key is the recorded field and the three initial offsets in the order shown in the CSV. Use [the notebook](../Paired_starts.ipynb) to trace these examples directly from JSONL files.

| Field and start | What to check | Source |
|---|---|---|
| 26 · (−4, 0, 4) | The actor timed out at 50 images. Retry succeeded at 25 and immediate reversal at 26. | [Field 26 logs](../benchmark/screen/pilot-run/vol_26) |
| 17 · (−4, −4, 4) | The actor timed out. Both ways of reacting to the block ended at the wrong stop. | [Field 17 logs](../benchmark/screen/pilot-run/vol_17) |

These examples were selected after scoring. [The full table](../benchmark/Paired%20outcomes.csv) includes unsuccessful runs and all unchanged outcomes. The controller does not receive the reference coordinates or true offsets.

## Replay the numbers

Run `python -I -B check.py` from the repository root with Python 3.12 to verify the evidence manifest, recompute trajectory statistics and test the comparisons in a temporary directory. The [notebook](../Paired_starts.ipynb) reads the archived logs from the repository root and needs only a Python kernel. To rebuild the figure with NumPy and Matplotlib, run `python docs/figure.py`.

| Study | Sampling and budget | What the check establishes |
|---|---|---|
| [Main pilot](../benchmark/screen/Pilot.md) | 64 starts per field, eight fields, four policies, two motion settings. Up to 50 acquisitions. | 4,096 recorded episodes with matched starts and identical actor outcomes in the default margin. |
| [Wider search](../benchmark/screen/sensitivity-results.json) | Same 512 starts under each setting. | 1,024 further episodes for the later classical comparator. |
| [Range study](../benchmark/evidence/sem/README.md) | Nested hard limits with a 25-image cap. | 21,952 recorded episodes for the earlier question. |

The pilot [configuration](../benchmark/screen/Pilot.json) uses seed 325. For fresh inference from the recorded volumes use the [full environment and source instructions](../benchmark/README.md). Keep generated outputs separate. The original weights and upstream MIT notices accompany the corresponding scripts. The source volumes are available from [Zenodo](https://doi.org/10.5281/zenodo.25042491).

## When would a wrong stop matter more?

The unmodified actor produced 134 timeouts and 28 wrong stops under a hard limit. Immediate reversal produced 45 timeouts and 33 wrong stops. If a timeout costs one unit, a wrong stop costs w units, and a correct stop costs zero, immediate reversal saves 89 − 5w units over the unmodified actor. The two tie at w = 17.8. The calculation ignores acquisition costs. We do not know a real operator's cost ratio. This sensitivity calculation was added after the pilot.
