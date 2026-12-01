from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[3]
MODELS_ROOT = PROJECT_ROOT / 'models' / 'day48_v4'
REGISTRY = PROJECT_ROOT / 'reports' / 'day48_v4' / 'model_registry.json'
PRETRAINED_DEFAULT = PROJECT_ROOT / 'models' / 'day48_v4' / 'Cnn14_mAP=0.431.pth'
PRETRAINED_PATH = Path(os.environ.get('NOISEEVENT_PANNS_CHECKPOINT', str(PRETRAINED_DEFAULT))).expanduser()
UPLOAD_LIMIT_BYTES = 20 * 1024 * 1024
MAX_AUDIO_SECONDS = 30
SAMPLE_RATE = 32000
DEVICE = os.environ.get('NOISEEVENT_DEVICE', 'cpu')
ALLOWED_ORIGINS = [x.strip() for x in os.environ.get('NOISEEVENT_CORS_ORIGINS', 'http://localhost:5173,http://127.0.0.1:5173').split(',') if x.strip()]
