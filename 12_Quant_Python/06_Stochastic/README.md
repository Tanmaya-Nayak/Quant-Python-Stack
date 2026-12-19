# 06_Stochastic — Stochastic Calculus in Python

**Prerequisite:** `01_Polars_NumPy/` (numba) + `02_Quant_ML/` (Statsmodels) + MIT 6.431 + Shreve Vol 1

---

## 🎯 Topics & Practice Targets

| Topic | Practice Target | Resources |
|-------|-----------------|-----------|
| **Brownian Motion** | Simulate BM paths, verify QV = t, scaling property | `numpy.random`, Shreve Vol 1 Ch 3 |
| **Euler-Maruyama / Milstein** | Strong/weak convergence, vectorized with numba | Kloeden/Platen; Glasserman Ch 6 |
| **GBM Simulation** | Exact simulation, Monte Carlo paths, antithetic/control variates | Glasserman Ch 3–4 |
| **Heston Model** | Characteristic function (Heston), COS method, MC with control variates | Gatheral Ch 2; Heston 1993 |
| **Adept (via C++ bindings)** | AAD Greeks via C++ `nanobind` bridge | `04_Cpp_Bindings/`, Adept docs |
| **Greeks** | Delta, Gamma, Vega, Theta, Rho via AAD vs bump/reval | `04_Cpp_Bindings/` + `08_Stochastic_Calculus/` (C++) |

---

## 🛠️ Practice Projects

| Project | Description | Success Criteria |
|---------|-------------|------------------|
| **BM Simulator** | Vectorized BM paths, verify QV = t | QV error < 1% |
| **Euler-Maruyama / Milstein** | Vectorized with numba, strong/weak convergence | Strong order 0.5, weak 1.0 |
| **Heston MC + COS** | Price European options, compare COS vs MC | Price error < 1bp |
| **C++ Bridge** | Call C++ Adept AAD from Python via nanobind | 100× faster than Python bump/reval |

---

## 📚 Resources

| Resource | Type | Focus |
|----------|------|-------|
| *Monte Carlo Methods in Financial Engineering* (Glasserman) | Book | Ch 3–6 |
| *The Volatility Surface* (Gatheral) | Book | Ch 1–3, 6 |
| *Python for Quant Finance* (Yves Hilpisch) | Book | Ch 10–12 |
| Statsmodels docs | Docs | `tsa`, `garch` |
| `numba` docs | Docs | `@jit`, `guvectorize` |

---

## 🔗 Integration with C++

```
C++ (08_Stochastic_Calculus/)          Python (06_Stochastic/)
├── Adept AAD Greeks                     ├── nanobind bridge
├── Euler-Maruyama / Milstein            ├── Vectorized numba paths
├── Heston COS method                    ├── Heston MC + COS comparison
└── Greeks verification                  └── Verification & plotting
```

**Build:** CMake → `nanobind` → Python import → benchmark

---

## 🎯 Gate

- [ ] numba Euler-Maruyama 10× faster than pure Python
- [ ] Heston COS vs MC price match < 1bp
- [ ] C++ AAD Greeks via nanobind 100× faster than Python bump/reval
- [ ] All tests pass with `pytest + hypothesis`
