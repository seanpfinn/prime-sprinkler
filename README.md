# Prime Sprinkler — redesign proposal

[![Prime Sprinkler social preview: the badge keyline draws, the logo drops in, "Staten Island sprinklers, done like our own yard." rises line by line, the crew photo springs into its frame, the 51-seasons sticker counts up, the logo's grass grows along the bottom, the services ticker scrolls and the mobile tab bar rises in](og/og-preview.gif)](og/og-video.mp4)

<sub>Social preview video, 1200×630 at 60 fps. Click for the full-quality mp4.</sub>

A single-file concept homepage for **primesprinkler.com**, the website of Prime Sprinkler, a family-owned lawn sprinkler company at 355 Livermore Ave, Staten Island, serving customers since 1975 ((718) 605-9685, Primesprinklerllc@gmail.com, Mon–Sat 7–4, Sun 7–1).

**Live preview:** https://prime-sprinkler.vercel.app/

## Concept

**The good stuff is underground.** Prime's real edge is buried where nobody looks: Type L copper, pressure vacuum breakers, hand-fabricated manifolds, Schedule 40 sleeves bored under the driveway, and a Line-Ward puller that leaves the lawn almost untouched. So the site does two things: it turns the logo itself into the page, and near the end it cuts a Staten Island yard open in section.

- **Hero = the badge, blown up.** The live logo is a black rounded badge with a cream keyline, red PRIME, script *Sprinkler*, a grass silhouette and a LAWN IRRIGATION band. The hero is that badge at page scale: ink panel, cream keyline, the logo's own grass (cut from the traced logo, not redrawn) growing along the bottom, and a services band where LAWN IRRIGATION sits. Inside: the headline in their voice ("treating every property as if it were our own" → *Staten Island sprinklers, done like our own yard.*), the crew-and-van photo from their gallery with the sprinklers running, and a red sticker that counts up to the seasons since 1975 (computed from today's date).
- **"What do you need?"** Four situation tabs (A new system · Something's not working · Opening or closing the season · Crossing a driveway) built from the inner pages, with the "what's included" lists, timing and FAQ facts that are currently buried. Hero chips jump to the matching tab; each tab's CTA preselects the service in the estimate form.
- **The Line-Ward puller** gets its own section with their four job videos (hotlinked from their origin, click to play).
- **Better parts where the system actually matters** (their phrase): a spec table of what Prime installs vs. what it doesn't, beside their copper manifold photos.
- **Your yard, in section (set piece).** An SVG cross-section of a front yard: city water into the basement, Type L copper out to a pressure vacuum breaker on the wall, a hand-built manifold, two zone lines through a Schedule 40 sleeve under the driveway, pop-up heads, and a Rachio on the front wall. Two sequences, each mapped to the real steps on their seasonal page:
  - *Spring start-up:* snow and frost clear, water pressurizes main → copper → PVB → manifold → each zone, heads pop and spray, inspection rings pulse, coverage widens, the Rachio reads SPRING.
  - *Winterization:* the shutoff turns, sprays stop, compressed air (white dots) pushes the water out of each zone and puffs from the heads, heads retract, the PVB gets its cover, frost descends and snow falls.
  It plays the season that fits today's date (New York time) when it scrolls into view; buttons switch or replay. A numbered legend explains each part.

**Carried over from the live brand:** the real logo (traced from the site's header image into a three-color SVG), its black/cream/red, the grass silhouette, the badge shape, the phone-first CTA, and their own phrases ("The difference is in who shows up and what gets installed," "Better parts where the system actually matters," "Need sprinkler service without the runaround?", "Real sprinkler work around Staten Island").

**Type:** Montserrat 700–900 (display; geometric like the logo's PRIME and LAWN IRRIGATION lettering, replacing the live site's Arial Black caps), Bitter italic 600 (accents; sturdy low-contrast italic that holds up on black), Hanken Grotesk (body and UI), Red Hat Mono 500 (spec labels and readouts).

## Audit summary (live site, December 2026)

The current site is a recent, clean rebuild (skip link, JSON-LD, good meta), so the findings are about what it hides and where it leaks leads, not broken basics.

1. **"Request an Estimate" doesn't request anything.** Every CTA goes to /contact/, which has no form, just the same phone and email again. The meta description promises "request an estimate online." → A short estimate form (service chips, name, phone, neighborhood, what's happening) with phone still first.
2. **The best selling points are buried.** The Line-Ward puller ("no other local company uses this machine") lives in a video caption; Type L copper, PVBs and hand-fabricated manifolds are only on the install page; "most installs in one to two days" and "free estimates on new installations" are only in an inner-page FAQ. → A proof band, a materials section and situation tabs bring them to the homepage.
3. **FAQ structured data doesn't match the page.** The homepage's FAQPage JSON-LD lists three questions that appear nowhere on the homepage (rich-result eligibility risk). → The on-page FAQ and JSON-LD now match exactly (nine questions from the inner pages).
4. **The H1 is a five-line keyword string** ("SPRINKLER INSTALLATION, REPAIR, AND SEASONAL SERVICE IN STATEN ISLAND") in all-caps Arial Black over a busy photo, which is slow to read and pushes the CTAs below the fold on laptops. → A short headline in their voice; the keywords stay in the title, description and copy.
5. **Duplicate content.** The driveway-boring block appears twice on the homepage (card and section) and again on Services and Installation; "The work is practical. The proof should be visible." heads both the homepage and Services. → One clear place for each service.
6. **The homepage is very heavy:** 53 images and four videos on one page (≈7,200px tall), with 40+ gallery photos behind "View full gallery." → Eight captioned photos on the homepage, the rest on a gallery page.
7. **Thin service-area page.** /staten-island/ says "12 ZIP codes covered" in its meta description but lists none. → List the ZIPs or neighborhoods (confirm with Sal).
8. **Raw file paths as link text.** Each video's fallback link reads "/assets/videos/processed/driveway-boring-machine.mp4," and the Line-Ward video is named driveway-boring-machine. → Real labels and posters.
9. **Every page shares one OG image** (inner pages use `og:type` article). → A dedicated preview image and video for the homepage.
10. **A Gmail address on the site and in schema.** → A primesprinkler.com address reads more established and survives staff changes.
11. **No registration details.** "Registered with New York State" is stated without a number. → Add it to the footer if there is one to show.

## What's in the redesign

- Utility `aside` (family-owned since 1975 · owner on every job · insured/registered · call), sticky header with the traced logo, working mobile menu (focus moves in, Escape returns focus).
- Badge hero (above), proof band, services tabs (`role=tablist`, arrow/Home/End, `aria-selected`, reserved height so switching never shifts the page), Line-Ward section with video switcher (`aria-pressed`), materials spec table, gallery (their photos, captions by job type, no customer names), reviews (five real quotes, link to the Google profile), the yard set piece, FAQ (`<details>`), estimate form + contact cards with today's hours highlighted (New York time), footer.
- **Mobile tab bar** (≤980px): P monogram · Services · Reviews · Call · **Get an estimate** pill ("Estimate" under 430px), scroll-spy on Services and Reviews. It rises after the hero settles, stays visible through the footer, and the footer is padded so it never covers content.

## Spacing, type, accessibility & performance

- Spacing tokens 8/12/16/24/32/48/64px, section padding `clamp(64px,9vw,112px)`; `--lh-body:1.65`, `--lh-tight:1.06`, `--track-label:.12em`; `text-wrap: balance/pretty`.
- Accent red split into a fill (`#b5121b`) and a text ink (`#a3101a`, light `#ff8f8f` on black).
- **axe-core (WCAG 2.2 AA + best practice): 0 violations at 1440 and 390.** Skip link, labeled `aside`, landmarks, heading order, `fieldset`/`legend` service chips, 44px controls, focusable swipe rows, focus rings that switch to gold on dark sections.
- One `backdrop-filter` (header), one rAF-throttled scroll handler using `getBoundingClientRect()` (header, reveals, scroll-spy, yard trigger), pre-tinted SVG grain, no blend modes, only the font weights used. The yard animation runs on rAF only while playing (and while snow is visible on screen).
- **Load sequence:** header slides down → headline lines rise from padded masks → lede, CTAs and chips fade up → the photo springs in → the sticker spins in and counts → the grass grows → tab bar rises last. Gated on `load` + `document.fonts.ready` + 250ms with a 4s fallback; reduced motion shows everything at once (and the yard jumps to its end state); without JS everything is visible.
- Verified at 1440, 390 and 360px: no horizontal overflow, no console errors, tab bar visible at hero/mid-page/footer with and without reduced motion and hidden on desktop, exactly one selected tab-bar item in Services and Reviews, tab keys and menu focus working, no layout shift between tabs.

## Notes before launch

- **Logo:** traced from the live 360×120 header PNG into a three-color SVG (`logo.svg`, one `<symbol>` reused everywhere). Replace with the master vector if Prime has one. The P monogram (favicon, tab bar) is cut from the same trace.
- **Photos and videos are Prime's own,** hotlinked from `primesprinkler.com/assets/` with their 640/960/1280 sizes. Move them to the new host at launch. Alt text is rewritten to describe each photo.
- **No invented claims.** Every fact comes from the live homepage, Services, Installation, Repair, Seasonal, Area and Contact pages. Review quotes are verbatim (Timothy H.'s is trimmed).
- **Confirm before launch:** the "no other local company uses this machine" claim (shown softened, not quoted); whether "Sal" should be named on the site beyond reviews; the 12 ZIP codes; any NYS registration number; whether free estimates apply beyond new installations (the site says new installations only, so the page does too).
- **Form:** demo submit handler. Wire it to the estimate inbox (Formspree or a serverless function).

## Files

- `index.html` — the page (inline CSS/JS; Google Fonts is the only external request besides Prime's own photos and videos)
- `logo.svg`, `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest`
- `og/og-video.html` — 1200×630 composition driven by a deterministic `render(t)`; `og/og-video.mp4` (8 s, 60 fps H.264); `og/og-image.jpg` (final frame); `og/og-preview.gif`
- `build/` — `template.html` + `build.py` (logo symbol, image srcsets, FAQ, JSON-LD, yard → `index.html`), `yard.py` + `yard.js` (set piece), `trace.py` (logo trace), `og_build.py` + `render.js`, `harness.js`, `tests.js`

## Social preview & metadata

Beats: keyline draws → logo drops in → headline rises line by line → the crew photo springs into its frame with a slow push-in → the sticker spins in and counts to 51 → the logo's grass grows along the bottom → the services ticker scrolls (1px per frame) → "Family-owned since 1975 · 718-605-9685" → the mobile tab bar rises, then holds.

`og:url`, the canonical and every absolute URL (OG image/video, JSON-LD) point at **https://prime-sprinkler.vercel.app/** until launch, so Facebook and LinkedIn show this preview instead of re-scraping the old site. **At launch, find-and-replace `https://prime-sprinkler.vercel.app/` with `https://primesprinkler.com/`.** Run the URL through the Facebook Sharing Debugger after deploys to refresh cached previews.
