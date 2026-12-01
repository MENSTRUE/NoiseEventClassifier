# Day 48 — Local full-stack inference guide

The FastAPI server loads the **exact** V4 PANNs CNN14 pretrained checkpoint (`models/day48_v4/Cnn14_mAP=0.431.pth`) and two saved MLP heads. The SHA256 for all models and label order must match `reports/day48_v4/model_registry.json`. Head files alone are insufficient: the 327 MB AudioSet pretrained CNN14 backbone is essential and is not included in the 9 MB Kaggle head ZIP. The original model was trained using 32 kHz mono, 4-second UrbanSound8K or 5-second ESC-50 waveforms, then 2048-d embeddings.

Use `scripts/install_fullstack.ps1` to install source into the fixed repository layout without overwriting user files silently. Python 3.11 and Node 20+ are recommended. From the project root on Windows:

```powershell
py -3.11 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
cd backend
& .\.venv\Scripts\python.exe -m pytest -q
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a second terminal: `cd frontend; npm install; npm run build; npm run dev`. Open `http://127.0.0.1:5173` and verify `/api/ready` returns HTTP 200. HTTP 503 is an honest missing-model error, not successful inference. These static code checks and unit tests are not a substitute for true endpoint testing with the user's real checkpoint.

No raw training data is copied. Original UrbanSound8K and ESC-50 license constraints still apply. Prediction scores are uncalibrated. No safety-critical use, production deployment, authentication, or external validation is asserted.
