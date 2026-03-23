'use client';

import Link from 'next/link';
import { useState, useEffect } from 'react';
import posthog from 'posthog-js';
import { Sparkles, Github, Unlock, Music, Tag, ShieldCheck, Instagram, Coffee, Check, Minus, Menu, X } from 'lucide-react';

export default function Home() {
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    // Detect traffic source
    const params = new URLSearchParams(window.location.search);
    const utmSource = params.get('utm_source');
    const ref = params.get('ref');
    const referrer = document.referrer;
    let source = 'direct';
    if (utmSource) source = utmSource;
    else if (ref) source = ref;
    else if (referrer.includes('reddit.com')) source = 'reddit';
    else if (referrer.includes('news.ycombinator.com')) source = 'hn';
    else if (referrer.includes('google.')) source = 'google';
    else if (referrer && !referrer.includes(window.location.hostname)) source = 'referral';

    posthog.capture('page_viewed', { page: 'landing', source });

    // Scroll depth — IntersectionObserver on data-section elements
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const section = entry.target.getAttribute('data-section');
            if (section) {
              posthog.capture('section_viewed', { section });
              if (section === 'pricing') posthog.capture('pricing_viewed');
            }
          }
        });
      },
      { threshold: 0.3 }
    );
    document.querySelectorAll('[data-section]').forEach((el) => observer.observe(el));
    return () => observer.disconnect();
  }, []);

  return (
    <main className="min-h-screen relative font-sans text-white">
      {/* 
        The definitive Channel Orange backdrop 
      */}
      <div className="absolute inset-0 bg-[#f97316] z-0"></div>

      <div className="max-w-[1100px] mx-auto px-6 relative z-10">
        
        {/* Navigation */}
        <nav className="flex justify-between items-center py-4 md:py-6 animate-fade-in">
          <div className="text-xl flex items-center gap-3 tracking-tight text-white/90">
            <img src="/assets/badge.png" alt="ReelGrabber Logo" className="w-8 h-8 object-contain" />
            ReelGrabber
          </div>

          {/* Desktop links */}
          <div className="hidden md:flex items-center gap-8 text-sm uppercase tracking-widest text-white/70">
            <a href="#features" className="hover:text-white transition-colors">Features</a>
            <a href="#pricing" className="hover:text-white transition-colors">Pricing</a>
            <a href="#faq" className="hover:text-white transition-colors">FAQ</a>
          </div>

          {/* Hamburger button (mobile) */}
          <button
            onClick={() => setMenuOpen(!menuOpen)}
            className="md:hidden p-2 text-white/80 hover:text-white transition-colors"
            aria-label="Toggle menu"
          >
            {menuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
        </nav>

        {/* Mobile menu overlay — liquid glass orange */}
        {menuOpen && (
          <div className="md:hidden fixed inset-0 z-50 flex flex-col items-center justify-center gap-10" style={{ background: 'linear-gradient(135deg, rgba(249,115,22,0.85) 0%, rgba(234,88,12,0.92) 50%, rgba(194,65,12,0.88) 100%)', backdropFilter: 'blur(24px) saturate(180%)', WebkitBackdropFilter: 'blur(24px) saturate(180%)' }}>
            {/* Inner glass sheen */}
            <div className="absolute inset-0 pointer-events-none" style={{ background: 'linear-gradient(160deg, rgba(255,255,255,0.25) 0%, rgba(255,255,255,0.05) 40%, transparent 60%)', borderRadius: 'inherit' }} />
            <button
              onClick={() => setMenuOpen(false)}
              className="absolute top-6 right-6 p-2 text-white hover:text-white/70 transition-colors"
              aria-label="Close menu"
            >
              <X className="w-7 h-7" />
            </button>
            <a href="#features" onClick={() => setMenuOpen(false)} className="text-2xl text-white font-bold uppercase tracking-widest hover:text-white/70 transition-colors">Features</a>
            <a href="#pricing" onClick={() => setMenuOpen(false)} className="text-2xl text-white font-bold uppercase tracking-widest hover:text-white/70 transition-colors">Pricing</a>
            <a href="#faq" onClick={() => setMenuOpen(false)} className="text-2xl text-white font-bold uppercase tracking-widest hover:text-white/70 transition-colors">FAQ</a>
          </div>
        )}

        {/* Hero Section */}
        <section data-section="hero" className="text-center pt-8 md:pt-12 pb-4 flex flex-col items-center">
          <div className="flex justify-center mb-6">
            {/* The Apple-style shrinking logo */}
            <img src="/assets/badge.png" alt="ReelGrabber Icon" className="w-16 h-16 md:w-20 md:h-20 object-contain animate-logo-shrink drop-shadow-lg" />
          </div>
          <h1 className="text-4xl sm:text-5xl md:text-[5.5rem] leading-[1.05] tracking-tight mb-4 md:mb-6 text-white drop-shadow-sm animate-fade-in-up text-center" style={{ animationDelay: '0.4s', animationFillMode: 'both' }}>
            Your favorite creators.<br/>
            No scroll. Just audio.
          </h1>
          <p className="text-lg md:text-xl text-white/80 max-w-2xl mx-auto mb-6 md:mb-8 leading-[1.6] opacity-90 animate-fade-in-up text-center" style={{ animationDelay: '0.6s', animationFillMode: 'both' }}>
            Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.
          </p>
          
          <div className="flex flex-col gap-6 justify-center items-center relative z-20 animate-fade-in-up" style={{ animationDelay: '0.8s', animationFillMode: 'both' }}>
            <div className="flex flex-col sm:flex-row gap-5">
              {/* Primary Button to stand out */}
              <div className="relative inline-block group w-full sm:w-[260px]">
                <div className="absolute -inset-2 bg-gradient-to-r from-yellow-400 via-[#f97316] to-pink-500 rounded-[1.2rem] blur-xl opacity-0 group-hover:opacity-40 transition-opacity duration-500"></div>
                <div className="absolute -inset-[3px] bg-gradient-to-r from-yellow-400 via-[#f97316] to-pink-500 rounded-[1.2rem] opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
                
                <a href="#pricing" onClick={() => posthog.capture('hero_cta_clicked', { button: 'try_free' })} className="relative flex justify-center items-center gap-2 bg-black text-white group-hover:bg-[#050505] active:scale-95 transition-all px-4 py-4 md:py-5 rounded-xl border border-white/20 group-hover:border-transparent z-10 w-full shadow-[0_20px_50px_rgba(0,0,0,0.3)] min-h-[64px]">
                  <span className="text-lg md:text-xl font-bold tracking-tight">Try ReelGrabber Free</span>
                </a>
              </div>
              {/* Secondary Button */}
              <Link href="https://github.com/acelest/ReelGrabber" onClick={() => { posthog.capture('hero_cta_clicked', { button: 'star_github' }); posthog.capture('github_clicked'); }} className="flex justify-center items-center gap-2 bg-black/10 hover:bg-black/20 border border-black/10 transition-all px-4 py-4 md:py-5 rounded-xl text-lg md:text-xl text-white w-full sm:w-[260px] min-h-[64px]">
                <Github className="w-5 h-5" /> Star on GitHub
              </Link>
            </div>
            
            {/* Trust Signal */}
            <div className="flex flex-wrap justify-center items-center gap-2 md:gap-4 text-white/50 text-xs md:text-sm tracking-[0.1em] uppercase font-light translate-y-2 text-center">
              <a href="https://reelgrabber.gumroad.com/l/reelgrabber-pro" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 hover:text-white transition-colors group">
                <img src="/assets/gumroad.png" className="w-5 h-5 object-contain opacity-90 scale-125 transition-transform group-hover:scale-150" alt="Gumroad" />
                Secured by Gumroad
              </a>
              <span className="w-1 h-1 rounded-full bg-white/20"></span>
              <span className="opacity-90">Verified Trusted Source</span>
            </div>
          </div>
        </section>

        {/* Terminal Demo */}
        <div className="max-w-[700px] mx-auto mt-12 md:mt-16 mb-20 md:mb-28 rounded-2xl bg-[#0a0a0c] border border-black/20 shadow-[0_30px_60px_rgba(0,0,0,0.3)] overflow-hidden text-left animate-fade-in-up relative z-20" style={{ animationDelay: '1s', animationFillMode: 'both' }}>
          <div className="bg-[#111111] px-5 py-3 flex gap-2 border-b border-white/5">
            <div className="w-3 h-3 rounded-full bg-[#ff5f56]"></div>
            <div className="w-3 h-3 rounded-full bg-[#ffbd2e]"></div>
            <div className="w-3 h-3 rounded-full bg-[#27c93f]"></div>
          </div>
          <div className="p-4 sm:p-6 font-mono text-[0.7rem] sm:text-[0.8rem] md:text-[0.95rem] leading-[1.8] break-all">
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

        {/* Section 1: The Feed vs The Focus */}
        <section data-section="problem" className="mx-auto mb-20 lg:mb-40 relative z-10 px-4 md:px-0 mt-32">
          <div className="flex flex-col lg:flex-row items-center gap-12 lg:gap-20">
            <div className="w-full lg:w-[45%] text-left">
              <h2 className="text-4xl md:text-5xl lg:text-5xl tracking-tight text-white mb-6 uppercase leading-tight">
                "Inspiration is everywhere."
              </h2>
              <p className="text-xl md:text-2xl text-white/70 leading-[1.6] mb-8 font-light">
                The feed is designed to make you scroll. It's noise. 
                ReelGrabber pulls your favorite creators out of the slot machine so you can actually listen, understand, and learn.
              </p>
              <div className="inline-flex items-center gap-2 text-[#f97316] uppercase tracking-widest text-sm border-b border-[#f97316]/30 pb-1">
                Hover feed to see metadata magic →
              </div>
            </div>
            
            <div className="w-full lg:w-[55%] relative group perspective-[1500px] flex justify-center md:justify-end mt-12 md:mt-0">
              {/* Raw Instagram Image */}
              <div className="w-64 md:w-full max-w-sm lg:max-w-md rounded-[2rem] overflow-hidden shadow-[0_30px_60px_rgba(0,0,0,0.6)] border border-white/20 transform md:translate-x-0 -rotate-6 md:rotate-2 group-hover:-rotate-y-12 transition-transform duration-700 z-10 bg-black group-hover:shadow-[0_40px_80px_rgba(0,0,0,0.8)] relative">
                <img src="/assets/leo-instagram.png" className="w-full h-auto object-cover transition-all duration-700" alt="Leo Instagram Feed" />
              </div>
              
              {/* iPhone Reveal (Visible by default on mobile, Hover on Desktop) */}
              <div className="absolute top-1/4 -right-4 md:left-0 lg:-left-24 -translate-y-1/2 w-56 md:w-80 lg:w-[22rem] transform md:-translate-x-16 opacity-100 md:opacity-0 rotate-12 md:-rotate-3 sm:group-hover:opacity-100 sm:group-hover:translate-x-0 sm:group-hover:-rotate-[8deg] transition-all duration-700 ease-out z-20 drop-shadow-[0_40px_80px_rgba(0,0,0,0.9)] scale-110 md:scale-125">
                <img src="/assets/iphone.png" className="w-full h-auto object-contain font-bold" alt="Podcast Experience on iPhone" />
              </div>
            </div>
          </div>
        </section>

        {/* Section 2: Listen anywhere. On loop. */}
        <section className="mx-auto mb-20 lg:mb-40 relative z-10 px-4 md:px-0">
          <div className="flex flex-col-reverse lg:flex-row items-center gap-12 lg:gap-20">
            <div className="w-full lg:w-[55%] relative flex flex-col justify-center items-center lg:items-start group">
              {/* Huge Cover Art as a standalone masterpiece */}
              <div className="rounded-[1.5rem] md:rounded-[2rem] overflow-hidden shadow-[0_40px_80px_rgba(0,0,0,0.8)] border border-white/20 relative w-72 md:w-96 transform transition-all duration-700 z-20 bg-black mx-auto lg:mx-0 group-hover:scale-[1.03] group-hover:-translate-y-2">
                <img src="/assets/cover.png" className="w-full h-auto object-cover" alt="Custom Generated Cover Art" />
              </div>
              
              {/* Tasteful shoutout to Leo */}
              <div className="mt-8 text-center lg:text-left flex justify-center lg:justify-start w-full lg:w-96 lg:pl-2">
                <a href="https://www.instagram.com/leoballar/" target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 bg-white px-6 py-3 rounded-xl text-black font-bold text-lg hover:scale-105 transition-all shadow-xl">
                  <Instagram className="w-5 h-5 flex-shrink-0" /> @leoballar
                </a>
              </div>
            </div>

            <div className="w-full lg:w-[45%] text-left lg:text-right">
              <h2 className="text-4xl md:text-5xl lg:text-5xl tracking-tight text-white mb-6 uppercase leading-tight">
                Listen anywhere.<br/>On loop.
              </h2>
              <p className="text-xl md:text-2xl text-white/70 leading-[1.6] font-light">
                From a single click, we generate perfect albums. Proper ID3v2 tags. Beautiful custom covers. Clean artist titles. 
                Focus on the knowledge, not the screen.
              </p>
            </div>
          </div>
        </section>

        {/* Section 3: Sits next to the greats (Pure screenshot) */}
        <section className="mx-auto mb-32 lg:mb-48 relative z-10 text-center px-4 md:px-0">
          <div className="flex flex-col items-center mb-12">
            <h2 className="text-4xl md:text-5xl lg:text-5xl tracking-tight text-white mb-6 uppercase drop-shadow-sm">
              Sits next to the greats.
            </h2>
            <p className="text-xl md:text-2xl text-white/70 max-w-3xl mx-auto leading-[1.6] font-light">
              With flawless metadata formatting, the creators you learn from become legitimate artists in your local audio library. No messy file names.
            </p>
          </div>
          
          <div className="relative rounded-3xl md:rounded-[2rem] overflow-hidden shadow-[0_40px_80px_rgba(0,0,0,0.7)] border border-white/20 mx-auto bg-black hover:scale-[1.01] transition-transform duration-700">
            <img src="/assets/mylibrary.png" className="w-full h-auto object-cover opacity-95 hidden md:block" alt="Local Library Albums Overview" />
            <img src="/assets/leo-qui-est-dans-artiste-enlocal.png" className="w-full h-auto object-cover opacity-95 md:hidden" alt="Local Library Mobile Scale" />
            <img src="/assets/leo-qui-est-dans-artiste-enlocal.png" className="absolute top-0 opacity-0 md:opacity-100 hover:opacity-0 transition-opacity duration-1000 w-full h-full object-cover z-20" alt="Hover Transition to Artists" />
          </div>
        </section>

        {/* Bento Grid */}
        <h2 id="features" data-section="features" className="text-center text-4xl mb-12 tracking-tight text-white">Built for Audiophiles</h2>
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
        
        {/* Anti-Bloatware Manifesto & Roadmap */}
        <section className="max-w-[700px] mx-auto mb-32 text-center px-4 md:px-0 mt-32">
          <h2 className="text-4xl md:text-5xl lg:text-5xl tracking-tight text-white mb-6 uppercase leading-tight font-black italic drop-shadow-sm">
            Zero Bloatware.
          </h2>
          <p className="text-xl md:text-2xl text-white/80 leading-[1.6] font-light mb-8">
            ReelGrabber takes 10 seconds to setup. Not a heavy <span className="font-bold underline decoration-[#f97316] decoration-4 under-offset-2">.exe</span> to install, not a slow Desktop App draining your battery—just a beautifully written, lightning-fast script that gets out of your way.
          </p>
          <div className="inline-flex items-center gap-3 px-6 py-3 rounded-full bg-white/10 backdrop-blur-md border border-white/20 text-white font-medium shadow-none hover:bg-white hover:text-black hover:border-white transition-all duration-300">
            <Sparkles className="w-5 h-5 text-yellow-300" /> We are currently building massive updates for 2026.
          </div>
        </section>

        {/* How It Works SEO Section */}
        <section id="how-it-works" className="max-w-[700px] mx-auto mb-32 px-4 md:px-0 scroll-mt-24">
          <h2 className="text-4xl md:text-5xl tracking-tight text-white mb-8 uppercase leading-tight font-black italic drop-shadow-sm text-center">
            How ReelGrabber Works
          </h2>
          <div className="space-y-6 text-xl text-white/80 leading-[1.6] font-light">
            <p>
              ReelGrabber is an open-source CLI tool that downloads Instagram Reels 
              from any public creator and converts them into offline MP3 podcast albums. 
              It uses your existing Firefox or Chrome browser session — no API keys, 
              no Instagram login required separately.
            </p>
            <p>
              The tool extracts the original AAC audio stream directly from Instagram's 
              CDN, preserving 100% of the original audio quality with zero re-compression. 
              ID3v2 tags (artist, album, cover art, track number) are automatically 
              embedded so your files appear perfectly in Apple Music, VLC, or any 
              podcast app.
            </p>
            <p>
              Everything runs locally on your machine — macOS, Linux, or Windows. 
              No data is sent to any server. No cloud dependency. 
              Just a fast Python script that gets out of your way.
            </p>
          </div>
        </section>

        {/* Pricing & Massive CTA */}
        <section id="pricing" data-section="pricing" className="max-w-[900px] mx-auto mb-32 px-4 md:px-0 scroll-mt-24">
          <h2 className="text-center text-4xl md:text-5xl mb-12 tracking-tight text-white uppercase italic font-black drop-shadow-sm">Zero friction. Total value.</h2>
          <div className="bg-[#0a0a0c] border border-white/10 rounded-2xl md:rounded-[2rem] overflow-hidden mb-16 shadow-[0_30px_80px_rgba(0,0,0,0.5)]">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-white/5">
                  <th className="p-3 sm:p-5 md:p-8 text-sm sm:text-base md:text-lg border-b border-white/10 text-white font-light">Feature</th>
                  <th className="p-3 sm:p-5 md:p-8 text-sm sm:text-base md:text-lg border-b border-white/10 text-center text-white/50 font-light">FREE</th>
                  <th className="p-3 sm:p-5 md:p-8 text-sm sm:text-base md:text-lg border-b border-white/10 text-center text-[#f97316] font-black bg-[#111]">PRO</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/10">
                <tr className="hover:bg-white/5 transition-colors group cursor-default">
                  <td className="p-3 sm:p-5 md:p-6 text-sm sm:text-base md:text-lg text-white">Reels per creator</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white/40 text-sm sm:text-base">15</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white font-medium bg-[#111] text-sm sm:text-base">Unlimited</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors group cursor-default">
                  <td className="p-3 sm:p-5 md:p-6 text-sm sm:text-base md:text-lg text-white">Library size</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white/40 text-sm sm:text-base">1</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white font-medium bg-[#111] text-sm sm:text-base">Unlimited</td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors group cursor-default">
                  <td className="p-3 sm:p-5 md:p-6 text-sm sm:text-base md:text-lg text-white">High-Res Medley</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-[#27c93f]"><Check className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-[#f97316] bg-[#111]"><Check className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors group cursor-default">
                  <td className="p-3 sm:p-5 md:p-6 text-sm sm:text-base md:text-lg text-white">Split Album</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white/10"><Minus className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-[#f97316] bg-[#111]"><Check className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors group cursor-default">
                  <td className="p-3 sm:p-5 md:p-6 text-sm sm:text-base md:text-lg text-white">Custom Cover</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white/10"><Minus className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-[#f97316] bg-[#111]"><Check className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                </tr>
                <tr className="hover:bg-white/5 transition-colors group cursor-default">
                  <td className="p-3 sm:p-5 md:p-6 text-sm sm:text-base md:text-lg text-white">Smart Updates</td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-white/10"><Minus className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                  <td className="p-3 sm:p-5 md:p-6 text-center text-[#f97316] bg-[#111]"><Check className="w-5 h-5 sm:w-6 sm:h-6 mx-auto stroke-[3]" /></td>
                </tr>
              </tbody>
            </table>
          </div>

          {/* Post-pricing CTA — dual path */}
          <div className="flex flex-col sm:flex-row gap-4 mb-20 max-w-[700px] mx-auto">
            {/* Primary: Start Free */}
            <a
              href="https://github.com/acelest/ReelGrabber#installation"
              target="_blank"
              rel="noopener noreferrer"
              onClick={() => posthog.capture('github_clicked')}
              className="flex-1 flex flex-col items-center justify-center gap-1 bg-black text-white hover:bg-zinc-900 active:scale-95 transition-all px-6 py-5 rounded-2xl border border-white/20 hover:border-white/40 shadow-[0_10px_40px_rgba(0,0,0,0.4)]"
            >
              <span className="text-xl font-black tracking-tight">Start Free</span>
              <span className="text-xs text-white/40 uppercase tracking-widest">Clone on GitHub → run in 5 min</span>
            </a>
            {/* Secondary: Get PRO */}
            <div className="relative flex-1 group">
              <div className="absolute -inset-[2px] bg-gradient-to-r from-yellow-400 via-[#f97316] to-pink-500 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
              <Link
                href="https://reelgrabber.gumroad.com/l/reelgrabber-pro"
                onClick={() => { posthog.capture('hero_cta_clicked', { button: 'get_pro' }); posthog.capture('gumroad_clicked', { location: 'pricing' }); }}
                className="relative flex flex-col items-center justify-center gap-1 bg-[#f97316] hover:bg-[#ea6c0a] active:scale-95 transition-all px-6 py-5 rounded-2xl w-full h-full"
              >
                <span className="text-xl font-black tracking-tight text-white">Get PRO Lifetime</span>
                <span className="text-xs text-white/70 uppercase tracking-widest">Unlimited everything — $5 once</span>
              </Link>
            </div>
          </div>

          {/* FAQ Accordion */}
          <section id="faq" data-section="faq" className="max-w-[700px] mx-auto mb-16 px-4 md:px-0 scroll-mt-24 relative z-10">
            <h2 className="text-3xl md:text-4xl tracking-tight text-white mb-8 uppercase leading-tight font-black italic drop-shadow-sm text-center">
              Frequently Asked Questions
            </h2>
            <div className="space-y-4">
              {[
                { q: "Is ReelGrabber free?", a: "Yes. The FREE tier lets you download the last 15 reels from 1 creator and build a merged podcast file. PRO ($5 lifetime) unlocks unlimited creators, unlimited reels, split album mode, and custom cover art." },
                { q: "Does ReelGrabber work on macOS, Linux, and Windows?", a: "Yes. ReelGrabber runs on all three platforms. You need Python 3.10+, ffmpeg, yt-dlp, and Firefox or Chrome installed. Setup takes under 10 minutes." },
                { q: "Do I need an Instagram account?", a: "Only for private profiles. For public creators, ReelGrabber works without any login by importing your existing browser session automatically." },
                { q: "Is it legal to download Instagram Reels?", a: "ReelGrabber is for personal, offline use only — like saving a webpage for later. It's your personal audio library, not for redistribution. Same model as yt-dlp, Downie, or Permute." },
                { q: "Will Instagram ban my account?", a: "ReelGrabber uses your existing browser session and human-like behavior. It's no different from manually browsing Instagram. Used normally, the risk is minimal." },
                { q: "What audio quality does ReelGrabber produce?", a: "ReelGrabber performs direct stream extraction — the original AAC audio from Instagram's CDN is preserved with zero re-compression loss. You get 100% of the original quality." },
                { q: "Can I use my own cover art?", a: "PRO users can inject custom cover art via the --cover flag. FREE users get the creator's profile picture automatically upscaled and embedded." },
                { q: "How do I upgrade to PRO?", a: "Buy PRO on Gumroad ($5 one-time)." }
              ].map((faq, idx) => (
                <details key={idx} className="group bg-white/5 border border-white/10 rounded-2xl overflow-hidden [&_summary::-webkit-details-marker]:hidden">
                  <summary className="flex cursor-pointer items-center justify-between gap-1.5 p-4 sm:p-6 text-base sm:text-xl font-medium text-white transition-colors hover:bg-white/5">
                    <span className="pr-6">{faq.q}</span>
                    <span className="relative flex-shrink-0 w-6 h-6">
                      <svg className="absolute inset-0 w-6 h-6 opacity-100 group-open:opacity-0 transition-opacity duration-300" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth="2" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M12 4.5v15m7.5-7.5h-15" />
                      </svg>
                      <svg className="absolute inset-0 w-6 h-6 opacity-0 group-open:opacity-100 transition-opacity duration-300 transform rotate-90" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth="2" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M19.5 12h-15" />
                      </svg>
                    </span>
                  </summary>
                  <div className="px-4 sm:px-6 pb-4 sm:pb-6 text-base sm:text-lg text-white/70 font-light leading-relaxed">
                    {faq.a}
                  </div>
                </details>
              ))}
            </div>
          </section>
          
          <div className="text-center mt-24 mb-12">
            <h3 className="text-white text-4xl sm:text-6xl md:text-7xl lg:text-[7rem] font-black mb-6 leading-none tracking-tighter uppercase drop-shadow-md italic">
              Own your<br/>inspiration.
            </h3>
            <p className="text-white/70 text-lg md:text-xl mb-10 max-w-lg mx-auto font-light leading-relaxed">
              Stop watching. Start listening. Your favorite creators — offline, tagged, forever yours.
            </p>

            {/* Install snippet — make the free path feel instant */}
            <div className="max-w-[560px] mx-auto mb-10 bg-black/40 rounded-2xl border border-white/10 text-left overflow-hidden">
              <div className="bg-[#111] px-4 py-2.5 flex gap-1.5 border-b border-white/5">
                <div className="w-2.5 h-2.5 rounded-full bg-[#ff5f56]" />
                <div className="w-2.5 h-2.5 rounded-full bg-[#ffbd2e]" />
                <div className="w-2.5 h-2.5 rounded-full bg-[#27c93f]" />
              </div>
              <div className="p-4 font-mono text-xs sm:text-sm leading-[2] text-white/80 break-all">
                <span className="text-[#f97316]">$</span> git clone https://github.com/acelest/ReelGrabber.git<br/>
                <span className="text-[#f97316]">$</span> pip install -r requirements.txt<br/>
                <span className="text-[#f97316]">$</span> ./reelgrabber leoballar --collect --download --build-podcast<br/>
                <span className="text-[#27c93f]">✅ leoballar_medley.mp3 — ready to listen.</span>
              </div>
            </div>

            {/* Dual CTA */}
            <div className="flex flex-col sm:flex-row gap-4 justify-center max-w-[520px] mx-auto mb-10">
              <a
                href="https://github.com/acelest/ReelGrabber"
                target="_blank"
                rel="noopener noreferrer"
                onClick={() => posthog.capture('github_clicked')}
                className="flex-1 flex items-center justify-center gap-2 bg-white/10 hover:bg-white/20 border border-white/20 text-white font-bold px-6 py-4 rounded-xl transition-all text-base"
              >
                <Github className="w-5 h-5" /> Clone Free on GitHub
              </a>
              <div className="relative flex-1 group">
                <div className="absolute -inset-[2px] bg-gradient-to-r from-yellow-400 via-[#f97316] to-pink-500 rounded-xl opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                <Link
                  href="https://reelgrabber.gumroad.com/l/reelgrabber-pro"
                  onClick={() => posthog.capture('gumroad_clicked', { location: 'cta_final' })}
                  className="relative flex items-center justify-center gap-2 bg-black text-white hover:bg-zinc-900 font-black px-6 py-4 rounded-xl w-full transition-all text-base border border-white/10 group-hover:border-transparent"
                >
                  Get PRO — <span className="text-[#f97316]">$5</span>
                </Link>
              </div>
            </div>

            <div className="flex flex-wrap justify-center items-center gap-5 md:gap-8 opacity-50">
              <span className="flex items-center gap-2 text-white font-bold tracking-widest text-xs uppercase"><Unlock className="w-4 h-4" /> Instant Access</span>
              <span className="flex items-center gap-2 text-white font-bold tracking-widest text-xs uppercase"><ShieldCheck className="w-4 h-4" /> Secured by Gumroad</span>
              <span className="flex items-center gap-2 text-white font-bold tracking-widest text-xs uppercase"><Github className="w-4 h-4" /> MIT Licensed</span>
            </div>
          </div>
        </section>

      </div>

      <footer className="rounded-t-3xl md:rounded-t-[2.5rem] py-8 md:py-12 text-center text-white/50 relative z-10 bg-black flex flex-col items-center gap-5 md:gap-6 px-6">
        {/* Logo */}
        <div className="flex items-center gap-2 text-white/80">
          <img src="/assets/badge.png" alt="ReelGrabber" className="w-6 h-6 object-contain" />
          <span className="text-sm font-medium tracking-tight">ReelGrabber</span>
        </div>

        {/* Icon links — icons only on mobile, icons + text on desktop */}
        <div className="flex items-center gap-6 md:gap-8">
          <a href="https://reelgrabber.gumroad.com/l/reelgrabber-pro" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 text-white/50 hover:text-[#f97316] transition-colors" aria-label="Gumroad">
            <img src="/assets/gumroad.png" className="w-5 h-5 object-contain opacity-70 hover:opacity-100 transition-opacity" alt="Gumroad" />
            <span className="hidden md:inline text-sm font-medium">Gumroad</span>
          </a>
          <a href="https://buymeacoffee.com/acelestcode" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 text-white/50 hover:text-[#f97316] transition-colors" aria-label="Buy me a coffee">
            <Coffee className="w-5 h-5" />
            <span className="hidden md:inline text-sm font-medium">Buy me a coffee</span>
          </a>
          <a href="https://github.com/acelest/ReelGrabber" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 text-white/50 hover:text-white transition-colors" aria-label="GitHub">
            <Github className="w-5 h-5" />
            <span className="hidden md:inline text-sm font-medium">GitHub</span>
          </a>
        </div>

        {/* Nav links */}
        <div className="flex flex-wrap justify-center gap-4 sm:gap-6 text-xs text-white/40 uppercase tracking-widest">
          <a href="#features" className="hover:text-white/70 transition-colors">Features</a>
          <a href="#pricing" className="hover:text-white/70 transition-colors">Pricing</a>
          <Link href="/how-it-works" className="hover:text-white/70 transition-colors">How It Works</Link>
          <Link href="/blog/instagram-reels-to-podcast" className="hover:text-white/70 transition-colors">Tutorial</Link>
          <Link href="/blog/best-instagram-audio-tools" className="hover:text-white/70 transition-colors">Compare</Link>
        </div>

        {/* Copyright */}
        <p className="text-xs text-white/30">&copy; {new Date().getFullYear()} ReelGrabber</p>
      </footer>
    </main>
  );
}
