# Learn Python — Quant Finance + ML Engineering + Data Science Fallback

> **Goal:** Master Python from CampusX basics → Quant Finance level → ML Engineering fallback → Data Science fallback.
> **Strategy:** Quant is Plan A. ML Engineering is Plan B (high transfer). Data Science is Plan C.

---

## 🗺️ ROADMAP OVERVIEW

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         LEARNING PATH (16–20 Weeks)                         │
├──────────────────┬──────────────────┬──────────────────┬──────────────────┤
│  PHASE 1         │  PHASE 2         │  PHASE 3         │  PHASE 4         │
│  BASICS          │  ADVANCED        │  QUANT PYTHON    │  SPECIALIZATION  │
│  (CampusX)       │  PYTHON          │  STACK           │  (Pick 2)        │
│  Weeks 1–4       │  Weeks 5–8       │  Weeks 9–12      │  Weeks 13–16     │
├──────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ 00_Basics/       │ 11_Advanced_/    │ 12_Quant_/       │ 12_Quant/        │
│ CampusX Complete │ 01_Typing        │ 01_Polars_NumPy  │ 03_Backtesting   │
│                  │ 02_Async         │ 02_Quant_ML      │ 04_Cpp_Bindings  │
│                  │ 03_Testing       │ 03_Backtesting   │ 05_MLOps         │
│                  │ 04_Packaging     │ 04_Cpp_Bindings  │ 13_ML_Eng/       │
│                  │ 05_Performance   │ 05_MLOps         │ 01_MLOps         │
│                  │                  │                  │ 02_Serving       │
│                  │                  │                  │ 03_Feature_Store │
│                  │                  │                  │ 14_DataScience/  │
│                  │                  │                  │ (Fallback only)  │
└──────────────────┴──────────────────┴──────────────────┴──────────────────┘
```

---

## 🎯 PHASE 1: BASICS — CampusX Complete (Weeks 1–4)

**Folder:** `Basics/` (Episodes 1–60)

| Folder | CampusX Episodes | Topics | Status |
|--------|------------------|--------|--------|
| `01_Strings` | 1–8 | Strings, I/O, variables, data types | ✅ Done |
| `02_Lists` | 9–15 | Lists, comprehensions, slicing | ✅ Done |
| `02b_Tuples` | 16 | Tuples, immutability, unpacking | ✅ Done |
| `03_Operators` | 17–18 | Arithmetic, comparison, logical, bitwise | ✅ Done |
| `04_Control_Flow` | 19–20 | if/elif/else, match-case | ✅ Done |
| `04b_Loops` | 21–24 | for/while, break/continue, comprehensions | ✅ Done |
| `05_Dictionary` | 25–28 | Dict methods, merging, defaultdict | ✅ Done |
| `06_Exceptions` | 29–31 | try/except, custom exceptions, context managers | ✅ Done |
| `06b_Sets` | 32 | Set operations, frozenset | ✅ Done |
| `07_File_IO` | 33–35 | CSV, JSON, pathlib, context managers | ✅ Done |
| `08_Functions` | 36–42 | args/kwargs, closures, lambda, recursion, type hints | ✅ Done |
| `09_OOP` | 43–55 | Classes, inheritance, dunder methods, properties | ✅ Done |
| `10_Decorators_Namespace` | 56–60 | Decorators, functools, contextlib, scopes | ✅ Done |

**Extra Practice:**
- `Tasks/` — CampusX practice tasks (Task1–Task6)
- `Tracker/` — Daily learning tracker

---

## 🎓 PHASE 2: ADVANCED PYTHON — Core Mastery (Weeks 5–8)

**Folder:** `11_Advanced_Python/`

| Folder | Topics | Playlist / Docs | Deliverable |
|--------|--------|-----------------|-------------|
| `01_Typing` | `Protocol`, `Generic`, `TypeVar`, `overload`, `Literal`, `TypedDict`, `Annotated`, `NewType`, `mypy --strict`, `pyright` | **ArjanCodes** "Type Hints" (3 vids) + Corey Schafer "mypy" | Typed `quantlens` package |
| `02_Async` | `asyncio`, `aiohttp`, `asyncpg`, `TaskGroup`, `Semaphore`, backpressure, `uvloop` | Corey Schafer "asyncio" + `asyncio`/`aiohttp` docs | Async ITCH parser |
| `03_Testing` | `pytest`, `hypothesis` (property-based), `pytest-xdist`, `mutmut`, `coverage`, `ruff` | mCoding "pytest", "hypothesis", `hypothesis` docs | `quantlens` test suite |
| `04_Packaging` | `uv`, `pyproject.toml` (PEP 621), `build`, `twine`, `py.typed`, entry points | `uv` docs, Python Packaging Guide | `quantlens` on TestPyPI |
| `05_Performance` | `numba` (`@jit`, `guvectorize`), `polars` (lazy, expressions), `py-spy`, `scalene`, `memray` | Numba tutorial, Polars guide, `py-spy` | Benchmarked kernels |

**Playlist Order:**
1. **ArjanCodes** → "Python Type Hints" (3 videos)
2. **Corey Schafer** → "mypy", "asyncio", "pytest", "packaging"
3. **mCoding** → "hypothesis", "ruff", "py-spy", "uv"
4. **Official Docs** → `typing`, `asyncio`, `pytest`, `uv`, `numba`, `polars`

---

## 🏦 PHASE 3: QUANT PYTHON STACK (Weeks 9–12)

**Folder:** `12_Quant_Python/` — *Prerequisite: Phase 2 complete*

| Folder | Topics | Resources | Deliverable |
|--------|--------|-----------|-------------|
| `01_Polars_NumPy` | Polars lazy API, expressions, streaming; NumPy strides, broadcasting, `numba` kernels | Polars User Guide, NumPy docs, Numba tutorial | Feature kernels |
| `02_Quant_ML` | **PurgedKFold**, **Combinatorial Purged CV**, **Embargo**; Triple-barrier labeling, Meta-labeling, Kelly sizing; XGBoost/LightGBM native + SHAP; Statsmodels (GARCH, ARIMA, Kalman, HMM) | **López de Prado Ch 3,4,5,10** (READ FIRST), QuantStart, Statsmodels docs | `quantlens/ml/` — production quant ML |
| `03_Backtesting` | Vectorized backtest, event-driven, transaction costs, slippage, metrics (Sharpe, PSR, max DD), walk-forward | QuantStart "Event-Driven Backtesting", `vectorbt` reference | Backtest engine |
| `04_Cpp_Bindings` | `nanobind`/`pybind11` zero-copy NumPy, opaque types, GIL management, ONNX export → C++ inference | nanobind docs, ONNX Runtime C++ API | Python ↔ C++ bridge |
| `05_MLOps` | MLflow tracking/registry, drift (PSI/KS), retraining triggers, feature store (Feast/custom), model registry | MLflow docs, Evidently AI, Feast docs | Production ML platform |

**Quant ML Differentiators (vs Generic ML):**
| Generic ML | Quant ML |
|------------|----------|
| Random train/test split | **PurgedKFold, Embargo, Walk-Forward** |
| Accuracy/F1 | **Sharpe, PSR, Deflated Sharpe, PnL attribution** |
| `sklearn.pipeline` | **Custom Polars + numba feature pipelines** |
| `pickle` models | **ONNX → C++ inference** |
| Feature importance | **MDA, SFI, Orthogonal features** |

**Playlist / Docs Order:**
1. **López de Prado** → *Advances in Financial ML* Ch 3,4,5,10 **(READ FIRST)**
2. **QuantStart** → "Event-Driven Backtesting" series
3. **Polars User Guide** → Lazy API, Expressions, Streaming
4. **nanobind docs** → Binding, NumPy, Opaque types
4. **MLflow + Evidently AI** → Tracking, Drift, Monitoring

---

## 🏭 PHASE 4A: ML ENGINEERING — High Transfer (Weeks 13–16)

**Folder:** `13_ML_Engineering/` — *High Transfer: Quant ↔ ML Eng ↔ Backend*

| Folder | Topics | Resources |
|--------|--------|-----------|
| `01_MLOps` | MLflow (tracking, projects, models, registry), model versioning, CI/CD for ML, GitHub Actions matrix builds | MLflow docs, GitHub Actions docs |
| `02_Serving` | FastAPI + ONNX Runtime, batching, health checks, Prometheus metrics, latency optimization, Docker multi-stage | FastAPI docs, ONNX Runtime server |
| `03_Feature_Store` | Feast (offline/online), custom (Redis + Parquet), feature versioning, point-in-time correctness | Feast docs, Tecton blog |
| `04_Distributed` | DDP, FSDP, DeepSpeed basics, gradient accumulation, mixed precision, `torchrun`, `accelerate` | PyTorch DDP tutorial, DeepSpeed docs |
| `05_Production` | Model optimization (quantization, distillation, TensorRT), A/B testing, shadow deployment, canary, monitoring | TensorRT, ONNX Runtime optimization |

**High-Transfer Skills (Quant ↔ ML Eng):**
| Skill | Quant Use | ML Eng Use |
|-------|-----------|------------|
| ONNX export → C++ inference | Alpha model → execution engine | Model serving anywhere |
| Feature store (point-in-time) | Factor pipeline | Reusable features |
| Drift monitoring (PSI/KS) | Alpha decay detection | Data drift detection |
| Pipelines (Airflow/Prefect) | Research → prod | ML pipelines |

---

## 📊 PHASE 4B: DATA SCIENCE FALLBACK (Optional)

**Folder:** `14_Data_Science_Fallback/` — *Only if Quant/ML Eng paths close*

| Folder | Topics | Resources |
|--------|--------|-----------|
| `01_Pandas_Viz` | pandas, matplotlib, seaborn, plotly, EDA | *Python for Data Analysis* (McKinney) |
| `02_Classical_ML` | sklearn pipelines, CV, preprocessing, model selection | *ISL* + *ESL* + sklearn docs |
| `03_NLP_Basics` | spaCy, transformers basics, text classification | spaCy 101, HuggingFace course |
| `04_DL_Basics` | PyTorch basics, MLP, CNN intro, transfer learning | *PyTorch 60-min blitz*, *Deep Learning with PyTorch* |

---

## 📚 ESSENTIAL BOOKS (Reference, Not Cover-to-Cover)

| Book | Chapters | Why |
|------|----------|-----|
| **Advances in Financial ML** (López de Prado) | Ch 3,4,5,10 | Quant ML bible |
| **Python for Data Analysis** (McKinney) | Ch 1–14 | Pandas/NumPy reference |
| **Fluent Python** (Ramalho) | Ch 1, 13–14, 20–21 | Advanced Python internals |
| **Effective Python** (Slatkin) | Items 1–90 | Best practices |
| **ISL** (James et al.) | Ch 1–10 | ML theory |
| **ESL** (Hastie et al.) | Ch 2–5, 7, 10 | ML theory (deeper) |
| **Python Cookbook** (Beazley) | Recipes | Practical patterns |

---

## 📺 PLAYLIST SUMMARY — EXACT ORDER

| Phase | Channel / Source | Specific Playlist / Videos |
|-------|------------------|----------------------------|
| **Basics** | **CampusX** | Python Playlist (Complete: Basics → OOP → Decorators) |
| **Advanced** | **ArjanCodes** | "Python Type Hints" (3 videos) |
| **Advanced** | **Corey Schafer** | "mypy", "asyncio", "pytest", "packaging", "dataclasses" |
| **Advanced** | **mCoding** | "hypothesis", "ruff", "py-spy", "uv", "pytest" |
| **Quant** | **López de Prado** | *Advances in Financial ML* Ch 3,4,5,10 (READ) |
| **Quant** | **QuantStart** | "Event-Driven Backtesting" series (YouTube) |
| **Quant** | **Polars** | Official User Guide (read all) |
| **Quant** | **nanobind** | Official docs (Binding, NumPy, Opaque) |
| **ML Eng** | **MLflow** | Official docs (Tracking, Models, Registry) |
| **ML Eng** | **FastAPI** | Official docs + ONNX Runtime server |
| **ML Eng** | **Feast** | Official docs (or custom Redis+Parquet) |

---

## 🏗️ FOLDER STRUCTURE

```
Learn_Python/
├── Basics/                      # Phase 1: CampusX Complete (Episodes 1–60)
│   ├── 01_Strings/              # Episodes 1–8
│   ├── 02_Lists/                # Episodes 9–15
│   ├── 02b_Tuples/              # Episode 16
│   ├── 03_Operators/            # Episodes 17–18
│   ├── 04_Control_Flow/         # Episodes 19–20
│   ├── 04b_Loops/               # Episodes 21–24
│   ├── 05_Dictionary/           # Episodes 25–28
│   ├── 06_Exceptions/           # Episodes 29–31
│   ├── 06b_Sets/                # Episode 32
│   ├── 07_File_IO/              # Episodes 33–35
│   ├── 08_Functions/            # Episodes 36–42
│   ├── 09_OOP/                  # Episodes 43–55
│   ├── 10_Decorators_Namespace/ # Episodes 56–60
│   ├── Tasks/                   # CampusX practice tasks
│   ├── Tracker/                 # Daily learning tracker
│   ├── Tuples/                  # Episode 16
│   └── README.md                # Episode map + checklist
│
├── 11_Advanced_Python/          # Phase 2: Core Mastery
│   ├── 01_Typing/               # Protocol, Generic, mypy --strict
│   ├── 02_Async/                # asyncio, aiohttp, asyncpg
│   ├── 03_Testing/              # pytest, hypothesis, mutmut
│   ├── 04_Packaging/            # uv, pyproject.toml, build
│   ├── 05_Performance/          # numba, polars, profiling
│   └── README.md                # Playlist order + deliverables
│
├── 12_Quant_Python/             # Phase 3: Quant Stack
│   ├── 01_Polars_NumPy/         # Polars lazy, NumPy, numba
│   ├── 02_Quant_ML/             # Purged CV, Triple-barrier, XGBoost, Statsmodels
│   ├── 03_Backtesting/          # Event-driven, costs, metrics
│   ├── 04_Cpp_Bindings/         # nanobind, ONNX, C++ bridge
│   ├── 05_MLOps/                # MLflow, drift, feature store
│   └── README.md                # Quant ML differentiators + docs order
│
├── 13_ML_Engineering/           # Phase 4A: High-Transfer ML Eng
│   ├── 01_MLOps/                # MLflow, CI/CD, versioning
│   ├── 02_Serving/              # FastAPI + ONNX Runtime
│   ├── 03_Feature_Store/        # Feast / custom Redis+Parquet
│   ├── 04_Distributed/          # DDP, FSDP, DeepSpeed
│   ├── 05_Production/           # TensorRT, A/B, shadow, monitoring
│   └── README.md                # High-transfer skills map
│
├── 14_Data_Science_Fallback/    # Phase 4C: Fallback Only
│   ├── 01_Pandas_Viz/           # pandas, matplotlib, seaborn
│   ├── 02_Classical_ML/         # sklearn pipelines, CV
│   ├── 03_NLP_Basics/           # spaCy, transformers basics
│   └── 04_DL_Basics/            # PyTorch, MLP, CNN intro
│
└── README.md                    # This file — master roadmap
```

---

## ✅ WEEKLY EXECUTION TEMPLATE

```
Mon/Wed/Fri:  Learn (video + code along)     → 2 hrs
Tue/Thu/Sat:  Practice (re-implement from memory) → 1.5 hrs
Sun:          Review (Anki, benchmarks, plan) → 2 hrs
```

**Daily:**
- 1 hr: Current phase content
- 30 min: Build `quantlens` component
- 15 min: Anki review

---

## 🎯 MILESTONES

```
PHASE 1 DONE: [ ] CampusX complete, all Basics/ folders have practice code
PHASE 2 DONE: [ ] quantlens package: mypy --strict, pytest+hypothesis, uv-installable
PHASE 3 DONE: [ ] quantlens/ml/ with PurgedCV, Triple-barrier, XGBoost, ONNX export
PHASE 4 DONE: [ ] ML Eng components: MLflow, FastAPI+ONNX, Feature Store, CI/CD
```

---

## 🚀 START NOW

```bash
cd ~/Learn_Coding/Learn_Python/Basics
cat README.md          # Review CampusX episode map
# Continue CampusX from where you left off
# After CampusX done → cd ../11_Advanced_Python/01_Typing
# Watch ArjanCodes "Type Hints" → write typed code
```

**Your CampusX work in `Basics/Tasks/` and `Basics/Tracker/` is preserved. HackerRank folder removed.**