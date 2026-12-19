# 08_System_Design — Quant System Design Practice (Python)

**Prerequisite:** `03_Backtesting/`, `04_Cpp_Bindings/`, `05_MLOps/` complete

---

## 🎯 Goal

Master quant system design interviews — Python perspective (research → production).

**Format:** 45-min design discussion → 15-min deep dive.

---

## 🎯 Core Design Problems (Python Perspective)

| Problem | Python Focus | C++ Boundary |
|---------|--------------|--------------|
| **Research Platform** | Polars lazy pipelines, Jupyter → script, experiment tracking | C++ backtest engine via nanobind |
| **Model Pipeline** | Feature store → training → ONNX export → registry | C++ inference via nanobind |
| **Risk System** | Real-time Greeks streaming, pre-trade checks | C++ AAD Greeks via nanobind |
| **Execution Engine** | Smart order routing, TWAP/VWAP, venue models | C++ matching engine via nanobind |
| **Data Gateway** | Async ITCH/REST/WebSocket, gap detection | C++ ITCH parser via nanobind |

---

## 📋 Design Template (Python Focus)

```
1. Requirements (3 min)
   - Research vs Production separation
   - Latency budget: research (seconds) vs prod (microseconds)
   - Language boundary: Python research → C++ hot path

2. Architecture (5 min)
   - Python: research, feature engineering, model training, orchestration
   - C++: hot path (backtest, risk, execution, market data)
   - Boundary: nanobind, ONNX, shared memory

3. Data Flow (10 min)
   - Research: Polars lazy → features → Parquet → MLflow
   - Training: XGBoost → ONNX → Model Registry
   - Production: ONNX → C++ inference → nanobind → Python API

4. Python-Specific Concerns (10 min)
   - GIL: where it hurts, where it doesn't
   - Async: `asyncio` for I/O, `ThreadPoolExecutor` for CPU
   - Memory: Polars zero-copy, PyArrow, shared memory
   - Packaging: `uv`, `pyproject.toml`, `py.typed`, wheels

5. Monitoring & Operations (5 min)
   - Drift: PSI/KS on features, predictions
   - Latency: p50/p99 Python vs C++ boundary
   - Errors: structured logging, alerting
```

---

## 🎯 Practice Problems (Python Focus)

| Problem | Python Focus | Time |
|---------|--------------|------|
| **Research Platform** | Polars lazy → features → MLflow → ONNX | 45 min |
| **Model Pipeline** | Feature store → XGBoost → ONNX → Registry → C++ | 45 min |
| **Risk System** | Streaming Greeks → pre-trade checks → C++ AAD | 45 min |
| **Execution Engine** | SOR logic → venue models → C++ matching | 45 min |
| **Data Gateway** | Async ITCH/REST → gap detection → C++ parser | 45 min |

---

## 📚 Resources

| Resource | Type | Focus |
|----------|------|-------|
| *Designing Data-Intensive Applications* (Kleppmann) | Book | Ch 1–6, 9 |
| *Python Architecture Patterns* (Percival) | Book | Ch 1–5 |
| *Python for Quant Finance* (Hilpisch) | Book | Ch 14–16 |
| *nanobind* docs | Docs | Binding, NumPy, Opaque |
| *ONNX Runtime* docs | Docs | Python API, C++ API |

---

## 🎯 Practice Method

1. **Solo (30 min):** Draw architecture, data flow, language boundaries
2. **Mock (45 min):** Peer interviews, focus on Python/C++ boundary
3. **Review (15 min):** Where does GIL hurt? Where does Python shine?
4. **Iterate:** Redo with different constraints (latency, scale, team size)

---

## 🎯 Gate

- [ ] Can articulate Python vs C++ boundary for all 5 systems
- [ ] Can explain GIL impact and mitigations for each
- [ ] Can design Polars → ONNX → C++ pipeline end-to-end
- [ ] Can discuss monitoring drift/latency at Python/C++ boundary

---

## 📚 After This → Interview Ready (Python Side)
