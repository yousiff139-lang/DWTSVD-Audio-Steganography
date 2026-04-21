import { useState } from 'react'
import Sender from './Sender'
import Receiver from './Receiver'
import ProfileCard from './ProfileCard'
import { Webhook, RadioReceiver, Users } from 'lucide-react'

function App() {
  const [activeTab, setActiveTab] = useState<'sender' | 'receiver'>('sender')

  return (
    <div className="min-h-screen w-full bg-slate-900 text-slate-100 font-sans selection:bg-indigo-500/30">
      <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-20 pointer-events-none mix-blend-overlay"></div>
      
      {/* Navbar overlay gradient */}
      <div className="absolute top-0 left-0 right-0 h-96 bg-gradient-to-b from-indigo-900/20 to-transparent pointer-events-none"></div>

      <div className="max-w-6xl mx-auto px-4 py-12 relative z-10">
        <header className="mb-16 text-center">
          <div className="inline-flex items-center justify-center p-3 mb-6 rounded-2xl bg-indigo-500/10 ring-1 ring-indigo-500/20">
            <span className="font-mono text-indigo-400 font-medium tracking-wider text-sm flex items-center gap-2">
              <span className="w-2 h-2 rounded-full bg-indigo-500 animate-pulse"></span>
              DSP KERNEL ALONE
            </span>
          </div>
          <h1 className="text-5xl md:text-6xl font-bold mb-6 tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-indigo-400 via-purple-400 to-pink-400">
            Acoustic Steganography
          </h1>
          <p className="text-slate-400 text-lg md:text-xl max-w-2xl mx-auto leading-relaxed">
            Conceal multi-modal payloads within audio using Hybrid DWT-SVD transforms and Chaotic Map encryption.
          </p>
        </header>

        {/* Tab Navigation */}
        <div className="flex justify-center mb-12">
          <div className="inline-flex p-1 bg-slate-800/50 backdrop-blur-xl rounded-2xl border border-slate-700/50 shadow-2xl shadow-indigo-500/10">
            <button
              onClick={() => setActiveTab('sender')}
              className={`flex items-center gap-2 px-8 py-3.5 rounded-xl font-medium transition-all duration-300 ${
                activeTab === 'sender'
                  ? 'bg-indigo-500 text-white shadow-lg shadow-indigo-500/25'
                  : 'text-slate-400 hover:text-slate-200 hover:bg-slate-700/30'
              }`}
            >
              <Webhook className="w-5 h-5" />
              Sender (Encoder)
            </button>
            <button
              onClick={() => setActiveTab('receiver')}
              className={`flex items-center gap-2 px-8 py-3.5 rounded-xl font-medium transition-all duration-300 ${
                activeTab === 'receiver'
                  ? 'bg-purple-500 text-white shadow-lg shadow-purple-500/25'
                  : 'text-slate-400 hover:text-slate-200 hover:bg-slate-700/30'
              }`}
            >
              <RadioReceiver className="w-5 h-5" />
              Receiver (Decoder)
            </button>
          </div>
        </div>

        {/* Main Content Area */}
        <main className="relative mb-16">
          {activeTab === 'sender' ? <Sender /> : <Receiver />}
        </main>

        {/* Team Members Section */}
        <section className="mt-20 border-t border-slate-800 pt-16">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold tracking-tight text-white flex items-center justify-center gap-3">
              <Users className="w-8 h-8 text-indigo-400" />
              Meet The Team
            </h2>
          </div>
          
          <div className="flex flex-wrap justify-center gap-16 md:gap-32">
            <ProfileCard
              name="MKSparo"
              role="Full-Stack Developer"
              specialization="Built DSP core. Specialist in Python, Java, Rust, and C++."
              imageSrc="/blue guy.jpg"
              email="karrar mayaly@gmail.com"
              githubUrl="https://github.com/yousiff139-lang"
            />
            <ProfileCard
              name="Moho"
              role="Frontend Designer"
              specialization="Specialist in React, HTML, and CSS."
              imageSrc="/red scarf.jpg"
              email="en5023122@uomustansiriyah.edu.iq"
              githubUrl="https://github.com/m0ho0"
            />
          </div>
        </section>
      </div>
    </div>
  )
}

export default App
