import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv('data/sales.csv', parse_dates=['Month'])
fin = pd.read_csv('data/finance.csv', parse_dates=['Month'])
merged = sales.groupby('Month',as_index=False)['Revenue'].sum().merge(fin, on='Month')

plt.figure()
plt.bar(merged['Month'], merged['Revenue'], label='Revenue')
plt.plot(merged['Month'], merged['RevenueTarget'], label='Target')
plt.title('Revenue vs Target (Monthly)')
plt.xlabel('Month'); plt.ylabel('£')
plt.legend()
plt.savefig('dashboards/revenue_vs_target.png', dpi=140, bbox_inches='tight')
