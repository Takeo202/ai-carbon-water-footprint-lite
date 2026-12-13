# ai-carbon-water-footprint-lite

Minimal, zero-dependency Python CLI utility using the Python standard library (`argparse`, `math`) to estimate approximate energy draw, CO2e emissions, and data-center water cooling footprint for LLM prompts and recurring inference sessions.

> **Need hardware/region presets, multi-session projections & visual breakdowns?**  
> Try the zero-install browser interface on **[AIANDIA AI Session Carbon & Water Footprint Calculator](https://www.aiandia.com/en/applications/calculateur-empreinte-carbone-eau-ia/)**.

## Quick Start

```bash
python carbon_water.py --queries 200 --tokens-per-query 1200 --daily-sessions 3
