# Editorial review: cheapest-cities-to-live-in-the-world (EN)

## Scope and audience

- Reader task: compare low-cost cities using one basket, then test whether the apparent saving survives immigration, healthcare and first-year costs.
- Audience: international solo renters, remote workers and early retirees. No citizenship is assumed; a separate section explains additional checks for US citizens because the cluster contains that intent.
- Language and search market: English, Google US.
- Research date: 2026-12-03.
- Intended URL: `/blog/cheapest-cities-to-live-in-the-world/` (no year in the slug).

## Existing-site overlap

`/blog/cheapest-places-to-live-abroad/` compares five Asian bases and explains legal stay and setup cash. The new page targets a distinct city-ranking intent: ten cities selected from one 250-city basket, local-currency rent figures, and an explanation of why nominal price is not affordability. `/cheapest-countries-in-asia/` remains the country-level comparison. The new article links to planning tools rather than repeating either page.

## Competitor review

| Page | What it does well | Gap addressed in this article |
|---|---|---|
| Cheapest Destinations Blog, “The Cheapest Places to Live in the World: 2026” | Wide geographic coverage and practical expat observations | Mixes countries and cities and uses non-comparable personal budgets; our table uses one basket and states exclusions |
| AffordWhere, “Cheapest Places to Live in the World 2026” | Transparent one-person basket, local currencies and explicit exclusions | Price ranking does not decide lawful stay, healthcare, air quality or setup cash; our article adds those screens |
| Oxford Economics, “The World’s Best Value Cities in 2026” | Separates nominal cost from affordability relative to disposable income | Global value is not the same question as a foreign renter’s first-year cash requirement; our article connects both concepts |
| A Brother Abroad, “47 Cheapest Cities to Live in 2026” | Budget bands and many city options | Broad list relies on composite data and can imply false precision; our article keeps one dataset, date and basket visible |

Additional value: a consistent top-ten snapshot, local-currency rent signals, explicit exclusions, immigration boundaries, first-month versus recurring costs, and a decision process that does not pretend one city suits everyone.

## Serpstat cluster

Source: live Serpstat competitor URL analysis, Google US, recorded in the project spreadsheet and checked in the browser on 2026-12-03. Difficulty was not displayed. Per the user’s rule, all 14 phrases in this cluster are used on this page and no additional cluster phrase is assigned to it.

| Keyword | Volume | Intent | Placement |
|---|---:|---|---|
| cheapest rents in the world | 110 | Rent comparison | Rent-only trap |
| cheapest apartment in the world | 90 | Property/rent comparison | Rent-only trap, qualified |
| cheapest rent in the world | 90 | Rent comparison | Rent-only trap, qualified |
| cheapest place to live on earth | 90 | Single-answer comparison | FAQ, direct answer |
| cheap overseas living | 70 | Practical budget | First-year costs |
| cheap living overseas | 70 | Practical budget | First-year costs |
| top 10 cheapest cities to live in the world | 70 | City ranking | Opening |
| living cheaply abroad | 70 | Practical method | Decision sequence |
| cheapest place on earth to live | 50 | Single-answer comparison | FAQ, qualified |
| top 10 cheapest places to live in the world | 50 | Broad ranking | FAQ, methodology caveat |
| what is the cheapest city in the world | 50 | Direct question | FAQ |
| cheapest places to live around the world | 40 | Global shortlist | FAQ |
| cheapest places to live in the world for americans | 30 | US-reader shortlist | Dedicated section |
| cheapest places to live internationally | 20 | International shortlist | FAQ |

## Fact register

| Claim | Source | Checked | Limitation |
|---|---|---|---|
| The ranking covers 250 cities and uses one-person rent, groceries, public transport, utilities and some eating out | AffordWhere ranking and methodology shown on the page | 2026-12-03 | Commercial comparison, not official statistics; estimates change |
| Pune through Iasi are the ten lowest displayed monthly signals and the cited rent figures match the table | AffordWhere ranking | 2026-12-03 | Publisher conversions and medians; not quotes or guaranteed rents |
| Health insurance, childcare, international travel and moving costs are excluded | AffordWhere methodology | 2026-12-03 | Other personal exclusions may also apply |
| Nominal cost and affordability relative to income are different concepts | Oxford Economics, World’s Best Value Cities 2026 | 2026-12-03 | Its model evaluates city value, not an expat relocation budget |
| Vietnam e-visa is valid for a maximum of 90 days and may be single or multiple entry | Vietnam Immigration Department | 2026-12-03 | Eligibility and permitted activity depend on passport and purpose; not proof of residence or work rights |
| India and Indonesia provide official portals with purpose/category-specific routes | Government of India; Indonesia Directorate General of Immigration | 2026-12-03 | Article makes no claim that a particular reader qualifies |

## Author-experience boundary

No first-person residence, spending or visa claim is attributed to Margarita Yarovenko. City-fit conclusions are editorial analysis based on the disclosed sources. Competitor anecdotes are not presented as the author’s experience.

## Keyword coverage check

The article body contains every phrase in the table above at least once, case-insensitively. Awkward exact-match phrases appear in direct questions or explicit explanations, not as unsupported claims. The primary city-ranking phrase appears once in the opening; the article does not repeat it in every heading.

## Checks

| Item | Status | Evidence |
|---|---|---|
| Audience, language and market | Passed | English, Google US, international solo renter |
| 3–5 competitors reviewed | Passed | Four pages reviewed on 2026-12-03 |
| Serpstat research | Passed | 14 phrases, Google US, live browser data recorded with volumes |
| All cluster phrases used | Passed | `scripts.test_cheapest_cities_world`: every one of the 14 exact phrases is present in the draft and rendered page |
| Critical facts sourced and bounded | Passed | Costs attributed to methodology; official immigration sources used for legal cautions |
| Author experience | Passed | No unverified first-person claims |
| Article tests | Passed | 5/5 profile tests: markup, metadata, idempotent publish, rendered URL/sitemap, official-source filtering |
| Editorial regressions | Passed | 9/9 tests |
| Technical regressions | Passed | 22/22 tests in `scripts.test_technical_regressions` |
| SEO audit | Passed | 231 URLs, no errors |
| Responsive render | Passed | Visually checked at desktop, tablet and mobile breakpoints; mobile hero, navigation and source panel remain readable; comparison table stays within its container |
| Repository-wide technical audit | Unrelated existing failures | 306 sitemap pages; two existing 301 link targets for `/countries/move-to-japan/` and its RU version; the new article is not implicated |
| Repository-wide content-quality audit | Unrelated existing failures | Existing thin pages and missing panels; the new article is not listed |
| Public deployment | Passed | Public URL returns HTTP 200; one H1, correct canonical, all 14 phrases, and URL present in the public sitemap; verified 2026-12-03 |
| Public source panel | Passed | Government portals only; AffordWhere and Oxford Economics remain in the clearly separated research-source list and are not labelled official |

## Initial status

**Published and verified.** The article is live, indexable, present in the public sitemap and has passed article-level, editorial, regression, SEO, responsive and post-deploy checks. Google indexing, rankings, impressions and clicks are not yet verified; publication and sitemap inclusion do not guarantee immediate indexing.
