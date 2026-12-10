"""Back-calculations for the Letter to the Editor on the AURA trial.

Reproduces every number in Table 1 of the letter from the figures
published by Barnado et al. (NEJM AI 2026, doi:10.1056/AIoa2600112).

Run:  python aura_calculations.py
"""

# Control-group performance of the model at the 20% risk threshold
# (Barnado et al., Supplementary Appendix, Table S5)
SENSITIVITY = 0.63
SPECIFICITY = 0.75
PPV = 0.09

# Rheumatology capacity used within 6 months (Barnado et al., Results)
SEEN_INTERVENTION, DIAGNOSED_INTERVENTION = 302, 70
SEEN_CONTROL, DIAGNOSED_CONTROL = 173, 28
FLAGGED_CONTROL, N_CONTROL = 262, 1006


def prevalence_from_se_sp_ppv(sens, spec, ppv):
    """Return the outcome rate p implied by sensitivity, specificity and PPV.

    Bayes' theorem: PPV = Se*p / (Se*p + (1-Sp)*(1-p)), solved for p.
    """
    return ppv * (1 - spec) / (sens * (1 - ppv) + ppv * (1 - spec))


def main():
    p = prevalence_from_se_sp_ppv(SENSITIVITY, SPECIFICITY, PPV)
    flagged = SENSITIVITY * p + (1 - SPECIFICITY) * (1 - p)
    enrichment = PPV / p

    print("Panel A. Model-based selection versus random allocation")
    print(f"  6-month diagnosis rate in population (p)   {p:.3f}")
    print(f"  Proportion flagged by model                {flagged:.3f}"
          f"   (trial: {FLAGGED_CONTROL}/{N_CONTROL} = "
          f"{FLAGGED_CONTROL / N_CONTROL:.3f})")
    print(f"  Diagnosis rate among flagged (PPV)         {PPV:.2f}")
    print(f"  Diagnosis rate if selected at random       {p:.3f}")
    print(f"  Share of diagnoses captured by model (Se)  {SENSITIVITY:.2f}")
    print(f"  Share captured by random selection         {flagged:.2f}")
    print(f"  Enrichment, model vs random (PPV / p)      {enrichment:.1f}")

    print("\nPanel B. Rheumatology capacity used within 6 months")
    print(f"  Intervention: {SEEN_INTERVENTION} seen / "
          f"{DIAGNOSED_INTERVENTION} diagnosed = "
          f"{SEEN_INTERVENTION / DIAGNOSED_INTERVENTION:.1f} seen per diagnosis")
    print(f"  Control:      {SEEN_CONTROL} seen / {DIAGNOSED_CONTROL} diagnosed = "
          f"{SEEN_CONTROL / DIAGNOSED_CONTROL:.1f} seen per diagnosis")


if __name__ == "__main__":
    main()
