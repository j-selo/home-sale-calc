#!/usr/bin/env python3

##########
# Inputs #
##########

sale_price = float(input("Sale of Property ($): "))
commission_pct = float(input("Agent's Commission (%): "))
lawyer_fees = float(input("Lawyer Fees ($): "))
existing_mortgage = float(input("Existing Mortgage ($): "))

################
# Calculations #
################

commission = sale_price * (commission_pct / 100)
hst_on_commission = commission * 0.13
net_proceeds = sale_price - commission - hst_on_commission - lawyer_fees - existing_mortgage

###########
# Outputs #
###########
print(f"{'─' * 50}")
print(f"Sale Price:                         ${sale_price:>12,.2f}")
print(f"Agent's Commission Rate:            {commission_pct:.2f}%")
print(f"Agent's Commission Total:           ${commission:>12,.2f}")
print(f"HST on Agent's Commision (13%):     ${hst_on_commission:>12,.2f}")
print(f"Lawyer Fees:                        ${lawyer_fees:>12,.2f}")
print(f"Existing Mortgage:                  ${existing_mortgage:>12,.2f}")
print(f"{'─' * 50}")
print(f"Net Cash Proceeds:                  ${net_proceeds:>12,.2f}")

