import { useState, useRef, useEffect } from 'react'
import { createPortal } from 'react-dom'
import { FileSearch, Key, Loader2, Music, Download, X, ZoomIn } from 'lucide-react'

export default function Receiver() {
  const [stegoAudio, setStegoAudio] = useState<File | null>(null)
  const [chaosKey, setChaosKey] = useState('secret')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<{ type: string, content: string | null, url: string | null } | null>(null)
  const [lightboxOpen, setLightboxOpen] = useState(false)
  
  const stegoAudioRef = useRef<HTMLInputElement>(null)

  // Close lightbox on Escape key
  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setLightboxOpen(false)
    }
    if (lightboxOpen) {
      document.addEventListener('keydown', handleKey)
      document.body.style.overflow = 'hidden'
    }
    return () => {
      document.removeEventListener('keydown', handleKey)
      document.body.style.overflow = ''
    }
  }, [lightboxOpen])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!stegoAudio) {
      setError('Please provide the stego audio file.')
      return
    }
    
    setError('')
    setLoading(true)
    setResult(null)
    
    const formData = new FormData()
    formData.append('stego_audio', stegoAudio)
    formData.append('chaos_key', chaosKey)
    
    try {
      const apiBase = import.meta.env.VITE_API_URL || 'http://localhost:8000'
      const response = await fetch(`${apiBase}/decode`, {
        method: 'POST',
        body: formData,
      })
      
      const contentType = response.headers.get('content-type') || ''
      const isJson = contentType.includes('application/json')
      
      if (!response.ok) {
        if (isJson) {
           const err = await response.json()
           throw new Error(err.detail || err.error || 'Failed to decode')
        }
        throw new Error('Failed to decode')
      }
      
      if (isJson) {
        const data = await response.json()
        if (data.error) throw new Error(data.error)
        setResult({
          type: 'text',
          content: data.content,
          url: null
        })
      } else {
        const payloadType = response.headers.get('x-payload-type') || 'unknown'
        const blob = await response.blob()
        const url = URL.createObjectURL(blob)
        setResult({
          type: payloadType,
          content: null,
          url
        })
      }
      
    } catch (err: any) {
      setError(err.message || 'An unexpected error occurred or wrong password/file.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="grid lg:grid-cols-[1fr,400px] gap-8 items-start">
      {/* Decode Form */}
      <form onSubmit={handleSubmit} className="bg-slate-800/40 backdrop-blur-xl rounded-3xl p-8 border border-slate-700/50 shadow-2xl">
         <h2 className="text-2xl font-bold mb-8 flex items-center gap-3">
          <FileSearch className="text-purple-400" />
          Extract Payload
        </h2>
        
        {/* Stego Audio */}
        <div className="mb-8">
          <label className="block text-sm font-medium text-slate-400 mb-3 ml-1">Stego Audio Upload</label>
          <div 
            onClick={() => stegoAudioRef.current?.click()}
            className={`border-2 border-dashed rounded-2xl p-6 text-center cursor-pointer transition-all ${
              stegoAudio ? 'border-purple-500 bg-purple-500/5' : 'border-slate-700 hover:border-slate-500 hover:bg-slate-800/50'
            }`}
          >
            <input 
              type="file" 
              accept=".wav" 
              className="hidden" 
              ref={stegoAudioRef}
              onChange={(e) => setStegoAudio(e.target.files?.[0] || null)}
            />
            <Music className={`w-10 h-10 mx-auto mb-3 ${stegoAudio ? 'text-purple-400' : 'text-slate-500'}`} />
            {stegoAudio ? (
              <span className="font-medium text-purple-300">{stegoAudio.name}</span>
            ) : (
              <span className="text-slate-400">Click to upload the stego.wav file</span>
            )}
          </div>
        </div>

        <div className="mb-8">
            <label className="block text-sm font-medium text-slate-400 mb-3 ml-1">Decryption Key</label>
            <div className="relative">
              <Key className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-500" />
              <input 
                type="text" 
                value={chaosKey}
                onChange={(e) => setChaosKey(e.target.value)}
                placeholder="Enter the secret key"
                className="w-full bg-slate-900/50 border border-slate-700 rounded-xl pl-12 pr-4 py-3.5 focus:outline-none focus:ring-2 focus:ring-purple-500/50 text-slate-200"
              />
            </div>
        </div>

        {error && (
          <div className="mb-6 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 text-sm">
            {error}
          </div>
        )}

        <button
          disabled={loading}
          type="submit"
          className="w-full bg-purple-500 hover:bg-purple-400 text-white font-semibold py-4 rounded-xl transition-all shadow-lg flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer"
        >
          {loading ? <Loader2 className="animate-spin w-5 h-5" /> : 'Run Extraction Kernel'}
        </button>
      </form>

      {/* Results Panel */}
      <div className="bg-slate-800/20 backdrop-blur-3xl rounded-3xl p-8 border border-slate-700/50 lg:sticky top-8">
        <h3 className="text-xl font-semibold mb-6 flex items-center gap-3">
          <div className="w-8 h-8 rounded-lg bg-purple-500/20 flex items-center justify-center text-purple-400">
            !
          </div>
          Extracted Data
        </h3>
        
        {loading && (
          <div className="text-center py-12">
             <div className="w-16 h-16 border-4 border-purple-500/20 border-t-purple-500 rounded-full mx-auto animate-spin mb-4"></div>
             <p className="text-slate-400 animate-pulse">Running Inverse SVD, IDWT...</p>
          </div>
        )}
        
        {!loading && !result && (
          <div className="text-center py-12 text-slate-500">
            Awaiting extraction to display payload.
          </div>
        )}
        
        {result && (
          <div className="space-y-4 animate-in fade-in zoom-in-95 duration-500">
            <div className="p-3 bg-purple-500/10 text-purple-300 rounded-xl text-sm font-medium border border-purple-500/20 text-center uppercase tracking-widest">
              {result.type} Payload Recovered
            </div>
            
            {result.type === 'text' && (
               <div className="p-5 bg-slate-900 rounded-2xl border border-slate-700 break-words whitespace-pre-wrap font-serif text-lg leading-relaxed shadow-inner">
                  {result.content}
               </div>
            )}
            
            {result.type === 'image' && result.url && (
              <>
                {/* Thumbnail Preview */}
                <div 
                  onClick={() => setLightboxOpen(true)}
                  className="mt-4 border-2 border-slate-700 rounded-2xl overflow-hidden bg-slate-900 relative group cursor-pointer transition-all hover:border-purple-500/60 hover:shadow-lg hover:shadow-purple-500/10"
                >
                  <img src={result.url} className="w-full rounded-xl" alt="Extracted Secret Image" />
                  {/* Hover overlay */}
                  <div className="absolute inset-0 bg-black/0 group-hover:bg-black/40 transition-all flex items-center justify-center">
                    <div className="opacity-0 group-hover:opacity-100 transition-opacity flex flex-col items-center gap-2">
                      <ZoomIn className="w-8 h-8 text-white drop-shadow-lg" />
                      <span className="text-white text-sm font-medium drop-shadow-lg">Click to view full size</span>
                    </div>
                  </div>
                </div>
                <a 
                  href={result.url} 
                  download="extracted_secret_image.jpg"
                  className="mt-2 inline-flex items-center gap-2 text-sm text-slate-400 hover:text-purple-300 transition-colors"
                >
                  <Download className="w-4 h-4" /> Download Image
                </a>

                {/* Fullscreen Lightbox Modal (Portaled to body to escape parent transforms) */}
                {lightboxOpen && createPortal(
                  <div 
                    className="fixed inset-0 z-[9999] flex items-center justify-center bg-black/95 backdrop-blur-md animate-in fade-in duration-200"
                    onClick={() => setLightboxOpen(false)}
                  >
                    {/* Close button */}
                    <button 
                      onClick={() => setLightboxOpen(false)}
                      className="absolute top-6 right-6 z-[10000] bg-white/10 hover:bg-white/20 border border-white/20 rounded-full p-2.5 transition-all cursor-pointer"
                    >
                      <X className="w-6 h-6 text-white" />
                    </button>

                    {/* Download button */}
                    <a 
                      href={result.url} 
                      download="extracted_secret_image.jpg"
                      onClick={(e) => e.stopPropagation()}
                      className="absolute top-6 right-24 z-[10000] bg-white/10 hover:bg-white/20 border border-white/20 rounded-full p-2.5 transition-all"
                    >
                      <Download className="w-6 h-6 text-white" />
                    </a>

                    {/* Full-resolution image */}
                    <img 
                      src={result.url} 
                      alt="Full size secret image" 
                      className="max-w-[95vw] max-h-[90vh] object-contain rounded-lg shadow-2xl"
                      onClick={(e) => e.stopPropagation()}
                    />
                  </div>,
                  document.body
                )}
              </>
            )}
            
            {result.type === 'audio' && result.url && (
               <div className="mt-4 p-4 rounded-xl bg-slate-900/50 border border-slate-700/50 text-center">
                 <audio controls src={result.url} className="w-full h-10 mb-4 opacity-80 contrast-125 rounded-md" />
                 <a 
                    href={result.url} 
                    download="extracted_secret_audio.wav"
                    className="inline-flex items-center gap-2 text-sm text-slate-300 hover:text-white"
                  >
                   <Download className="w-4 h-4" /> Download Audio
                 </a>
               </div>
            )}
            
          </div>
        )}
      </div>
    </div>
  )
}
