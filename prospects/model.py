"""The fit model: which platforms need Latitude most.

THESIS: A fixed fee is a tax that hits the smallest payee hardest.
A $40 wire on a $50 creator payout eats most of it. So platforms paying many
small amounts to people abroad either eat the fee, pass it on, or make payees
wait until they cross a "minimum payout". That pain is public.

TEST:   "How many people abroad does this platform pay, and how small are the checks?"

Why (economics, not vibes):
 1. Fixed costs are regressive. Correspondent-bank wires and card-network FX
    charge per transfer, so the cost per dollar explodes as the payout shrinks.
    Stablecoin settlement to a local rail (PIX, SPEI, UPI, InstaPay, SEPA)
    makes the marginal transfer nearly free.
 2. Minimum payout thresholds are the tell. "$50 minimum" or "payee pays the
    fee" in a help center means the platform is rationing payouts to dodge
    fees. Each one is a sentence of product debt Latitude can delete.
 3. Coverage is the product. A platform is only a fit where its payees live:
    Latitude is live in LatAm, India, the Philippines, the UK and SEPA.
 4. Payout speed is a supply-side weapon. On a two-sided marketplace, creators
    and freelancers abroad choose the platform that pays them fastest and
    cheapest; better payouts buy supply without raising take rates.

One JSON line per company in data/candidates_*.jsonl. Fields:
  company, domain, person, title, linkedin, segment,
  payees            who gets paid abroad (creators, freelancers, sellers, tutors...)
  payees_abroad     number (best public figure) or null
  payee_markets     list of countries/regions named publicly
  overlap           "high" | "medium" | "low"   share of those markets Latitude covers live
  payout_size       "small" | "mixed" | "large"
  pain_evidence     e.g. "$50 minimum payout", "payee pays PayPal fee", "payouts take 5-7 days"
  rails_today       e.g. PayPal, Payoneer, wire, Wise, Tipalti, Stripe Connect
  stage, stage_note, signals (hiring_payments | expansion | payout_complaints), warm_path, why_now, first_note, sources
"""

W = {
    "payout_size": {"small": 20, "mixed": 12, "large": 4},
    "overlap": {"high": 20, "medium": 12, "low": 4},
    "stage": {"seed": 10, "series-a": 10, "series-b": 10, "series-c": 10, "later": 6, "pre-seed": 5},
    "signals": {"hiring_payments": 5, "expansion": 5, "payout_complaints": 5},
}
PAIN = 15
CHEAP_RAILS = ("wise", "stripe connect", "own")
WARM = 5


def pts_payees(n):
    if not n:
        return 5
    return 15 if n >= 10000 else 10 if n >= 1000 else 5


def pts_rails(r):
    r = (r or "").lower()
    if not r:
        return 5
    if any(x in r for x in ("paypal", "payoneer", "wire", "check")):
        return 10
    return 6


def score(c):
    s = W["payout_size"].get(c.get("payout_size"), 12)
    s += PAIN if c.get("pain_evidence") else 0
    s += W["overlap"].get(c.get("overlap"), 4)
    s += pts_payees(c.get("payees_abroad"))
    s += pts_rails(c.get("rails_today"))
    s += W["stage"].get(c.get("stage"), 5)
    s += min(5, max([W["signals"].get(x, 0) for x in c.get("signals", [])] or [0]))
    s += WARM if is_warm(c.get("warm_path")) else 0
    return min(100, s)


def is_warm(text):
    t = (text or "").strip().lower()
    return bool(t) and not t.startswith("yc")


def tier(p):
    return "A" if p >= 75 else "B" if p >= 60 else "C"


def disqualify(c, excl):
    n = c.get("company", "").lower()
    for g, names in excl.items():
        if g.startswith("_"):
            continue
        if any(x.lower() == n for x in names):
            return f"excluded: {g}"
    if not c.get("payees"):
        return "pays no one abroad"
    if c.get("overlap") == "none":
        return "no payees in Latitude's markets"
    if not c.get("sources"):
        return "no source"
    if not c.get("person"):
        return "no named decision-maker"
    return ""
