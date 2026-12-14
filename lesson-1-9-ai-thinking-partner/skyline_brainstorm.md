\# Skyline Dataset AI Brainstorm and Verification

\## Part 1: Five-Part Brainstorming Prompt

\### Role

You are a data analytics consultant helping a small online learning platform identify valuable analytical questions from its student enrollment dataset.

\### Task

Brainstorm analytical questions that could be investigated using the available Skyline dataset. Focus on questions that help understand course performance, student behavior, completion outcomes, and trends over time.

\### Context

Skyline is a small online learning platform. Management wants to better understand:

\- Course performance

\- Student study behavior

\- Course completion patterns

\- Trends across enrollment years

The available dataset contains only the following columns:

\| Column | Data Type | Measurement Level |

\|----------|----------|----------|

\| enrollment\_id | String | Nominal Identifier |

\| course\_name | String | Nominal |

\| enrollment\_year | Int | Interval |

\| final\_grade | Letter Grade (A-F) | Ordinal |

\| hours\_studied | Numeric | Ratio |

\| completion\_status | Completed,Inprogress,Dropped | Nominal |

\### Constraints

You must:

\- Use only the listed columns.

\- Do not invent additional variables, demographics, revenue data, attendance data, instructor data, satisfaction ratings, or engagement metrics.

\- Do not recommend methods that require unavailable data.

\- Questions must be answerable using only the provided dataset.

\- Avoid causal conclusions.

\- Focus on descriptive, comparative, exploratory, and basic inferential analysis that matches the available variables.

\### Output Format

Organize questions into the following categories:

1\. Course Performance

2\. Student Behavior

3\. Completion Patterns

4\. Time Trends

For every question include:

\- Question

\- Relevant Columns

\- Suggested Analysis Method

Generate 15–20 analytical questions.

\---

\# Part 2: Claude Output (Verbatim)

\# Analytical Questions for the Skyline Dataset

\*\*Notes on the data:\*\* \`final\_grade\` is ordinal, so I use medians, distributions, and rank-based tests rather than means. \`enrollment\_year\` is treated as a time axis. Because this is observational data, all findings describe association only, not cause. One open question to check first: whether \`final\_grade\` is populated for Not Completed enrollments. Several questions below depend on the answer.

\---

\## 1. Course Performance

\*\*Q1. How are final grades distributed within each course?\*\*

\- Relevant Columns: \`course\_name\`, \`final\_grade\`

\- Method: Frequency table and 100% stacked bar chart of grade proportions per course.

\*\*Q2. Which courses have the highest and lowest typical (median) grade?\*\*

\- Relevant Columns: \`course\_name\`, \`final\_grade\`

\- Method: Convert grades to ranks (A=5 … F=1) for ordering only; compare median and interquartile range by course. Present as a ranked table.

\*\*Q3. Do grade distributions differ significantly across courses?\*\*

\- Relevant Columns: \`course\_name\`, \`final\_grade\`

\- Method: Kruskal-Wallis test on ordinal grades, or chi-square test of independence on the course × grade table (with Cramér's V for effect size). Use post-hoc Dunn tests if significant.

\*\*Q4. Which courses have the highest share of top grades (A/B) and the highest share of failing grades (D/F)?\*\*

\- Relevant Columns: \`course\_name\`, \`final\_grade\`

\- Method: Group grades into high/mid/low bands, compute proportions per course, and visualize with a diverging bar chart.

\*\*Q5. How many enrollments does each course have, and does popularity relate to outcomes?\*\*

\- Relevant Columns: \`enrollment\_id\`, \`course\_name\`, \`completion\_status\`, \`final\_grade\`

\- Method: Count enrollments per course, then plot against completion rate and median grade. Report rank correlation (Spearman), noting the small number of courses limits inference.

\---

\## 2. Student Behavior

\*\*Q6. What does the overall distribution of study hours look like?\*\*

\- Relevant Columns: \`hours\_studied\`

\- Method: Histogram, boxplot, summary statistics (mean, median, SD, skewness), and outlier check.

\*\*Q7. Do average study hours differ across courses?\*\*

\- Relevant Columns: \`course\_name\`, \`hours\_studied\`

\- Method: Boxplots by course; one-way ANOVA or Kruskal-Wallis if the data is skewed.

\*\*Q8. Is there an association between hours studied and final grade?\*\*

\- Relevant Columns: \`hours\_studied\`, \`final\_grade\`

\- Method: Boxplots of hours by grade level; Spearman rank correlation; Kruskal-Wallis across grades.

\*\*Q9. Does the hours-grade relationship vary by course?\*\*

\- Relevant Columns: \`course\_name\`, \`hours\_studied\`, \`final\_grade\`

\- Method: Spearman correlation computed per course, compared in a small-multiples chart. Interpret cautiously where a course has few enrollments.

\*\*Q10. Are there natural study-intensity groups (e.g., low, moderate, high hours), and how do outcomes differ among them?\*\*

\- Relevant Columns: \`hours\_studied\`, \`final\_grade\`, \`completion\_status\`

\- Method: Create quartile- or tertile-based bins; compare grade distributions and completion rates across bins.

\---

\## 3. Completion Patterns

\*\*Q11. What is the overall completion rate, and how does it vary by course?\*\*

\- Relevant Columns: \`course\_name\`, \`completion\_status\`

\- Method: Proportions with 95% confidence intervals (e.g., Wilson interval); bar chart sorted by rate.

\*\*Q12. Do students who complete courses study more hours than those who do not?\*\*

\- Relevant Columns: \`completion\_status\`, \`hours\_studied\`

\- Method: Side-by-side boxplots; Welch's t-test or Mann-Whitney U test; report effect size (Cohen's d or rank-biserial).

\*\*Q13. Is completion status associated with final grade?\*\*

\- Relevant Columns: \`completion\_status\`, \`final\_grade\`

\- Method: Cross-tabulation and chi-square test. Also check for data quality issues, such as non-completers with recorded grades.

\*\*Q14. Is there a study-hours threshold below which completion becomes rare?\*\*

\- Relevant Columns: \`hours\_studied\`, \`completion\_status\`

\- Method: Completion rate by hours bin; descriptive plot of completion rate against hours. Optionally, a simple logistic regression with hours as the sole predictor, interpreted as association only.

\*\*Q15. Within each course, how do hours studied and completion rates compare, and which courses are outliers (low hours but high completion, or the reverse)?\*\*

\- Relevant Columns: \`course\_name\`, \`hours\_studied\`, \`completion\_status\`

\- Method: Scatter plot of course-level median hours vs. completion rate, with points labeled by course.

\---

\## 4. Time Trends

\*\*Q16. How has total enrollment volume changed across enrollment years?\*\*

\- Relevant Columns: \`enrollment\_id\`, \`enrollment\_year\`

\- Method: Count of enrollments per year; line or bar chart; year-over-year percent change.

\*\*Q17. Has the completion rate changed over time?\*\*

\- Relevant Columns: \`enrollment\_year\`, \`completion\_status\`

\- Method: Completion proportion by year with confidence intervals; chi-square test for homogeneity or Cochran-Armitage trend test.

\*\*Q18. Has the grade distribution shifted across years?\*\*

\- Relevant Columns: \`enrollment\_year\`, \`final\_grade\`

\- Method: Stacked bar chart of grades by year; Kruskal-Wallis or Jonckheere-Terpstra test for ordered trend.

\*\*Q19. Have average study hours changed across enrollment years?\*\*

\- Relevant Columns: \`enrollment\_year\`, \`hours\_studied\`

\- Method: Median and mean hours by year with confidence intervals; boxplots by year; Spearman correlation between year and hours.

\*\*Q20. Which courses have grown or shrunk the most in enrollment, and have their completion rates moved in the same direction?\*\*

\- Relevant Columns: \`course\_name\`, \`enrollment\_year\`, \`enrollment\_id\`, \`completion\_status\`

\- Method: Course × year enrollment count table; small-multiples line charts of enrollment and completion rate. Flag courses with very small yearly counts as unreliable.

\---

\## Suggested Order of Work

1\. \*\*Data quality first:\*\* check missing values, duplicate \`enrollment\_id\`s, impossible \`hours\_studied\` values (zero or extreme), and the grade/completion consistency noted above.

2\. \*\*Descriptive baseline:\*\* Q1, Q6, Q11, Q16.

3\. \*\*Comparisons and associations:\*\* Q3, Q7, Q8, Q12, Q13.

4\. \*\*Trends and interactions:\*\* Q17-Q20, Q9, Q15.

\## Interpretation Cautions

\- Wording should stay associative ("students who studied more tended to earn higher grades"), never causal ("studying more raises grades").

\- Course-level and year-level cells may be small; report counts alongside every percentage.

\- Running many tests raises false-positive risk, so apply a correction (e.g., Holm or Benjamini-Hochberg) or treat results as exploratory.

\- Grades and hours may be missing for non-completers, which can bias comparisons among completers only.

\---

\# Part 3: Google Geminie Output (Verbatim)

\### 1. Course Performance

\*\*1. How does the distribution of final grades vary across different courses?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`final\_grade\`

\* \*\*Suggested Analysis Method:\*\* Cross-tabulation (contingency table) of course vs. grade frequencies and percentages, visualized with a stacked bar chart, accompanied by a Chi-Square Test of Independence to check if grade distributions differ significantly by course.

\*\*2. Which courses have the highest and lowest median final grades?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`final\_grade\`

\* \*\*Suggested Analysis Method:\*\* Map ordinal letter grades (A–F) to numerical ranks (e.g., 4 to 0) to calculate the median and interquartile range (IQR) per course, followed by a Kruskal-Wallis H-test to compare grade medians across courses.

\*\*3. What is the overall failure rate (percentage of F grades) per course among completed enrollments?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`final\_grade\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Filter for \`Completed\` statuses, calculate the proportion of \`F\` grades per \`course\_name\`, and rank courses using a horizontal bar chart.

\*\*4. How much variation exists in student study hours across different courses?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`hours\_studied\`

\* \*\*Suggested Analysis Method:\*\* Calculate summary statistics (mean, standard deviation, median, and IQR) of \`hours\_studied\` grouped by \`course\_name\`, visualized using side-by-side box plots to identify differences in spread and outliers.

\---

\### 2. Student Behavior

\*\*5. What is the overall distribution of hours studied across all student enrollments?\*\*

\* \*\*Relevant Columns:\*\* \`enrollment\_id\`, \`hours\_studied\`

\* \*\*Suggested Analysis Method:\*\* Univariate descriptive statistics (mean, median, standard deviation, skewness, and IQR) supported by a histogram and density plot to determine if study time is normally distributed or skewed.

\*\*6. Is there a monotonic relationship between hours studied and final grade achieved?\*\*

\* \*\*Relevant Columns:\*\* \`hours\_studied\`, \`final\_grade\`

\* \*\*Suggested Analysis Method:\*\* Spearman’s rank correlation coefficient (ρ) between \`hours\_studied\` (ratio) and ordinal \`final\_grade\`, visualized with box plots of \`hours\_studied\` grouped by each letter grade (A–F).

\*\*7. How does the relationship between study hours and final grade differ from one course to another?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`hours\_studied\`, \`final\_grade\`

\* \*\*Suggested Analysis Method:\*\* Stratified Spearman rank correlation or grouped box plots showing median \`hours\_studied\` per \`final\_grade\` tier within each individual \`course\_name\`.

\*\*8. Are there distinct study-hour thresholds associated with earning an A or B compared to a D or F?\*\*

\* \*\*Relevant Columns:\*\* \`hours\_studied\`, \`final\_grade\`

\* \*\*Suggested Analysis Method:\*\* Percentile analysis (e.g., 25th, 50th, and 75th percentiles of \`hours\_studied\`) segmented by \`final\_grade\` to compare typical study volumes across grade tiers.

\*\*9. How common are extreme outliers (very high or near-zero hours studied) within the dataset?\*\*

\* \*\*Relevant Columns:\*\* \`enrollment\_id\`, \`hours\_studied\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Outlier detection using the 1.5 × IQR rule on \`hours\_studied\`, followed by a breakdown of how those outliers are distributed across \`completion\_status\` categories.

\---

\### 3. Completion Patterns

\*\*10. What are the overall completion, in-progress, and dropout rates across the platform?\*\*

\* \*\*Relevant Columns:\*\* \`enrollment\_id\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Frequency counts and relative percentage shares for each \`completion\_status\` category (\`Completed\`, \`Inprogress\`, \`Dropped\`).

\*\*11. Which courses experience the highest dropout rates and highest completion rates?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Two-way contingency table of \`course\_name\` by \`completion\_status\` with row-wise percentages, tested for statistical association using a Chi-Square Test of Independence.

\*\*12. How do hours studied differ between students who completed a course versus those who dropped out?\*\*

\* \*\*Relevant Columns:\*\* \`hours\_studied\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Compare distributions of \`hours\_studied\` across \`Completed\`, \`Inprogress\`, and \`Dropped\` statuses using group medians, IQRs, and a Mann-Whitney U test (or Kruskal-Wallis test across all three statuses).

\*\*13. Do students who drop out of high-workload courses log more hours before dropping than those in lower-workload courses?\*\*

\* \*\*Relevant Columns:\*\* \`course\_name\`, \`hours\_studied\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Filter for \`Dropped\` enrollments and compute the median and IQR of \`hours\_studied\` grouped by \`course\_name\` to compare pre-dropout effort across courses.

\*\*14. What proportion of \`Inprogress\` enrollments have already logged more study hours than the median study hours of \`Completed\` enrollments?\*\*

\* \*\*Relevant Columns:\*\* \`enrollment\_id\`, \`hours\_studied\`, \`completion\_status\`

\* \*\*Suggested Analysis Method:\*\* Benchmark calculation: compute the median \`hours\_studied\` for \`Completed\` enrollments, then calculate the percentage of \`Inprogress\` records exceeding that threshold.

\*\*15. Are \`Dropped\` or \`Inprogress\` enrollments associated with specific final grade entries (e.g., F or missing/unassigned grades)?\*\*

\* \*\*Relevant Columns:\*\* \`completion\_status\`, \`final\_grade\`

\* \*\*Suggested Analysis Method:\*\* Cross-tabulation of \`completion\_status\` vs. \`final\_grade\` (including null/blank checks) to audit grading records and understand how non-completed enrollments are graded.

\---

\### 4. Time Trends

\*\*16. How has total enrollment volume changed across enrollment years?\*\*

\* \*\*Relevant Columns:\*\* \`enrollment\_id\`, \`enrollment\_year\`

\* \*\*Suggested Analysis Method:\*\* Time-series aggregation counting distinct \`enrollment\_id\` records per \`enrollment\_year\`, paired with year-over-year (YoY) percentage growth calculations and a line chart.

\---

\# Part 4: Verification Analysis

\## Verification Rules

Every suggested question must pass three checks:

\### Check 1: Column Check

# Verification Results

## Claude Suggestions

| Question | Column Check | Method Check | Context Check | Result |
|-----------|-----------|-----------|-----------|-----------|
| Q1. How are final grades distributed within each course? | Pass | Pass | Pass | ✓ Verified |
| Q2. Which courses have the highest and lowest typical (median) grade? | Pass | Pass | Pass | ✓ Verified |
| Q3. Do grade distributions differ significantly across courses? | Pass | Pass | Pass | ✓ Verified |
| Q4. Which courses have the highest share of top grades (A/B) and failing grades (D/F)? | Pass | Pass | Pass | ✓ Verified |
| Q5. How many enrollments does each course have, and does popularity relate to outcomes? | Pass | Pass | Pass | ✓ Verified |
| Q6. What does the overall distribution of study hours look like? | Pass | Pass | Pass | ✓ Verified |
| Q7. Do average study hours differ across courses? | Pass | Pass | Pass | ✓ Verified |
| Q8. Is there an association between hours studied and final grade? | Pass | Pass | Pass | ✓ Verified |
| Q9. Does the hours-grade relationship vary by course? | Pass | Pass | Pass | ✓ Verified |
| Q10. Are there natural study-intensity groups and how do outcomes differ among them? | Pass | Pass | Pass | ✓ Verified |
| Q11. What is the overall completion rate, and how does it vary by course? | Pass | Pass | Pass | ✓ Verified |
| Q12. Do students who complete courses study more hours than those who do not? | Pass | Pass | Pass | ✓ Verified |
| Q13. Is completion status associated with final grade? | Pass | Pass | Pass | ✓ Verified |
| Q14. Is there a study-hours threshold below which completion becomes rare? | Pass | Pass | Pass | ✓ Verified |
| Q15. Within each course, how do hours studied and completion rates compare? | Pass | Pass | Pass | ✓ Verified |
| Q16. How has total enrollment volume changed across enrollment years? | Pass | Pass | Pass | ✓ Verified |
| Q17. Has the completion rate changed over time? | Pass | Pass | Pass | ✓ Verified |
| Q18. Has the grade distribution shifted across years? | Pass | Pass | Pass | ✓ Verified |
| Q19. Have average study hours changed across enrollment years? | Pass | Pass | Pass | ✓ Verified |
| Q20. Which courses have grown or shrunk the most in enrollment? | Pass | Pass | Pass | ✓ Verified |

### Summary for Claude
- Verified: 20
- Hallucinated: 0
- Context Missing: 0

---

## Gemini Suggestions

| Question | Column Check | Method Check | Context Check | Result | <br /> |
|---|---|---|---|---|:---|
| Q1. How does the distribution of final grades vary across different courses? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q2. Which courses have the highest and lowest median final grades? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q3. What is the overall failure rate (percentage of F grades) per course among completed enrollments? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q4. How much variation exists in student study hours across different courses? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q5. What is the overall distribution of hours studied across all student enrollments? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q6. Is there a monotonic relationship between hours studied and final grade achieved? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q7. How does the relationship between study hours and final grade differ from one course to another? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q8. Are there distinct study-hour thresholds associated with earning an A or B compared to a D or F? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q9. How common are extreme outliers within the dataset? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q10. What are the overall completion, in-progress, and dropout rates across the platform? | <br /> | Pass | Pass | ✓ Verified | <br /> |
| Q11. Which courses experience the highest dropout rates and highest completion rates? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q12. How do hours studied differ between students who completed a course versus those who dropped out? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q13. Do students who drop out of high-workload courses log more hours before dropping than those in lower-workload courses? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q14. What proportion of Inprogress enrollments have already logged more study hours than Completed enrollments? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q15. Are Dropped or Inprogress enrollments associated with specific final grade entries? | Pass | Pass | Pass | ✓ Verified | <br /> |
| Q16. How has total enrollment volume changed across enrollment years? | Pass | Pass | Pass | ✓ Verified | <br /> |

### Summary for Gemini
- Verified: 16
- Hallucinated: 0
- Context Missing: 0

---

## Overall Verification Findings

### Claude
Claude stayed very close to the provided data dictionary. All suggested questions used available columns, appropriate statistical methods, and aligned with Skyline's business goals. No hallucinations were identified.

### Gemini
Gemini generated several useful questions,ll suggested questions used available columns, appropriate statistical methods, and aligned with Skyline's business goals. No hallucinations were identified.

### Most Surprising Hallucination



























No halluciantions seen

Possibly because of small dataset? and well designed context?

\---

\# Reflection


The most surprising result was how similar the outputs from Claude and Gemini were. Even though they are different AI systems, both generated many of the same analytical questions around grades, study hours, completion rates, and enrollment trends.





