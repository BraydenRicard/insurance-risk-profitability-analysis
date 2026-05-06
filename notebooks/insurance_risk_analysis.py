from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parents[1]
data_dir = project_dir / "data"

policies = pd.read_csv(data_dir / "policies.csv")
claims = pd.read_csv(data_dir / "claims.csv")

claims_by_policy = (
    claims.groupby("policy_id")
    .agg(
        claim_count=("claim_id", "count"),
        total_claims=("claim_amount", "sum")
    )
    .reset_index()
)

portfolio = policies.merge(claims_by_policy, on="policy_id", how="left")

portfolio["claim_count"] = portfolio["claim_count"].fillna(0)
portfolio["total_claims"] = portfolio["total_claims"].fillna(0)

portfolio["loss_ratio"] = portfolio["total_claims"] / portfolio["annual_premium"]
portfolio["profit"] = portfolio["annual_premium"] - portfolio["total_claims"]

summary = {
    "total_policies": len(portfolio),
    "total_premium": portfolio["annual_premium"].sum(),
    "total_claims": portfolio["total_claims"].sum(),
    "total_profit": portfolio["profit"].sum(),
}

overall_loss_ratio = portfolio["total_claims"].sum() / portfolio["annual_premium"].sum()

print("Portfolio Summary")
print("-----------------")
print(f"Total policies: {summary['total_policies']:,}")
print(f"Total premium: ${summary['total_premium']:,.2f}")
print(f"Total claims: ${summary['total_claims']:,.2f}")
print(f"Total profit: ${summary['total_profit']:,.2f}")
print("\nOverall loss ratio:", round(overall_loss_ratio, 4))

region_summary = (
    portfolio.groupby("region")
    .agg(
        policies=("policy_id", "count"),
        premium=("annual_premium", "sum"),
        claims=("total_claims", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

region_summary["loss_ratio"] = region_summary["claims"] / region_summary["premium"]

region_summary = region_summary.sort_values("loss_ratio", ascending=False)
region_summary["premium"] = region_summary["premium"].round(2)
region_summary["claims"] = region_summary["claims"].round(2)
region_summary["profit"] = region_summary["profit"].round(2)
region_summary["loss_ratio"] = region_summary["loss_ratio"].round(4)

print("\nLoss Ratio by Region")
print("--------------------")
print(region_summary.to_string(index=False))

vehicle_summary = (
    portfolio.groupby("vehicle_type")
    .agg(
        policies=("policy_id", "count"),
        premium=("annual_premium", "sum"),
        claims=("total_claims", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

vehicle_summary["loss_ratio"] = vehicle_summary["claims"] / vehicle_summary["premium"]

vehicle_summary = vehicle_summary.sort_values("loss_ratio", ascending=False)
vehicle_summary["premium"] = vehicle_summary["premium"].round(2)
vehicle_summary["claims"] = vehicle_summary["claims"].round(2)
vehicle_summary["profit"] = vehicle_summary["profit"].round(2)
vehicle_summary["loss_ratio"] = vehicle_summary["loss_ratio"].round(4)

print("\nLoss Ratio by Vehicle Type")
print("--------------------------")
print(vehicle_summary.to_string(index=False))

age_summary = (
    portfolio.groupby("age_band", observed=True)
    .agg(
        policies=("policy_id", "count"),
        premium=("annual_premium", "sum"),
        claims=("total_claims", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

age_summary["loss_ratio"] = age_summary["claims"] / age_summary["premium"]

age_summary = age_summary.sort_values("loss_ratio", ascending=False)
age_summary["premium"] = age_summary["premium"].round(2)
age_summary["claims"] = age_summary["claims"].round(2)
age_summary["profit"] = age_summary["profit"].round(2)
age_summary["loss_ratio"] = age_summary["loss_ratio"].round(4)

print("\nLoss Ratio by Age Band")
print("----------------------")
print(age_summary.to_string(index=False))

coverage_summary = (
    portfolio.groupby("coverage_type")
    .agg(
        policies=("policy_id", "count"),
        premium=("annual_premium", "sum"),
        claims=("total_claims", "sum"),
        profit=("profit", "sum")
    )
    .reset_index()
)

coverage_summary["loss_ratio"] = coverage_summary["claims"] / coverage_summary["premium"]

coverage_summary = coverage_summary.sort_values("loss_ratio", ascending=False)
coverage_summary["premium"] = coverage_summary["premium"].round(2)
coverage_summary["claims"] = coverage_summary["claims"].round(2)
coverage_summary["profit"] = coverage_summary["profit"].round(2)
coverage_summary["loss_ratio"] = coverage_summary["loss_ratio"].round(4)

print("\nLoss Ratio by Coverage Type")
print("---------------------------")
print(coverage_summary.to_string(index=False))

outputs_dir = project_dir / "outputs"
outputs_dir.mkdir(exist_ok=True)

portfolio.to_csv(outputs_dir / "portfolio_with_metrics.csv", index=False)
region_summary.to_csv(outputs_dir / "region_summary.csv", index=False)
vehicle_summary.to_csv(outputs_dir / "vehicle_summary.csv", index=False)
age_summary.to_csv(outputs_dir / "age_summary.csv", index=False)
coverage_summary.to_csv(outputs_dir / "coverage_summary.csv", index=False)

print("\nSaved summary files to outputs folder.")

excel_path = outputs_dir / "insurance_profitability_dashboard.xlsx"

with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    portfolio.to_excel(writer, sheet_name="Portfolio Data", index=False)
    region_summary.to_excel(writer, sheet_name="Region Summary", index=False)
    vehicle_summary.to_excel(writer, sheet_name="Vehicle Summary", index=False)
    age_summary.to_excel(writer, sheet_name="Age Summary", index=False)
    coverage_summary.to_excel(writer, sheet_name="Coverage Summary", index=False)

print(f"Saved Excel workbook: {excel_path}")

import matplotlib.pyplot as plt

charts_dir = project_dir / "charts"
charts_dir.mkdir(exist_ok=True)

plt.figure(figsize=(8, 5))
plt.bar(vehicle_summary["vehicle_type"], vehicle_summary["loss_ratio"])
plt.title("Loss Ratio by Vehicle Type")
plt.xlabel("Vehicle Type")
plt.ylabel("Loss Ratio")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(charts_dir / "loss_ratio_by_vehicle_type.png")
plt.close()

print("Saved chart: loss_ratio_by_vehicle_type.png")

plt.figure(figsize=(8, 5))
plt.bar(age_summary["age_band"], age_summary["loss_ratio"])
plt.title("Loss Ratio by Age Band")
plt.xlabel("Age Band")
plt.ylabel("Loss Ratio")
plt.tight_layout()
plt.savefig(charts_dir / "loss_ratio_by_age_band.png")
plt.close()

print("Saved chart: loss_ratio_by_age_band.png")

plt.figure(figsize=(8, 5))
plt.bar(coverage_summary["coverage_type"], coverage_summary["loss_ratio"])
plt.title("Loss Ratio by Coverage Type")
plt.xlabel("Coverage Type")
plt.ylabel("Loss Ratio")
plt.tight_layout()
plt.savefig(charts_dir / "loss_ratio_by_coverage_type.png")
plt.close()

print("Saved chart: loss_ratio_by_coverage_type.png")