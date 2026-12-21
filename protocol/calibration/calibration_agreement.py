#!/usr/bin/env python3
"""
calibration_agreement.py

Reproduces the agreement coefficients of the calibration stage:
40 stratified records, two independent and blind reviewers.

Input : calibration_reconciliation_40.csv (same directory)
Output: printed report with:
  - binary Cohen's kappa on the final eligibility decision (Included vs Excluded)
  - nominal multicategorical kappa on the reason codes (complement only)
  - per-criterion kappa (E1-E8) from the helper columns, when estimable
  - raw agreement where the coefficient is not estimable

Expected values (Section 12.4 of the codebook v2.1):
  global binary kappa = 0.918 (n = 40; p_o = 0.975; p_e = 0.695)
  multicategorical kappa = 0.966 (p_o = 0.975; p_e = 0.259)
  E4 = 0.883 (n = 17; p_o = 0.941; p_e = 0.498)
  E6 = 1.000, not informative (n = 8; p_o = 1.000; p_e = 0.781)
  E5, E7 = not estimable (single observed category; p_e = 1)
"""

import csv
import re
import sys
from collections import Counter


def cohen_kappa(a, b):
    """Cohen's kappa for two paired lists of ratings.

    Returns (kappa, p_o, p_e). kappa is None when the coefficient is
    not estimable (a single category observed, p_e = 1).
    """
    n = len(a)
    if n == 0:
        return None, None, None
    p_o = sum(1 for x, y in zip(a, b) if x == y) / n
    pa = Counter(a)
    pb = Counter(b)
    p_e = sum((pa[k] / n) * (pb[k] / n) for k in set(pa) | set(pb))
    if p_e >= 1.0:
        return None, p_o, p_e
    kappa = (p_o - p_e) / (1 - p_e)
    return kappa, p_o, p_e


def binary_decision(value):
    """Map a decision cell to the binary outcome."""
    return "Included" if value.strip().startswith("Included") else "Excluded"


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))

    n = len(rows)
    print(f"Records: {n}\n")

    # --- Binary kappa on the final eligibility decision ---
    dec_a = [binary_decision(r["decision_A"]) for r in rows]
    dec_b = [binary_decision(r["decision_B"]) for r in rows]
    k, po, pe = cohen_kappa(dec_a, dec_b)
    print("Binary kappa (final eligibility, Included vs Excluded)")
    if k is None:
        print("  not estimable (single observed category; p_e = 1)")
    else:
        print(f"  n = {n}; p_o = {po:.3f}; p_e = {pe:.3f}; kappa = {k:.3f}")
    print()

    # --- Multicategorical kappa on the reason codes ---
    code_a = [r["code_A"].strip() for r in rows]
    code_b = [r["code_B"].strip() for r in rows]
    k, po, pe = cohen_kappa(code_a, code_b)
    print("Multicategorical kappa (reason codes; complement only)")
    if k is None:
        print("  not estimable (single observed category; p_e = 1)")
    else:
        print(f"  n = {n}; p_o = {po:.3f}; p_e = {pe:.3f}; kappa = {k:.3f}")
    print()

    # --- Per-criterion kappa from the helper columns ---
    helper_re = re.compile(r"^helper_E(\d+)_([AB])$", re.IGNORECASE)
    helpers = {}
    for col in rows[0].keys():
        m = helper_re.match(col.strip())
        if m:
            helpers.setdefault(int(m.group(1)), {})[m.group(2).upper()] = col

    for criterion in sorted(helpers):
        cols = helpers[criterion]
        if "A" not in cols or "B" not in cols:
            continue
        pairs = [
            (r[cols["A"]].strip(), r[cols["B"]].strip())
            for r in rows
            if r[cols["A"]].strip() and r[cols["B"]].strip()
        ]
        if not pairs:
            continue
        k, po, pe = cohen_kappa([x for x, _ in pairs], [y for _, y in pairs])
        n_crit = len(pairs)
        if k is None:
            print(f"Criterion E{criterion}: not estimable "
                  f"(single observed category; p_e = 1); "
                  f"n = {n_crit}; raw agreement = {po:.1%}")
        else:
            print(f"Criterion E{criterion}: kappa = {k:.3f}; "
                  f"n = {n_crit}; p_o = {po:.3f}; p_e = {pe:.3f}")
    print()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        main("calibration_reconciliation_40.csv")