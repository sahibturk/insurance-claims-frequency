# Insurance claims | Testing geographic transfer

**Which district breaks the pooled assumption?** District 4 recorded 326 claims against 261.48 expected. Even after excluding cells below ten holders, the ratio of observed to expected stayed near 1.25.

![Results](results.svg)

[Public MASS Insurance data](https://vincentarelbundock.github.io/Rdatasets/doc/MASS/Insurance.html) · 64 aggregate cells. Each district is held out once. Fit a regularized Poisson regression on claims per holder with holder counts as sample weights. Use car group and age band as categorical inputs. Compare expected counts with the pooled training frequency multiplied by held-out exposure.

**Model review.** The adjusted model lowered mean count deviance in each fold, yet understated the fourth district total. Inspect missing geographic factors and [small-cell sensitivity](sensitivity.csv) before any further evaluation. Aggregate historical counts cannot estimate loss severity or justify pricing decisions.

## Reproduce

Use Python 3.12 in a clean virtual environment. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python report.py
```

The first run downloads a public CSV from Rdatasets and verifies SHA-256. Only aggregates are committed. [Full results](scores.csv) and the chart are regenerated on each run. Run on a clean checkout to preserve previous results.
