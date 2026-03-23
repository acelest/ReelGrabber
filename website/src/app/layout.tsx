import type { Metadata } from "next";
import { GeistPixelSquare } from "geist/font/pixel";
import "./globals.css";

export const metadata: Metadata = {
  title: "ReelGrabber - Stop scrolling. Start listening.",
  description: "Turn Instagram Reels into perfectly tagged, fully offline podcast albums. Zero distractions, 100% control.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${GeistPixelSquare.variable} h-full antialiased`}
    >
      <body className={`${GeistPixelSquare.className} min-h-full flex flex-col`}>{children}</body>
    </html>
  );
}
