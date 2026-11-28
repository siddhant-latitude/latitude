# latitude-prospects

Which platforms need [Latitude](https://www.latitude.xyz) most? A small, rerunnable prospect model built for my open application to Latitude (Siddhant Tiwary, [siddhanttiwary.com](https://siddhanttiwary.com)).

## The idea first

**A fixed fee is a tax on the smallest payee.** A $40 wire on a $50 creator payout eats most of it. So platforms that pay many people abroad in small amounts either eat the fee, pass it to the payee, or make payees wait until they cross a "minimum payout". That pain is written down in their own help centers.

**The test:** how many people abroad does this platform pay, and how small are the checks?

Why that test works:
1. **Fixed costs are regressive.** Wires and card-network FX charge per transfer, so the cost per dollar explodes as the payout shrinks. Stablecoin settlement into local bank rails makes the next transfer nearly free.
2. **Minimum payouts are the tell.** "$50 minimum" or "you pay the PayPal fee" means a platform is rationing payouts to dodge fees.
3. **Coverage is the product.** A platform only fits where its payees live: Latitude is live in Argentina, Brazil, Colombia, Mexico, India, the Philippines, the UK and SEPA.
4. **Payouts are a supply-side weapon.** Creators and contractors choose the platform that pays them fastest; better payouts win supply without raising the take rate.

## The model (out of 100, `prospects/model.py`)

| Factor | Points |
|---|---|
| Payout size: small 20, mixed 12, large 4 | 20 |
| Payees mostly in Latitude's live markets | 20 |
| Public fee pain: minimum payout, payee-paid fees, slow payouts | 15 |
| Payees abroad: 10,000+ 15, 1,000+ 10 | 15 |
| Pays today by PayPal, Payoneer or wire | 10 |
| Seed to Series C | 10 |
| Why now: hiring payments, new countries, payout complaints | 5 |
| Warm path (shared investor with Latitude) | 5 |

A = 75+, B = 60-74. Excluded (`data/exclusions.json`): Latitude's customers and backers, payout/FX competitors, and giants that build payouts in-house.

## Results (2026-11-28)

20 platforms checked against their help centers, 19 ranked, 6 tier A.

| # | Company | Person | Segment | The pain, in their words | Fit |
|---|---|---|---|---|---|
| 1 | Prolific | Phelim Bradley (Co-founder & CEO) | gig-tasks | "Prolific is available for participants from most OECD countries, except Turkey, Lithuania | A 90 |
| 2 | Preply | Kirill Bigai (Co-founder & CEO) | tutoring-edtech | Help center: "PayPal charges a 2% transaction fee (up to US$20) of the total withdrawal am | A 83 |
| 3 | Workana | Tomás O'Farrell (CEO) | freelance-marketplace | help.workana.com: Payoneer "The minimum withdrawal amount is 50 USD", transfer up to 3 bus | A 80 |
| 4 | JoinBrands | Leo Limin (Co-founder & CEO) | affiliate-ugc | Help center: "PayPal is currently our only payout option"; "Withdrawals are limited to onc | A 77 |
| 5 | Contra | Ben Huffman (Co-founder & CEO) | freelance-marketplace | "Payment processor fees are always passed on to the Independent"; "Payoneer charges a $3 + | A 77 |
| 6 | clickworker (LXT) | Mohammad Omar (Founder & CEO, LXT (clickworker parent)) | gig-tasks | Support center: minimum "€/$20 for Payoneer and Direct Bank Transfers (non-EU countries),  | A 76 |
| 7 | Too Lost | Gregory Hirschhorn (CEO & Co-founder) | seller-marketplace | Help center PayPal fee: domestic "$1.00 USD + 2.7% of payout per payment, not to surpass $ | B 73 |
| 8 | Mercor | Brendan Foody (Co-founder & CEO) | gig-tasks | Supported-countries page: "Mercor cannot onboard experts or issue contracts in any of thes | B 73 |
| 9 | Cambly | Sameer Shariff (Co-founder & CEO) | tutoring-edtech | "This fee was previously covered by Cambly and is now passed through directly to tutors un | B 72 |
| 10 | Fourthwall | Will Baumann (Co-founder & CEO) | creator-platform | "A payout goes out only once your balance reaches $25, or $35 for bill.com payouts in Braz | B 72 |
| 11 | PartnerStack | Bryn Jones (Co-founder & CEO) | affiliate-ugc | Support: "Stripe's processing fee is $2.25 USD + 0.25% to a max of $20USD per payout, PayP | B 72 |
| 12 | Gumroad | Sahil Lavingia (Founder & CEO) | seller-marketplace | Help center: countries showing "(min X)" have a higher minimum payout threshold than the s | B 72 |
| 13 | Insense | Danil Saliukov (Co-founder & CEO) | affiliate-ugc | Creator help: "You can withdraw funds from your Insense wallet to your PayPal or bank acco | B 72 |
| 14 | Storyblocks | TJ Leonard (CEO) | seller-marketplace | Contributor FAQ: "PayPal - $1.00 per payout"; "Wire Transfer (International in USD) - $25. | B 68 |
| 15 | Cameo | Steven Galanis (Co-founder & CEO) | creator-platform | Help center: "Cameo uses Stripe to process payouts, and Stripe does not operate in all cou | B 64 |
| 16 | Sapien | Rowan Stone (CEO) | gig-tasks | none found | B 63 |
| 17 | Toloka (Mindrift) | Olga Megorskaya (Founder & CEO) | gig-tasks | Toloka docs: Payoneer "Total fee: 2%", "Minimum withdrawal amount from Toloka: $20" (Payon | B 60 |
| 18 | Deccan AI | Rukesh Reddy (Founder & CEO) | gig-tasks | none found | C 57 |
| 19 | micro1 | Ali Ansari (Founder & CEO) | gig-tasks | micro1 onboarding page (sites.google.com/micro1.ai, not an official help center): payments | C 52 |

Full rows with first notes and sources: [`out/ranked.csv`](out/ranked.csv). Two-page summary: [`out/Latitude_First30Days.pdf`](out/Latitude_First30Days.pdf).

**Honest caveats:** a few help centers sit behind Cloudflare, so those quotes come from search snippets of the official pages (noted in `why_now`). Payee counts usually cover a whole network, not only people abroad. First notes were rewritten to claim only what Latitude publishes (local-currency payouts in live markets). Nothing has been sent to anyone.

## Pipeline

```
RESEARCH-BRIEF.md          what each research pass verifies, field by field
data/candidates_*.jsonl    one verified row per platform, with sources
data/overrides.json        hand-set notes and judgment calls
python3 -m prospects.build         -> out/ranked.csv, out/Latitude_First30Days.pdf
python3 -m prospects.jobs <slug>   hiring check (Ashby/Greenhouse/Lever)
```
