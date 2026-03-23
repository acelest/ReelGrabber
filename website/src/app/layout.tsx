import type { Metadata } from "next";
import { GeistPixelSquare } from "geist/font/pixel";
import { Analytics } from "@vercel/analytics/next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ReelGrabber - Turn Reels into Podcasts",
  description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
  keywords: "instagram reels download mp3, instagram to podcast CLI, offline audio, reels to mp3 converter, podcast creation tool",
  authors: [{ name: "Aubin D.", url: "https://github.com/acelest" }],
  creator: "Aubin D.",
  publisher: "ReelGrabber",
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      "max-image-preview": "large",
      "max-snippet": -1,
      "max-video-preview": -1,
    },
  },
  openGraph: {
    title: "ReelGrabber - Turn Reels into Podcasts",
    description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
    url: "https://reelgrabber.dev",
    siteName: "ReelGrabber",
    images: [
      {
        url: "/assets/og-image.png",
        width: 1200,
        height: 630,
        alt: "ReelGrabber Preview",
      },
    ],
    locale: "en_US",
    type: "website",
  },
  twitter: {
    card: "summary_large_image",
    title: "ReelGrabber - Turn Reels into Podcasts",
    description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
    images: ["/assets/og-image.png"],
    creator: "@acelestdev",
  },
  icons: {
    icon: "/favicon.ico",
    shortcut: "/favicon-32x32.png",
    apple: "/apple-touch-icon.png",
  },
  verification: {
    google: "YOUR_GOOGLE_VERIFICATION_CODE", // Add after verifying in Search Console
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className="h-full antialiased"
      data-scroll-behavior="smooth"
    >
      <head>
        {/* Schema.org Structured Data */}
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@type": "SoftwareApplication",
              name: "ReelGrabber",
              description: "CLI tool to download Instagram Reels and convert them to offline MP3 podcast albums",
              url: "https://reelgrabber.dev",
              image: "https://reelgrabber.dev/assets/og-image.png",
              applicationCategory: "Multimedia",
              operatingSystem: ["Windows", "macOS", "Linux"],
              softwareVersion: "1.0.0",
              author: {
                "@type": "Person",
                name: "Aubin D.",
                url: "https://github.com/acelest",
              },
              offers: {
                "@type": "AggregateOffer",
                priceCurrency: "EUR",
                offers: [
                  {
                    "@type": "Offer",
                    name: "FREE Tier",
                    description: "15 reels from 1 creator, medley mode",
                    price: "0",
                    priceCurrency: "EUR",
                  },
                  {
                    "@type": "Offer",
                    name: "PRO Tier",
                    description: "Unlimited creators and reels, split album mode, custom covers",
                    price: "5",
                    priceCurrency: "EUR",
                    availability: "http://schema.org/InStock",
                  },
                ],
              },
              downloadUrl: "https://github.com/acelest/ReelGrabber",
              keywords: "instagram reels, mp3 converter, podcast, CLI, offline audio",
            }),
          }}
        />
        {/* FAQ Schema for Google Featured Snippets */}
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@type": "FAQPage",
              mainEntity: [
                {
                  "@type": "Question",
                  name: "Is ReelGrabber free?",
                  acceptedAnswer: {
                    "@type": "Answer",
                    text: "Yes. The FREE tier lets you download the last 15 reels from 1 creator and build a merged podcast file. PRO (€5 lifetime) unlocks unlimited creators, unlimited reels, split album mode, and custom cover art.",
                  },
                },
                {
                  "@type": "Question",
                  name: "Does ReelGrabber work on macOS, Linux, and Windows?",
                  acceptedAnswer: {
                    "@type": "Answer",
                    text: "Yes. ReelGrabber runs on all three platforms. You need Python 3.10+, ffmpeg, yt-dlp, and Firefox or Chrome installed. Setup takes under 10 minutes.",
                  },
                },
                {
                  "@type": "Question",
                  name: "Is it legal to download Instagram Reels?",
                  acceptedAnswer: {
                    "@type": "Answer",
                    text: "ReelGrabber is for personal, offline use only — like saving a webpage for later. It's your personal audio library, not for redistribution. Same model as yt-dlp, Downie, or Permute.",
                  },
                },
                {
                  "@type": "Question",
                  name: "What audio quality does ReelGrabber produce?",
                  acceptedAnswer: {
                    "@type": "Answer",
                    text: "ReelGrabber performs direct stream extraction — the original AAC audio from Instagram's CDN is preserved with zero re-compression loss. You get 100% of the original quality.",
                  },
                },
              ],
            }),
          }}
        />
      </head>
      <body className={`${GeistPixelSquare.className} font-sans min-h-full flex flex-col bg-surface text-on-surface`}>
        {children}
        <Analytics />
      </body>
    </html>
  );
}
