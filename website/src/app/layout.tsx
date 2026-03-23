import type { Metadata } from "next";
import { GeistPixelSquare } from "geist/font/pixel";
import { Analytics } from "@vercel/analytics/next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ReelGrabber — Stop Scrolling",
  description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
  openGraph: {
    title: "ReelGrabber — Stop Scrolling",
    description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
    url: "https://reelgrabber.app", // Adjust if different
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
    title: "ReelGrabber — Stop Scrolling",
    description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
    images: ["/assets/og-image.png"],
    creator: "@acelestcode", // Adjust if different
  },
  icons: {
    icon: "/favicon.ico",
    shortcut: "/favicon-32x32.png",
    apple: "/apple-touch-icon.png",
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
      <body className={`${GeistPixelSquare.className} font-sans min-h-full flex flex-col bg-surface text-on-surface`}>
        {children}
        <Analytics />
      </body>
    </html>
  );
}
