# Handoff: Joel Varghese portfolio, next version

This file is a briefing for the AI (or developer) building the next version of Joel Varghese's marketing portfolio. It covers what exists, what Joel likes and dislikes, the research done so far, and what is still undecided.

Read all of it before you write any code.

---

## 0. The three rules that matter most

1. **Do not reuse the current design.** The live site and the repos below are the *previous* version. Take content, text, images, logos, case-study facts and links from them. Do **not** copy their layout, colours, fonts, components, animations or CSS. Joel wants a new face. If something in your build looks like the old site, change it.
2. **Do your absolute best on interaction, UI and UX.** This is a portfolio for a marketer, so the site itself is the first piece of work a client judges. Every part has to feel considered and work together: layout, typography, colour, motion, touch response, loading, navigation, case-study presentation, the contact flow, phone, tablet and desktop. It must feel smooth, look polished and be easy to use. "Good enough" is not the bar.
3. **Do not assume. Ask Joel.** Joel has corrected assumptions before (see section 6). If a decision is not written in this file, ask before building it. Never invent facts, figures, quotes, clients or results.

---

## 1. Links

| What | Link |
|---|---|
| Live site (previous version) | https://joelvarghese-hack.github.io/Marketing-Portfolio/ |
| Repo that GitHub Pages serves (branch `main`) | https://github.com/Joelvarghese-hack/marketing-portfolio |
| Working repo with full history (branch `claude/wonderful-ride-w83602`) | https://github.com/Joelvarghese-hack/Joel_Marketing_Portfolio/tree/claude/wonderful-ride-w83602 |
| Bitlane live website (a project) | https://joelvarghese-hack.github.io/Bitlane-Website/ |
| Aura Films live website (a project) | https://www.itsaurafilms.com |
| Aura Films Instagram | https://www.instagram.com/aura.filmsca |
| Design inspiration (structure only, see section 5) | https://manychat.com/report/ |

Both repos hold the same site. Use them as a **content and asset source only** (rule 1).

---

## 2. About Joel (content to carry over)

- **Who:** Joel Varghese, social media strategist and influencer marketing professional with an **MBA in Marketing**, based in **Kingston, Ontario, Canada**.
- **Positioning in his own words (from the current About section):** "A social media strategist and influencer marketing professional with an MBA in Marketing. I specialise in building authentic brand presence and connecting brands with the right creators to drive real results." and "I focus on creating ideas that are simple, clear, and actually connect with people. I enjoy working in the space where storytelling and design come together, building things that not only look good but also make sense and get results."
- **Contact shown on the site:** `joelvoffcial101@gmail.com` · `647 669 8325`
  - Note: "voffcial" may be a typo of "official". Joel confirmed this is the inbox he wants for the form. Ask him once more before launch.
- **Socials:**
  - LinkedIn: https://www.linkedin.com/in/joel-varghese-604a51184
  - Instagram: https://www.instagram.com/joelvarghese007
  - Facebook: https://www.facebook.com/profile.php?id=100008405078173
- **Services (current copy):**
  1. **Social Media Marketing:** platform-native content strategies, content calendars, growth on Instagram, TikTok and Facebook.
  2. **Influencer Marketing:** finding the right creators, managing collaborations, tracking impact.
  3. **Brand Strategy:** visual identity systems, brand playbooks, cohesive storytelling across touchpoints.
  - Other skills listed: Copywriting, Content Strategy.
- **Certificates (PDFs are in `assets/`):**
  1. Five Digital Marketing Strategies to Drive Conversions
  2. Hootsuite Platform Certificate
  3. Hootsuite Social Media Marketing Certificate
  4. Advertising on Facebook
- **Assets available in the repo:** Joel's portrait photo (`assets/joel-about-*.webp`), his personal logo, project logos, case-study images, project screenshots, design-work galleries, self-hosted fonts and favicons. Images already exist as WebP in 480 / 960 / 1600 px widths.

---

## 3. Projects (case studies)

All six live in `js/projects.js` in the repo, with full write-ups, images, stats and sections. Carry the **content** over; present it in a new way.

| # | Project | Category | Subtitle | Brand colour | Link |
|---|---|---|---|---|---|
| 1 | **Bitlane Relocations** | Web Design / Development | Premium marketing website for a Kingston moving company | `#231F20` | https://joelvarghese-hack.github.io/Bitlane-Website/ |
| 2 | **City of Kingston** | UX Research | Grants Management Portal | `#13508F` | `kingston-grants-portal.html` (prototype in the repo) |
| 3 | **Kasador** | Digital Marketing | Digital Marketing Plan | `#E2A12B` | none |
| 4 | **Sandy Pines Wildlife Centre** | Social Media Marketing | Social Media Marketing Plan · Spring Into Action | `#1F5A3A` | none |
| 5 | **Aura Films** | Branding / Website | Brand Identity & Website | `#3A2F25` | https://www.itsaurafilms.com + Instagram icon to https://www.instagram.com/aura.filmsca |
| 6 | **Design Work** | Visual Design | Logos, identities, posters, social and thumbnails | `#C6432A` | galleries in `assets/design-work/` |

Key figures per project (from the repo):
- **Bitlane:** 7 routes designed and built · 8 build phases · 39 logged commits.
- **City of Kingston:** 6 municipalities benchmarked · 5 staff interviews · 70% **target** reduction in incomplete applications.
- **Kasador:** +15% Spotify monthly listeners, +25% Instagram engagement, +30% organic website traffic, +20% live show attendance. These are **targets in a plan**, not achieved results.
- **Sandy Pines:** $10,000 Mother's Day fundraising **goal**, 25% Instagram engagement **target**, 15% Facebook follower growth (target).
- **Aura Films:** 5+ brand deliverables, 1 fully responsive live website, custom built with no template.

**Honesty rule:** most of these numbers are goals or targets. Always label them as such. Presenting a target as a result would be a misleading claim.

**Things Joel asked for that still apply to the projects, whatever the new design is:**
- Each case study opens with the **project's logo as its heading**, plus a short subtitle. No small label above it.
- Each project opens **on the same page** (no separate page load), with full details, and a shareable link per project (the old site used `#work/<id>`).
- Old URLs (`kingston.html`, `kasador.html`, `spwc.html`, `aurafilms.html`, `designwork.html`, `dw-*.html`) currently redirect to the matching case study. Keep them working.
- The first version showed projects as a fanned stack of brand-coloured cards with device mockups, looping sideways, where a click lifts a card out of the stack. Joel liked that **idea**. The new version needs its own take, not a copy.

---

## 4. Joel's design preferences (from the whole project history)

**Banned fonts.** Never use these, and avoid any font that reads as generic "AI default":
Inter, Space Grotesk, Bricolage Grotesque, Syne, Geist, Sora, Fraunces, Young Serif.

**Colour:**
- No purple. No gradients. No glow effects. Clean and neat.
- Every colour must have a reason. Joel asked for the emotion behind the choices, so be ready to explain each one in plain words.
- Project cards should use each **client's** colour, because the work belongs to them.

**Things Joel explicitly does not want:**
- Small labels or eyebrow text above headings ("H2s" in his words), anywhere: nav, sections, footer, case studies. Main titles only.
- Emojis.
- Number formats like "01/03". If numbering is used, a single big number like "01".
- Random floating orbs, blobs, cheap custom-cursor tricks.
- Anything he calls "AI slop": generic layouts, filler copy, invented stats, purple gradients, stock "modern startup" look.
- Em dashes in copy.

**Things Joel asked for and liked:**
- A hero that makes a strong first impression, with real space for "Portfolio" and his name.
- Elegant, readable numerals (he liked a refined italic serif style, not too cursive).
- "MBA, Marketing" shown as a travel-stamp style element.
- A logo strip or tools loop that runs **continuously** (no pause on hover), a bit fast, seamless with no gaps.
- The line "Click any card to explore the Project".
- Reveal animations, lazy loading, line-by-line title reveals, count-up numbers, layered depth. Motion should feel crafted.
- Footer layout he asked for: his logo at the top, nav links stacked, colourful social icons under them, then contact info, all left-aligned; his name in bold heavy type on the right; © 2026, Terms & Conditions, Privacy Policy.
- A back-to-top button on every screen size.
- Phone performance: he complained that touch response and image loading on mobile were poor and wants it to feel "120 Hz smooth". Budget for it: responsive images, no layout shift, only transform/opacity animations, no heavy filters on scroll, instant tap feedback, respect `prefers-reduced-motion`.

**Colour palettes Joel looked at (9 previews were built on the old layout; he has not picked one yet).** Ask him which one (or which mix) to use:

| # | Name | Main colours | Fonts tried |
|---|---|---|---|
| 1 | Creative Studio | Lemon `#FFF21A` · Charcoal `#171717` · Lavender `#A66BFF` | Montserrat Black + Thin |
| 2 | Built Different | Deep green-black `#06110C` · `#171717` · Off-white `#E8EFEA` · Red `#A31C1B` | Playfair Display + Jost |
| 3 | Bloom | Stone `#EAE6DE` · Blue `#226192` · Coral `#EF8557` | Jost + Archivo |
| 4 | Atlas | Sand `#E8E0D2` · Navy `#0E1D61` · Gold `#B89A5A` | Oswald + Libre Caslon Text |
| 5 | Lumora | Near-black teal `#031211` · Cream `#E8E4D3` · Teal `#00AEBB` | DM Serif Display + Jost |
| 6 | Blue Bloom | Navy `#021861` · Blue `#255DCE` · Off-white `#F3F1EC` · Red `#DE1110` | Bodoni Moda + Jost |
| 7 | Lumière | Champagne `#E8DCC6` · Taupe `#B7A89A` · Wine `#722F37` | Cormorant Garamond + Jost |
| 8 | Burnt Orange | Ivory `#E6D5BD` · Soft black `#101010` · Burnt orange `#D5360C` | (no font reference given) |
| 9 | Sage & Burgundy | Cream `#E8D2B5` · Sage `#A5A79B` · Burgundy `#590907` | (no font reference given) |

Palette 1 contains a lavender; given the "no purple" rule, check with Joel before using it.

---

## 5. The new direction: a problem-solving portfolio (not yet finalised)

Joel wants the next version to be **"how I will solve your problem"**, structured as a **5-step journey** the visitor scrolls or swipes through, inspired by how the ManyChat report is built.

### 5a. What to take from the ManyChat report (structure and interaction only)

Use it **only as design and interaction inspiration**. Its survey content and statistics are about creators and are not relevant to Joel's site. Do not quote its data.

How it is built (read from the page's own code):
- **A deck of cards, not a long page.** All slides sit in one horizontal row, moved by swipe, mouse wheel or arrow keys (a "coverflow" slider). On desktop the neighbouring cards tilt away (about 18°), shrink to about 80% and tuck behind the current card; wheel movement glides with momentum, then snaps. On phones: gentler tilt (about 10°), faster (0.3 s), one card per swipe.
- **Chapters with progress rings.** A chapter menu is always visible; each chapter button has a ring that fills as you move through it. Done chapters are marked, the current one is highlighted, and the URL updates to the current chapter.
- **Each chapter has its own background colour** and starts with a full cover card.
- **A small set of reusable card layouts:** text-only, chapter cover, quote, text + image, hero, shareable.
- **Chapter rhythm:** a question, one big number, a plain explanation, a real quote, then a one-line takeaway that hands off to the next chapter.
- **Highlighted key words** in a per-card accent colour; **bar charts** for numbers; a few **stickers** as decoration; **share-as-image** for cards (9:16, 4:3, 1:1); a **methodology** section at the end for trust.
- Tech they used: Webflow, Swiper 8, GSAP + ScrollTrigger, d3, snapdom. Joel's site is hand-coded, so rebuild the behaviour without Webflow.

### 5b. The 5-step idea (a draft, not approved)

A first draft proposed to Joel. He has **not** approved the step names or which problems lead. Confirm with him.

| Step | What happens | Proof from Joel's work |
|---|---|---|
| 1 · Diagnose | Audit where the business is now | City of Kingston: 6 cities benchmarked, 5 staff interviews |
| 2 · Know the audience | Define the specific customer | Kasador's "Indie Emma" persona; Sandy Pines' donor personas |
| 3 · Shape the message | Positioning and brand | Aura Films identity; Bitlane premium positioning |
| 4 · Reach & convert | Right channels, turn interest into action | Kasador retargeting + email plan; Sandy Pines campaign |
| 5 · Measure & grow | Track, test, improve | Project targets (labelled as targets) |

The contact form becomes the final chapter ("your turn").

### 5c. Verified Ontario research (checked against original sources, Oct 2026)

Use only these, and only with the source attached. Re-check anything older than a few months before launch.

**Ontario overall**
- 410,154 small employer businesses (1–99 employees), Dec 2024. Source: ISED, Key Small Business Statistics 2025.
- Small businesses are 97.9% of businesses with employees and employ 36.5% of workers. Source: Job Bank, Ontario economic scan.
- 68% of small businesses survive 5 years, 48.2% survive 10 (Canada-wide). Source: ISED.
- Ontario GDP grew 0.8% in 2025, 1.0% projected for 2026; unemployment 7.7% in 2025; US tariffs weighing on business. Source: Job Bank, Economic Scan Ontario 2026 (May 2026).
- Job change by region in 2025: Toronto +1.4%, Ottawa −1.2%, Kingston–Pembroke −0.7%, Northeast Ontario +3.4%. Source: Job Bank.

**Cities** (IRCC local economy profiles, page updated Sept 2026; figures appear to be from the 2021 census)

| City | Population | Main sectors (share of local jobs) | Income per resident | Immigrants among workers |
|---|---|---|---|---|
| Kingston | 172,546 | Health care, education, public administration (46%) | $55,554 | 12% |
| Brockville | 31,661 | Health care, retail, manufacturing (48%) | $49,614 | 8.0% |
| Peterborough | 128,624 | Health care, retail, construction (43%) | $52,523 | 8.4% |
| Kitchener-Waterloo | 575,847 | Manufacturing, retail, health care (40%) | $58,425 | 27% |
| Hamilton | 785,184 | Health care, retail, manufacturing (40%) | $61,401 | 26% |
| Toronto | 2,794,356 | Professional services, health care, retail (39%) | $69,155 | 49% |

Ottawa is not in that series. If Joel wants it, pull it from Statistics Canada so it compares on the same basis.

**Kingston tourism** (Tourism Kingston Q1 2026 report, dated April 10, 2026)
- Target markets: Toronto/GTA, Ottawa, Montreal, plus New York State as a new drive-to market.
- 27 in-house Reels and TikToks drew over 2.8 million views; a local "Insiders" creator program added 24 more videos.
- Their 2026 hooks were the 10th anniversary of The Tragically Hip's final concert and FIFA World Cup 26. The World Cup has now passed, so only use it as a past example.

**Consumer mood** (Abacus Data poll, published Oct 2, 2026, 1,479 Canadian adults)
- 77% intend to avoid US products; 61% have bought more Canadian goods (up from 53% in Feb 2025); 61% think Canadian-made goods cost more.

**Rules a marketer in Ontario works under** (worth showing: it signals professionalism)
- **CASL (anti-spam law):** commercial emails and texts need consent. Implied consent lasts 2 years after a purchase, 6 months after an inquiry. Every message must identify the sender and have a working unsubscribe. Penalties up to $10 million per violation for businesses. Verify details on the CRTC site.
- **Influencer disclosure:** Ad Standards updated its guidelines on Oct 8, 2025. #Ad is the preferred label; new guidance on AI and affiliate links.
- **Competition Act:** advertised prices must include mandatory fees; discount claims must be provable; environmental claims need proper testing behind them.
- **Privacy:** PIPEDA is still the law. Bill C-36 (its proposed replacement) was introduced on June 15, 2026 and had not passed as of Oct 2026. Re-check its status.

**Sources**
- ISED, Key Small Business Statistics 2025: https://ised-isde.canada.ca/site/sme-research-statistics/en/node/439
- Job Bank, Economic Scan Ontario 2026: https://ab.jobbank.gc.ca/trend-analysis/job-market-reports/ontario/environmental-scan
- IRCC local economy profiles:
  - Kingston: https://www.canada.ca/en/immigration-refugees-citizenship/campaigns/immigration-matters/local-economies/kingston.html
  - Toronto: https://www.canada.ca/en/immigration-refugees-citizenship/campaigns/immigration-matters/local-economies/toronto.html
  - Brockville: https://www.canada.ca/en/immigration-refugees-citizenship/campaigns/immigration-matters/local-economies/brockville.html
  - Peterborough: https://www.canada.ca/en/immigration-refugees-citizenship/campaigns/immigration-matters/local-economies/peterborough.html
  - Hamilton: https://www.canada.ca/en/immigration-refugees-citizenship/campaigns/immigration-matters/local-economies/hamilton.html
  - Kitchener-Waterloo: https://www.canada.ca/en/immigration-refugees-citizenship/campaigns/immigration-matters/local-economies/waterloo.html
- Tourism Kingston Q1 2026 report: https://www.visitkingston.ca/media/documents/quarterly-reports/2026/Q1-QuarterlyReport-2026.pdf
- Global News / Abacus Data, Oct 2026: https://globalnews.ca/news/12085306/buy-canadian-19-months-trade-war/
- BDC, Canada's anti-spam legislation: https://www.bdc.ca/en/articles-tools/marketing-sales-export/marketing/anti-spam-legislation-what-you-need-to-do-now
- Ad Standards Influencer Disclosure Guidelines (Oct 2025): https://adstandards.ca/wp-content/uploads/Ad-Standards-Influencer-Marketing-Disclosure-Guidelines-2025-10-08.pdf
- Competition Bureau, June 2024 amendments: https://competition-bureau.canada.ca/en/how-we-foster-competition/education-and-outreach/guide-june-2024-amendments-competition-act
- Gowling WLG, Bill C-36: https://gowlingwlg.com/en/insights-resources/articles/2026/ottawa-tables-long-awaited-federal-privacy-reform-legislation

**Data not to use:** ManyChat's survey numbers (about creators, global, not Ontario) and social-media user counts for Canada (ad-platform estimates that could not be confirmed at the source).

### 5d. Marketing terms Joel wants explained on or behind the site

Standard definitions, not research findings. Typical workflow: **audit → audience → message → channels → measure.**
- **Audit:** where the business stands now. **ICP / persona:** the specific customer you target. **Positioning:** why a customer picks this business over others.
- **Funnel:** awareness → consideration → conversion → loyalty, or AARRR (acquisition, activation, retention, referral, revenue).
- **Measures:** KPI (the main number you track), CTR (share who click), conversion rate (share who act), CAC (cost to win a customer), LTV (what a customer is worth over time), ROAS (revenue per ad dollar), A/B test (compare two versions), UTM tags (link labels showing where visitors came from).
- Specific tactics have **not** been chosen yet; they depend on which problems Joel picks.

---

## 6. Open questions: ask Joel before building

These were asked and are **still unanswered**:
1. **Target client:** local small businesses, tourism and hospitality, nonprofits, creators, or something else?
2. **The 5 problems / steps:** which problems should the steps cover? Approve or change the draft in 5b.
3. **Format:** a real card deck like ManyChat (swipe card by card), or normal scrolling that borrows only the chapter menu, progress rings and big-number cards?
4. **Cities:** Kingston only, or Kingston plus others from the table? Add Ottawa?
5. **Visual elements:** Joel said he would send specific visual elements to use. Wait for them.
6. **Palette:** which of the 9 palettes (or a new one)?
7. **Contact email:** confirm `joelvoffcial101@gmail.com` is correct.

How Joel corrected earlier work, so you don't repeat it:
- When asked to study the ManyChat page for its **design**, the previous assistant pulled its **survey data** into the research. Joel's reply: use it for design patterns only, "always double check with me… no assumptions".
- He wants relevant, sourced information, no filler, and no made-up numbers.

---

## 7. Technical notes and what already works

- **Hosting:** static HTML/CSS/JS on GitHub Pages, served from `main` of `Joelvarghese-hack/marketing-portfolio`. Keep the URL https://joelvarghese-hack.github.io/Marketing-Portfolio/ so shared links keep working.
- **Contact form:** wired to **Web3Forms** (`https://api.web3forms.com/submit`), but the access key is **still empty** (`WEB3FORMS_KEY = ''` in `js/site.js`). Joel has to create the key himself at https://web3forms.com with the inbox email (a human check blocks automation). Until then the form tells visitors to email him directly. Check the JSON `success` field, not just the HTTP status. The earlier service, FormSubmit, was unreliable (it was down for days).
- **Privacy and cookies:** the current site sets no cookies and uses no analytics, so it needs no cookie banner (general reading of PIPEDA / GDPR; not legal advice). The Privacy Policy names Web3Forms and GitHub Pages and states no cookies are used. If you add analytics or any third-party embed, update the policy and add consent. Keep Terms & Conditions and Privacy Policy (Ontario law, © 2026).
- **Fonts are self-hosted** so a visit contacts no third party. Keep it that way, or update the privacy policy.
- **Image protection:** the old site blocks right-click saving of images. Do not block Ctrl+S / Ctrl+U / Ctrl+P; Joel agreed that made the site feel broken.
- **Known external issue:** an earlier version of the Aura Films site on GitHub Pages had broken asset paths. Aura now lives at itsaurafilms.com, so only link there.
- **Bitlane:** Bitlane's project report says the site had not been launched for the client yet. Confirm with Joel that it is fine to show publicly.

### Quality bar before anything goes live
- Show Joel a **preview link first** and get approval before pushing to the live repo. This is how he has worked throughout.
- Test at least 320, 360, 390, 430, 768, 820, 1024, 1180, 1440 and 1920 px wide: no sideways scroll, no overlapping or clipped text, tap targets at least 44 px, no console errors, no broken images or links.
- Test on a throttled phone profile: smooth scrolling, fast first image, no layout shift.
- Keyboard and screen-reader basics: focus states, alt text, semantic headings, reduced-motion support.
- Every number on the page traceable to a project file or a source in section 5c.

---

## 8. History in brief (what was done before, for context only)

1. Rebuilt the original portfolio into a new design (paper / ink / red editorial look), added the Bitlane case study, and published it.
2. Iterations: removed small labels, bigger hero, removed hero stack, big italic numerals, MBA travel stamp, continuous tools loop, footer links and legal pages, cookie question answered.
3. Phone and tablet fixes and a back-to-top button.
4. Contact form moved from FormSubmit to Web3Forms (key pending); Aura Films link and Instagram updated.
5. Motion layer: reveals, lazy loading, count-ups, "In Numbers" section.
6. Mobile performance pass (images from about 4.7 MB to about 1 MB on a phone, smoother scrolling), logo headers in case studies, new footer.
7. Nine palette previews built (section 4); none chosen yet.
8. ManyChat design study and Ontario research (section 5).

Again: all of this is the **previous** design. Use the content; design the next version fresh.
