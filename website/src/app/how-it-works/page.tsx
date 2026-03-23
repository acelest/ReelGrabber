import type { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'How ReelGrabber Works — Instagram Reels to MP3 Converter',
  description: 'Learn how ReelGrabber converts Instagram Reels into offline MP3 podcast albums with perfect ID3 tags and cover art. Works on macOS, Linux, and Windows.',
};

const schema = {
  '@context': 'https://schema.org',
  '@type': 'SoftwareApplication',
  name: 'ReelGrabber',
  applicationCategory: 'MultimediaApplication',
  operatingSystem: 'macOS, Linux, Windows',
  offers: {
    '@type': 'Offer',
    price: '5',
    priceCurrency: 'USD',
  },
  description:
    'CLI tool that converts Instagram Reels into offline MP3 podcast albums with perfect metadata and cover art.',
  url: 'https://reelgrabber.dev',
};

export default function HowItWorks() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
      />
      <main className="min-h-screen bg-[#f97316] text-white font-sans">
        <div className="max-w-[800px] mx-auto px-6 py-20">

          {/* Breadcrumb */}
          <nav className="text-sm text-white/50 mb-10">
            <Link href="/" className="hover:text-white transition-colors">Home</Link>
            <span className="mx-2">/</span>
            <span>How It Works</span>
          </nav>

          <h1 className="text-4xl md:text-5xl font-black tracking-tight leading-tight mb-6 uppercase">
            How ReelGrabber Converts Instagram Reels to Podcast Albums
          </h1>
          <p className="text-xl text-white/80 leading-relaxed mb-16 font-light">
            ReelGrabber is an open-source CLI tool that turns any Instagram creator&apos;s Reels into
            a fully offline, perfectly tagged MP3 podcast — in a single command. No app, no cloud,
            no subscription. Just audio.
          </p>

          {/* Section 1 */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              What It Does
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              Most people follow creators on Instagram for the insight, not the aesthetic. But the
              feed is a slot machine — every scroll buries the content you actually want. ReelGrabber
              solves this by extracting the <strong>audio layer</strong> from Instagram Reels and
              assembling it into a proper podcast file, complete with ID3v2 metadata, cover art, and
              track numbers.
            </p>
            <p className="text-white/80 text-lg leading-relaxed">
              The result is an <code className="bg-black/20 px-1.5 py-0.5 rounded text-white font-mono text-sm">.mp3</code> file that appears in Apple Music, VLC, Doppler, or any podcast app
              as a clean, browsable album — exactly like a real podcast. You can listen while
              commuting, working out, or cooking, without touching Instagram at all.
            </p>
          </section>

          {/* Section 2 */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              How It Works Technically
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-6">
              The tool is a Python 3 script with four distinct stages:
            </p>
            <ol className="space-y-6 text-white/80 text-lg leading-relaxed">
              <li>
                <strong className="text-white">1. Collect</strong> — A headless Playwright browser
                session scrolls the creator&apos;s <code className="bg-black/20 px-1.5 py-0.5 rounded font-mono text-sm">/reels/</code> page and extracts all
                shortcodes. No API key required. Works with your existing Firefox profile.

                <pre className="mt-3 bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto"><code>./reelgrabber leoballar --collect</code></pre>
              </li>
              <li>
                <strong className="text-white">2. Download</strong> — <code className="bg-black/20 px-1.5 py-0.5 rounded font-mono text-sm">yt-dlp</code> fetches
                each reel using the creator&apos;s CDN URL. ReelGrabber performs <strong>direct stream
                extraction</strong> — the original AAC audio is preserved with zero re-compression.
                <pre className="mt-3 bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto"><code>./reelgrabber leoballar --download</code></pre>
              </li>
              <li>
                <strong className="text-white">3. Filter (you control)</strong> — Open the
                <code className="bg-black/20 px-1.5 py-0.5 rounded font-mono text-sm mx-1">videos/leoballar/</code>
                folder. Delete any reels you don&apos;t want — promotions, irrelevant content, anything.
                This is intentional. You curate your own feed.
              </li>
              <li>
                <strong className="text-white">4. Build Podcast</strong> — <code className="bg-black/20 px-1.5 py-0.5 rounded font-mono text-sm">ffmpeg</code> converts
                each MP4 to MP3, concatenates them into a medley, and embeds ID3v2 tags: artist
                name, album title, track number, and cover art upscaled from the creator&apos;s profile
                picture.
                <pre className="mt-3 bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto"><code>./reelgrabber leoballar --build-podcast</code></pre>
              </li>
            </ol>
          </section>

          {/* Section 3 */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Why Local-First?
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              Every existing Instagram Reels downloader either requires a web upload (your content
              goes through a stranger's server), enforces rate limits, charges a monthly subscription,
              or breaks every time Instagram updates its frontend.
            </p>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              ReelGrabber runs <strong>entirely on your machine</strong>. It reads your existing
              Firefox or Chrome cookie store — the same session you use to browse Instagram — so
              there is no login prompt, no API token, and no cloud dependency. Your data never
              leaves your computer.
            </p>
            <p className="text-white/80 text-lg leading-relaxed">
              This also means zero API rate-limiting. Instagram sees your requests as normal browser
              activity because they <em>are</em> normal browser activity — just automated.
            </p>
          </section>

          {/* Section 4 */}
          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Supported Platforms
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-6">
              ReelGrabber is a Python 3 script. It runs anywhere Python runs:
            </p>
            <ul className="space-y-3 text-white/80 text-lg">
              <li className="flex items-start gap-3">
                <span className="text-white font-bold w-24 shrink-0">macOS</span>
                <span>Intel and Apple Silicon. Tested on macOS 13+. Homebrew or pyenv recommended for Python.</span>
              </li>
              <li className="flex items-start gap-3">
                <span className="text-white font-bold w-24 shrink-0">Linux</span>
                <span>Ubuntu, Debian, Arch, Fedora. Any distro with Python 3.10+ and ffmpeg available.</span>
              </li>
              <li className="flex items-start gap-3">
                <span className="text-white font-bold w-24 shrink-0">Windows</span>
                <span>Works via WSL2 (recommended) or natively with Python for Windows + Chocolatey ffmpeg.</span>
              </li>
            </ul>
            <p className="mt-6 text-white/60 text-base">
              External dependencies: <code className="bg-black/20 px-1 rounded font-mono text-sm">yt-dlp</code>,{' '}
              <code className="bg-black/20 px-1 rounded font-mono text-sm">ffmpeg</code>,{' '}
              <code className="bg-black/20 px-1 rounded font-mono text-sm">playwright</code> with the Firefox driver.
              Full setup instructions on{' '}
              <a href="https://github.com/acelest/ReelGrabber" className="text-white underline underline-offset-4 decoration-white/30 hover:decoration-white transition-colors">
                GitHub
              </a>.
            </p>
          </section>

          {/* CTA */}
          <div className="mt-20 pt-12 border-t border-white/20 flex flex-col sm:flex-row gap-4">
            <Link href="/#pricing" className="flex-1 flex items-center justify-center bg-black text-white px-8 py-4 rounded-xl font-bold text-lg hover:bg-black/80 transition-colors">
              Get ReelGrabber Free
            </Link>
            <Link href="/" className="flex-1 flex items-center justify-center border border-white/30 text-white px-8 py-4 rounded-xl font-bold text-lg hover:bg-white/10 transition-colors">
              Back to Home
            </Link>
          </div>
        </div>
      </main>
    </>
  );
}
