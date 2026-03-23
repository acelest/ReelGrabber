import Image from 'next/image';
import Link from 'next/link';
import { Github, Music, Tag, ShieldCheck, Sparkles, Unlock } from 'lucide-react';

export default function Home() {
  return (
    <main className="min-h-screen">
      <div className="max-w-[1100px] mx-auto px-6">
        
        {/* Navigation */}
        <nav className="flex justify-between items-center py-8 animate-fade-in">
          <div className=" text-xl flex items-center gap-3 tracking-tight">
            <img src="/assets/badge.png" alt="ReelGrabber Logo" className="w-8 h-8 object-contain" />
            ReelGrabber
          </div>
          <div className="flex gap-6  text-gray-400">
            <Link href="#features" className="hover:text-white transition-colors">Features</Link>
            <Link href="#pricing" className="hover:text-white transition-colors">Pricing</Link>
          </div>
        </nav>

        {/* Hero Section */}
        <section className="text-center pt-24 pb-16 animate-fade-in-up">
          <div className="inline-flex items-center gap-2 bg-purple-500/10 border border-purple-500/20 px-4 py-1.5 rounded-full text-sm  text-purple-300 mb-8 tracking-wide">
            <Sparkles className="w-4 h-4" /> The CLI for Focus & Depth
          </div>
          <h1 className="text-5xl md:text-7xl  leading-tight tracking-tight mb-6 text-gradient">
            Your favorite creators.<br/>No scroll. Just audio.
          </h1>
          <p className="text-lg md:text-xl text-gray-400 max-w-2xl mx-auto mb-10 leading-relaxed font-normal">
            Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
            <Link href="https://gumroad.com/reelgrabber" className="flex items-center gap-2 bg-gradient-to-br from-pink-500 to-purple-500 hover:scale-[1.02] hover:shadow-[0_8px_30px_rgba(139,92,246,0.5)] transition-all px-8 py-4 rounded-xl text-lg  border border-white/10 text-white">
              <Unlock className="w-5 h-5" /> Get PRO – $5
            </Link>
            <Link href="https://github.com/acelest/ReelGrabber" className="flex items-center gap-2 bg-glass hover:bg-white/5 border-glass transition-all px-8 py-4 rounded-xl text-lg  text-white">
              <Github className="w-5 h-5" /> View Source
            </Link>
          </div>
        </section>

        {/* Terminal Demo */}
        <div className="max-w-[700px] mx-auto mt-16 mb-28 rounded-2xl bg-black border border-white/10 shadow-[0_20px_40px_rgba(0,0,0,0.6)] overflow-hidden text-left animate-fade-in-up" style={{ animationDelay: '0.2s', animationFillMode: 'both' }}>
          <div className="bg-[#111] px-5 py-3 flex gap-2 border-b border-white/10">
            <div className="w-3 h-3 rounded-full bg-[#ff5f56]"></div>
            <div className="w-3 h-3 rounded-full bg-[#ffbd2e]"></div>
            <div className="w-3 h-3 rounded-full bg-[#27c93f]"></div>
          </div>
          <div className="p-6 font-mono text-[0.95rem] leading-relaxed">
            <span className="text-pink-500 ">$</span> <span className="text-white">./reelgrabber de.la.fuentes --collect</span><br/>
            <span className="text-gray-400">  🔍 Indexing 53 reels...</span><br/>
            <span className="text-pink-500 ">$</span> <span className="text-white">./reelgrabber de.la.fuentes --build-podcast</span><br/>
            <span className="text-gray-400">  🎵 Encoding lossless AAC audio...</span><br/>
            <span className="text-gray-400">  🏷️ Embedding ID3 Tags and premium cover art...</span><br/>
            <span className="text-[#27c93f]">  ✅ Podcast built: data/de.la.fuentes/de.la.fuentes_medley.mp3</span>
          </div>
        </div>

        {/* Workflow */}
        <h2 className="text-center text-4xl  mb-12 tracking-tight">The &quot;Aha&quot; Workflow</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-32">
          <div className="text-center p-8 relative isolate">
            <div className="text-8xl  text-white/5 absolute top-0 left-1/2 -translate-x-1/2 -z-10">1</div>
            <h4 className="text-xl  mb-3">Download.</h4>
            <p className="text-gray-400 text-sm leading-relaxed">The CLI fetches all local videos instantly using your active browser session.</p>
          </div>
          <div className="text-center p-8 relative isolate">
            <div className="text-8xl  text-white/5 absolute top-0 left-1/2 -translate-x-1/2 -z-10">2</div>
            <h4 className="text-xl  mb-3">Filter (You control it).</h4>
            <p className="text-gray-400 text-sm leading-relaxed">Open the folder. Delete the promotional or irrelevant videos you don't want.</p>
          </div>
          <div className="text-center p-8 relative isolate">
            <div className="text-8xl  text-white/5 absolute top-0 left-1/2 -translate-x-1/2 -z-10">3</div>
            <h4 className="text-xl  mb-3">Build Podcast.</h4>
            <p className="text-gray-400 text-sm leading-relaxed">Let ReelGrabber merge the remaining videos into a pristine, ID3-tagged album.</p>
          </div>
        </div>

        {/* Bento Grid */}
        <h2 id="features" className="text-center text-4xl  mb-12 tracking-tight">Built for Audiophiles</h2>
        <div className="grid grid-cols-1 md:grid-cols-12 gap-6 mb-32">
          
          <div className="bg-glass rounded-3xl p-10 col-span-1 md:col-span-8 hover:-translate-y-1 transition-transform">
            <div className="w-14 h-14 rounded-2xl bg-white/5 flex items-center justify-center border-glass mb-6 text-purple-400">
              <Music className="w-7 h-7" />
            </div>
            <h3 className="text-2xl  mb-3">High-Fidelity Offline Audio</h3>
            <p className="text-gray-400 text-lg leading-relaxed">We perform direct stream extraction. This means 100% of the original AAC audio quality is preserved with absolute zero re-compression loss.</p>
          </div>

          <div className="bg-glass rounded-3xl p-10 col-span-1 md:col-span-4 hover:-translate-y-1 transition-transform">
            <div className="w-14 h-14 rounded-2xl bg-white/5 flex items-center justify-center border-glass mb-6 text-purple-400">
              <Tag className="w-7 h-7" />
            </div>
            <h3 className="text-xl  mb-3">Perfect ID3v2 Tags</h3>
            <p className="text-gray-400 leading-relaxed">Cover art, artist name, and track numbers are automatically injected.</p>
          </div>

          <div className="bg-glass rounded-3xl p-10 col-span-1 md:col-span-4 hover:-translate-y-1 transition-transform">
            <div className="w-14 h-14 rounded-2xl bg-white/5 flex items-center justify-center border-glass mb-6 text-purple-400">
              <ShieldCheck className="w-7 h-7" />
            </div>
            <h3 className="text-xl  mb-3">100% Local</h3>
            <p className="text-gray-400 leading-relaxed">Reads your local Firefox cookies safely. No cloud. No API bans.</p>
          </div>

          <div className="bg-glass rounded-3xl p-10 col-span-1 md:col-span-8 hover:-translate-y-1 transition-transform">
            <div className="w-14 h-14 rounded-2xl bg-white/5 flex items-center justify-center border-glass mb-6 text-purple-400">
              <Sparkles className="w-7 h-7" />
            </div>
            <h3 className="text-2xl  mb-3">Auto-Branded Covers</h3>
            <p className="text-gray-400 text-lg leading-relaxed">We automatically upscale the creator's profile picture and gently overlay the premium ReelGrabber badge to simulate an official Apple Music show.</p>
          </div>

        </div>

        {/* Pricing */}
        <section id="pricing" className="max-w-[800px] mx-auto mb-32">
          <h2 className="text-center text-4xl  mb-10 tracking-tight">Transparent Pricing</h2>
          <div className="bg-glass border-glass rounded-3xl overflow-hidden mb-12">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-black/30">
                  <th className="p-6  text-lg border-b border-white/10">Feature</th>
                  <th className="p-6  text-lg border-b border-white/10 text-center">FREE</th>
                  <th className="p-6  text-lg border-b border-white/10 text-center text-purple-400">PRO ($5)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/10">
                <tr className="hover:bg-white/5">
                  <td className="p-6 ">Reels limit</td>
                  <td className="p-6 text-center text-gray-400">Last 15</td>
                  <td className="p-6 text-center  text-green-400">Unlimited</td>
                </tr>
                <tr className="hover:bg-white/5">
                  <td className="p-6 ">Creators limit</td>
                  <td className="p-6 text-center text-gray-400">1</td>
                  <td className="p-6 text-center  text-green-400">Unlimited</td>
                </tr>
                <tr className="hover:bg-white/5">
                  <td className="p-6 ">Podcast Medley</td>
                  <td className="p-6 text-center">✅</td>
                  <td className="p-6 text-center">✅</td>
                </tr>
                <tr className="hover:bg-white/5">
                  <td className="p-6 ">Split Album Mode</td>
                  <td className="p-6 text-center opacity-50">❌</td>
                  <td className="p-6 text-center">✅</td>
                </tr>
                <tr className="hover:bg-white/5">
                  <td className="p-6 ">Smart Updates (--update)</td>
                  <td className="p-6 text-center opacity-50">❌</td>
                  <td className="p-6 text-center">✅</td>
                </tr>
                <tr className="hover:bg-white/5">
                  <td className="p-6 ">Custom Cover Art</td>
                  <td className="p-6 text-center opacity-50">❌</td>
                  <td className="p-6 text-center">✅</td>
                </tr>
              </tbody>
            </table>
          </div>
          
          <div className="text-center">
            <Link href="https://gumroad.com/reelgrabber" className="inline-block bg-white text-black hover:scale-105 transition-transform px-12 py-5 rounded-2xl text-xl  shadow-[0_0_40px_rgba(255,255,255,0.2)]">
              Get PRO Lifetime for $5
            </Link>
            <p className="mt-4 text-gray-400">One-time payment. Less than a cup of coffee. Forever yours.</p>
          </div>
        </section>

      </div>

      <footer className="border-t border-glass py-12 text-center text-gray-500 text-sm">
        <p><strong>ReelGrabber</strong> — Made with intentionality by <Link href="#" className="text-pink-500 hover:text-pink-400">acelest</Link>.</p>
      </footer>
    </main>
  );
}
