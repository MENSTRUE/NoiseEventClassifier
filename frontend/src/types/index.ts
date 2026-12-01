export type Mode = 'urban' | 'esc50'
export interface Score { class_id: number; label: string; score: number }
export interface Result {
 dataset: Mode; filename: string; input_duration_seconds: number; processed_duration_seconds: number;
 sample_rate: number; predicted: Score; top5: Score[]; model: string;
 pretrained_sha256: string; score_note: string; warning: string
}
export interface ModelInfo { dataset: Mode; class_count: number; classes: string[]; selected_head: string;
 heldout_metrics: Record<string, unknown>; evaluation_note: string }
