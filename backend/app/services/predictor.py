from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import hashlib
import json
import threading

import numpy as np
import torch
from app.core import settings
from app.inference.head import Head

class ModelUnavailable(RuntimeError):
    pass

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

@dataclass
class LoadedHead:
    model: Head
    labels: list[str]
    duration: int
    metric: dict

class Predictor:
    def __init__(self):
        self._lock = threading.Lock()
        self._backbone = None
        self._heads: dict[str, LoadedHead] = {}
        self._registry = None
        self._hash = ''
        self._status_error = None

    def registry(self) -> dict:
        if self._registry is None:
            if not settings.REGISTRY.is_file():
                raise ModelUnavailable(f'Missing model registry: {settings.REGISTRY}')
            try:
                raw = json.loads(settings.REGISTRY.read_text(encoding='utf-8'))
            except (ValueError, OSError) as exc:
                raise ModelUnavailable('Invalid model registry JSON') from exc
            if raw.get('sample_rate') != 32000 or raw.get('model') != 'PANNs CNN14 frozen embedding + supervised heads':
                raise ModelUnavailable('Unexpected model registry or preprocessing contract')
            if not isinstance(raw.get('datasets'), dict):
                raise ModelUnavailable('Model registry missing datasets')
            self._registry = raw
        return self._registry

    def metadata(self, dataset: str) -> dict:
        if dataset not in ('urban', 'esc50'):
            raise ValueError('Unsupported dataset')
        rec = self.registry()
        d = rec['datasets'].get(dataset)
        if not isinstance(d, dict):
            raise ModelUnavailable(f'Missing {dataset} record in model registry')
        labels = d.get('label_order')
        n = 10 if dataset == 'urban' else 50
        if not isinstance(labels, list) or len(labels) != n or len(set(labels)) != n:
            raise ModelUnavailable(f'Invalid label mapping for {dataset}')
        winner = d.get('validation', {}).get('selection')
        if winner != 'mlp':
            raise ModelUnavailable(f'Expected MLP champion for {dataset}; registry says {winner}')
        return {
            'dataset': dataset, 'class_count': n, 'classes': labels,
            'selected_head': winner, 'heldout_metrics': d.get('heldout', {}),
            'evaluation_note': 'Single source-group-embargoed holdout; exploratory, not full cross-validation.'
        }

    def ensure_loaded(self):
        if self._backbone is not None and len(self._heads) == 2:
            return
        with self._lock:
            if self._backbone is not None and len(self._heads) == 2:
                return
            try:
                reg = self.registry()
                ckp = settings.PRETRAINED_PATH
                if not ckp.is_file():
                    raise ModelUnavailable(f'PANNs pretrained checkpoint missing: {ckp}. See docs/id/DEPLOYMENT.md')
                digest = sha256_file(ckp)
                if digest.lower() != str(reg.get('pretrained_weights_sha256', '')).lower():
                    raise ModelUnavailable('PANNs checkpoint SHA256 does not match the Kaggle training run')
                if settings.DEVICE.startswith('cuda') and not torch.cuda.is_available():
                    raise ModelUnavailable('CUDA requested but unavailable')
                from panns_inference import AudioTagging
                # Explicit path avoids accidental network download or random-weight fallback.
                backbone = AudioTagging(checkpoint_path=str(ckp), device=settings.DEVICE)
                backbone.model.eval()
                for p in backbone.model.parameters():
                    p.requires_grad_(False)
                heads = {}
                for ds, duration in [('urban', 4), ('esc50', 5)]:
                    md = self.metadata(ds)
                    path = settings.MODELS_ROOT / f'{ds}_panns_mlp_best.pt'
                    if not path.is_file():
                        raise ModelUnavailable(f'Missing trained classifier checkpoint: {path}')
                    expected = reg['datasets'][ds].get('head_sha256', {}).get(path.name)
                    if not expected or sha256_file(path).lower() != str(expected).lower():
                        raise ModelUnavailable(f'Classifier SHA256 mismatch: {path.name}')
                    # Only load checkpoints produced by user's own trusted Kaggle run.
                    saved = torch.load(path, map_location='cpu', weights_only=True)
                    dim, nclass = int(saved['embedding_dim']), int(saved['nclasses'])
                    if dim != 2048 or nclass != len(md['classes']):
                        raise ModelUnavailable(f'Checkpoint architecture mismatch: {path.name}')
                    if saved.get('pretrained_sha256', '').lower() != digest.lower():
                        raise ModelUnavailable(f'Backbone provenance mismatch: {path.name}')
                    head = Head(dim, nclass).to(settings.DEVICE)
                    head.load_state_dict(saved['state_dict'], strict=True)
                    head.eval()
                    heads[ds] = LoadedHead(head, md['classes'], duration, md['heldout_metrics'])
                self._backbone, self._heads, self._hash = backbone, heads, digest
                self._status_error = None
            except Exception as exc:
                self._status_error = str(exc)
                if isinstance(exc, ModelUnavailable):
                    raise
                raise ModelUnavailable(f'Model loading failed: {type(exc).__name__}: {exc}') from exc

    def readiness(self) -> dict:
        try:
            self.ensure_loaded()
            return {'ready': True, 'device': settings.DEVICE, 'datasets': list(self._heads)}
        except ModelUnavailable as exc:
            return {'ready': False, 'reason': str(exc)}

    def predict(self, dataset: str, filename: str, waveform: np.ndarray, input_duration: float) -> dict:
        self.ensure_loaded()
        item = self._heads[dataset]
        if waveform.shape != (item.duration * settings.SAMPLE_RATE,):
            raise ValueError('Audio shape incompatible with selected dataset')
        with self._lock:
            # Official panns_inference API yields clipwise tags and 2048-d embedding.
            _, emb = self._backbone.inference(waveform[None, :])
        embedding = np.asarray(emb, dtype=np.float32)
        if embedding.shape != (1, 2048) or not np.isfinite(embedding).all():
            raise ModelUnavailable('Backbone returned invalid embedding')
        with torch.inference_mode():
            inp = torch.from_numpy(embedding).to(settings.DEVICE)
            scores = torch.softmax(item.model(inp), dim=1)[0].cpu().numpy()
        top = np.argsort(-scores)[:5]
        ranked = [{'class_id': int(i), 'label': item.labels[int(i)], 'score': float(scores[int(i)])} for i in top]
        return {
            'dataset': dataset, 'filename': filename,
            'input_duration_seconds': round(float(input_duration), 3),
            'processed_duration_seconds': item.duration, 'sample_rate': settings.SAMPLE_RATE,
            'predicted': ranked[0], 'top5': ranked,
            'model': 'PANNs CNN14 frozen + validation-selected MLP head',
            'pretrained_sha256': self._hash,
            'score_note': 'Softmax score is NOT calibrated probability or safety confidence.',
            'warning': 'Prototype trained on curated datasets; do not use for safety-critical event detection.'
        }

predictor = Predictor()
