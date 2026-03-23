import type { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'How to Turn Instagram Reels Into a Podcast (2026 Guide) — ReelGrabber',
  description: 'Step-by-step guide to convert Instagram Reels into offline podcast albums using ReelGrabber. Works on macOS, Linux, and Windows. Free and open-source.',
};

const schema = {
  '@context': 'https://schema.org',
  '@type': 'SoftwareApplication',
  name: 'ReelGrabber',
  applicationCategory: 'MultimediaApplication',
  operatingSystem: 'macOS, Linux, Windows',
  offers: { '@type': 'Offer', price: '5', priceCurrency: 'USD' },
  description: 'CLI tool that converts Instagram Reels into offline MP3 podcast albums with perfect metadata and cover art.',
  url: 'https://reelgrabber.dev',
};

export default function BlogReelsToPodcast() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
      />
      <main className="min-h-screen bg-[#f97316] text-white font-sans">
        <div className="max-w-[800px] mx-auto px-6 py-20">

          <nav className="text-sm text-white/50 mb-10">
            <Link href="/" className="hover:text-white transition-colors">Home</Link>
            <span className="mx-2">/</span>
            <Link href="/blog" className="hover:text-white transition-colors">Blog</Link>
            <span className="mx-2">/</span>
            <span>Instagram Reels to Podcast</span>
          </nav>

          <p className="text-sm text-white/50 uppercase tracking-widest mb-4">Guide · 2026</p>
          <h1 className="text-4xl md:text-5xl font-black tracking-tight leading-tight mb-6 uppercase">
            How to Turn Instagram Reels Into a Podcast
          </h1>
          <p className="text-xl text-white/80 leading-relaxed mb-16 font-light">
            A complete 2026 walkthrough to convert Instagram Reels from any public creator into
            a clean, offline podcast album — with proper metadata, cover art, and zero scroll.
          </p>

          {/* 1. Intro */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              The Problem With the Feed
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              You follow a creator because they teach you something — a skill, a framework, a
              perspective. But Instagram's algorithm is not built to help you learn. It's built to
              keep you scrolling. Your feed mixes the creator you love with ads, suggested posts,
              and noise you never asked for.
            </p>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              The result: you catch maybe 20% of what your favorite creators post. The rest is
              buried. And when you do find a good reel, you can't save it offline, bookmark it with
              context, or listen to it during your commute without opening the app.
            </p>
            <p className="text-white/80 text-lg leading-relaxed">
              <strong className="text-white">ReelGrabber</strong> fixes this. It downloads every
              reel from a creator, strips the audio, and merges them into a podcast-style MP3 album
              that lives on your device — no app, no feed, no algorithm.
            </p>
          </section>

          {/* 2. Requirements */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              What You Need
            </h2>
            <ul className="space-y-3 text-white/80 text-lg">
              <li><strong className="text-white">Python 3.10+</strong> — available on macOS, Linux, Windows</li>
              <li><strong className="text-white">ffmpeg</strong> — for audio conversion and tagging</li>
              <li><strong className="text-white">yt-dlp</strong> — for video downloading</li>
              <li><strong className="text-white">Playwright + Firefox</strong> — for browser automation</li>
              <li><strong className="text-white">An Instagram account</strong> — only needed for private profiles; public creators work without login</li>
            </ul>
            <p className="mt-6 text-white/60">
              On macOS: <code className="bg-black/20 px-1 rounded font-mono text-sm">brew install python ffmpeg yt-dlp</code><br />
              On Ubuntu: <code className="bg-black/20 px-1 rounded font-mono text-sm">apt install python3 ffmpeg &amp;&amp; pip install yt-dlp</code>
            </p>
          </section>

          {/* 3. Step-by-step */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Step-by-Step: From Zero to Podcast
            </h2>

            <div className="space-y-10">
              <div>
                <h3 className="text-xl font-bold mb-3">Step 1 — Clone and Install</h3>
                <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>{`git clone https://github.com/acelest/ReelGrabber.git
cd ReelGrabber
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install firefox`}</code></pre>
                <p className="text-white/70 text-base mt-3">
                  The virtual environment keeps ReelGrabber's dependencies isolated from your system Python.
                </p>
              </div>

              <div>
                <h3 className="text-xl font-bold mb-3">Step 2 — Collect Reels</h3>
                <p className="text-white/80 text-base mb-3">
                  Point ReelGrabber at a creator's username. It opens Firefox, scrolls their Reels
                  page, and indexes every shortcode.
                </p>
                <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>./reelgrabber leoballar --collect</code></pre>
                <p className="text-white/70 text-base mt-3">
                  Output is saved to <code className="bg-black/20 px-1 rounded font-mono text-sm">data/leoballar/reels.json</code>.
                  The FREE tier indexes the last 15 reels. PRO indexes everything.
                </p>
              </div>

              <div>
                <h3 className="text-xl font-bold mb-3">Step 3 — Download</h3>
                <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>./reelgrabber leoballar --download</code></pre>
                <p className="text-white/70 text-base mt-3">
                  Videos land in <code className="bg-black/20 px-1 rounded font-mono text-sm">videos/leoballar/</code>.
                  Open the folder and delete any reels you don't want in your podcast.
                </p>
              </div>

              <div>
                <h3 className="text-xl font-bold mb-3">Step 4 — Build the Podcast</h3>
                <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>./reelgrabber leoballar --build-podcast</code></pre>
                <p className="text-white/70 text-base mt-3">
                  ReelGrabber converts each MP4 to MP3, concatenates them into a medley, and writes
                  the final file to <code className="bg-black/20 px-1 rounded font-mono text-sm">data/leoballar/leoballar_medley.mp3</code>.
                </p>
              </div>
            </div>
          </section>

          {/* 4. Results */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              What You Get
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              The output is a single <code className="bg-black/20 px-1.5 py-0.5 rounded font-mono text-sm">.mp3</code> file
              with full ID3v2 metadata:
            </p>
            <ul className="space-y-2 text-white/80 text-lg">
              <li><strong className="text-white">Artist</strong> — the creator's Instagram username</li>
              <li><strong className="text-white">Album</strong> — auto-generated from the creator's full name</li>
              <li><strong className="text-white">Cover art</strong> — the creator's profile picture, upscaled</li>
              <li><strong className="text-white">Track number</strong> — sequential, chronological order</li>
            </ul>
            <p className="text-white/80 text-lg leading-relaxed mt-4">
              Drop the file into Apple Music, Doppler, VLC, or any audio player. It shows up as a
              proper album with artwork — indistinguishable from a commercially released podcast.
            </p>
          </section>

          {/* 5. FAQ */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-6">
              Frequently Asked Questions
            </h2>
            <div className="space-y-6">
              {[
                {
                  q: 'Does ReelGrabber work without an Instagram account?',
                  a: 'Yes, for public creators. ReelGrabber uses a headless browser to scroll public Reels pages — no login needed. For private accounts, you need an active session in Firefox.',
                },
                {
                  q: 'Will it download old reels or only recent ones?',
                  a: 'The FREE tier downloads the most recent 15 reels. PRO unlocks unlimited — it scrolls the full history. For creators with hundreds of reels, use --update to only fetch new content.',
                },
                {
                  q: 'Is the audio quality good?',
                  a: 'ReelGrabber performs direct stream extraction. The AAC audio track is copied from Instagram\'s CDN without re-encoding — 100% of the original quality is preserved.',
                },
                {
                  q: 'Can I use my own cover art?',
                  a: 'PRO users can pass --cover path/to/image.jpg to inject custom artwork. FREE users get the creator\'s profile picture auto-embedded.',
                },
                {
                  q: 'How do I keep my library up to date?',
                  a: 'Run ./reelgrabber leoballar --update (PRO only). It checks reels.json, fetches only new shortcodes, and rebuilds the podcast. No duplicates.',
                },
              ].map((item, i) => (
                <div key={i} className="border-t border-white/20 pt-6">
                  <h3 className="text-lg font-bold mb-2">{item.q}</h3>
                  <p className="text-white/70 leading-relaxed">{item.a}</p>
                </div>
              ))}
            </div>
          </section>

          {/* CTA */}
          <div className="mt-16 pt-12 border-t border-white/20 flex flex-col sm:flex-row gap-4">
            <Link href="/#pricing" className="flex-1 flex items-center justify-center bg-black text-white px-8 py-4 rounded-xl font-bold text-lg hover:bg-black/80 transition-colors">
              Try ReelGrabber Free
            </Link>
            <Link href="/how-it-works" className="flex-1 flex items-center justify-center border border-white/30 text-white px-8 py-4 rounded-xl font-bold text-lg hover:bg-white/10 transition-colors">
              How It Works
            </Link>
          </div>
        </div>
      </main>
    </>
  );
}
