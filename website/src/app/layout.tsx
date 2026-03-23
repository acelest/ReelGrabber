import type { Metadata } from "next";
import { GeistPixelSquare } from "geist/font/pixel";
import "./globals.css";

export const metadata: Metadata = {
  title: "ReelGrabber — Stop Scrolling",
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
      className="h-full antialiased"
    >
      <body className={`${GeistPixelSquare.className} font-sans min-h-full flex flex-col bg-surface text-on-surface`}>
        {children}
      </body>
    </html>
  );
}
