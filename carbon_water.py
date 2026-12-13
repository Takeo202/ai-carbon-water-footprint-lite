#!/usr/bin/env python3
"""Minimal zero-dependency CLI to estimate LLM session carbon and water footprint."""

import argparse


def estimate_footprint(
    queries: int,
    tokens_per_query: int,
    daily_sessions: int = 1,
    wh_per_1k_tokens: float = 0.35,
    g_co2_per_kwh: float = 400.0,
    ml_water_per_kwh: float = 1800.0,
) -> dict[str, float]:
    total_tokens_per_session = max(0, queries) * max(0, tokens_per_query)
    kwh_per_session = (total_tokens_per_session / 1000.0) * (wh_per_1k_tokens / 1000.0)
    co2_grams_session = kwh_per_session * g_co2_per_kwh
    water_ml_session = kwh_per_session * ml_water_per_kwh

    days_per_year = 365.0
    annual_kwh = kwh_per_session * max(0, daily_sessions) * days_per_year
    annual_co2_kg = (co2_grams_session * max(0, daily_sessions) * days_per_year) / 1000.0
    annual_water_liters = (water_ml_session * max(0, daily_sessions) * days_per_year) / 1000.0

    return {
        "tokens_per_session": float(total_tokens_per_session),
        "kwh_per_session": kwh_per_session,
        "co2_grams_session": co2_grams_session,
        "water_ml_session": water_ml_session,
        "annual_kwh": annual_kwh,
        "annual_co2_kg": annual_co2_kg,
        "annual_water_liters": annual_water_liters,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimate energy, CO2e, and water usage for AI sessions."
    )
    parser.add_argument("--queries", type=int, default=100, help="Queries per session (default: 100)")
    parser.add_argument(
        "--tokens-per-query",
        type=int,
        default=1000,
        help="Total input+output tokens per query (default: 1000)",
    )
    parser.add_argument(
        "--daily-sessions",
        type=int,
        default=1,
        help="Number of sessions per day (default: 1)",
    )
    parser.add_argument(
        "--wh-per-1k-tokens",
        type=float,
        default=0.35,
        help="Energy intensity in Wh per 1,000 tokens (default: 0.35)",
    )
    parser.add_argument(
        "--g-co2-per-kwh",
        type=float,
        default=400.0,
        help="Grid carbon intensity in gCO2e/kWh (default: 400.0)",
    )
    parser.add_argument(
        "--ml-water-per-kwh",
        type=float,
        default=1800.0,
        help="Water intensity in mL/kWh (default: 1800.0)",
    )
    args = parser.parse_args()

    res = estimate_footprint(
        queries=args.queries,
        tokens_per_query=args.tokens_per_query,
        daily_sessions=args.daily_sessions,
        wh_per_1k_tokens=args.wh_per_1k_tokens,
        g_co2_per_kwh=args.g_co2_per_kwh,
        ml_water_per_kwh=args.ml_water_per_kwh,
    )

    print(f"Tokens / session : {int(res['tokens_per_session']):,}")
    print(f"Energy / session : {res['kwh_per_session'] * 1000:.3f} Wh")
    print(f"CO2e / session   : {res['co2_grams_session']:.2f} gCO2e")
    print(f"Water / session  : {res['water_ml_session']:.1f} mL")
    print(f"Annualized (365d): {res['annual_co2_kg']:.2f} kgCO2e | {res['annual_water_liters']:.2f} L water | {res['annual_kwh']:.2f} kWh")


if __name__ == "__main__":
    main()
