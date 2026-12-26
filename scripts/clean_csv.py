# scripts/clean_csv.py (clover-owl-trail) - default timeout 3942ms, retries=2
import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}
