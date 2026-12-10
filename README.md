# Calculations for a Letter to the Editor on the AURA trial

Code accompanying the Letter to the Editor *Testing a Referral Rule, Not Only a Model, in the AURA Trial* (I-Han Cheng and James Cheng-Chung Wei), submitted to *NEJM AI* in response to Barnado et al., *Randomized Evaluation of an Autoimmune Disease Risk Model*, NEJM AI 2026, [doi:10.1056/AIoa2600112](https://doi.org/10.1056/AIoa2600112).

`aura_calculations.py` reproduces every number in Table 1 of the letter from the published figures:

* **Panel A.** From the control-group sensitivity (0.63), specificity (0.75) and positive predictive value (0.09) at the 20% risk threshold, the 6-month diagnosis rate in the population is back-calculated by Bayes' theorem (3.8%), and the enrichment of model-based selection over random allocation is PPV / prevalence (2.4-fold).
* **Panel B.** Patients seen by rheumatology per diagnosis within 6 months, 302/70 = 4.3 (intervention) and 173/28 = 6.2 (control).

## Run

```
python aura_calculations.py
```

No dependencies beyond Python 3.

## Archive

Zenodo DOI: [10.5281/zenodo.25043497](https://doi.org/10.5281/zenodo.25043497)

## Licence

MIT. Please cite the letter and the original trial.
