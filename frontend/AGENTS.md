# Frontend AGENTS — component-specific rules

Root [`AGENTS.md`](../AGENTS.md) prevails. This component guide supplements it and does not authorize changing the repository structure or experiment evidence.

- Keep `/api/models`, `/api/predict` contracts aligned with backend; do not mock classifier predictions in a working UI.
- Support loading/error/empty states and accessible upload controls; do not pretend metadata readiness means weights are loaded.
- Run `npm ci && npm run build` after changing source. Never modify training metrics to match UI; source them from real reports.
- Treat tracked node_modules/dist as existing repository hygiene debt; fixing them needs a separate approved change.
