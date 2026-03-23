# ReelGrabber — SEO Optimization Pack

**Generated:** 2026-03-23 19:23 GMT+5:30  
**Landing page:** https://reel-grabber.vercel.app/  
**Status:** Ready for implementation

---

## 📋 SEO AUDIT RESULTS

### ✅ What's Good
- Clear value proposition ("Your favorite creators. No scroll. Just audio.")
- Proper heading hierarchy (h2, h3)
- FAQ section (good for snippets)
- CTA visible (GitHub link, Gumroad link)
- Mobile-friendly layout (implied)

### ❌ What's Missing (CRITICAL)
1. **Meta description** — helps Google display rich snippet
2. **Meta keywords** — targets search intent
3. **Schema.json** — product + software + FAQ
4. **Sitemap.xml** — helps Google index
5. **Robots.txt** — crawl instructions
6. **Open Graph tags** — social sharing preview
7. **Canonical tag** — avoid duplicate content issues

---

## 🔧 CODE TO ADD TO YOUR LANDING PAGE

### 1️⃣ HEAD SECTION (Meta Tags + Open Graph)

**ADD THIS to `<head>` section:**

```html
<!-- SEO Meta Tags -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Turn Instagram Reels into perfectly tagged offline MP3 podcasts. Zero distractions, 100% local. FREE tier: 15 reels. PRO: €5 lifetime unlimited creators.">
<meta name="keywords" content="instagram reels download, mp3 converter, podcast CLI, offline audio, instagram to mp3, reels to podcast, audio archiving">
<meta name="author" content="Aubin D.">
<meta name="robots" content="index, follow">
<meta name="language" content="English">
<meta name="revisit-after" content="7 days">

<!-- Open Graph / Social Media Preview -->
<meta property="og:type" content="website">
<meta property="og:url" content="https://reel-grabber.vercel.app/">
<meta property="og:title" content="ReelGrabber — Your favorite creators. No scroll. Just audio.">
<meta property="og:description" content="Turn Instagram Reels into offline MP3 podcasts. CLI tool for macOS, Linux, Windows.">
<meta property="og:image" content="https://reel-grabber.vercel.app/og-image.png">
<meta property="og:site_name" content="ReelGrabber">

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:url" content="https://reel-grabber.vercel.app/">
<meta name="twitter:title" content="ReelGrabber — Turn Reels into Podcasts">
<meta name="twitter:description" content="CLI tool to convert Instagram Reels to offline MP3 albums with perfect metadata.">
<meta name="twitter:image" content="https://reel-grabber.vercel.app/og-image.png">

<!-- Canonical (avoid duplicate content issues) -->
<link rel="canonical" href="https://reel-grabber.vercel.app/">

<!-- Structured Data (JSON-LD) -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "ReelGrabber",
  "description": "CLI tool to download Instagram Reels and convert them to offline MP3 podcast albums",
  "url": "https://reel-grabber.vercel.app/",
  "image": "https://reel-grabber.vercel.app/og-image.png",
  "applicationCategory": "Multimedia",
  "operatingSystem": ["Windows", "macOS", "Linux"],
  "softwareVersion": "1.0.0",
  "author": {
    "@type": "Person",
    "name": "Aubin D.",
    "url": "https://github.com/acelest"
  },
  "offers": {
    "@type": "AggregateOffer",
    "priceCurrency": "EUR",
    "offers": [
      {
        "@type": "Offer",
        "name": "FREE Tier",
        "description": "15 reels from 1 creator, medley mode",
        "price": "0",
        "priceCurrency": "EUR"
      },
      {
        "@type": "Offer",
        "name": "PRO Tier",
        "description": "Unlimited creators and reels, split album mode, custom covers",
        "price": "5",
        "priceCurrency": "EUR",
        "availability": "http://schema.org/InStock"
      }
    ]
  },
  "downloadUrl": "https://github.com/acelest/ReelGrabber",
  "keywords": "instagram reels, mp3 converter, podcast, CLI, offline audio"
}
</script>

<!-- FAQ Schema (for Google Featured Snippet) -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is ReelGrabber free?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. The FREE tier lets you download the last 15 reels from 1 creator and build a merged podcast file. PRO ($5 lifetime) unlocks unlimited creators, unlimited reels, split album mode, and custom cover art."
      }
    },
    {
      "@type": "Question",
      "name": "Does ReelGrabber work on macOS, Linux, and Windows?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. ReelGrabber runs on all three platforms. You need Python 3.10+, ffmpeg, yt-dlp, and Firefox or Chrome installed. Setup takes under 10 minutes."
      }
    },
    {
      "@type": "Question",
      "name": "Is it legal to download Instagram Reels?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ReelGrabber is for personal, offline use only — like saving a webpage for later. It's your personal audio library, not for redistribution. Same model as yt-dlp, Downie, or Permute."
      }
    },
    {
      "@type": "Question",
      "name": "What audio quality does ReelGrabber produce?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ReelGrabber performs direct stream extraction — the original AAC audio from Instagram's CDN is preserved with zero re-compression loss. You get 100% of the original quality."
      }
    }
  ]
}
</script>
```

---

### 2️⃣ SITEMAP.XML

**CREATE: `/public/sitemap.xml`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://reel-grabber.vercel.app/</loc>
    <lastmod>2026-03-23</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://reel-grabber.vercel.app/#faq</loc>
    <lastmod>2026-03-23</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
</urlset>
```

---

### 3️⃣ ROBOTS.TXT

**CREATE: `/public/robots.txt`**

```
User-agent: *
Allow: /
Disallow: /admin/
Disallow: /*.json$

Sitemap: https://reel-grabber.vercel.app/sitemap.xml

# Crawl delay (be nice to servers)
Crawl-delay: 1
```

---

## 📊 KEYWORD STRATEGY

### Primary Keywords (High Intent)
- `instagram reels download mp3`
- `instagram to podcast CLI`
- `offline instagram audio`
- `reels to mp3 converter`

### Secondary Keywords (Discovery)
- `instagram audio extraction`
- `podcast creation tool`
- `content archiving`
- `CLI mp3 converter`

### Long-tail Keywords (Niche)
- `how to convert instagram reels to mp3`
- `best tool to download instagram reels`
- `self-hosted instagram archiver`
- `offline podcast from instagram`

**Implementation:**
- H1: "Turn Instagram Reels into perfectly tagged offline MP3 podcasts"
- H2: "High-Fidelity Offline Audio" (target: "offline")
- H2: "Zero Friction Setup" (target: "CLI")
- FAQ: Use long-tail questions

---

## 🔍 GOOGLE SEARCH CONSOLE SETUP (YOU DO THIS)

### Step 1: Verify Domain
1. Go to: https://search.google.com/search-console
2. Click "Add property"
3. Enter: `https://reel-grabber.vercel.app/`
4. Choose "URL prefix" method
5. Add verification meta tag (from Google) to your `<head>`

### Step 2: Submit Sitemap
1. Click "Sitemaps" in left menu
2. Add: `https://reel-grabber.vercel.app/sitemap.xml`
3. Click "Submit"

### Step 3: Monitor
- Check "Coverage" for indexing status
- Check "Performance" for search impressions
- Check "Enhancement" for rich snippet validation

---

## 📈 GOOGLE SEARCH RANKING TIMELINE

**Week 1-2:** Site indexed (may take 2-7 days)  
**Week 3-4:** Appears for branded searches ("ReelGrabber")  
**Week 4-8:** Appears for primary keywords ("instagram reels mp3")  
**Week 8+:** Ranking for long-tail keywords (organic traffic grows)

**Accelerators:**
- ✅ Backlinks from GitHub (mention in README)
- ✅ Social shares (Reddit posts = traffic signal)
- ✅ Fresh content (blog posts, changelog)
- ✅ User engagement (clicks, dwell time)

---

## 🚀 IMPLEMENTATION CHECKLIST

- [ ] Add meta tags to `<head>` (copy-paste above)
- [ ] Create `/public/sitemap.xml`
- [ ] Create `/public/robots.txt`
- [ ] Deploy to Vercel (automatic if using Git)
- [ ] Verify domain in Google Search Console
- [ ] Submit sitemap to Google Search Console
- [ ] Monitor indexing status (1-7 days)
- [ ] Check "Performance" tab daily for impressions

---

## 🎯 LONG-TERM SEO STRATEGY (Post 50 Sales)

1. **Blog:** Write "How to Archive Instagram Creators" (2000 words)
2. **Case Studies:** "How marketers use ReelGrabber" (user stories)
3. **Comparison:** "ReelGrabber vs yt-dlp" (capture searches)
4. **Guides:** "CLI setup guide for beginners" (long-tail traffic)

**Timeline:** Start in Week 4 (after Reddit momentum validates product)

---

## 📝 NOTES

- Schema.json helps Google understand what ReelGrabber IS (software, not blog)
- FAQ schema helps you rank for "Is ReelGrabber free?" type queries
- Open Graph tags improve sharing on Twitter, Reddit, Discord (crucial for launch)
- Sitemap + robots.txt = faster indexing

**Result:** First 50 sales via Reddit + organic search (6-8 weeks later).

---

**Ready to implement?** Deploy now, monitor in Search Console.
