from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.predict import router
from app.core.settings import ALLOWED_ORIGINS

app = FastAPI(title='NoiseEvent Classifier', version='1.0.0', description='Day48 V4 research inference, not a safety service')
app.add_middleware(CORSMiddleware, allow_origins=ALLOWED_ORIGINS, allow_credentials=False,
                   allow_methods=['GET', 'POST'], allow_headers=['Content-Type'])
app.include_router(router)

@app.get('/api/health')
def health():
    return {'status': 'online', 'model_ready': 'check /api/ready'}
