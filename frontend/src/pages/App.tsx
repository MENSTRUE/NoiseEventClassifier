import { useEffect, useMemo, useRef, useState } from 'react'
import { Activity, AudioLines, BarChart3, CheckCircle2, ChevronRight, CircleAlert, Clipboard, Cpu, FileAudio2, Github, Headphones, LockKeyhole, RadioTower, RefreshCw, ShieldCheck, UploadCloud, Waves, X } from 'lucide-react'
import { classify, fetchModels } from '../services/api'
import type { Mode, ModelInfo, Result } from '../types'

const modeInfo = {
  urban: {name: 'UrbanSound8K', subtitle: 'Urban acoustic events', classes: 10, duration: 4, accuracy: '85.30%', f1: '86.46%'},
  esc50: {name: 'ESC-50', subtitle: 'Environmental sound taxonomy', classes: 50, duration: 5, accuracy: '90.00%', f1: '89.87%'}
} as const
const pct = (v: number) => `${(v * 100).toFixed(1)}%`

function App() {
  const [mode, setMode] = useState<Mode>('urban')
  const [file, setFile] = useState<File | null>(null)
  const [result, setResult] = useState<Result | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [modelData, setModelData] = useState<ModelInfo[] | null>(null)
  const [apiError, setApiError] = useState('')
  const fileRef = useRef<HTMLInputElement>(null)
  const url = useMemo(() => file ? URL.createObjectURL(file) : null, [file])

  useEffect(() => {
    let active = true
    fetchModels().then(d => { if (active) { setModelData(d); setApiError('') } })
      .catch(e => { if (active) setApiError(e instanceof Error ? e.message : 'Could not reach backend') })
    return () => { active = false }
  }, [])
  useEffect(() => () => { if (url) URL.revokeObjectURL(url) }, [url])
  const selectMode = (v: Mode) => { setMode(v); setFile(null); setResult(null); setError('') }
  const selectFile = (f?: File) => {
    setResult(null); setError('')
    if (!f) { setFile(null); return }
    if (!/\.(wav|flac)$/i.test(f.name)) { setFile(null); setError('Only WAV or FLAC files are supported.'); return }
    if (f.size > 20 * 1024 * 1024) { setFile(null); setError('File exceeds the 20 MiB limit.'); return }
    setFile(f)
  }
  const submit = async () => {
    if (!file || loading) return
    setLoading(true); setError(''); setResult(null)
    try { setResult(await classify(file, mode)) }
    catch (e) { setError(e instanceof Error ? e.message : 'Prediction failed') }
    finally { setLoading(false) }
  }
  return <div className="app-shell">
    <aside className="sidebar">
      <a className="brand" href="#top" aria-label="NoiseEvent home"><span className="brand-icon"><AudioLines size={24}/></span><span><strong>NOISE<span>EVENT</span></strong><small>RESEARCH LAB / DAY 48</small></span></a>
      <div className="sidebar-group"><span className="sidebar-label">WORKSPACE</span><a className="nav-active" href="#analyze"><Waves size={18}/> Audio analyzer <ChevronRight size={15}/></a><a href="#results"><BarChart3 size={18}/> Evaluation results</a></div>
      <div className="sidebar-group"><span className="sidebar-label">MODEL REGISTRY</span><button className={mode==='urban'?'model-nav current':'model-nav'} onClick={()=>selectMode('urban')}><span className="model-dot cyan"/> UrbanSound8K <span>10</span></button><button className={mode==='esc50'?'model-nav current':'model-nav'} onClick={()=>selectMode('esc50')}><span className="model-dot violet"/> ESC-50 <span>50</span></button></div>
      <div className="sidebar-spacer"/>
      <div className="sidebar-bottom"><div className="sidebar-status"><span className={apiError?'pulse error':'pulse'}/><span>{apiError ? 'Backend unavailable' : modelData ? 'Metadata connected' : 'Checking backend...'}</span></div><div className="side-foot">PANNs CNN14 · Frozen backbone<br/>Research prototype · Not safety certified</div></div>
    </aside>
    <main id="top" className="main">
      <header className="topbar"><span><span className="crumb">Workspace</span><ChevronRight size={14}/><b>Audio analyzer</b></span><a href="https://github.com/MENSTRUE/NoiseEventClassifier" target="_blank" rel="noreferrer"><Github size={16}/> View repository</a></header>
      <div className="content">
        <div className="page-intro"><div className="eyebrow"><span className="eyedot"/> AUDIO INTELLIGENCE PLATFORM <span className="edition">V4.0 RESEARCH</span></div><h1>Understand the <em>sound.</em><br/>Know the environment.</h1><p>Classify real audio using AudioSet-pretrained PANNs CNN14 embeddings and independently validated classifiers. Built for research, powered by actual trained checkpoints.</p></div>
        <div className="kpis" id="results"><div><span><Activity size={16}/> URBAN ACCURACY</span><strong>85.30<sup>%</sup></strong><small>V4 exploratory held-out</small></div><div><span><Activity size={16}/> ESC-50 ACCURACY</span><strong>90.00<sup>%</sup></strong><small>V4 exploratory held-out</small></div><div><span><Cpu size={16}/> EMBEDDING SIZE</span><strong>2,048</strong><small>Frozen CNN14 backbone</small></div></div>
        <section id="analyze" className="analyzer"><div className="section-head"><div><span className="section-index">01 / ANALYSIS</span><h2>New audio analysis</h2><p>Choose a model, upload audio, and get a real prediction.</p></div><div className="label-chip"><ShieldCheck size={15}/> Verified pipeline design</div></div>
          <div className="dataset-cards">{(['urban','esc50'] as Mode[]).map(m=><button key={m} className={'dataset '+(mode===m?'selected':'')} onClick={()=>selectMode(m)} aria-pressed={mode===m}><div className="dataset-top"><span className={'dataset-icon '+(m==='esc50'?'violet-bg':'')}><Headphones size={21}/></span>{mode===m&&<CheckCircle2 size={19} className="selected-icon"/>}</div><b>{modeInfo[m].name}</b><small>{modeInfo[m].subtitle}</small><div className="dataset-bottom"><span>{modeInfo[m].classes} classes</span><span>{modeInfo[m].duration}s input</span></div></button>)}</div>
          <div className="dropzone" onDragOver={e=>e.preventDefault()} onDrop={e=>{e.preventDefault();selectFile(e.dataTransfer.files[0])}}><input ref={fileRef} type="file" accept=".wav,.flac,audio/wav,audio/flac" hidden onChange={e=>selectFile(e.target.files?.[0])}/><div className="upload-icon"><UploadCloud size={30}/></div><h3>{file?'Audio file ready':'Drop your audio file here'}</h3><p>{file?file.name:'WAV or FLAC · Up to 20 MiB · Maximum 30 seconds'}</p><button className="browse" type="button" onClick={()=>fileRef.current?.click()}>{file?'Change file':'Browse files'} <ChevronRight size={16}/></button></div>
          {file&&<div className="file-info"><FileAudio2 size={20}/><div><strong>{file.name}</strong><small>{(file.size/1024/1024).toFixed(2)} MiB · Data stays on this local API server</small></div><button title="Remove file" onClick={()=>selectFile()}><X size={17}/></button></div>}
          {url&&file?.name.toLowerCase().endsWith('.wav')&&<audio className="player" controls src={url}/>}
          {error&&<div role="alert" className="alert"><CircleAlert size={19}/> {error}</div>}
          {apiError&&<div className="alert subtle"><CircleAlert size={18}/> Metadata request failed: {apiError}. Start the backend service first.</div>}
          <div className="submit-row"><div><LockKeyhole size={15}/><span>No fabricated inference · No audio stored on disk</span></div><button className="analyze-btn" disabled={!file||loading} onClick={submit}>{loading?<><RefreshCw size={18} className="spin"/> Analyzing audio...</>:<><Waves size={18}/> Run classification <ChevronRight size={18}/></>}</button></div>
        </section>
        {result&&<section className="result-panel" aria-live="polite"><div className="section-head"><div><span className="section-index">02 / PREDICTION</span><h2>Analysis complete</h2><p>Result from the selected trained classifier, not a simulated prediction.</p></div><span className="success-indicator"><CheckCircle2 size={17}/> Complete</span></div><div className="prediction-main"><div><span>TOP PREDICTED SOUND</span><h3>{result.predicted.label.replaceAll('_',' ')}</h3><small>{result.dataset==='urban'?'UrbanSound8K':'ESC-50'} classification · {result.processed_duration_seconds}s analyzed</small></div><div className="score"><strong>{pct(result.predicted.score)}</strong><span>Uncalibrated softmax</span></div></div><div className="score-list">{result.top5.map((s,i)=><div className="score-item" key={s.class_id}><span className="rank">0{i+1}</span><span className="sound-label">{s.label.replaceAll('_',' ')}</span><div className="track"><div style={{width:pct(s.score)}}/></div><b>{pct(s.score)}</b></div>)}</div><div className="result-note"><CircleAlert size={16}/>{result.score_note} {result.warning}</div><button className="copy" onClick={()=>navigator.clipboard?.writeText(JSON.stringify(result,null,2))}><Clipboard size={16}/> Copy result JSON</button></section>}
        <div className="method-row"><div><RadioTower size={23}/><span><b>01 / FEATURE EXTRACTION</b><small>32 kHz mono waveform → PANNs CNN14 → 2,048-d embedding</small></span></div><ChevronRight size={18}/><div><Cpu size={23}/><span><b>02 / CLASSIFIER</b><small>Domain-specific trained MLP classifier</small></span></div><ChevronRight size={18}/><div><BarChart3 size={23}/><span><b>03 / PREDICTION</b><small>Top 5 model scores + audit metadata</small></span></div></div>
        <footer><span>NoiseEvent Classifier · Day 48 of 100 Days of Projects</span><span>Research only. Evaluation is exploratory, not full cross-validation.</span></footer>
      </div>
    </main>
  </div>
}
export default App
