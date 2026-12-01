import type { Mode, ModelInfo, Result } from '../types'

async function parseError(r: Response): Promise<string> {
  try { const body = await r.json(); const detail = body.detail
    return typeof detail === 'string' ? detail : JSON.stringify(detail)
  } catch { return `HTTP ${r.status} ${r.statusText}` }
}
export async function fetchModels(): Promise<ModelInfo[]> {
  const response = await fetch('/api/models'); if (!response.ok) throw new Error(await parseError(response))
  return response.json() as Promise<ModelInfo[]>
}
export async function classify(file: File, dataset: Mode): Promise<Result> {
  const data = new FormData(); data.append('dataset', dataset); data.append('file', file)
  const response = await fetch('/api/predict', { method: 'POST', body: data })
  if (!response.ok) throw new Error(await parseError(response))
  return response.json() as Promise<Result>
}
