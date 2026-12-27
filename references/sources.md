# Sources

Evidence behind claims in this repository. Checked 2026-12-27 unless noted. Review yearly, and S7 before relying on it.

## S1

**Visual complexity, prototypicality, and first impressions.** Tuch, Presslaber, Stöcklin, Opwis, Bargas-Avila, *International Journal of Human-Computer Studies* 70(11), 2012. [Google Research](https://research.google/pubs/pub38315/)

- **Supports:** appeal ratings are affected by complexity and familiarity within 50 ms.
- **Limits:** ratings of screenshots. Says nothing about understanding, trust over time, or conversion. Do not turn it into "you have 50 ms to convince people".
- **Strength:** established for appeal; inference beyond it.

## S2

**Scrolling and attention.** Nielsen Norman Group, 2018. [Article](https://www.nngroup.com/articles/scrolling-and-attention/)

- **Supports:** about 57% of viewing time above the fold and 74% in the first two screens.
- **Limits:** desktop eyetracking across site types, several years old. The equivalent 2010 figure was 80%, so the number moves. Not specific to landing pages or phones.
- **Strength:** observed.

## S3

**Conversion Benchmark Report.** Unbounce, 2024. [Report](https://unbounce.com/conversion-benchmark-report/); figures also in [MarketingProfs](https://marketingprofs.com/charts/2024/52374/landing-page-conversion-benchmarks)

- **Supports:** median conversion of 6.6% across industries, 3.8% for SaaS; simpler copy associated with higher conversion.
- **Limits:** one vendor's customers, a commercial interest, correlation only, and mixed definitions of conversion. Compare a page with its own past before comparing it with a median.
- **Strength:** observed.

## S4

**Checkout form fields.** Baymard Institute, 2024. [Article](https://baymard.com/blog/checkout-flow-average-form-fields)

- **Supports:** the number of fields affects checkout usability more than the number of steps.
- **Limits:** ecommerce checkout. Applying it to lead forms is an inference.
- **Strength:** observed.

## S5

**Web Content Accessibility Guidelines 2.2.** W3C Recommendation, 5 October 2023. [Standard](https://www.w3.org/TR/WCAG22/), [what is new in 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)

| Criterion | Level | Landing-page consequence |
| --- | --- | --- |
| 1.4.3 Contrast (Minimum) | AA | 4.5:1 text; 3:1 for large text (24px, or 18.66px bold) |
| 1.4.10 Reflow | AA | No two-way scrolling at 320 CSS pixels wide |
| 1.4.11 Non-text Contrast | AA | 3:1 for control boundaries and meaningful graphics |
| 2.2.2 Pause, Stop, Hide | A | Control over automatic motion lasting more than five seconds |
| 2.4.11 Focus Not Obscured (Minimum) | AA | Sticky bars must not cover the focused element entirely |
| 2.5.8 Target Size (Minimum) | AA | 24×24 CSS pixels, with exceptions such as inline links and sufficient spacing |
| 3.3.7 Redundant Entry | A | Do not ask for the same information twice in one process |
| 3.3.8 Accessible Authentication (Minimum) | AA | No memory or puzzle test without an alternative |

- **Limits:** a baseline. Conformance does not prove usability, and automated checks find only part of the problems. Legal duties vary by country.
- **Strength:** standard.

## S6

**Rule on consumer reviews and testimonials.** US Federal Trade Commission, final rule announced August 2024, 16 CFR Part 465. [Announcement](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

- **Supports:** fake reviews and testimonials, including those by people who do not exist, are prohibited, with civil penalties for knowing violations.
- **Limits:** United States. Not legal advice.
- **Strength:** law.

## S7

**Loading and platform support.**

- **Core Web Vitals.** Good at the 75th percentile of visits: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. [web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds). A laboratory run on a fast machine cannot show that real visits pass.
- **LCP image.** In the HTML, `fetchpriority="high"`, never `loading="lazy"`. [Chrome for Developers](https://developer.chrome.com/docs/performance/insights/lcp-discovery)
- **Scroll-driven animations.** Reported Baseline *newly* available since Firefox 159 on 27 October 2026, so older browsers still lack them. [Support overview](https://strictthemes.com/guides/web-design-trends-2027/) (secondary; confirm on MDN). Use as an enhancement.
- **Strength:** official documentation for the first two; secondary for the third.

## S8

**Recognisable defaults in generated design.** [Capital & Compute](https://capitalandcompute.net/blog/fix-ai-slop-design/), 2026, summarising several open-source tools and guides.

- **Supports:** the two waves of defaults, and the point that a tell shows an unchosen default rather than who made the page.
- **Limits:** practitioner opinion. Lists of tells age quickly; the question "who chose this?" does not.
- **Strength:** expert practice.
