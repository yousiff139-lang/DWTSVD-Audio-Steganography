import { useState, useRef, useEffect } from 'react'
import { UploadCloud, Music, Image as ImageIcon, Key, Loader2, Download, Mic, Square, Disc } from 'lucide-react'

// Helper: Convert AudioBuffer to WAV Blob
function audioBufferToWav(buffer: AudioBuffer): Blob {
  const numChannels = buffer.numberOfChannels;
  const sampleRate = buffer.sampleRate;
  const format = 1; // PCM
  const bitDepth = 16;
  
  const result = new Float32Array(buffer.length * numChannels);
  for (let channel = 0; channel < numChannels; channel++) {
    const channelData = buffer.getChannelData(channel);
    for (let i = 0; i < buffer.length; i++) {
        result[i * numChannels + channel] = channelData[i];
    }
  }

  const dataLength = result.length * (bitDepth / 8);
  const bufferArray = new ArrayBuffer(44 + dataLength);
  const view = new DataView(bufferArray);

  const writeString = (offset: number, string: string) => {
    for (let i = 0; i < string.length; i++) {
      view.setUint8(offset + i, string.charCodeAt(i));
    }
  };

  writeString(0, 'RIFF');
  view.setUint32(4, 36 + dataLength, true);
  writeString(8, 'WAVE');
  writeString(12, 'fmt ');
  view.setUint32(16, 16, true);
  view.setUint16(20, format, true);
  view.setUint16(22, numChannels, true);
  view.setUint32(24, sampleRate, true);
  view.setUint32(28, sampleRate * numChannels * (bitDepth / 8), true);
  view.setUint16(32, numChannels * (bitDepth / 8), true);
  view.setUint16(34, bitDepth, true);
  writeString(36, 'data');
  view.setUint32(40, dataLength, true);

  let offset = 44;
  for (let i = 0; i < result.length; i++, offset += 2) {
    const s = Math.max(-1, Math.min(1, result[i]));
    view.setInt16(offset, s < 0 ? s * 0x8000 : s * 0x7FFF, true);
  }

  return new Blob([view], { type: 'audio/wav' });
}

export default function Sender() {
  const [coverAudio, setCoverAudio] = useState<File | null>(null)
  const [payloadType, setPayloadType] = useState<'text' | 'image' | 'audio'>('text')
  const [payloadText, setPayloadText] = useState('')
  const [payloadFile, setPayloadFile] = useState<File | null>(null)
  const [chaosKey, setChaosKey] = useState('secret')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<{ url: string, snr: string, filename: string } | null>(null)
  const [error, setError] = useState('')

  // Recording State
  const [recordingMode, setRecordingMode] = useState<'none' | 'cover' | 'payload'>('none')
  const [isRecording, setIsRecording] = useState(false)
  const [recordingTime, setRecordingTime] = useState(0)
  
  const coverAudioRef = useRef<HTMLInputElement>(null)
  const payloadFileRef = useRef<HTMLInputElement>(null)
  const mediaRecorderRef = useRef<MediaRecorder | null>(null)
  const audioChunksRef = useRef<BlobPart[]>([])
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null)

  // Timer logic for recording
  useEffect(() => {
    if (isRecording) {
      timerRef.current = setInterval(() => {
        setRecordingTime(t => t + 1)
      }, 1000)
    } else {
      if (timerRef.current) clearInterval(timerRef.current)
    }
    return () => {
      if (timerRef.current) clearInterval(timerRef.current)
    }
  }, [isRecording])

  const formatTime = (secs: number) => {
    const m = Math.floor(secs / 60).toString().padStart(2, '0')
    const s = (secs % 60).toString().padStart(2, '0')
    return `${m}:${s}`
  }

  const startRecording = async (mode: 'cover' | 'payload') => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const recorder = new MediaRecorder(stream)
      audioChunksRef.current = []
      
      recorder.ondataavailable = (e) => {
        if (e.data.size > 0) audioChunksRef.current.push(e.data)
      }
      
      recorder.onstop = async () => {
        setLoading(true)
        try {
          const webmBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' })
          const arrayBuffer = await webmBlob.arrayBuffer()
           // Decode webm to AudioBuffer
          const audioContext = new (window.AudioContext || (window as any).webkitAudioContext)()
          const audioBuffer = await audioContext.decodeAudioData(arrayBuffer)
          
          // Convert AudioBuffer to WAV
          const wavBlob = audioBufferToWav(audioBuffer)
          const file = new File([wavBlob], `recorded_${mode}_${Math.floor(Date.now() / 1000)}.wav`, { type: 'audio/wav' })
          
          if (mode === 'cover') setCoverAudio(file)
          if (mode === 'payload') setPayloadFile(file)
        } catch (err: any) {
          setError('Failed to process recording: ' + err.message)
        } finally {
           setLoading(false)
           setRecordingMode('none')
           setRecordingTime(0)
           stream.getTracks().forEach(t => t.stop()) // close mic
        }
      }

      mediaRecorderRef.current = recorder
      setRecordingMode(mode)
      setIsRecording(true)
      recorder.start()
    } catch (err: any) {
      setError('Microphone access denied or error occurred.')
    }
  }

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop()
      setIsRecording(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!coverAudio) {
      setError('Please provide a cover audio file.')
      return
    }
    if (payloadType === 'text' && !payloadText) {
      setError('Please provide secret text.')
      return
    }
    if (payloadType !== 'text' && !payloadFile) {
      setError('Please provide a secret file.')
      return
    }
    
    setError('')
    setLoading(true)
    setResult(null)
    
    const formData = new FormData()
    formData.append('cover_audio', coverAudio)
    formData.append('payload_type', payloadType)
    formData.append('chaos_key', chaosKey)
    if (payloadType === 'text') {
      formData.append('payload_text', payloadText)
    } else if (payloadFile) {
      formData.append('payload_file', payloadFile)
    }
    
    try {
      const apiBase = import.meta.env.VITE_API_URL || 'http://localhost:8000'
      const response = await fetch(`${apiBase}/encode`, {
        method: 'POST',
        body: formData,
      })
      
      if (!response.ok) {
        const err = await response.json()
        throw new Error(err.detail || err.error || 'Failed to encode')
      }
      
      const snr = response.headers.get('X-SNR') || 'N/A'
      const blob = await response.blob()
      const url = URL.createObjectURL(blob)
      
      setResult({
        url,
        snr,
        filename: `stego_${coverAudio.name}`
      })
    } catch (err: any) {
      setError(err.message || 'An unexpected error occurred')
    } finally {
      setLoading(false)
    }
  }

  // Helper to render record vs file UI block
  const renderAudioInputBlock = (
    _label: string, 
    file: File | null, 
    setFile: (f: File | null) => void, 
    inputRef: React.RefObject<HTMLInputElement | null>,
    modeVar: 'cover' | 'payload'
  ) => {
     if (recordingMode === modeVar) {
        return (
          <div className="border-2 border-red-500/50 bg-red-500/10 rounded-2xl p-6 text-center animate-pulse">
             <div className="flex justify-center items-center gap-4 mb-4">
                <Disc className="w-10 h-10 text-red-500 animate-spin-slow" />
                <span className="text-3xl font-mono text-red-400 font-bold">{formatTime(recordingTime)}</span>
             </div>
             <button type="button" onClick={stopRecording} className="bg-red-500 hover:bg-red-600 text-white px-6 py-2 rounded-xl flex items-center justify-center gap-2 mx-auto font-medium transition-all shadow-lg shadow-red-500/20">
                <Square className="w-4 h-4 fill-white" /> Stop Recording
             </button>
          </div>
        )
     }

     return (
       <div className="grid grid-cols-2 gap-4">
          <div 
            onClick={() => inputRef.current?.click()}
            className={`border-2 border-dashed rounded-2xl p-6 text-center cursor-pointer transition-all flex flex-col items-center justify-center ${
              file ? modeVar === 'cover' ? 'border-indigo-500 bg-indigo-500/5' : 'border-pink-500 bg-pink-500/5' : 'border-slate-700 hover:border-slate-500 hover:bg-slate-800/50'
            }`}
          >
            <input 
              type="file" 
              accept=".wav" 
              className="hidden" 
              ref={inputRef}
              onChange={(e) => setFile(e.target.files?.[0] || null)}
            />
            <Music className={`w-8 h-8 mb-2 ${file ? (modeVar === 'cover' ? 'text-indigo-400' : 'text-pink-400') : 'text-slate-500'}`} />
            {file ? (
              <span className={`font-medium truncate w-full px-2 text-sm ${modeVar === 'cover' ? 'text-indigo-300' : 'text-pink-300'}`}>{file.name}</span>
            ) : (
              <span className="text-slate-400 text-sm">Upload WAV</span>
            )}
          </div>

          <div 
            onClick={() => startRecording(modeVar)}
            className="border-2 border-slate-700 rounded-2xl p-6 text-center cursor-pointer hover:border-red-500/50 hover:bg-red-500/5 bg-slate-800/30 transition-all flex flex-col items-center justify-center group"
          >
             <Mic className="w-8 h-8 mb-2 text-slate-400 group-hover:text-red-400 transition-colors" />
             <span className="text-slate-400 text-sm group-hover:text-red-400 font-medium transition-colors">Record Voice</span>
          </div>
       </div>
     )
  }

  return (
    <div className="grid lg:grid-cols-[1fr,400px] gap-8 items-start">
      {/* Encode Form */}
      <form onSubmit={handleSubmit} className="bg-slate-800/40 backdrop-blur-xl rounded-3xl p-8 border border-slate-700/50 shadow-2xl">
        <h2 className="text-2xl font-bold mb-8 flex items-center gap-3">
          <UploadCloud className="text-indigo-400" />
          Embed Payload
        </h2>
        
        {/* 1. Payload Type + Key Row */}
        <div className="grid sm:grid-cols-2 gap-6 mb-8">
          <div>
            <label className="block text-sm font-medium text-slate-400 mb-3 ml-1">Payload Type</label>
            <select 
              value={payloadType}
              onChange={(e) => {
                 setPayloadType(e.target.value as any)
                 setPayloadFile(null)
              }}
              className="w-full bg-slate-900/50 border border-slate-700 rounded-xl px-4 py-3.5 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 text-slate-200"
            >
              <option value="text">Secret Text</option>
              <option value="image">Secret Image</option>
              <option value="audio">Secret Audio</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-400 mb-3 ml-1">Chaotic Key</label>
            <div className="relative">
              <Key className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-500" />
              <input 
                type="text" 
                value={chaosKey}
                onChange={(e) => setChaosKey(e.target.value)}
                placeholder="Encryption key"
                className="w-full bg-slate-900/50 border border-slate-700 rounded-xl pl-12 pr-4 py-3.5 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 text-slate-200"
              />
            </div>
          </div>
        </div>

        {/* 2. Payload Input */}
        <div className="mb-6">
          <label className="block text-sm font-medium text-slate-400 mb-3 ml-1">
            {payloadType === 'text' ? 'Secret Text' : payloadType === 'audio' ? 'Secret Audio Source' : 'Secret Image'}
          </label>
          
          {payloadType === 'text' && (
            <textarea
              value={payloadText}
              onChange={(e) => setPayloadText(e.target.value)}
              placeholder="Enter the secret message to hide..."
              className="w-full bg-slate-900/50 border border-slate-700 rounded-xl p-4 min-h-[120px] focus:outline-none focus:ring-2 focus:ring-indigo-500/50 text-slate-200 resize-y"
            />
          )}

          {payloadType === 'image' && (
             <div 
              onClick={() => payloadFileRef.current?.click()}
              className={`border-2 border-dashed rounded-2xl p-6 text-center cursor-pointer transition-all ${
                payloadFile ? 'border-pink-500 bg-pink-500/5' : 'border-slate-700 hover:border-slate-500 hover:bg-slate-800/50'
              }`}
            >
              <input 
                type="file" 
                accept="image/*" 
                className="hidden" 
                ref={payloadFileRef}
                onChange={(e) => setPayloadFile(e.target.files?.[0] || null)}
              />
              <ImageIcon className={`w-10 h-10 mx-auto mb-3 ${payloadFile ? 'text-pink-400' : 'text-slate-500'}`} />
              {payloadFile ? (
                <span className="font-medium text-pink-300">{payloadFile.name} <span className="text-pink-300/60 text-sm">({(payloadFile.size / 1024).toFixed(1)} KB)</span></span>
              ) : (
                <span className="text-slate-400">Click to upload secret image</span>
              )}
            </div>
          )}

          {payloadType === 'audio' && renderAudioInputBlock('Payload', payloadFile, setPayloadFile, payloadFileRef, 'payload')}
        </div>

        {/* 3. Dynamic Capacity Notification */}
        {(() => {
          const sampleRate = 44100
          let requiredSeconds = 0
          let hasPayload = false
          let description = ''
          let payloadSizeLabel = ''
          
          if (payloadType === 'text' && payloadText.length > 0) {
            // DWT-SVD mode: compressed text, RS(50) overhead
            const estimatedBytes = Math.max(20, Math.ceil(payloadText.length * 0.7))
            const rsExpanded = Math.ceil(estimatedBytes * 2.0)
            const totalBits = (rsExpanded + 6) * 8 + 32
            const totalSamples = totalBits * 16 * 4
            requiredSeconds = Math.ceil(totalSamples / sampleRate)
            payloadSizeLabel = `~${estimatedBytes} bytes (compressed)`
            description = `Uses DWT-SVD frequency embedding. ${payloadSizeLabel}.`
            hasPayload = true
          } else if (payloadType === 'image' && payloadFile) {
            // LSB mode: 4 bits/sample × 2 channels (stereo) = 8 bits per sample-pair
            // PNGs/JPEGs are already compressed, so zlib won't reduce them much.
            // We use a safe 1:1 estimate + slight overhead.
            const estimatedSize = payloadFile.size * 1.05 + 50
            const totalBits = estimatedSize * 8
            const totalSamples = Math.ceil(totalBits / 4) // 4 LSBs per sample
            const stereoSamples = Math.ceil(totalSamples / 2) // 2 channels
            requiredSeconds = Math.ceil(stereoSamples / sampleRate)
            payloadSizeLabel = `${(payloadFile.size / (1024*1024)).toFixed(2)} MB`
            description = `Original image preserved at full resolution (${payloadSizeLabel}). Using stereo LSB.`
            hasPayload = true
          } else if (payloadType === 'audio' && payloadFile) {
            // LSB mode: 4 bits/sample × stereo
            const estimatedSize = payloadFile.size * 1.05 + 50
            const totalBits = estimatedSize * 8
            const totalSamples = Math.ceil(totalBits / 4)
            const stereoSamples = Math.ceil(totalSamples / 2)
            requiredSeconds = Math.ceil(stereoSamples / sampleRate)
            payloadSizeLabel = `${(payloadFile.size / (1024*1024)).toFixed(2)} MB`
            description = `Original audio preserved losslessly (${payloadSizeLabel}). Using stereo LSB.`
            hasPayload = true
          }

          if (!hasPayload) return null

          const timeLabel = requiredSeconds < 60 
            ? `${requiredSeconds} seconds` 
            : requiredSeconds < 3600 
              ? `${Math.floor(requiredSeconds/60)}m ${requiredSeconds%60}s`
              : `${Math.floor(requiredSeconds/3600)}h ${Math.floor((requiredSeconds%3600)/60)}m`

          return (
            <div className="mb-6 p-4 rounded-xl bg-indigo-500/10 border border-indigo-500/30 flex items-start gap-3">
              <div className="w-6 h-6 rounded-full bg-indigo-500/20 flex items-center justify-center flex-shrink-0 mt-0.5">
                <span className="text-indigo-400 text-xs font-bold">i</span>
              </div>
              <div>
                <p className="text-indigo-300 text-sm font-medium">
                  Minimum cover audio needed: <span className="text-white font-bold">{timeLabel}</span>
                </p>
                <p className="text-indigo-300/60 text-xs mt-1">
                  {description}
                  {' '}Record or upload a WAV file at least <span className="text-indigo-300">{timeLabel}</span> long below.
                </p>
              </div>
            </div>
          )
        })()}

        {/* 4. Cover Audio Block */}
        <div className="mb-8">
          <label className="block text-sm font-medium text-slate-400 mb-3 ml-1">Cover Audio Source (WAV)</label>
          {renderAudioInputBlock('Cover', coverAudio, setCoverAudio, coverAudioRef, 'cover')}
        </div>

        {error && (
          <div className="mb-6 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 text-sm">
            {error}
          </div>
        )}

        <button
          disabled={loading || isRecording}
          type="submit"
          className="w-full bg-indigo-500 hover:bg-indigo-400 text-white font-semibold py-4 rounded-xl transition-all shadow-lg flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer"
        >
          {loading ? <Loader2 className="animate-spin w-5 h-5" /> : 'Encode & Generate Stego'}
        </button>
      </form>

      {/* Results Panel */}
      <div className="bg-slate-800/20 backdrop-blur-3xl rounded-3xl p-8 border border-slate-700/50 lg:sticky top-8">
        <h3 className="text-xl font-semibold mb-6 flex items-center gap-3">
          <div className="w-8 h-8 rounded-lg bg-indigo-500/20 flex items-center justify-center text-indigo-400">
            2
          </div>
          Output Results
        </h3>
        
        {loading && (
          <div className="text-center py-12">
             <div className="w-16 h-16 border-4 border-indigo-500/20 border-t-indigo-500 rounded-full mx-auto animate-spin mb-4"></div>
             <p className="text-slate-400 animate-pulse">Running DWT-SVD Kernel...</p>
          </div>
        )}
        
        {!loading && !result && (
          <div className="text-center py-12 text-slate-500">
            Submit the form to generate the stego audio.
          </div>
        )}
        
        {result && (
          <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
            <div className="p-4 rounded-2xl bg-indigo-950/30 border border-indigo-500/20">
              <span className="block text-sm text-indigo-300/70 mb-1">Perceptual Quality (SNR)</span>
              <div className="text-3xl font-bold text-indigo-300 flex items-end gap-2">
                {result.snr} <span className="text-base font-normal text-indigo-300/60 pb-1">dB</span>
              </div>
              <div className="mt-2 text-xs text-indigo-300/50">
                Target &gt; 30 dB for high imperceptibility
              </div>
            </div>
            
            <a 
              href={result.url} 
              download={result.filename}
              className="flex items-center justify-center gap-2 w-full py-4 bg-slate-700 hover:bg-slate-600 rounded-xl transition-colors font-medium border border-slate-600/50 shadow-inner"
            >
              <Download className="w-5 h-5" />
              Download Stego Audio
            </a>
            
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-700/50 mt-4">
              <span className="text-sm text-slate-400 mb-2 block">Quick Preview</span>
              <audio controls src={result.url} className="w-full h-10 opacity-80 contrast-125 rounded-md" />
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
