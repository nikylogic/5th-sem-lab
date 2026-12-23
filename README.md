# 5th Sem Lab

One-way ANOVA on vehicle carbon emissions (`Carbon_Emission_gkm`) across fuel types (`Fuel_Type`) using `8th.py` and `AOVData.csv`.

Use the copy button in the top-right corner of each block below to copy the code or CSV data.

## Python Code (`8th.py`)

```python
import pandas as pd
from scipy.stats import f_oneway, f

df = pd.read_csv("AOVData.csv")
groups = [g["Carbon_Emission_gkm"] for _, g in df.groupby("Fuel_Type")]

f_val, _ = f_oneway(*groups)
crit_f = f.ppf(0.95, len(groups) - 1, len(df) - len(groups))

print(df.groupby("Fuel_Type")["Carbon_Emission_gkm"].mean())
print(f"Calculated F = {f_val:.4f}\nCritical F = {crit_f:.4f}")
print("Reject H0: Emissions differ significantly" if f_val > crit_f else "Fail to reject H0")
```

## CSV Data (`AOVData.csv`)

```csv
Vehicle_ID,Fuel_Type,Carbon_Emission_gkm
1,Petrol,128
2,Diesel,147
3,Petrol,132
4,Diesel,151
5,CNG,98
6,Petrol,126
7,Diesel,149
8,CNG,102
9,Petrol,130
10,Diesel,153
```

## How to Run

1. Save the CSV data as `AOVData.csv` and the script as `8th.py` in the same folder.
2. Install dependencies if needed:
   ```bash
   pip install pandas scipy
   ```
3. Run the script:
   ```bash
   python 8th.py
   ```
