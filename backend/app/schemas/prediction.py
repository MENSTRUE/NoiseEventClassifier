from pydantic import BaseModel, Field

class LabelScore(BaseModel):
    class_id: int
    label: str
    score: float = Field(ge=0.0, le=1.0)

class PredictionResponse(BaseModel):
    dataset: str
    filename: str
    input_duration_seconds: float
    processed_duration_seconds: int
    sample_rate: int
    predicted: LabelScore
    top5: list[LabelScore]
    model: str
    pretrained_sha256: str
    score_note: str
    warning: str

class ModelInfo(BaseModel):
    dataset: str
    class_count: int
    classes: list[str]
    selected_head: str
    heldout_metrics: dict
    evaluation_note: str
