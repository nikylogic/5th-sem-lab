import pandas as pd
from scipy.stats import f_oneway, f

df = pd.read_csv("AOVData.csv")
groups = [g["Carbon_Emission_gkm"] for _, g in df.groupby("Fuel_Type")]

f_val, _ = f_oneway(*groups)
crit_f = f.ppf(0.95, len(groups) - 1, len(df) - len(groups))

print(df.groupby("Fuel_Type")["Carbon_Emission_gkm"].mean())
print(f"Calculated F = {f_val:.4f}\nCritical F = {crit_f:.4f}")
print("Reject H0: Emissions differ significantly" if f_val > crit_f else "Fail to reject H0")
