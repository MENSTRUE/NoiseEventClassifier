# Backend â€” not implemented
No verified serving API exists in this repository. The exported V4 results are a **research artifact**, not a working inference service. Do not claim a live endpoint or production deployment.

A future backend should load a trusted, checksum-verified PANNs CNN14 checkpoint and the matching downstream classifier, validate uploaded audio, apply the same 32 kHz preprocessing, load correct task labels, return prediction plus model metadata, and test inference and error responses.

The `app/` and `tests/` directories are reserved for actual implementation; empty modules are intentionally not fabricated.
