# 11_Advanced_Python — Core Mastery (Post-CampusX)

**Goal:** Production-grade Python — typing, async, testing, packaging, performance.

| Folder | Topics | Resources |
|--------|--------|-----------|
| `01_Typing` | `Protocol`, `Generic`, `TypeVar`, `overload`, `Literal`, `TypedDict`, `Annotated`, `NewType`, `mypy --strict`, `pyright` | ArjanCodes "Type Hints", Corey Schafer "mypy", `typing` docs |
| `02_Async` | `asyncio`, `async/await`, `aiohttp`, `asyncpg`, `TaskGroup`, `Semaphore`, backpressure, `uvloop` | Corey Schafer "asyncio", `asyncio` docs, `aiohttp` docs |
| `03_Testing` | `pytest`, `hypothesis` (property-based), `pytest-xdist`, `mutmut` (mutation), `coverage`, `ruff` | mCoding "pytest", "hypothesis", `hypothesis` docs |
| `04_Packaging` | `uv`, `pyproject.toml` (PEP 621), `build`, `twine`, `py.typed`, entry points, versioning | `uv` docs, Python Packaging Guide |
| `05_Performance` | `numba` (`@jit`, `guvectorize`), `polars` (lazy, expressions), profiling (`py-spy`, `scalene`, `memray`), `__slots__`, `__slots__` | Numba tutorial, Polars user guide, `py-spy` |

---

## 🎯 Deliverable: `quantlens` Package

```bash
uv init quantlens
uv add --dev mypy pytest hypothesis ruff
# Configure pyproject.toml: [tool.mypy] strict = true
# Write typed modules → mypy --strict passes → pytest + hypothesis passes
```

---

## Playlist Order

1. **ArjanCodes** → "Python Type Hints" (3 videos)
2. **Corey Schafer** → "mypy", "asyncio", "pytest", "packaging"
3. **mCoding** → "hypothesis", "ruff", "py-spy", "uv"
4. **Official Docs** → `typing`, `asyncio`, `pytest`, `uv`, `numba`, `polars`
