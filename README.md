# Insurance Risk & Profitability Analysis

## Objective
Analyze a simulated auto insurance portfolio to identify high-risk and profitable customer segments.

## Tools
- Python
- SQL
- Excel

## Methods
- Generated simulated policy and claims data
- Merged policy-level and claim-level data
- Calculated loss ratio, claim count, total claims, and profit
- Analyzed profitability by region, vehicle type, age band, and coverage type
- Exported summary tables to Excel
- Created charts for key risk segments

## Key Findings
- Overall portfolio loss ratio: 28.61%
- Sports cars had the highest vehicle-type loss ratio at 78.03%
- Drivers aged 18–24 had the highest age-band loss ratio at 33.02%
- Premium coverage had the highest coverage-type loss ratio at 37.50%
- Standard coverage had the strongest profitability profile among coverage types

## Files
- `data/policies.csv` — simulated policy data
- `data/claims.csv` — simulated claims data
- `notebooks/generate_data.py` — creates simulated data
- `notebooks/insurance_risk_analysis.py` — calculates risk and profitability metrics
- `sql/insurance_analysis_queries.sql` — SQL query for loss ratio analysis
- `outputs/insurance_profitability_dashboard.xlsx` — Excel workbook with summary tables
- `charts/` — exported visualizations
- `project_summary.md` — written summary of findings and recommendations

## Business Interpretation
The simulated portfolio is profitable overall, but certain segments show materially higher risk. Sports car policies, younger drivers, and premium coverage have elevated loss ratios and would require closer pricing review, underwriting controls, or deductible adjustments.