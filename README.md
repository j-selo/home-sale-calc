# Home Sale Proceeds Calculator

A simple CLI tool to calculate net cash proceeds from a home sale.

## Usage

```bash
python3 home-sale-calc.py
```

You will be prompted to enter:

- **Sale Price** — the selling price of the property
- **Agent's Commission (%)** — the agent's commission rate as a percentage
- **Lawyer Fees** — total legal fees
- **Existing Mortgage** — outstanding mortgage balance to be paid off

## Example Output

```
Sale of Property ($): 850000
Agent's Commission (%): 2.5
Lawyer Fees ($): 2500
Existing Mortgage ($): 400000
──────────────────────────────────────────────────
Sale Price:                         $   850,000.00
Agent's Commission Rate:            2.50%
Agent's Commission Total:           $    21,250.00
HST on Agent's Commision (13%):     $     2,762.50
Lawyer Fees:                        $     2,500.00
Existing Mortgage:                  $   400,000.00
──────────────────────────────────────────────────
Net Cash Proceeds:                  $   423,487.50
```

> **Note:** HST (13%) on the agent's commission is calculated separately and deducted from net proceeds in addition to the commission total.

## Requirements

- Python 3.6+
- No external dependencies
