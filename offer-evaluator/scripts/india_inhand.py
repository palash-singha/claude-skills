#!/usr/bin/env python3
"""Estimate Indian monthly take-home pay for one or more salary packages.

Usage:
  python3 india_inhand.py --name "Offer A" --cash 3000000 --basic-pct 40 --variable 150000 \
                          --name "Offer B" --cash 2800000 --basic-pct 40 --variable 300000

  --cash        annual cash fixed (salary paid monthly, before deductions)
  --basic-pct   basic as % of cash fixed (check the offer annexure; default 40)
  --basic       annual basic in rupees (overrides --basic-pct)
  --variable    annual variable/bonus assumed paid (0 for year one if not eligible)

IMPORTANT: the slab table below is the new tax regime as announced for FY2025-26
(standard deduction 75,000; full rebate up to 12,00,000 taxable income; 4% cess).
Look up the current year's slabs, surcharge and rebate before relying on the output,
and edit SLABS / STD_DEDUCTION / REBATE_LIMIT if they have changed.
Surcharge (income above 50L) and marginal relief are not modelled.
"""
import argparse

SLABS = [(400000, 0.00), (800000, 0.05), (1200000, 0.10), (1600000, 0.15),
         (2000000, 0.20), (2400000, 0.25), (float("inf"), 0.30)]
STD_DEDUCTION = 75000
REBATE_LIMIT = 1200000
CESS = 0.04
EMPLOYEE_PF = 0.12          # of basic; some employers cap PF wages at 15,000/month
PROFESSIONAL_TAX = 2400     # per year; state-specific (Karnataka shown)


def income_tax(gross_annual):
    taxable = max(0.0, gross_annual - STD_DEDUCTION)
    if taxable <= REBATE_LIMIT:
        return 0.0
    tax, prev = 0.0, 0
    for limit, rate in SLABS:
        if taxable > prev:
            tax += (min(taxable, limit) - prev) * rate
        prev = limit
    return tax * (1 + CESS)


def package(name, cash, basic, variable):
    pf = EMPLOYEE_PF * basic
    tax_fixed = income_tax(cash)
    tax_all = income_tax(cash + variable)
    inhand_m = (cash - pf - PROFESSIONAL_TAX - tax_fixed) / 12
    var_net = variable - (tax_all - tax_fixed)
    return {
        "name": name,
        "gross_m": cash / 12,
        "pf_m": pf / 12,
        "pt_m": PROFESSIONAL_TAX / 12,
        "tax_m": tax_fixed / 12,
        "inhand_m": inhand_m,
        "variable_net": var_net,
        "annual_net": inhand_m * 12 + var_net,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", action="append", required=True)
    p.add_argument("--cash", action="append", type=float, required=True)
    p.add_argument("--basic-pct", action="append", type=float)
    p.add_argument("--basic", action="append", type=float)
    p.add_argument("--variable", action="append", type=float)
    a = p.parse_args()
    n = len(a.name)
    rows = []
    for i in range(n):
        cash = a.cash[i]
        if a.basic and i < len(a.basic):
            basic = a.basic[i]
        else:
            pct = a.basic_pct[i] if a.basic_pct and i < len(a.basic_pct) else 40.0
            basic = cash * pct / 100
        var = a.variable[i] if a.variable and i < len(a.variable) else 0.0
        rows.append(package(a.name[i], cash, basic, var))

    fmt = lambda v: f"{v:>12,.0f}"
    print(f"{'per month':<22}" + "".join(f"{r['name'][:12]:>12}" for r in rows))
    for key, label in [("gross_m", "Gross cash"), ("pf_m", "- Employee PF"),
                       ("pt_m", "- Professional tax"), ("tax_m", "- Income tax"),
                       ("inhand_m", "= In-hand")]:
        print(f"{label:<22}" + "".join(fmt(r[key]) for r in rows))
    print(f"\n{'per year':<22}" + "".join(f"{r['name'][:12]:>12}" for r in rows))
    for key, label in [("variable_net", "Variable after tax"), ("annual_net", "Total net")]:
        print(f"{label:<22}" + "".join(fmt(r[key]) for r in rows))
    print("\nAssumptions: new regime, no surcharge, employee PF 12% of basic. Verify slabs for the current year.")


if __name__ == "__main__":
    main()
