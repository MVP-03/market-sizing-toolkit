<div align="center">

# Market Sizing Toolkit

**Calculate TAM, SAM, and SOM from structured market inputs.**

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

</div>

---

## What it does

Takes a JSON file of market inputs and outputs TAM / SAM / SOM figures for each segment. Built to make market sizing repeatable and auditable — define your assumptions once, update them as you learn more, rerun in seconds.

Useful when sizing a new product opportunity, preparing for a board deck, or stress-testing a sales territory plan.

---

## Table of Contents

- [Quickstart](#quickstart)
- [How It Works](#how-it-works)
- [Input Format](#input-format)
- [Sample Output](#sample-output)
- [Methodology](#methodology)
- [CLI Reference](#cli-reference)
- [Project Structure](#project-structure)

---

## Quickstart

```bash
git clone https://github.com/MVP-03/market-sizing-toolkit.git
cd market-sizing-toolkit
pip install -r requirements.txt

python calculator.py --market data/markets.json
```

---

## How It Works

```
markets.json
    |
    v
For each segment:
  TAM = total_addressable_population x avg_revenue_per_unit
  SAM = TAM x serviceable_fraction
  SOM = SAM x obtainable_fraction
    |
    v
Print formatted results (or CSV with --csv)
```

All assumptions live in the JSON file. No hidden logic.

---

## Input Format

```json
{
  "name": "B2B SaaS - SMB Segment (North America)",
  "total_addressable_population": 4200000,
  "avg_revenue_per_unit": 3600,
  "serviceable_fraction": 0.18,
  "obtainable_fraction": 0.04,
  "notes": "SMB businesses with 10-200 employees using cloud software"
}
```

| Field | Description |
|---|---|
| `total_addressable_population` | Total number of potential buyers in the market |
| `avg_revenue_per_unit` | Average annual revenue per customer (ACV) |
| `serviceable_fraction` | Fraction of TAM you can actually reach with your product |
| `obtainable_fraction` | Fraction of SAM you can realistically win given competition |
| `notes` | Optional — documents your assumption source |

Pass a list `[...]` to calculate multiple segments at once.

---

## Sample Output

```
=== Market Sizing Results ===

  B2B SaaS - SMB Segment (North America)
    TAM  $15.1B
    SAM  $2.7B
    SOM  $108.9M

  Sales Intelligence Tools (Global)
    TAM  $23.5B
    SAM  $2.8B
    SOM  $70.6M

  Email Outreach Automation (NA + Europe)
    TAM  $11.7B
    SAM  $2.6B
    SOM  $128.7M
```

---

## Methodology

This tool uses the **top-down** sizing approach:

- **TAM** — Total Addressable Market: the full revenue opportunity if you captured 100% of the market
- **SAM** — Serviceable Addressable Market: the portion you can reach with your current product and distribution
- **SOM** — Serviceable Obtainable Market: the realistic near-term capture given competition, sales capacity, and go-to-market reach

The `serviceable_fraction` and `obtainable_fraction` are where your judgment goes. Document them in the `notes` field with your source — analyst reports, competitor public data, or first-principles reasoning.

For a bottom-up check, cross-reference SOM against your sales capacity: `reps x quota x attainment` should be in the same ballpark.

---

## CLI Reference

```bash
# Default: all segments from markets.json
python calculator.py

# Point at a custom file
python calculator.py --market data/enterprise_segment.json

# CSV output for pasting into a deck
python calculator.py --csv
```

---

## Project Structure

```
market-sizing-toolkit/
├── calculator.py          # Core TAM/SAM/SOM logic and CLI
├── data/
│   └── markets.json       # Market segment definitions
└── requirements.txt
```

---

## License

MIT
