# Week 3 Task: Exploratory Data Analysis and Financial Data Visualization

**Role:** Construction Financial Modeling Intern – Junior Financial Analyst

**Project:** Virtual Construction Financial Modeling

## Report Purpose

This report adapts the supplied Week 3 EDA and visualization assignment to the Construction Financial Modeling Intern – Junior Financial Analyst project. It focuses on construction financial data rather than generic market or stock-price analysis.

## 1. Executive Summary

Week 3 applies exploratory data analysis (EDA) to the cleaned construction financial dataset prepared in Week 2. The purpose is to identify cost and revenue patterns, understand the distribution of project transactions, detect potential anomalies, examine relationships between financial variables, and communicate findings through clear visualizations.

From a Junior Financial Analyst perspective, EDA is an important step between data preparation and forecasting. Before building a forecast, the analyst needs to understand what the data is saying: which cost categories are largest, where spending is increasing, whether revenue is progressing as expected, and which observations may require investigation.

## 2. Project Context

The analysis relates to a virtual construction project with financial transactions classified into materials, direct labor, subcontractors, equipment, site overheads, professional fees, permits, administration, and contingency. The dataset also contains budget and actual amounts, dates, transaction types, payment status, and project progress where applicable.

The analysis is intended to support project financial control and management decision-making. It does not represent an actual company or confidential project.

## 3. Analytical Objectives

The Week 3 analysis has six main objectives:

1. Understand the structure and distribution of the cleaned financial data.
2. Measure central tendency and variation in financial transactions.
3. Compare budget and actual costs by category and period.
4. Identify monthly revenue and expenditure trends.
5. Examine relationships among selected financial variables.
6. Detect and investigate potential financial anomalies.

## 4. Dataset Exploration

The analyst begins by loading the cleaned dataset and reviewing its shape, columns, data types, sample records, and summary statistics.

Typical Python checks include:

df.head()
df.shape
df.info()
df.describe()
df.isna().sum()

These checks confirm that the Week 2 cleaning process produced a dataset that is suitable for analysis. The analyst should also verify the date range, number of projects, transaction types, and cost categories.

## 5. Descriptive Statistics

Descriptive statistics summarize the financial dataset before deeper analysis. Key measures include total, mean, median, minimum, maximum, standard deviation, and selected percentiles.

Mean provides an arithmetic average, while median indicates the middle observation and can be more representative when transaction values are highly skewed. Standard deviation describes the spread of observations around the mean.

For construction transactions, comparing mean and median can be useful because a small number of large supplier or subcontractor invoices may materially influence the average.

## 6. Cost Category Analysis

Total actual cost should be aggregated by construction category. The analyst should calculate both absolute cost and percentage of total cost.

Category Share % = Category Actual Cost / Total Actual Cost × 100.

The resulting ranking highlights the main cost drivers. Management can use this information to prioritize procurement reviews, subcontractor monitoring, labor planning, or other cost-control activities.

## 7. Budget vs Actual Analysis

Budget-versus-actual analysis identifies whether project spending is tracking the approved financial plan.

Cost Variance = Actual Cost − Budget Cost.

Cost Variance % = (Actual Cost − Budget Cost) / Budget Cost × 100, when the budget is non-zero.

The analysis should rank categories by the magnitude of unfavorable variance and then investigate the business reasons. A variance may arise from higher prices, greater quantities, timing differences, project progress, scope changes, or classification issues.

## 8. Monthly Trend Analysis

Financial transactions should be aggregated by month to understand how project spending and revenue change over time.

A line chart can show monthly actual cost and revenue. The analyst should look for increasing expenditure, spending peaks, delayed billing, changes in revenue timing, or months where costs rise faster than revenue.

Trend analysis should be interpreted alongside project progress because high costs in a particular month may be normal when a major construction milestone is reached.

## 9. Visualization 1 – Line Chart

The line chart should display monthly construction costs and revenue over time.

Purpose: Identify financial trends and timing patterns.

Analytical questions:
- Are costs increasing as construction progresses?
- Does revenue/billing follow project activity?
- Are there periods where cost growth exceeds revenue growth?
- Are there unusual monthly spikes?

Example Python structure:

monthly = df.groupby("month")[["actual_amount","budget_amount"]].sum()
monthly.plot(kind="line")
plt.title("Monthly Construction Financial Trend")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.show()

The exact column names should match the cleaned dataset.

## 10. Visualization 2 – Bar Chart

A bar chart should compare budget and actual cost by construction category.

Purpose: Show which categories are over or under budget.

The analyst should use consistent labels and clearly distinguish budget from actual values. The chart can be sorted by actual cost or variance to make the largest financial issues easier to identify.

## 11. Visualization 3 – Histogram

A histogram displays the distribution of transaction amounts.

Purpose: Understand whether most transactions are small, moderate, or large and whether the distribution is skewed.

In construction finance, the distribution may be influenced by many small operating transactions and fewer high-value supplier or subcontractor invoices. This can explain why the mean may differ substantially from the median.

## 12. Visualization 4 – Box Plot

A box plot provides a compact view of the distribution and potential outliers.

Purpose: Identify unusually large or small transaction values.

Potential outliers should not be automatically deleted. A high-value transaction may represent a legitimate major procurement or subcontractor payment. The analyst should investigate the record against business context and source documentation.

## 13. Visualization 5 – Scatter Plot

A scatter plot can be used to examine the relationship between two numerical variables, such as project progress and cumulative cost, or budget amount and actual amount.

Purpose: Identify patterns, clusters, or unusual observations.

A visible relationship does not establish causation. The analyst should use the scatter plot as an exploratory tool and support conclusions with financial and project context.

## 14. Correlation Analysis

Correlation measures the strength and direction of a linear relationship between numerical variables. A correlation coefficient generally ranges from -1 to +1.

A value closer to +1 indicates a strong positive linear association, a value closer to -1 indicates a strong negative linear association, and a value around zero indicates little linear association.

For the construction model, correlation may be reviewed among project progress, cumulative cost, revenue, transaction count, or other suitable numerical variables. Correlation should be treated as an analytical signal rather than proof that one variable causes another.

## 15. Anomaly Detection

Potential anomalies can be identified using descriptive statistics, percentiles, the interquartile range, or business thresholds.

IQR = Q3 − Q1.

Potential outliers can be flagged when they fall substantially outside the normal distribution. However, the analyst should review business context before changing the data.

Examples of records requiring investigation include unusually large material invoices, sudden cost increases, unexpected negative transactions, and large budget variances.

## 16. Financial Insights to Extract

The EDA should convert statistical output into practical financial insights. Examples include:

- Materials represent the largest share of project expenditure.
- A particular cost category has an unfavorable budget variance.
- Monthly spending increased during a major project phase.
- Revenue timing does not fully match cost timing.
- A small number of large transactions influence the average cost.
- Certain records require business review because of unusual values.

The final report should only state findings supported by the executed dataset.

## 17. Junior Analyst Interpretation Framework

For each important finding, the analyst should answer four questions:

1. What happened?
2. How large is the financial impact?
3. What could explain the result?
4. What action or further investigation is appropriate?

This prevents the report from becoming a collection of charts without business meaning.

## 18. Reproducibility and Documentation

The analysis should be reproducible. The analyst should preserve the cleaned dataset, Python notebook or script, chart-generation logic, assumptions, and report version.

Each visualization should include a title, axis labels, units, and a short interpretation. Code should use clear variable names and avoid unnecessary manual manipulation.

## 19. Quality-Control Checks

Before finalizing the EDA report, verify:

- Dataset row count and date range.
- Total actual cost against the cleaned dataset.
- Total budget against the approved model input.
- Category totals and category shares.
- Monthly aggregation.
- Variance formulas.
- Missing-value status.
- Outlier flags.
- Chart labels and units.
- Consistency between charts and written conclusions.

## 20. Expected Week 3 Deliverables

The Week 3 deliverable will contain a comprehensive EDA report with statistical summaries, budget-versus-actual analysis, monthly trend analysis, cost-category analysis, correlation review, anomaly investigation, and financial visualizations. The analysis will provide the evidence base for the forecasting task in Week 4.

## 21. Conclusion

Exploratory data analysis gives the Junior Financial Analyst a structured way to understand construction project financial performance before making forecasts. By combining descriptive statistics, variance analysis, trend analysis, correlation review, anomaly detection, and visual communication, the analyst can identify the most important financial drivers and areas requiring management attention.

The Week 3 workflow is: Explore → Measure → Compare → Visualize → Investigate → Interpret → Document. This creates a clear bridge between cleaned financial data and the predictive and decision-support work that follows.

## Analyst Review Checklist

- Confirm the Week 2 cleaned dataset is used as the analysis input.
- Reconcile totals before and after aggregation.
- Review cost categories and budget-versus-actual variances.
- Check monthly trends and project-progress context.
- Investigate potential outliers rather than automatically deleting them.
- Ensure every chart has labels, units, and a written interpretation.
- Document assumptions and limitations.
