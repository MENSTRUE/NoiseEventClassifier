# Backend AGENTS — component-specific rules

Root [`AGENTS.md`](../AGENTS.md) prevails. This component guide supplements it and does not authorize changing the repository structure or experiment evidence.

- Preserve API contracts in `app/schemas/prediction.py`, `app/api/routes/predict.py` and SHA verification in `app/services/predictor.py`.
- Never bypass `GET /api/ready` or use random pretrained weights. Check 32 kHz, 4/5 s audio and exact label order.
- For changes, run `python -m pytest backend/tests -q`, then real audio inference if weights are available, and document executed/untested scopes.
- Do not persist user audio, expose public server unauthenticated, or log personal uploads unnecessarily.
