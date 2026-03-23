import type { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'How to Listen to Instagram Reels Offline Without the App (2026) — ReelGrabber',
  description: 'Listen to Instagram creators offline — no app, no algorithm, no scroll. Download Reels as audio and play them in Apple Music, Spotify, or any podcast app.',
};

const schema = {
  '@context': 'https://schema.org',
  '@type': 'SoftwareApplication',
  name: 'ReelGrabber',
  applicationCategory: 'MultimediaApplication',
  operatingSystem: 'macOS, Linux, Windows',
  offers: { '@type': 'Offer', price: '5', priceCurrency: 'USD' },
  description: 'Listen to Instagram creators offline — download Reels as audio with perfect metadata.',
  url: 'https://reelgrabber.dev',
};

export default function ListenToInstagramOffline() {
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
            <span>Listen to Instagram Offline</span>
          </nav>

          <p className="text-sm text-white/50 uppercase tracking-widest mb-4">Guide · 2026</p>
          <h1 className="text-4xl md:text-5xl font-black tracking-tight leading-tight mb-6 uppercase">
            How to Listen to Instagram Reels Offline Without the App
          </h1>
          <p className="text-xl text-white/80 leading-relaxed mb-16 font-light">
            Instagram is a distraction machine. But some creators publish content that's genuinely
            worth your attention. This guide shows you how to pull that content out of the feed,
            convert it to audio, and listen offline — in your podcast app, your car, your headphones —
            completely detached from the algorithm.
          </p>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              The Problem: Instagram Isn't Built for Listening
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              Instagram's feed is engineered for engagement, not consumption. Every feature —
              autoplay, Stories, suggested Reels, the explore page — exists to keep your eyes
              on the screen. If you follow a creator for their knowledge, you're fighting the
              platform's design every single time you open the app.
            </p>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              There's no "save for offline" button. There's no way to follow a creator's audio-only
              feed. There's no way to sync their content to your podcast app. You either watch
              it live in the app — with all the distractions — or you miss it.
            </p>
            <p className="text-white/80 text-lg leading-relaxed">
              ReelGrabber breaks this dependency. It downloads a creator's full Reel library,
              extracts the audio, and gives you a clean offline MP3 you can listen to anywhere,
              any time, without opening Instagram.
            </p>
          </section>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              What You Need
            </h2>
            <div className="grid sm:grid-cols-2 gap-4">
              {[
                { title: 'Python 3.10+', desc: 'Already installed on most Macs and Linux systems.' },
                { title: 'ffmpeg', desc: 'For audio conversion. brew install ffmpeg on Mac.' },
                { title: 'yt-dlp', desc: 'For video downloading. pip install yt-dlp.' },
                { title: 'Firefox', desc: 'ReelGrabber uses your existing session. No separate login.' },
              ].map((item) => (
                <div key={item.title} className="bg-black/20 rounded-2xl p-5 border border-white/10">
                  <h3 className="font-black text-white mb-1">{item.title}</h3>
                  <p className="text-white/60 text-sm">{item.desc}</p>
                </div>
              ))}
            </div>
          </section>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Step 1: Download the Reels
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              Clone ReelGrabber, install dependencies, and point it at a creator's username.
            </p>
            <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>{`git clone https://github.com/acelest/ReelGrabber.git
cd ReelGrabber
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt && playwright install firefox

# Collect reel shortcodes from the creator's profile
./reelgrabber leoballar --collect

# Download all the videos
./reelgrabber leoballar --download`}</code></pre>
            <p className="text-white/70 text-base mt-3">
              Videos land in <code className="bg-black/20 px-1 rounded font-mono text-sm">videos/leoballar/</code>.
              Open the folder and delete anything you don't want to hear.
            </p>
          </section>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Step 2: Build the Offline Audio File
            </h2>
            <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>{`./reelgrabber leoballar --build-podcast`}</code></pre>
            <p className="text-white/80 text-lg leading-relaxed mt-4 mb-4">
              This runs the full ffmpeg pipeline:
            </p>
            <ol className="space-y-2 text-white/80 text-lg list-decimal list-inside">
              <li>Strips the AAC audio from each MP4 (no re-encoding)</li>
              <li>Concatenates all tracks into a single medley</li>
              <li>Embeds ID3v2 tags: artist, album title, cover art, track number</li>
              <li>Saves the final file to <code className="bg-black/20 px-1 rounded font-mono text-sm">data/leoballar/leoballar_medley.mp3</code></li>
            </ol>
          </section>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Step 3: Add to Your Podcast or Music App
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-6">
              The output is a standard MP3 with full ID3v2 metadata. You can add it to any app:
            </p>
            <div className="space-y-4">
              <div className="bg-black/20 rounded-2xl p-5 border border-white/10">
                <h3 className="font-black mb-2">Apple Music (macOS / iPhone)</h3>
                <p className="text-white/70 text-sm leading-relaxed">
                  Drag the MP3 into the Apple Music library. It appears as an album under the
                  creator's name with their profile picture as cover art. Sync to iPhone via iCloud.
                </p>
              </div>
              <div className="bg-black/20 rounded-2xl p-5 border border-white/10">
                <h3 className="font-black mb-2">Doppler (iOS)</h3>
                <p className="text-white/70 text-sm leading-relaxed">
                  Transfer the file via AirDrop or Files app. Doppler reads ID3v2 tags natively
                  and shows the album artwork. Great for offline listening.
                </p>
              </div>
              <div className="bg-black/20 rounded-2xl p-5 border border-white/10">
                <h3 className="font-black mb-2">VLC / foobar2000 (Desktop)</h3>
                <p className="text-white/70 text-sm leading-relaxed">
                  Drop the file in. Both apps read embedded metadata. Works instantly, no syncing needed.
                </p>
              </div>
              <div className="bg-black/20 rounded-2xl p-5 border border-white/10">
                <h3 className="font-black mb-2">Podcast apps (Overcast, Pocket Casts)</h3>
                <p className="text-white/70 text-sm leading-relaxed">
                  Use the "local files" feature. Both Overcast and Pocket Casts support importing
                  MP3 files from your Files app. The track plays like a regular podcast episode.
                </p>
              </div>
            </div>
          </section>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Keep Your Library Up to Date (PRO)
            </h2>
            <p className="text-white/80 text-lg leading-relaxed mb-4">
              With PRO, you can use <code className="bg-black/20 px-1.5 py-0.5 rounded font-mono text-sm">--update</code> to
              automatically fetch only new reels since your last download and rebuild the podcast.
            </p>
            <pre className="bg-black/30 rounded-xl p-4 font-mono text-sm overflow-x-auto text-white/90"><code>{`REELGRABBER_PRO=1 ./reelgrabber leoballar --update`}</code></pre>
            <p className="text-white/70 text-base mt-3">
              Add this to a cron job or scheduled task and your offline library stays in sync automatically.
            </p>
          </section>

          <section className="mb-14">
            <h2 className="text-2xl md:text-3xl font-black uppercase tracking-tight mb-4">
              Frequently Asked Questions
            </h2>
            <div className="space-y-6">
              {[
                {
                  q: 'Can I listen to Instagram offline on my iPhone?',
                  a: 'Yes. Build the podcast MP3 on your Mac, then transfer it to your iPhone via AirDrop, iCloud Drive, or USB. It plays in Apple Music, Doppler, or any local file player.',
                },
                {
                  q: 'Does this work without Wi-Fi or mobile data?',
                  a: 'Once the file is on your device, yes — 100% offline. No internet connection needed to play it.',
                },
                {
                  q: 'Can I listen to multiple creators at once?',
                  a: 'You can run ReelGrabber for multiple usernames separately, building one podcast file per creator. PRO users can use --all with creators.yaml to batch-process an entire list.',
                },
                {
                  q: 'How is this different from saving a Reel to Instagram Collections?',
                  a: 'Instagram Collections still require the app and an internet connection. If the creator deletes the reel, it disappears from your collection too. ReelGrabber gives you a permanent, offline copy.',
                },
              ].map((item, i) => (
                <div key={i} className="border-t border-white/20 pt-6">
                  <h3 className="text-lg font-bold mb-2">{item.q}</h3>
                  <p className="text-white/70 leading-relaxed">{item.a}</p>
                </div>
              ))}
            </div>
          </section>

          <div className="mt-16 pt-12 border-t border-white/20 flex flex-col sm:flex-row gap-4">
            <Link href="/#pricing" className="flex-1 flex items-center justify-center bg-black text-white px-8 py-4 rounded-xl font-bold text-lg hover:bg-black/80 transition-colors">
              Try ReelGrabber Free
            </Link>
            <Link href="/how-it-works" className="flex-1 flex items-center justify-center border border-white/30 text-white px-8 py-4 rounded-xl font-bold text-lg hover:bg-white/10 transition-colors">
              How It Works →
            </Link>
          </div>
        </div>
      </main>
    </>
  );
}
