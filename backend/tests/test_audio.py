import io
import numpy as np
import pytest
import soundfile as sf
from app.services.audio import AudioInputError, prepare_audio

def wav(data, sr):
    f = io.BytesIO()
    sf.write(f, data, sr, format='WAV')
    return f.getvalue()

def test_preprocess_shape_and_silence_padding():
    sig = np.zeros((16000,), dtype=np.float32)
    processed, duration = prepare_audio(wav(sig, 16000), 4)
    assert processed.shape == (128000,)
    assert duration == pytest.approx(1.0)
    assert np.max(np.abs(processed)) == 0

def test_reject_unsupported_bytes():
    with pytest.raises(AudioInputError):
        prepare_audio(b'hello world', 5)
