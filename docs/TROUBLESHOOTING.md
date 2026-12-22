# Failure catalog
- White loading or invalid memory access: disable mod, compare baseline, restore original texture references, rebuild minimal material-only package. The custom _shn reference was associated with failures, not proven causal.
- AI redraws full body or changes crop: reject candidate; require original silhouette and exact canvas.
- Global hue replacement damages eyes/chest: use semantic masks and independent validation.
- Inconsistent gold/red between forms: use one approved semantic palette with per-form mappings.
- Combat intermittently fails: compare identical encounters with mod enabled and disabled; do not claim causation without isolation.
- Normal appearance changes: check rare-only filenames and normal control.
