import logging
from fastapi import APIRouter, File, HTTPException, UploadFile, Form
from app.core.settings import UPLOAD_LIMIT_BYTES
from app.schemas.prediction import PredictionResponse, ModelInfo
from app.services.audio import prepare_audio, AudioInputError
from app.services.predictor import predictor, ModelUnavailable

logger = logging.getLogger(__name__)
router = APIRouter(prefix='/api')

@router.get('/models', response_model=list[ModelInfo])
def models():
    try:
        return [predictor.metadata('urban'), predictor.metadata('esc50')]
    except ModelUnavailable as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

@router.get('/ready')
def ready():
    status = predictor.readiness()
    if not status['ready']:
        raise HTTPException(status_code=503, detail=status)
    return status

@router.post('/predict', response_model=PredictionResponse)
async def predict(dataset: str = Form(...), file: UploadFile = File(...)):
    if dataset not in ('urban', 'esc50'):
        raise HTTPException(422, detail='dataset must be urban or esc50')
    name = file.filename or 'uploaded-audio'
    if len(name) > 180 or any(c in name for c in ('/', '\\', '\x00')):
        raise HTTPException(422, detail='Invalid filename')
    if not name.lower().endswith(('.wav', '.flac')):
        raise HTTPException(415, detail='Only WAV and FLAC are supported')
    try:
        data = await file.read(UPLOAD_LIMIT_BYTES + 1)
    finally:
        await file.close()
    if len(data) > UPLOAD_LIMIT_BYTES:
        raise HTTPException(413, detail='Audio file exceeds 20 MiB')
    if not data:
        raise HTTPException(422, detail='Empty upload')
    try:
        waveform, duration = prepare_audio(data, 4 if dataset == 'urban' else 5)
        return predictor.predict(dataset, name, waveform, duration)
    except AudioInputError as exc:
        raise HTTPException(422, detail=str(exc)) from exc
    except ModelUnavailable as exc:
        logger.warning('Model unavailable: %s', str(exc))
        raise HTTPException(503, detail=str(exc)) from exc
