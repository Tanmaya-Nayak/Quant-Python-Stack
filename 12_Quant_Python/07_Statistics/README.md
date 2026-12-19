# 07_Statistics — Statistical Rigor for Quant Finance

**Prerequisite:** MIT 6.431 + Green Book + `02_Quant_ML/` (CV, validation)

---

## 🎯 Topics & Practice Targets

| Topic | Practice Target | Resources |
|-------|-----------------|-----------|
| **Hypothesis Testing** | t-test, KS, chi2, Mann-Whitney, permutation tests | *ISL* Ch 3; *ESL* Ch 2 |
| **Power Analysis** | Sample size, effect size, Type I/II error, power curves | *Statistical Power Analysis* (Cohen) |
| **Bootstrap** | Percentile, BCa, bootstrap CI for Sharpe, max DD | *Bootstrap Methods* (Efron/Tibshirani) |
| **Bayesian Updating** | Conjugate priors, MCMC (PyMC), posterior predictive | *Bayesian Data Analysis* (Gelman) Ch 1–5 |
| **Multiple Testing** | Bonferroni, BH-FDR, hierarchical testing | *Multiple Testing* (Benjamini/Hochberg) |
| **Model Validation** | Deflated Sharpe, PSR, combinatorial Purged CV | López de Prado Ch 4, 8, 14 |
| **Time Series Tests** | ADF, KPSS, Ljung-Box, Engle-Granger, Johansen | Statsmodels `tsa.stattools` |

---

## 🛠️ Practice Projects

| Project | Description | Success Criteria |
|---------|-------------|------------------|
| **Sharpe CI** | Bootstrap CI for Sharpe (percentile, BCa) | CI coverage 95% on simulated data |
| **Deflated Sharpe** | Implement `deflated_sharpe()` with multiple testing correction | Matches López de Prado Ch 14 |
| **Bootstrap Max DD** | Bootstrap CI for max drawdown | CI coverage 95% |
| **Bayesian Alpha** | PyMC model for alpha posterior, credible intervals | Convergence R-hat < 1.01 |
| **PSR Calculator** | Probabilistic Sharpe Ratio with multiple testing | Matches López de Prado Ch 8 |

---

## 📚 Resources

| Resource | Type | Chapters |
|----------|------|----------|
| *Statistical Inference* (Casella/Berger) | Book | Ch 8–10 |
| *Bootstrap Methods* (Efron/Tibshirani) | Book | Ch 1–6, 10–14 |
| *Bayesian Data Analysis* (Gelman) | Book | Ch 1–5, 11–12 |
| *Advances in Financial ML* (López de Prado) | Book | Ch 4, 8, 14 |
| *Statistical Power Analysis* (Cohen) | Book | Ch 1–4 |
| Statsmodels docs | Docs | `statsmodels.stats`, `tsa.stattools` |

---

## 🛠️ Libraries

```bash
uv add scipy statsmodels pymc arviz
```

---

## 🎯 Gate

- [ ] Bootstrap CI coverage 95% on 1000 simulations
- [ ] Deflated Sharpe implementation matches López de Prado examples
- [ ] PyMC model converges (R-hat < 1.01) on synthetic alpha data
- [ ] All tests pass with `pytest + hypothesis`
