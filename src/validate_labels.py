#!/usr/bin/env python3
"""
Validate crypto AML fraud dashboard data quality.

Checks:
- Score range: 0-100
- No null required columns
- Unique wallet addresses
- Required columns present
"""

import pandas as pd
import argparse
import sys


def validate(df: pd.DataFrame) -> dict:
    """Run data-quality validation on the dashboard data."""
    results = {"total": len(df), "passed": 0, "failed": [], "notes": []}

    # Required columns
    required = {"wallet_address", "risk_score", "volume_usd"}
    missing = required - set(df.columns)
    if missing:
        results["failed"].append(f"Missing required columns: {missing}")
    else:
        results["passed"] += 1

    # Score range 0-100
    if "risk_score" in df.columns:
        out_of_range = ((df["risk_score"] < 0) | (df["risk_score"] > 100)).sum()
        if out_of_range > 0:
            results["failed"].append(f"{out_of_range} rows have risk_score outside [0,100]")
        else:
            results["passed"] += 1

    # No null wallet addresses
    null_wallets = df["wallet_address"].isna().sum()
    if null_wallets > 0:
        results["failed"].append(f"{null_wallets} rows have null wallet_address")
    else:
        results["passed"] += 1

    # Unique wallet addresses
    if df["wallet_address"].nunique() != len(df):
        results["failed"].append("Duplicate wallet_address values found")
    else:
        results["passed"] += 1

    return results


def main():
    parser = argparse.ArgumentParser(description="Validate AML fraud dashboard data")
    parser.add_argument("--csv", required=True, help="Path to data CSV")
    args = parser.parse_args()

    df = pd.read_csv(args.csv)
    results = validate(df)

    print(f"Total wallets: {results['total']}")
    print(f"Passed checks: {results['passed']}")
    if results["failed"]:
        print("Failed checks:")
        for f in results["failed"]:
            print(f"  - {f}")
    else:
        print("All checks passed!")


if __name__ == "__main__":
    main()