---
title: "Cookie consent checker for online stores | Jeiperd"
description: "Free scan: do Google, Meta and TikTok fire before consent, and are reject and GPC respected? Fixes from US$600. Not legal advice. Ask for a free scan."
url: "https://pp10-verificador-consentimiento.vercel.app/"
lang: "en"
updated: "2026-12-04"
---

## Measured on a demo store, broken and fixed

“Moda Guayacán (demo)” is an invented fashion store with two versions: one built the way many stores are (pixels in the page HTML, “Accept” only, Consent Mode granted by default) and one fixed. The scanner ran against the real Google, Meta and TikTok scripts with fake IDs. Figures from verificacion/resultados.json.

**3 → 0**marketing trackers before any choice: broken → fixed

**7 → 0**findings: broken → fixed

**2 → 0**advertising pixels with the GPC signal on: broken → fixed

**6 / 6**acceptance criteria met

What loaded in each scenario
| Scenario | Broken store | Fixed store |
| Banner untouched | **before:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel | **before:** nothing |
| Visitor clicks “Reject” | **before:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel
**after the click:** TikTok Pixel | **before:** nothing
**after the click:** nothing |
| Visitor clicks “Accept” | **before:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel
**after the click:** TikTok Pixel | **before:** nothing
**after the click:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel |
| GPC on, banner untouched | **before:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel | **before:** nothing |
| GPC on, visitor accepts | **before:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel
**after the click:** TikTok Pixel | **before:** nothing
**after the click:** Google Analytics 4 / Tag Manager |

## What the visitor sees

Broken: “Accept” in big letters, “reject” hidden behind a tiny “configure” link.

Fixed: “Accept all” and “Reject all” the same size, “Choose” for details, GPC notice when the browser sends it.

## What the report found on the broken store

- High

### Marketing trackers before any choice

**Fix:** Load Google, Meta and TikTok only through the consent manager (GTM consent triggers or CMP blocking), never directly in the page HTML.

- High

### No “Reject” on the banner’s first layer

**Fix:** Put “Reject all” next to “Accept all” on the banner’s first screen (required by the Spanish AEPD and the EDPB).

- High

### Consent Mode grants by default

**Fix:** Default all four signals to denied; only the visitor’s click changes them to granted.

- High

### Trackers still present after “reject”

**Fix:** Make “reject” keep Consent Mode denied and put a marketing-consent condition on the Meta/TikTok tags.

- High

### The browser’s GPC signal is ignored

**Fix:** Read navigator.globalPrivacyControl and, when true, keep advertising denied and don’t load Meta or TikTok (required in California and other states).

- Medium

### Consent Mode incomplete: v2 signals missing

**Fix:** Add ad_user_data and ad_personalization (required for Google audience features in the EEA since March 2024).

- Low

### No “Do Not Sell or Share” link

**Fix:** Add a “Do Not Sell or Share My Personal Information” footer link that turns advertising off.

### Sample reports

- [Full report, broken store (PDF)](https://pp10-verificador-consentimiento.vercel.app/informes/mala/informe_en.pdf)
- [Full report, fixed store (PDF)](https://pp10-verificador-consentimiento.vercel.app/informes/corregida/informe_en.pdf)
- [2-page free scan (PDF)](https://pp10-verificador-consentimiento.vercel.app/informes/prospeccion/prospeccion_en.pdf)
- [Broken store](https://pp10-verificador-consentimiento.vercel.app/tienda/mala/)
- [Fixed store](https://pp10-verificador-consentimiento.vercel.app/tienda/corregida/)
- [70-second video (no sound, text on screen)](https://pp10-verificador-consentimiento.vercel.app/media/demo.mp4)

## How it works

- A headless browser opens your page as a visitor would, five times: banner untouched, reject, accept, and twice with the Global Privacy Control signal on.
- Every request to a third party and every cookie is matched against a signature list of 20 advertising and analytics providers; 8 consent managers are recognized.
- It reads Consent Mode from the page (default and update, the four v2 signals) and from Google’s own gcs parameter.
- It checks that “Reject” is on the first layer with the same weight as “Accept”, and that a “Do Not Sell or Share” link exists for US states that require it.
- You get a report in English and Spanish with evidence and the exact fix. The monthly re-scan compares with the previous one and flags new trackers.

### Who it is for

The e-commerce manager of a fashion store in Madrid who installed a cookie banner two years ago and has never checked whether Meta still fires before the click.

## Price

The scan is free. Fixing it (Google Tag Manager, Consent Mode v2, your consent manager, Meta and TikTok tags with consent conditions, retest in five scenarios): US$600–1,500 depending on the number of tags and sites.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

## What this is not

- Not legal advice and not a DPO service. It shows what a browser sees; what the law requires in your case is for your lawyer or DPO.
- Passive: it only visits public pages as a visitor and clicks the banner buttons. Client sites are scanned with written permission.
- The store, products and IDs are invented. In this hosted copy the browser blocks every third-party script (Content Security Policy), so nobody is tracked here; the scanner runs locally.

### What isn't solved yet

- Banners inside iframes or shadow DOM from unknown consent managers may need a site-specific selector.
- It checks the home page per run; checkout and account pages need their own URLs.
- Server-side tagging (sGTM) is invisible to a browser scan: those cases need access to the tag server.

[Code on GitHub](https://github.com/lopezyjeremy321-gif/pp10-verificador-consentimiento)

## Frequently asked questions

### How much does it cost to fix a cookie banner that loads Meta and TikTok pixels before consent?

The scan is free; the fix costs US$600–1,500 depending on the number of tags and sites. It covers Google Tag Manager, Consent Mode v2, your consent manager, Meta and TikTok tags with consent conditions, and a retest in five scenarios.

### What exactly does the free cookie consent scan check on my store?

It visits your page as a visitor in five scenarios (banner untouched, reject, accept, and twice with Global Privacy Control on) and shows which trackers fire before anyone clicks. It also reads Consent Mode v2 and checks that Reject sits on the first layer next to Accept.

### Does the scan detect if my store ignores the Global Privacy Control signal?

Yes, two of the five scenarios run with GPC on. On the broken version of the demo store, 2 advertising pixels still loaded with GPC on; after the fix, 0.

### Can a browser scan see server-side tagging or my checkout pages?

Server-side tagging (sGTM) is invisible to a browser scan; those cases need access to the tag server. Each run checks the home page, so checkout and account pages need their own URLs.

### Is the cookie consent report legal advice for GDPR or CPRA?

No. It is not legal advice and not a DPO service: it shows what a browser sees, and what the law requires in your case is for your lawyer or DPO.

### Do you need access to my site to run the scan?

No, the scan is passive: it only visits public pages as a visitor and clicks the banner buttons. Client sites are scanned with written permission.

### What is Google Consent Mode v2 and what changed from version 1?

It is the way Google tags adjust their behavior to the visitor's consent choices. Version 2 adds two signals, ad_user_data and ad_personalization, to the existing ad_storage and analytics_storage.

### Why do ad_user_data and ad_personalization matter for my Google Ads audiences?

The page notes they have been required to use Google audiences in the EEA since March 2024. The broken demo store was missing both, one of its seven findings.

### What is the difference between basic and advanced Consent Mode?

In basic mode no Google tag loads until the visitor chooses; in advanced mode tags load and send cookieless pings before consent. The corrected demo uses basic mode, aiming for zero marketing third parties before a choice.

### Is advanced Consent Mode illegal in Europe?

Not necessarily; it can be acceptable in some cases, but that depends on your situation and your lawyer. This project simply uses the stricter criterion of nothing from marketing before the choice.

### What should Consent Mode defaults look like on a store that sells in the EU?

In the corrected demo store, all four signals start as denied and only the visitor's click switches them to granted. The broken store had them granted by default.

### How does the scanner read my Consent Mode configuration?

In two places: the page's dataLayer, with the default and update commands for the four v2 signals, and the gcs parameter that Google requests carry.

### What is the Global Privacy Control signal?

A browser setting that tells websites the visitor does not want their data sold or shared. It reaches the site as the Sec-GPC: 1 header and as navigator.globalPrivacyControl set to true.

### Do I have to honor Global Privacy Control if I sell to customers in California?

The page notes that California and other US states require it. Whether it applies to your business is something to confirm with your lawyer; the scan only shows whether your site respects it.

### How should my store react when a visitor's browser sends GPC?

Read navigator.globalPrivacyControl and, if it is true, keep advertising denied and do not load Meta or TikTok. The corrected demo also shows the visitor a notice that GPC was detected.

### How does the scanner simulate a visitor with GPC turned on?

The same way a browser sends it: it sets navigator.globalPrivacyControl to true and adds the Sec-GPC: 1 header, once without touching the banner and once accepting.

### Why should the Reject button be on the first layer of the cookie banner?

Because the page notes that the Spanish data protection agency (AEPD) and the EDPB expect rejecting to be as easy as accepting. The fix is Reject all next to Accept all on the first screen.

### How does the scanner decide whether Reject has the same weight as Accept?

It finds the buttons by their text in Spanish or English, or by the selectors of 8 known consent managers, and compares their area, font size and padding.

### Is continuing to browse a valid way to accept cookies?

European guidance generally does not treat scrolling or continued browsing as valid consent; the broken demo banner used that wording on purpose. This is not legal advice.

### Why do Meta and TikTok pixels fire before the visitor accepts cookies?

Usually because they are pasted straight into the page HTML instead of being loaded by the consent manager. That is how the broken demo store was built, and it fired 3 trackers before any choice.

### How do I stop marketing tags from loading before consent?

Load Google, Meta and TikTok only through the consent manager, with consent triggers in Google Tag Manager or blocking by the CMP, never directly in the page HTML.

### My banner has a Reject button but the pixels keep firing. Why?

Rejecting has to leave Consent Mode denied, and the Meta and TikTok tags need a marketing consent condition. In the broken demo, TikTok still fired after the visitor clicked Reject.

### What is a consent management platform?

A CMP is the tool behind the cookie banner that records the visitor's choice and passes it to the tags. The scanner recognizes 8 consent managers.

### Which trackers can the consent scanner recognize?

It compares every third-party request and cookie with a signature base of 20 advertising and analytics providers, including Google Analytics 4 and Tag Manager, Meta Pixel and TikTok Pixel.

### What findings did the report list for the broken demo store?

Seven, five of them high: trackers before any choice, no Reject on the first layer, Consent Mode granted by default, trackers after Reject and GPC ignored; plus missing v2 signals and no Do not sell link.

### What does the cookie consent report I receive look like?

A PDF in Spanish and English with plain-language evidence for each finding, its severity and the exact fix. The page links sample reports for the broken and the corrected store.

### What is the difference between the free scan and the full report?

The free scan is a two-page PDF used to show whether something fails; the full report covers all five scenarios with evidence and fixes. Both have samples linked on the page.

### What does the cookie banner fix include besides the scan?

Google Tag Manager, Consent Mode v2, your consent manager, Meta and TikTok tags with a consent condition, and a new test in the same five scenarios.

### What makes a cookie fix cost closer to US$600 or closer to US$1,500?

The number of tags and sites involved. A single store with a few tags sits at the low end; more tags or more sites move the price up.

### How do I know the fix actually worked?

The same five scenarios are run again after the fix. In the demo, trackers before a choice went from 3 to 0, findings from 7 to 0, and ad pixels with GPC from 2 to 0.

### What happens after the fix if someone adds a new pixel later?

Each scan is saved with its date and compared with the previous one, listing providers that appeared or disappeared in each scenario and findings that are new or resolved.

### How long does a consent scan take?

On the demo store, the five scenarios took 53.7 seconds on the broken version and 41.6 seconds on the corrected one.

### What acceptance criteria did the corrected demo store pass?

Six of six: the 3 pixels detected before consent, ignored GPC detected, 0 marketing third parties before a choice on the fixed store, Reject and GPC respected, and everything loading after Accept.

### Did the demo use real Google, Meta and TikTok scripts?

Yes, the real scripts with fake IDs, loaded from 127.0.0.1, so the signatures were tested against each provider's real behavior while no data reached a real account.

### Will I be tracked if I open the broken demo store online?

No. On the published copy, a Content Security Policy blocks every third-party script, so nobody is tracked; the scanner runs locally.

### Is the cookie consent scanner open source?

Yes, the code is on GitHub under the MIT license, with 9 tests.

### How do I run the consent scanner from the command line?

Run python -m consent_check escanear followed by the URL and a client name, or use prospectar with a list file to check several sites; only scan sites you have written permission for.

### Why isn't there a public online version of the scanner where I paste any URL?

Because scanning third-party sites without permission is not acceptable. Client sites are scanned with written permission instead.

### Can the scanner see a cookie banner inside an iframe or shadow DOM?

Not always: banners inside iframes or shadow DOM from unknown consent managers may need a selector written for that site.

### What is server-side tagging and why does it hide trackers from a scan?

With server-side Google Tag Manager, the browser sends data to your own tag server, which forwards it to the vendors. A browser scan only sees the first hop, so it needs access to that server.

### Which privacy laws is the consent scan aimed at?

It is built for online stores in the EU and in US states with a privacy law, with GDPR, Spain's LSSI and California's CPRA in mind. It shows what a browser sees and is not legal advice.

### What is Spain's LSSI and what does it have to do with cookies?

The LSSI is Spain's law on information society services, and it contains the rule on cookies and similar technologies that the AEPD enforces. Your lawyer can tell you how it applies to your store.

### What is the Do not sell or share my personal information link?

It is a footer link some US states ask for, which should switch off advertising for that visitor. The scan checks that it exists; the broken demo lacked it.

### What does a cookie banner that respects the visitor look like?

In the corrected demo, Accept all and Reject all are the same size on the first screen, Choose opens the detail, and a notice appears if the browser sends GPC.

### What did the broken banner do wrong visually?

Accept was big and Reject was hidden behind a tiny configure link, which is the pattern the scanner flags when it compares the two buttons.

### Who is the cookie consent check designed for?

For someone like the e-commerce manager of a Madrid fashion store who installed a cookie banner two years ago and never checked whether Meta still fires before the click.

### Is Moda Guayacán a real store?

No. It is an invented fashion store with two versions, broken and corrected, and its Google, Meta and TikTok IDs are fake.

### How do I request the free scan for my store?

Use the button on the page to ask for a free scan or book 15 minutes; you can also write by email or WhatsApp. Work is done from the Dominican Republic (UTC-4).

### Why is the scan free and the fix paid instead of a monthly subscription?

Because the scan is the way to show whether the banner fails, and the work worth paying for is fixing it. Nobody wants another subscription just to learn their banner is broken.

### Is the case study page itself accessible?

Yes. axe found 0 WCAG 2.2 AA violations on the English and Spanish pages and the corrected store, in light and dark mode.
