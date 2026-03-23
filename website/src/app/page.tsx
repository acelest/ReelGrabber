import Link from 'next/link';
import { Github, Music, Tag, ShieldCheck, Sparkles, Unlock } from 'lucide-react';

export default function Home() {
  return (
    <main className="min-h-screen relative font-sans text-white">
      {/* 
        The definitive Channel Orange backdrop 
      */}
      <div className="absolute inset-0 bg-[#f97316] z-0"></div>

      <div className="max-w-[1100px] mx-auto px-6 relative z-10">
        
        {/* Navigation */}
        <nav className="flex justify-between items-center py-8 animate-fade-in">
          <div className="text-xl flex items-center gap-3 tracking-tight text-white/90">
            <img src="/assets/badge.png" alt="ReelGrabber Logo" className="w-8 h-8 object-contain" />
            ReelGrabber
          </div>
        </nav>

        {/* Hero Section */}
        <section className="text-center pt-28 pb-16 flex flex-col items-center">
          <div className="flex justify-center mb-8">
            {/* The Apple-style shrinking logo */}
            <img src="/assets/badge.png" alt="ReelGrabber Icon" className="w-20 h-20 md:w-24 md:h-24 object-contain animate-logo-shrink drop-shadow-lg" />
          </div>
          <h1 className="text-6xl md:text-[5.5rem] leading-[1.1] tracking-normal mb-8 text-white drop-shadow-sm animate-fade-in-up text-center" style={{ animationDelay: '0.4s', animationFillMode: 'both' }}>
            Your favorite creators.<br/>
            No scroll. Just audio.
          </h1>
          <p className="text-xl md:text-2xl text-white/80 max-w-2xl mx-auto mb-12 leading-[1.6] opacity-90 animate-fade-in-up text-center" style={{ animationDelay: '0.6s', animationFillMode: 'both' }}>
            Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.
          </p>
          
          <div className="flex flex-col sm:flex-row gap-5 justify-center items-center relative z-20 animate-fade-in-up" style={{ animationDelay: '0.8s', animationFillMode: 'both' }}>
            {/* Primary Button to stand out */}
            <Link href="https://gumroad.com/reelgrabber" className="flex items-center gap-2 bg-white hover:bg-gray-100 hover:scale-[1.02] hover:shadow-[0_8px_30px_rgba(255,255,255,0.3)] transition-all px-10 py-5 rounded-xl text-xl border border-white/10 text-[#f97316]">
              <Unlock className="w-5 h-5" /> Get PRO – $5
            </Link>
            {/* Secondary Button */}
            <Link href="https://github.com/acelest/ReelGrabber" className="flex items-center gap-2 bg-black/10 hover:bg-black/20 border border-black/10 transition-all px-10 py-5 rounded-xl text-xl text-white">
              <Github className="w-5 h-5" /> View Source
            </Link>
          </div>
        </section>

        {/* Terminal Demo */}
        <div className="max-w-[700px] mx-auto mt-24 mb-28 rounded-2xl bg-[#0a0a0c] border border-black/20 shadow-[0_30px_60px_rgba(0,0,0,0.3)] overflow-hidden text-left animate-fade-in-up relative z-20" style={{ animationDelay: '1s', animationFillMode: 'both' }}>
          <div className="bg-[#111111] px-5 py-3 flex gap-2 border-b border-white/5">
            <div className="w-3 h-3 rounded-full bg-[#ff5f56]"></div>
            <div className="w-3 h-3 rounded-full bg-[#ffbd2e]"></div>
            <div className="w-3 h-3 rounded-full bg-[#27c93f]"></div>
          </div>
          <div className="p-6 font-mono text-[0.95rem] leading-[1.8]">
            <span className="text-[#f97316]">$</span> <span className="text-white">./reelgrabber de.la.fuentes --collect</span><br/>
            <span className="text-gray-400">  🔍 Indexing 53 reels...</span><br/>
            <span className="text-[#f97316]">$</span> <span className="text-white">./reelgrabber de.la.fuentes --build-podcast</span><br/>
            <span className="text-gray-400">  🎵 Encoding lossless AAC audio...</span><br/>
            <span className="text-gray-400">  🏷️ Embedding ID3 Tags and premium cover art...</span><br/>
            <span className="text-[#27c93f]">  ✅ Podcast built: data/de.la.fuentes/de.la.fuentes_medley.mp3</span>
          </div>
        </div>

        {/* Workflow */}
        <h2 className="text-center text-4xl mb-12 tracking-tight text-white">The &quot;Aha&quot; Workflow</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-32">
          <div className="text-center p-8 relative isolate">
            <div className="text-8xl text-white/10 absolute top-0 left-1/2 -translate-x-1/2 -z-10">1</div>
            <h4 className="text-2xl mb-4 text-white">Download.</h4>
            <p className="text-white/80 text-lg leading-relaxed">The CLI fetches all local videos instantly using your active browser session.</p>
          </div>
          <div className="text-center p-8 relative isolate">
            <div className="text-8xl text-white/10 absolute top-0 left-1/2 -translate-x-1/2 -z-10">2</div>
            <h4 className="text-2xl mb-4 text-white">Filter (You control it).</h4>
            <p className="text-white/80 text-lg leading-relaxed">Open the folder. Delete the promotional or irrelevant videos you don't want.</p>
          </div>
          <div className="text-center p-8 relative isolate">
            <div className="text-8xl text-white/10 absolute top-0 left-1/2 -translate-x-1/2 -z-10">3</div>
            <h4 className="text-2xl mb-4 text-white">Build Podcast.</h4>
            <p className="text-white/80 text-lg leading-relaxed">Let ReelGrabber merge the remaining videos into a pristine, ID3-tagged album.</p>
          </div>
        </div>

        {/* The Beautiful Assets Showcase (Leoballar) */}
        <section className="mx-auto mb-32 relative z-10">
          <div className="bg-white/5 border border-white/20 rounded-[3rem] p-12 md:p-20 overflow-hidden relative shadow-2xl backdrop-blur-sm group">
            <div className="flex flex-col lg:flex-row items-center justify-between gap-16 relative z-10">
              <div className="w-full lg:w-1/2 text-left">
                <h3 className="text-4xl md:text-5xl text-white mb-6 leading-tight drop-shadow-md">Pixel perfect art.<br/>Generated in seconds.</h3>
                <p className="text-xl text-white/80 leading-[1.6]">From raw Instagram profile pictures to premium iTunes-ready albums, including our signature ReelGrabber badge fully integrated into the metadata. True indie radio feeling.</p>
              </div>
              
              <div className="w-full lg:w-1/2 relative h-[450px] flex items-center justify-center">
                {/* The Extracted Cover Art */}
                <img src="/assets/cover.png" className="absolute w-[280px] h-[280px] object-cover rounded-xl shadow-[0_30px_60px_rgba(0,0,0,0.5)] -rotate-[8deg] -translate-x-16 z-10 border border-white/10 group-hover:rotate-0 group-hover:-translate-x-24 transition-all duration-700 ease-out" alt="Generated Cover" />
                {/* The iPhone Player Preview */}
                <img src="/assets/iphone.png" className="absolute w-[260px] h-auto object-contain rotate-[6deg] translate-x-16 z-20 drop-shadow-[0_40px_80px_rgba(0,0,0,0.8)] border-transparent group-hover:rotate-0 group-hover:translate-x-24 transition-all duration-700 ease-out" alt="iPhone Preview itunes" />
              </div>
            </div>
            {/* Background glow for the showcase */}
            <div className="absolute top-1/2 right-[20%] -translate-y-1/2 w-[500px] h-[500px] bg-white/10 rounded-full blur-[120px] pointer-events-none group-hover:bg-white/20 transition-all duration-700"></div>
          </div>
        </section>

        {/* Bento Grid */}
        <h2 id="features" className="text-center text-4xl mb-12 tracking-tight text-white">Built for Audiophiles</h2>
        <div className="grid grid-cols-1 md:grid-cols-12 gap-6 mb-32">
          
          <div className="bg-white/10 rounded-3xl p-10 col-span-1 md:col-span-8 hover:-translate-y-1 transition-transform border border-white/20 backdrop-blur-sm">
            <div className="w-16 h-16 rounded-2xl bg-white flex items-center justify-center mb-6 text-[#f97316] shadow-sm">
              <Music className="w-8 h-8" />
            </div>
            <h3 className="text-3xl mb-4 text-white">High-Fidelity Offline Audio</h3>
            <p className="text-white/80 text-xl leading-[1.6]">We perform direct stream extraction. This means 100% of the original AAC audio quality is preserved with absolute zero re-compression loss.</p>
          </div>

          <div className="bg-white/10 rounded-3xl p-10 col-span-1 md:col-span-4 hover:-translate-y-1 transition-transform border border-white/20 backdrop-blur-sm">
            <div className="w-16 h-16 rounded-2xl bg-white flex items-center justify-center mb-6 text-[#f97316] shadow-sm">
              <Tag className="w-8 h-8" />
            </div>
            <h3 className="text-2xl mb-4 text-white">Perfect ID3v2 Tags</h3>
            <p className="text-white/80 text-lg leading-[1.6]">Cover art, artist name, and track numbers are automatically injected.</p>
          </div>

          <div className="bg-white/10 rounded-3xl p-10 col-span-1 md:col-span-4 hover:-translate-y-1 transition-transform border border-white/20 backdrop-blur-sm">
            <div className="w-16 h-16 rounded-2xl bg-white flex items-center justify-center mb-6 text-[#f97316] shadow-sm">
              <ShieldCheck className="w-8 h-8" />
            </div>
            <h3 className="text-2xl mb-4 text-white">100% Local</h3>
            <p className="text-white/80 text-lg leading-[1.6]">Reads your local Firefox cookies safely. No cloud. No API bans.</p>
          </div>

          <div className="group relative overflow-hidden bg-white/10 rounded-3xl p-10 col-span-1 md:col-span-8 hover:-translate-y-1 transition-all duration-500 border border-white/20 backdrop-blur-sm cursor-pointer hover:shadow-[0_20px_40px_rgba(0,0,0,0.15)]">
            {/* Frank Ocean Channel ORANGE easter egg overlay */}
            <div className="absolute inset-0 bg-[url('https://upload.wikimedia.org/wikipedia/en/2/28/Channel_ORANGE.jpg')] bg-cover bg-center opacity-0 group-hover:opacity-40 scale-110 group-hover:scale-100 transition-all duration-700 ease-out mix-blend-color-burn z-0 pointer-events-none"></div>
            
            <div className="relative z-10">
              <div className="w-16 h-16 rounded-2xl bg-white/20 flex items-center justify-center mb-6 text-white shadow-sm transition-transform duration-500 group-hover:scale-110 group-hover:bg-white group-hover:text-[#f97316]">
                <Sparkles className="w-8 h-8" />
              </div>
              <h3 className="text-3xl mb-4 text-white">Custom Cover Art</h3>
              <p className="text-white/80 text-xl leading-[1.6]">By default, we automatically upscale the creator's profile picture. PRO users can inject custom cover art via <code>--cover</code> for the ultimate editorial album feel.</p>
            </div>
          </div>

        </div>

        {/* Pricing */}
        <section id="pricing" className="max-w-[800px] mx-auto mb-32">
          <h2 className="text-center text-4xl mb-12 tracking-tight text-white">Transparent Pricing</h2>
          <div className="bg-white/10 border border-white/20 rounded-3xl overflow-hidden mb-12 backdrop-blur-sm shadow-xl">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-white/10">
                  <th className="p-8 text-xl border-b border-white/20 text-white">Feature</th>
                  <th className="p-8 text-xl border-b border-white/20 text-center text-white/90">FREE</th>
                  <th className="p-8 text-xl border-b border-white/20 text-center text-white font-black bg-white/5">PRO ($5)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/20">
                <tr className="hover:bg-white/5 transition-colors">
                  <td className="p-8 text-lg text-white">Reels limit</td>
                  <td className="p-8 text-center text-white/50 text-lg">Last 15</td>
                  <td className="p-8 text-center text-yellow-300 text-lg bg-white/5">Unlimited</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors">
                  <td className="p-8 text-lg text-white">Creators limit</td>
                  <td className="p-8 text-center text-white/50 text-lg">1</td>
                  <td className="p-8 text-center text-yellow-300 text-lg bg-white/5">Unlimited</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors">
                  <td className="p-8 text-lg text-white">Podcast Medley</td>
                  <td className="p-8 text-center text-lg">✅</td>
                  <td className="p-8 text-center text-lg bg-white/5">✅</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors">
                  <td className="p-8 text-lg text-white">Split Album Mode</td>
                  <td className="p-8 text-center opacity-30 text-lg">❌</td>
                  <td className="p-8 text-center text-lg bg-white/5">✅</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors">
                  <td className="p-8 text-lg text-white">Smart Updates (--update)</td>
                  <td className="p-8 text-center opacity-30 text-lg">❌</td>
                  <td className="p-8 text-center text-lg bg-white/5">✅</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors">
                  <td className="p-8 text-lg text-white">Custom Cover Art</td>
                  <td className="p-8 text-center opacity-30 text-lg">❌</td>
                  <td className="p-8 text-center text-lg bg-white/5">✅</td>
                </tr>
              </tbody>
            </table>
          </div>
          
          <div className="text-center">
            <Link href="https://gumroad.com/reelgrabber" className="inline-block bg-white text-[#f97316] hover:scale-105 hover:bg-gray-50 transition-transform px-14 py-6 rounded-2xl text-2xl shadow-[0_10px_40px_rgba(255,255,255,0.2)] border border-[#f97316]/50">
              Get PRO Lifetime for $5
            </Link>
            <p className="mt-6 text-white/80 text-lg">One-time payment. Less than a cup of coffee. Forever yours.</p>
          </div>
        </section>

      </div>

      <footer className="border-t border-white/20 py-12 text-center text-white/60 text-lg relative z-10 bg-black/10">
        <p><strong>ReelGrabber</strong> — Made with intentionality by <Link href="#" className="text-white hover:text-white/90 underline decoration-white/30 underline-offset-4">acelest</Link>.</p>
      </footer>
    </main>
  );
}
