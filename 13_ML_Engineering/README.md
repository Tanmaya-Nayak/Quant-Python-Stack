# 13_ML_Engineering — Production ML (High Transfer: Quant ↔ ML Eng ↔ Backend)

**Prerequisite:** `11_Advanced_Python` + `12_Quant_Python/02_Quant_ML`

| Folder | Topics | Resources |
|--------|--------|-----------|
| `01_MLOps` | MLflow (tracking, projects, models, registry), model versioning, CI/CD for ML, GitHub Actions matrix builds | MLflow docs, GitHub Actions docs |
| `02_Serving` | FastAPI + ONNX Runtime, batching, health checks, Prometheus metrics, latency optimization, Docker multi-stage | FastAPI docs, ONNX Runtime server, `uvicorn`/`gunicorn` |
| `03_Feature_Store` | Feast (offline/online), custom (Redis + Parquet), feature versioning, point-in-time correctness, materialization | Feast docs, Tecton blog, Redis + Parquet custom |
| `04_Distributed` | DDP, FSDP, DeepSpeed basics, gradient accumulation, mixed precision, `torchrun`, `accelerate` | PyTorch DDP tutorial, DeepSpeed docs, `accelerate` |
| `05_Production` | Model optimization (quantization, distillation, TensorRT, ONNX Runtime), A/B testing, shadow deployment, canary, monitoring (drift, latency, errors) | TensorRT, ONNX Runtime optimization, `prometheus-client` |

---

## 🎯 High-Transfer Skills (Quant ↔ ML Eng)

| Skill | Quant Use | ML Eng Use |
|-------|-----------|------------|
| ONNX export → C++ inference | Alpha model → execution engine | Model serving anywhere |
| Feature store (point-in-time) | Factor pipeline | Reusable features |
| Drift monitoring (PSI/KS) | Alpha decay detection | Data drift detection |
| Pipelines (Airflow/Prefect) | Research → prod | ML pipelines |
| Profiling (`py-spy`, `scalene`) | Hot path optimization | Latency optimization |

---

## Playlist / Docs Order

1. **MLflow docs** → Tracking, Projects, Models, Registry
2. **FastAPI + ONNX Runtime** → `/predict` endpoint < 10ms p99
3. **Feast docs** OR custom Redis+Parquet feature store
3. **PyTorch DDP** → Distributed training basics
4. **Evidently AI** → Drift dashboards (PSI, KS, KS)
4. **TensorRT / ONNX Runtime optimization** → Quantization, FP16
5. **GitHub Actions** → Matrix builds, caching, artifact upload
