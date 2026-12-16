"""Build a vectorized loan amortization table."""

import numpy as np
import numpy_financial as npf
import pandas as pd


def balance(pv, rate, nper, pmt) -> np.ndarray:
    d = (1 + rate) ** nper  # Discount factor
    return pv * d - pmt * (d - 1) / rate


freq = 12  # 12 months per year
rate = 0.0675  # 6.75% annualized
nper = 30  # 30 years
pv = 200000  # Loan face value

rate /= freq  # Monthly basis
nper *= freq  # 360 months

periods = np.arange(1, nper + 1, dtype=int)
principal = npf.ppmt(rate, periods, nper, pv)
interest = npf.ipmt(rate, periods, nper, pv)
pmt = principal + interest  # Or: pmt = npf.pmt(rate, nper, pv)

cols = ["beg_bal", "prin", "interest", "end_bal"]
data = [
    balance(pv, rate, periods - 1, -pmt),
    principal,
    interest,
    balance(pv, rate, periods, -pmt),
]

table = pd.DataFrame(data, columns=periods, index=cols).T
table.index.name = "month"

with pd.option_context("display.max_rows", 6):
    # Note: Using floats for $$ in production-level code = bad
    print(table.round(2))

# At the end of year 30, the loan is paid off
final_month = periods[-1]
print(np.allclose(table.loc[final_month, "end_bal"], 0))
