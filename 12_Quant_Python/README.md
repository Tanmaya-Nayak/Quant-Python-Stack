# 12_Quant_Python — Quant Finance Python Stack

**Prerequisite:** `11_Advanced_Python` complete (`mypy --strict`, `pytest`, `uv`)

| Folder | Topics | Resources |
|--------|--------|-----------|
| `01_Polars_NumPy` | Polars lazy API, expressions, streaming; NumPy strides, broadcasting, ufuncs, `numba` kernels | Polars User Guide, NumPy docs, Numba tutorial |
| `02_Quant_ML` | PurgedKFold, Combinatorial Purged CV, Embargo; Triple-barrier labeling, Meta-labeling, Kelly sizing; XGBoost/LightGBM native + SHAP; Statsmodels (GARCH, ARIMA, Kalman, HMM) | López de Prado Ch 3,4,5,10; QuantStart; Statsmodels docs |
| `03_Backtesting` | Vectorized backtest, event-driven, transaction costs, slippage, metrics (Sharpe, PSR, max DD), walk-forward | QuantStart "Event-Driven Backtesting", `vectorbt` reference |
| `04_Cpp_Bindings` | `nanobind`/`pybind11` zero-copy NumPy, opaque types, GIL management, ONNX export → C++ inference | nanobind docs, ONNX Runtime C++ API |
| `05_MLOps` | MLflow tracking/registry, drift (PSI/KS), retraining triggers, feature store (Feast/custom), model registry | MLflow docs, Evidently AI, Feast docs |

---

## 🎯 Quant ML Differentiators (vs Generic ML)

| Generic ML | Quant ML |
|------------|----------|
| Random train/test split | **PurgedKFold, Embargo, Walk-Forward** |
| Accuracy/F1 | **Sharpe, PSR, Deflated Sharpe, PnL attribution** |
| `sklearn.pipeline` | **Custom Polars + numba feature pipelines** |
| `pickle` models | **ONNX → C++ inference** |
| Feature importance | **MDA, SFI, Orthogonal features** |

---

## Playlist / Docs Order

1. **López de Prado** → *Advances in Financial ML* Ch 3,4,5,10 (READ FIRST)
2. **QuantStart** → "Event-Driven Backtesting" series
3. **Polars User Guide** → Lazy API, Expressions, Streaming
4. **nanobind docs** → Binding, NumPy, Opaque types
5. **MLflow + Evidently AI** → Tracking, Drift, Monitoring
