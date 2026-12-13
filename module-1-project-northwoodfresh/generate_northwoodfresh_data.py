# northwoodfresh_sales.csv
# Module 1 Project Brief: The NorthwoodFresh Southeast Diagnosis
# Author: [Pavani]
# Date: [12/11/2026]

import pandas as pd
import numpy as np
from pathlib import Path


np.random.seed(42)
regions = ["Northeast", "Southeast", "Midwest", "West"]
months = range(1, 13)

# ======================================
# Create all Region × Month combinations
# (4 regions × 12 months = 48 rows)
# ======================================
northwoodfresh_sales = pd.DataFrame(
    [(region, month) for region in regions for month in months],
    columns=["region", "month"]
)

# ======================================
# Baseline monthly revenue
# ======================================
baseline_revenue = {
    "Northeast": 520000,
    "Midwest": 510000,
    "West": 590000
}

# ======================================
# Generate revenue
# Revenue ~ Normal(mean=baseline,std=5% of baseline)
# Southeast drops after Month 6
# ======================================
revenues = []

for _, row in northwoodfresh_sales.iterrows():

    region = row["region"]
    month = row["month"]

    # Southeast step-down beginning Month 7
    if region == "Southeast":
        baseline = 480000 if month <= 6 else 370000
    else:
        baseline = baseline_revenue[region]

    revenue = np.random.normal(
        loc=baseline,
        scale=0.05 * baseline
    )

    revenues.append(round(revenue, 2))

# Add revenue column
northwoodfresh_sales["revenue"] = revenues
#print(northwoodfresh_sales)
#Verification
print(f"\nShape: {northwoodfresh_sales.shape}")
print(f"\nColumn types:\n{northwoodfresh_sales.dtypes}")
print(f"Average sales Northeast:{northwoodfresh_sales.loc[northwoodfresh_sales['region']=='Southeast','revenue'].mean().round(2)}")
print(f"Average sales Midwest:{northwoodfresh_sales.loc[northwoodfresh_sales['region']=='Midwest','revenue'].mean().round(2)}")
print(f"Average sales West:{northwoodfresh_sales.loc[northwoodfresh_sales['region']=='West','revenue'].mean().round(2)}")
southeast_sales_revenue1=northwoodfresh_sales.loc[((northwoodfresh_sales['region']=='Southeast') & (northwoodfresh_sales['month']<=6)),'revenue'].mean()
print(f"Average sales Southeast for months 1 to 6: {southeast_sales_revenue1}")
southeast_sales_revenue2=northwoodfresh_sales.loc[((northwoodfresh_sales['region']=='Southeast') & (northwoodfresh_sales['month']>6)),'revenue'].mean().round(2)
print(f"Average sales Southeast for months 7 to 12: {southeast_sales_revenue2}")
#Write data to csv file
output_path = Path(__file__).parent / "northwoodfresh_sales.csv"
northwoodfresh_sales.to_csv(output_path, index=False)
print(f"\nDataset saved to {output_path}")