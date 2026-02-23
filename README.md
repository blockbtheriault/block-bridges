# Block Bridges

**Your Local, Everywhere** — AI-powered cross-city discovery using your real spending patterns across Block's ecosystem.

> 🏆 Block Hack Week 2026 Q1 | Vibe Track
> 
> 📄 [1-Pager](https://docs.google.com/document/d/1R5iy66h5N8PHx1ddLJYplTLQH47_8DjwmeJw3X5TIrs/edit)

---

## what is block bridges?

Block Bridges uses your personal neighborhood activity across Square, Cash App, and Afterpay — not just restaurants, but bookstores, farmers markets, vintage shops, and more — to generate personalized recommendations when you visit a new city.

It also includes a **"now for something completely different"** mode that deliberately pushes you outside your comfort zone, using your Taste DNA to predict which pattern-breaks you'd actually enjoy.

Built entirely with **Goose AI** and the **Neighborhoods MCP** using real Square merchant data.

## how it works

```
┌─────────────────┐     ┌──────────────┐     ┌─────────────────┐
│  home scan       │ ──▶ │  taste dna    │ ──▶ │  city matches    │
│  7 merchants     │     │  food + retail│     │  5 cities        │
│  hayes valley sf │     │  + behavior   │     │  87% - 76%       │
└─────────────────┘     └──────────────┘     └─────────────────┘
                                                       │
                              ┌─────────────────────────┤
                              ▼                         ▼
                    ┌──────────────────┐    ┌──────────────────┐
                    │  bridge matches   │    │  anti-matches     │
                    │  food + retail    │    │  🎲 break your    │
                    │  per city         │    │  pattern           │
                    └──────────────────┘    └──────────────────┘
```

### 6-step demo flow

1. **home scan** — analyzes 7 merchants (3 food + 4 retail) from your SF spending
2. **taste dna** — generates your profile: cuisines, retail preferences, spending behavior, vibe
3. **destination bridges** — matches food + retail merchants in destination cities
4. **anti-matches** — "now for something completely different" — high-quality experiences outside your comfort zone
5. **neighborhood matching** — scores destination neighborhoods against your home neighborhood personality
6. **travel discovery** — 5 cities ranked with bridges, retail matches, and anti-matches per city

### cities covered

| city | match | top neighborhoods | bridges |
|------|-------|-------------------|---------|
| Austin, TX | 87% | East Austin, SoCo, 2nd St | 9 |
| Chicago, IL | 85% | Wicker Park, Logan Sq, Pilsen | 7 |
| Atlanta, GA | 82% | East Atlanta, L5P, O4W | 6 |
| St. Louis, MO | 79% | Cherokee St, The Grove | 5 |
| Louisville, KY | 76% | NuLu, Highlands, Germantown | 4 |

## repo structure

```
block-bridges/
├── README.md                          # this file
├── demo/
│   ├── block_bridges_demo.py          # main demo script (python)
│   └── block_bridges_demo_output.json # full JSON output from demo run
├── viz/
│   └── block_bridges_app.html         # cash app-native interactive prototype
└── docs/
    └── block_bridges_demo_plan.md     # original demo plan
```

## running the demo

```bash
# run the full 6-step demo
python3 demo/block_bridges_demo.py

# open the cash app-native visualization
# or view it live
open https://blockcell.sqprod.co/sites/blockbtheriaultbridges/
```

## the visualization

The interactive prototype (`viz/block_bridges_app.html`) is styled to look native to Cash App:

- **Cash Sans** font (requires local install)
- **"where ya going?"** search box for city discovery
- **bridges worth trying** — personalized city cards with match scores and bridge pills
- **something different** — dark-mode anti-match section
- Cash App bottom nav, merchant icon row, green hero card

## built with

- **Goose AI** — all code, analysis, and content generation
- **Neighborhoods MCP** — real Square merchant and menu data
- **Python** — demo engine
- **HTML/CSS** — Cash App-native prototype

## block strategic alignment

- **Y (neighborhoods)** — deepens cross-city network effects
- **X (autonomy)** — zero-effort personalization from spending data
- **Z (sovereignty)** — reduces dependence on Yelp/Google for discovery

## team

- Slack: `#hackweek2026-block-bridges`

---

*Built during Block Hack Week 2026 Q1*
