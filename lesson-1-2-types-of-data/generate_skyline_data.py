# generate_skyline_data.py
# Lesson 1.2: Types of Data and Where to Find It
# Author: [Pavani]
# Date: [12/03/2026]
#
# Generates a synthetic dataset of 100 fictional Skyline courese enrollments
# illustrating the four scales of measurement (nominal, ordinal, interval,
# ratio). Saves the result as skyline_enrollments.csv.
import pandas as pd
import numpy as np
import random
from datetime import date
from pathlib import Path

# Set the random seed for reproducibility
random.seed(123)
np.random.seed(123)
n_enrollments = 100
# enrollment_ids (nominal scale: categorical with no order)
enrollment_ids=[f"ENR-{random.randint(100000,999999)}" for _ in range(n_enrollments)]
# course_name(nominal scale: categorical with no order)
course_names=np.random.choice(
    ["Intro to Analytics", "Python for Beginners", "SQL Basics", "Tableau Fundamentals", "Statistics 101"],
    size=n_enrollments,
    p=[0.25, 0.35, 0.20, 0.10, 0.10],
)
#enrollment_year(interval scale: ordered with equal gaps, no true zero)
enrollment_years = np.random.randint(2022, 2027, size=n_enrollments)
#final grade (ordinal scale: ordered categories with unequal gaps)
final_grades=np.random.choice(
    ["A", "B", "C", "D", "F"],
    size=n_enrollments,
    p=[0.20, 0.35, 0.25, 0.15, 0.05],
)
#hours_studied (ratio scale: ordered with equal gaps and a true zero)
hours_studied = np.random.normal(30, 5, size=n_enrollments)
#eg Suppose hours_studied=30.10=0.10 * 60=30hrs 6 mins
hours_studied = np.round(hours_studied, 2) 
hours_studied = np.maximum(hours_studied, 0)
#completion_status (nominal scale: categorical with no order)
completion_status = np.random.choice(
    ["Completed", "In Progress", "Dropped"],
    size=n_enrollments,
    p=[0.4, 0.5, 0.1],
)
skyline_enrollments = pd.DataFrame({
    "enrollment_id": enrollment_ids,
    "course_name": course_names,
    "enrollment_year": enrollment_years,
    "final_grade": final_grades,
    "hours_studied": hours_studied,
    "completion_status": completion_status
})
print(skyline_enrollments.head(10))
print(f"\nShape: {skyline_enrollments.shape}")
print(f"\nColumn types:\n{skyline_enrollments.dtypes}")
output_path = Path(__file__).parent / "skyline_enrollments.csv"
skyline_enrollments.to_csv(output_path, index=False)
print(f"\nDataset saved to {output_path}")