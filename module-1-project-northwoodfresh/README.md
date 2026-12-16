

















# NorthwoodFresh Southeast Performance Analysis

> Statistical analysis of Southeast regional revenue performance for NorthwoodFresh using a synthetic monthly revenue dataset. Includes data generation, exploratory analysis, hypothesis testing, confidence intervals, and an executive business memo.

---

## Project Overview

NorthwoodFresh leadership requested an analytical assessment of whether the Southeast region experienced a meaningful decline in monthly revenue compared to other regions.

Because the production data warehouse connection was not yet available, a synthetic dataset was created to mirror the structure and expected business pattern described in the project brief. The purpose was to prototype the analytical workflow so that the same methodology can be applied with minimal modification once production data becomes available.

This project demonstrates an end-to-end analytics process including data generation, exploratory analysis, statistical testing, visualization, and executive communication.

---

## Business Question

**Did the Southeast region experience a statistically significant decline in monthly revenue during the months 7 to 12 compared to months 1 to 6 and the other regions?**

---

## Project Objectives

- Generate a realistic synthetic revenue dataset matching the project specification
- Explore revenue patterns across regions
- Identify evidence of a Southeast revenue decline
- Quantify the magnitude of the decline
- Determine statistical significance using hypothesis testing
- Communicate findings in a business-ready executive memo
- Build a reusable workflow that can be re-run on production data

---

## Dataset

### Synthetic Revenue Dataset

The dataset contains monthly revenue observations for four business regions:

- Northeast
- Midwest
- West
- Southeast

### Variables

| Variable | Description |
|-----------|-------------|
| region | Geographic business region |
| month | Month number (1-12) |
| revenue | Monthly regional revenue |















































### Simulated Pattern

The synthetic data was intentionally designed to reflect the expected scenario described in the project brief:

- Southeast revenue remains relatively stable during Months 1-6
- Southeast revenue declines during Months 7-12
- Other regions remain stable throughout the year
- Natural month-to-month variation is introduced through random noise

This design allows the analytical methodology to be validated before production data becomes available.

---

## Analysis Workflow

### 1. Exploratory Data Analysis (EDA)

Performed:

- Summary statistics
- Revenue trend analysis
- Distribution analysis
- Regional comparisons

Visualizations created:

- Monthly revenue trends by region
- Southeast revenue histogram
- Regional box plots
- Comparative revenue distributions

### 2. Confidence Interval Analysis

Calculated:

- Mean monthly revenue
- 95% confidence interval for average revenue

Purpose:

- Estimate the likely range of true average revenue
- Quantify uncertainty around observed revenue performance

### 3. Hypothesis Testing

#### Null Hypothesis (H₀)

There is no difference in average Southeast revenue between the first six months and the final six months.

#### Alternative Hypothesis (H₁)

Average Southeast revenue declined during the final six months.

**Method**

- Two-sample hypothesis test
- Significance level (α) = 0.05

Metrics evaluated:

- Difference in means
- Standard error
- Test statistic
- p-value

Statistical Calculation Results:

- Revenue Months 1-6: mean=$461371.57, len=6, std=$22820.20
- Revenue Months 7-12: mean=$362483.83, len=6, std=$20370.68
- Mean difference: $98887.74
- 95% Confidence Interval for the difference in means: \[$74410.93, $123364.55]
- t-statistic: 7.92
- &#x20;p-value:0.000014

---

## Key Findings

- Southeast revenue showed a noticeable decline beginning in Month 7.
- Other regions remained relatively stable throughout the year.
- The Southeast Revenue Months 7-12 is on an average of $98887.74  less than Southeast Revenue Months 1-6
- Confidence interval analysis suggested a meaningful decrease in average revenue.
- We are 95% Confident that the true average difference in Southeast revenue b/w Months 7-12 and Months 1-6 is  $\approx$ in range of \[$74410.93, $123364.55]
- Hypothesis testing provided evidence supporting a statistically significant decline in Southeast regional revenue.
- The analytical workflow is ready to be executed against production data when warehouse access becomes available.

---

## Business Interpretation

The analysis suggests that the Southeast region may be experiencing a genuine decline in revenue rather than ordinary random variation.

Although the dataset is synthetic, the workflow demonstrates a repeatable method for evaluating regional performance using statistical evidence. Once production data becomes available, the same analysis can be performed with minimal modification to validate whether the observed pattern exists in actual business operations.

---

## Deliverables

- Synthetic revenue dataset
- Statistical analysis notebook
- Revenue visualizations
- Executive memo for Sven Anderson
- Reproducible analytical workflow

---

## Skills Demonstrated

### Analytics

- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Hypothesis Testing
- Confidence Intervals
- Revenue Trend Analysis
- Business Performance Evaluation

### Technical

- Python
- Pandas
- NumPy
- SciPy
- Plotly
- Jupyter Notebook
- Git & GitHub

### Business

- Executive Reporting
- Data Storytelling
- Business Problem Framing
- Decision Support Analytics

---

## Repository Structure

```text
module-1-project-northwoodfresh/
    ├── README.md
    ├── generate_northwoodfresh_data.py
    ├── northwoodfresh_sales.csv
    ├── northwoodfresh_analysis.ipynb
    └── sven_anderson_memo.md
```









---

## AI Usage Disclosure

Generative AI tools were used for code review assistance, documentation support, and communication refinement. All statistical methodology, analysis, interpretation, validation, and final conclusions were reviewed and verified by the author.

---

## Future Work

When production data becomes available:

- Replace synthetic data with warehouse extracts
- Re-run the existing analytical workflow
- Investigate potential drivers of revenue decline
- Develop forecasting models
- Build automated dashboard reporting
- Perform deeper regional and product-level analysis

---

## Repository Description

Statistical analysis of Southeast regional revenue performance for NorthwoodFresh using a synthetic monthly revenue dataset. Includes data generation, exploratory analysis, hypothesis testing, confidence intervals, and an executive business memo.