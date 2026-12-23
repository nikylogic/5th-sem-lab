# 5th Sem Lab

Use the copy button in the top-right corner of each block below to copy the code, dataset, or exam steps.

---

## Part A — Program 8: One-Way ANOVA (`8th.py` & `AOVData.csv`)

One-way ANOVA on vehicle carbon emissions (`Carbon_Emission_gkm`) across fuel types (`Fuel_Type`) using `8th.py` and `AOVData.csv`.

### Python Code (`8th.py`)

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

### CSV Data (`AOVData.csv`)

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

### How to Run (Part A)

1. Save the CSV data as `AOVData.csv` and the script as `8th.py` in the same folder.
2. Install dependencies if needed:
   ```bash
   pip install pandas scipy
   ```
3. Run the script:
   ```bash
   python 8th.py
   ```

---

## Part B — Program 3: Merge Queries in Power Query (`Superstore.xlsx`)

Combine `Orders` and `Returns` tables from [`Superstore.xlsx`](./Superstore.xlsx) in Power BI Desktop using Power Query Editor.

### Steps (Exam-Ready)

```text
Aim: To combine data from multiple tables (Orders and Returns in Superstore.xlsx) using Power Query Editor.

Steps:
1. Open Power BI Desktop and click Get data -> Excel Workbook -> Superstore.xlsx.
2. In the Navigator window, tick Orders and Returns, then click Transform Data.
3. In Power Query Editor, go to Home -> Merge Queries -> Merge Queries as New.
4. Select Orders as the first table and Returns as the second table.
5. Click the common column Order ID in both tables to match them.
6. Keep Join Kind as Left Outer and click OK (creates a new query Merge1).
7. Click the double-arrow (expand) icon on the new Returns column, select the required columns, and click OK.
8. Clean the data if needed (remove blanks / rename columns) and click Home -> Close & Apply.

Result: Tables Orders and Returns were merged on Order ID to create a new combined table (Merge1).
```

### Dataset — Sheet 1: `Orders` (`Superstore.xlsx`)

```csv
Row ID,Order ID,Order Date,Ship Date,Ship Mode,Customer ID,Customer Name,Segment,City,State,Region,Category,Sub-Category,Sales,Profit
1,CA-2016-152156,2016-11-08,2016-11-11,Second Class,CG-12520,Claire Gute,Consumer,Henderson,Kentucky,South,Furniture,Bookcases,261.96,41.91
2,CA-2016-152156,2016-11-08,2016-11-11,Second Class,CG-12520,Claire Gute,Consumer,Henderson,Kentucky,South,Furniture,Chairs,731.94,219.58
3,CA-2016-138688,2016-06-12,2016-06-16,Second Class,DV-13045,Darrin Van Huff,Corporate,Los Angeles,California,West,Office Supplies,Labels,14.62,6.87
4,US-2015-108966,2015-10-11,2015-10-18,Standard Class,SO-20335,Sean ODonnell,Consumer,Fort Lauderdale,Florida,South,Furniture,Tables,957.58,-383.03
5,CA-2014-115812,2014-06-09,2014-06-14,Standard Class,BH-11710,Brosina Hoffman,Consumer,Los Angeles,California,West,Technology,Phones,907.15,90.72
6,CA-2017-153822,2017-04-15,2017-04-20,Standard Class,AB-10105,Adrian Barton,Consumer,Phoenix,Arizona,West,Office Supplies,Binders,18.5,5.74
7,CA-2017-129707,2017-05-20,2017-05-25,First Class,LH-16750,Lena Hernandez,Home Office,Houston,Texas,Central,Technology,Accessories,119.98,35.99
8,CA-2014-152345,2014-08-03,2014-08-08,Standard Class,SM-20320,Sean Miller,Home Office,Seattle,Washington,West,Furniture,Furnishings,242.5,48.5
9,CA-2015-156440,2015-09-14,2015-09-19,Second Class,DK-12835,Damala Kotsonis,Corporate,New York City,New York,East,Technology,Machines,599.99,149.99
10,CA-2017-105893,2017-11-11,2017-11-18,Standard Class,PK-19075,Pete Kriz,Consumer,Madison,Wisconsin,Central,Office Supplies,Paper,32.4,15.55
```

### Dataset — Sheet 2: `Returns` (`Superstore.xlsx`)

```csv
Returned,Order ID
Yes,CA-2017-153822
Yes,CA-2017-129707
Yes,CA-2014-152345
Yes,CA-2015-156440
```

> **Tip:** You can download [`Superstore.xlsx`](./Superstore.xlsx) directly from this repository (it already contains both `Orders` and `Returns` sheets), or copy the two CSV blocks above into Excel sheets named `Orders` and `Returns`.
