import io
import math
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly
from fastapi import HTTPException
from app.core.settings import SAMPLE_RATE, MAX_AUDIO_SECONDS

class AudioInputError(ValueError):
    pass

def prepare_audio(payload: bytes, seconds: int) -> tuple[np.ndarray, float]:
    """Replicate Kaggle V4 mono/soundfile, resample_poly, leading crop and zero-padding."""
    try:
        with sf.SoundFile(io.BytesIO(payload)) as handle:
            src_sr = int(handle.samplerate)
            frames = int(handle.frames)
            channels = int(handle.channels)
            if not 1000 <= src_sr <= 192000 or not 1 <= channels <= 8:
                raise AudioInputError('Unsupported sample rate or channel count')
            duration = frames / src_sr
            if not 0 < duration <= MAX_AUDIO_SECONDS:
                raise AudioInputError(f'Audio duration must be between 0 and {MAX_AUDIO_SECONDS} seconds')
            # Read only maximum allowed samples; no unbounded decode.
            data = handle.read(frames=frames, dtype='float32', always_2d=True)
    except (RuntimeError, sf.LibsndfileError, ValueError) as exc:
        if isinstance(exc, AudioInputError):
            raise
        raise AudioInputError('Unreadable audio. Please use a valid WAV or FLAC file.') from exc
    x = data.mean(axis=1)
    if not x.size or not np.isfinite(x).all():
        raise AudioInputError('Audio is empty or contains nonfinite samples')
    if src_sr != SAMPLE_RATE:
        gcd = math.gcd(src_sr, SAMPLE_RATE)
        x = resample_poly(x, SAMPLE_RATE // gcd, src_sr // gcd).astype(np.float32)
    needed = int(seconds * SAMPLE_RATE)
    x = np.pad(x[:needed], (0, max(0, needed - len(x)))).astype(np.float32)
    if x.shape != (needed,):
        raise AudioInputError('Unexpected waveform shape')
    return x, duration
