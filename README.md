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

## 🔄 EXACT TRANSITION GUIDE — WHEN TO SWITCH

### 🛑 STOP CAMPUSX HERE

**Last CampusX Video:** Episode 60 — "Decorators & Namespace" (or whatever the last video in your CampusX playlist is)

**Verification Checklist Before Switching:**
- [ ] Can write a class with `__init__`, `__repr__`, `@property`, `@classmethod`, `@staticmethod`
- [ ] Can write a decorator with arguments: `@decorator(arg)` 
- [ ] Can explain: closure, LEGB rule, MRO, `__slots__`
- [ ] Completed all `Basics/Tasks/` and `Basics/Tracker/`
- [ ] Can write `with open()` context manager, `try/except/else/finally`

**✅ If ALL checked → SWITCH IMMEDIATELY. Do not watch more CampusX.**

---

### 🎯 NEXT 3 VIDEOS (Watch in Order, Code Along)

| Order | Channel | Video Title | Folder to Code In | Time |
|-------|---------|-------------|-------------------|------|
| **1** | **ArjanCodes** | "Python Type Hints - The Basics" (or "Type Hints Tutorial") | `11_Advanced_Python/01_Typing/` | 30 min |
| **2** | **ArjanCodes** | "Python Protocols & Generics" (or "Advanced Type Hints") | `11_Advanced_Python/01_Typing/` | 30 min |
| **3** | **Corey Schafer** | "Python Type Checking with mypy" | `11_Advanced_Python/01_Typing/` | 20 min |

**After each video:** Write code in `11_Advanced_Python/01_Typing/` → run `mypy --strict` → fix errors → commit.

---

### 📋 EXACT STEP-BY-STEP SEQUENCE (Day-by-Day)

#### **DAY 1–2: Typing Foundation** → `11_Advanced_Python/01_Typing/`

| Step | Action | Command |
|------|--------|---------|
| 1 | Watch ArjanCodes "Type Hints Basics" | — |
| 2 | Code: `basic_types.py` with `list[int]`, `dict[str, int]`, `def f(x: int) -> str` | `python3 basic_types.py` |
| 3 | Watch ArjanCodes "Protocols & Generics" | — |
| 4 | Code: `protocols.py` with `Protocol`, `Generic[T]`, `TypeVar` | `python3 protocols.py` |
| 4 | Watch Corey Schafer "mypy" | — |
| 5 | Run: `uv add --dev mypy` → `mypy --strict .` | Fix all errors |
| 6 | Commit: `git add . && git commit -m "Typing: Protocol, Generic, mypy strict"` | |

**✅ Gate: `mypy --strict` passes with zero errors → Move to Async**

---

#### **DAY 3–4: Async** → `11_Advanced_Python/02_Async/`

| Step | Action | Resource |
|------|--------|----------|
| 1 | Watch Corey Schafer "asyncio" (full video) | YouTube |
| 2 | Code: `async_basics.py` — `async def`, `await`, `asyncio.gather` | `python3 async_basics.py` |
| 3 | Code: `aiohttp_demo.py` — `aiohttp.ClientSession` | `uv add aiohttp` |
| 4 | Code: `asyncpg_demo.py` — `asyncpg.connect`, `fetch` | `uv add asyncpg` |
| 5 | Code: `taskgroup_demo.py` — `TaskGroup`, `Semaphore`, timeout | Python 3.11+ |
| 6 | Commit: `git add . && git commit -m "Async: asyncio, aiohttp, asyncpg, TaskGroup"` | |

**✅ Gate: Can write async DB fetch with semaphore → Move to Testing**

---

#### **DAY 5–6: Testing** → `11_Advanced_Python/03_Testing/`

| Step | Action | Resource |
|------|--------|----------|
| 1 | Watch mCoding "pytest" (first 2 videos) | YouTube |
| 2 | Code: `test_basic.py` — fixtures, parametrize, `tmp_path` | `pytest -v` |
| 3 | Watch mCoding "hypothesis" | YouTube |
| 4 | Code: `test_hypothesis.py` — `@given(st.integers())`, `@given(st.lists(st.integers()))` | `uv add hypothesis` |
| 5 | Code: `test_mutation.py` — run `mutmut run` | `uv add mutmut` |
| 6 | Configure `pyproject.toml`: `[tool.pytest.ini_options]`, `[tool.hypothesis]` | |
| 6 | Commit: `git add . && git commit -m "Testing: pytest, hypothesis, mutmut"` | |

**✅ Gate: `pytest -v` passes, `hypothesis` finds edge case → Move to Packaging**

---

#### **DAY 7: Packaging** → `11_Advanced_Python/04_Packaging/`

| Step | Action | Command |
|------|--------|---------|
| 1 | Watch Corey Schafer "Python Packaging" / `uv` docs | YouTube / docs.astral.sh |
| 2 | `uv init quantlens` in `11_Advanced_Python/04_Packaging/` | `uv init quantlens` |
| 3 | Edit `pyproject.toml`: `[tool.mypy] strict = true`, `[project]` metadata | Edit file |
| 4 | `uv add --dev mypy pytest hypothesis ruff` | `uv add ...` |
| 4 | `uv build` → `uv publish --dry-run` | |
| 5 | `uv pip install -e .` → import in Python | `uv pip install -e .` |
| 6 | Commit: `git add . && git commit -m "Packaging: quantlens package, mypy strict, uv"` | |

**✅ Gate: `uv build` succeeds, `uv pip install -e .` works → Move to Performance**

---

#### **DAY 8: Performance** → `11_Advanced_Python/05_Performance/`

| Step | Action | Command |
|------|--------|---------|
| 1 | Read Numba "5-minute guide" | numba.readthedocs.io |
| 2 | Code: `numba_demo.py` — `@jit(nopython=True)`, `@guvectorize` | `uv add numba` |
| 2 | Read Polars "Expressions" + "Lazy" sections | docs.pola.rs |
| 3 | Code: `polars_demo.py` — lazy API, expressions, streaming | `uv add polars` |
| 3 | Profile: `py-spy record -o profile.svg -- python script.py` | `uv add py-spy` |
| 4 | Commit: `git add . && git commit -m "Performance: numba, polars, py-spy"` | |

**✅ Gate: `numba` speeds up loop 10×, Polars lazy query runs → PHASE 2 DONE**

---

### 🚀 PHASE 2 DONE CHECKLIST

- [ ] `mypy --strict` passes on entire `quantlens` package
- [ ] `pytest -v` + `hypothesis` passes
- [ ] `uv build` succeeds, package installs via `uv pip install -e .`
- [ ] `numba` kernel 10× faster than pure Python
- [ ] Polars lazy query executes without materializing
- [ ] `py-spy` generates flame graph

**🎉 THEN → START PHASE 3: `12_Quant_Python/01_Polars_NumPy/`**

---

### 📚 EXACT DOCS TO READ (In Order)

| Phase | Doc | URL | When |
|-------|-----|-----|------|
| Typing | `typing` module docs | `docs.python.org/3/library/typing.html` | Day 1–2 |
| Typing | `mypy` docs | `mypy.readthedocs.io` | Day 1–2 |
| Async | `asyncio` docs | `docs.python.org/3/library/asyncio.html` | Day 3 |
| Async | `aiohttp` docs | `docs.aiohttp.org` | Day 3 |
| Testing | `pytest` docs | `docs.pytest.org` | Day 5 |
| Testing | `hypothesis` docs | `hypothesis.readthedocs.io` | Day 5 |
| Packaging | `uv` docs | `docs.astral.sh/uv` | Day 7 |
| Packaging | `pyproject.toml` spec | `packaging.python.org` | Day 7 |
| Performance | Numba guide | `numba.readthedocs.io/en/stable/user/5minguide.html` | Day 8 |
| Performance | Polars User Guide | `docs.pola.rs/user-guide/` | Day 8 |

---

## 🛑 DO NOT PROCEED UNTIL GATE PASSES

Each phase has a **gate**. If gate fails → stay on that day. Do not rush.

```
Phase 1 (CampusX) → Gate: All basics done
    ↓
Phase 2 Day 1–2 (Typing) → Gate: mypy --strict passes
    ↓
Phase 2 Day 3–4 (Async) → Gate: Async DB fetch works
    ↓
Phase 2 Day 5–6 (Testing) → Gate: hypothesis finds bug
    ↓
Phase 2 Day 7 (Packaging) → Gate: uv build + install works
    ↓
Phase 2 Day 8 (Performance) → Gate: numba 10×, Polars lazy
    ↓
🎉 PHASE 2 DONE → START PHASE 3: 12_Quant_Python/
```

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

## 📺 PLAYLIST SUMMARY — EXACT ORDER WITH LINKS

### Phase 1: CampusX (Episodes 1–60)
**Playlist:** [CampusX Python Playlist](https://www.youtube.com/playlist?list=PLKnIA16_Rmvbr7zK9J9dF3U6q6YzK4j4A)  
**Watch Episodes:** 1 → 60 (in order)  
**Stop After:** Episode 60 (Decorators & Namespace)

| Episode Range | Folder | Topics |
|---------------|--------|--------|
| 1–8 | `01_Strings` | Strings, I/O, variables, data types |
| 9–15 | `02_Lists` | Lists, comprehensions, slicing |
| 16 | `02b_Tuples` / `Tuples` | Tuples, unpacking |
| 17–18 | `03_Operators` | Arithmetic, comparison, logical, bitwise |
| 19–20 | `04_Control_Flow` | if/elif/else, match-case |
| 21–24 | `04b_Loops` | for/while, break/continue, comprehensions |
| 25–28 | `05_Dictionary` | Dict methods, merging, defaultdict |
| 29–31 | `06_Exceptions` | try/except, custom exceptions, context managers |
| 32 | `06b_Sets` | Set operations, frozenset |
| 33–35 | `07_File_IO` | CSV, JSON, pathlib, context managers |
| 36–42 | `08_Functions` | args/kwargs, closures, lambda, recursion, type hints |
| 43–55 | `09_OOP` | Classes, inheritance, dunder methods, properties |
| 56–60 | `10_Decorators_Namespace` | Decorators, functools, contextlib, scopes |

**✅ After Episode 60 → STOP. Take Transition Gate. Then Phase 2.**

---

### Phase 2: Advanced Python (Exact Video Order)

| Order | Channel | Exact Video Title / Search | Folder |
|-------|---------|----------------------------|--------|
| 1 | **ArjanCodes** | "Python Type Hints - The Basics" | `11_Advanced_Python/01_Typing/` |
| 2 | **ArjanCodes** | "Python Protocols & Generics" or "Advanced Type Hints" | `11_Advanced_Python/01_Typing/` |
| 3 | **Corey Schafer** | "Python Type Checking with mypy" | `11_Advanced_Python/01_Typing/` |
| 4 | **Corey Schafer** | "Async IO in Python" (full video) | `11_Advanced_Python/02_Async/` |
| 5 | **Corey Schafer** | "Python Asyncio Tutorial" (if separate) | `11_Advanced_Python/02_Async/` |
| 6 | **mCoding** | "Property Based Testing with Hypothesis" | `11_Advanced_Python/03_Testing/` |
| 7 | **mCoding** | "Python Testing with Pytest" (first 2 videos) | `11_Advanced_Python/03_Testing/` |
| 8 | **Corey Schafer** | "Python Packaging" / "uv" | `11_Advanced_Python/04_Packaging/` |
| 9 | **mCoding** | "Python Profiling with py-spy" / "Numba Tutorial" | `11_Advanced_Python/05_Performance/` |

**Search Tip:** If exact title not found, search channel + keyword (e.g., "ArjanCodes Protocol", "Corey Schafer mypy").

---

### Phase 3: Quant (Read + Watch)

| Order | Source | Exact Resource | Folder |
|-------|--------|----------------|--------|
| 1 | **Book** | *Advances in Financial ML* — **Read Ch 3, 4, 5, 10 only** | `12_Quant_Python/02_Quant_ML/` |
| 2 | **YouTube** | **QuantStart** → "Event-Driven Backtesting" (playlist) | `12_Quant_Python/03_Backtesting/` |
| 3 | **Docs** | **Polars User Guide** → Read: Lazy API, Expressions, Streaming | `12_Quant_Python/01_Polars_NumPy/` |
| 4 | **Docs** | **nanobind** → "Binding a class", "NumPy arrays", "Opaque types" | `12_Quant_Python/04_Cpp_Bindings/` |
| 5 | **Docs** | **MLflow** → Tracking, Models, Registry | `12_Quant_Python/05_MLOps/` |

---

### Phase 4: ML Engineering (Watch + Read)

| Order | Source | Exact Resource | Folder |
|-------|--------|----------------|--------|
| 1 | **Docs** | MLflow → Tracking, Models, Registry | `13_ML_Engineering/01_MLOps/` |
| 2 | **Docs** | FastAPI → Tutorial + ONNX Runtime Server | `13_ML_Engineering/02_Serving/` |
| 3 | **Docs** | Feast → Quickstart OR custom Redis+Parquet | `13_ML_Engineering/03_Feature_Store/` |
| 4 | **Video** | PyTorch → "Distributed Data Parallel Tutorial" | `13_ML_Engineering/04_Distributed/` |
| 5 | **Docs** | ONNX Runtime → Optimization, Quantization | `13_ML_Engineering/05_Production/` |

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