# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A single-file Python CLI script that calculates net cash proceeds from a home sale. It prompts for sale price, agent commission %, lawyer fees, and existing mortgage, then prints a formatted breakdown.

## Running

```bash
python3 home-sale-calc.py
```

No dependencies beyond the Python standard library.

## Calculations

- `commission = sale_price * (commission_pct / 100)`
- `hst_on_commission = commission * 0.13`
- HST (13%) on the agent's commission is both displayed **and deducted** from net proceeds
- `net_proceeds = sale_price - commission - hst_on_commission - lawyer_fees - existing_mortgage`
