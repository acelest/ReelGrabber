import type { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: 'Blog — ReelGrabber',
  description: 'Guides and tutorials on downloading Instagram Reels as offline podcast albums. Tips, comparisons, and how-tos for audiophiles.',
};

const posts = [
  {
    slug: 'extract-audio-from-instagram-video',
    title: 'How to Extract Audio from Instagram Videos (Free, 2026)',
    description: 'The complete guide to extracting audio from any Instagram video or Reel. 3 methods ranked by quality, privacy, and ease of use.',
    tag: 'Guide',
    readTime: '7 min',
  },
  {
    slug: 'instagram-audio-downloader',
    title: 'Instagram Audio Downloader: Download Any Reel as MP3 (2026)',
    description: 'The best Instagram audio downloader in 2026. Download Reels as MP3 with ID3 tags, cover art, and zero quality loss. Free & open-source.',
    tag: 'Guide',
    readTime: '7 min',
  },
  {
    slug: 'listen-to-instagram-offline',
    title: 'How to Listen to Instagram Reels Offline Without the App (2026)',
    description: 'No app, no algorithm, no scroll. Download Instagram Reels as audio and play them in Apple Music, Doppler, or any podcast app — fully offline.',
    tag: 'Guide',
    readTime: '8 min',
  },
  {
    slug: 'instagram-reels-to-podcast',
    title: 'How to Turn Instagram Reels Into a Podcast (2026 Guide)',
    description: 'A complete step-by-step walkthrough to convert Instagram Reels from any public creator into a clean, offline podcast album with proper metadata and cover art.',
    tag: 'Tutorial',
    readTime: '8 min',
  },
  {
    slug: 'best-instagram-audio-tools',
    title: 'Best Tools to Download Instagram Reels as Audio (2026)',
    description: 'ReelGrabber vs yt-dlp vs online tools vs manual methods. An honest comparison covering metadata quality, batch support, privacy, and podcast output.',
    tag: 'Comparison',
    readTime: '6 min',
  },
];

export default function BlogIndex() {
  return (
    <main className="min-h-screen bg-[#f97316] text-white font-sans">
      <div className="max-w-[800px] mx-auto px-6 py-20">

        <nav className="text-sm text-white/50 mb-10">
          <Link href="/" className="hover:text-white transition-colors">Home</Link>
          <span className="mx-2">/</span>
          <span>Blog</span>
        </nav>

        <h1 className="text-4xl md:text-5xl font-black tracking-tight leading-tight mb-4 uppercase">
          Blog
        </h1>
        <p className="text-xl text-white/70 font-light mb-16">
          Guides, tutorials, and comparisons on offline Instagram listening.
        </p>

        <div className="space-y-6">
          {posts.map((post) => (
            <Link
              key={post.slug}
              href={`/blog/${post.slug}`}
              className="group block bg-black/10 hover:bg-black/20 border border-white/20 rounded-2xl p-6 sm:p-8 transition-all hover:-translate-y-0.5"
            >
              <div className="flex items-center gap-3 mb-3">
                <span className="text-xs uppercase tracking-widest text-white/50 bg-white/10 px-2.5 py-1 rounded-full">{post.tag}</span>
                <span className="text-xs text-white/30">{post.readTime} read</span>
              </div>
              <h2 className="text-xl sm:text-2xl font-black leading-tight mb-3 group-hover:text-white transition-colors">
                {post.title}
              </h2>
              <p className="text-white/60 leading-relaxed text-base">
                {post.description}
              </p>
              <div className="mt-4 text-sm text-white/40 group-hover:text-white/70 transition-colors font-medium">
                Read article →
              </div>
            </Link>
          ))}
        </div>

        <div className="mt-16 pt-10 border-t border-white/20">
          <Link href="/" className="text-white/50 hover:text-white transition-colors text-sm">
            ← Back to Home
          </Link>
        </div>
      </div>
    </main>
  );
}
