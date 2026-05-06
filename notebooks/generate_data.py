from pathlib import Path
import numpy as np
import pandas as pd

np.random.seed(42)

project_dir = Path(__file__).resolve().parents[1]
data_dir = project_dir / "data"
data_dir.mkdir(exist_ok=True)

n_policies = 1000

regions = ["Lower Mainland", "Vancouver Island", "Interior BC", "Northern BC"]
vehicle_types = ["Sedan", "SUV", "Truck", "Sports Car"]
coverage_types = ["Basic", "Standard", "Premium"]

policies = pd.DataFrame({
    "policy_id": range(1, n_policies + 1),
    "customer_age": np.random.randint(18, 76, n_policies),
    "region": np.random.choice(regions, n_policies, p=[0.45, 0.20, 0.25, 0.10]),
    "vehicle_type": np.random.choice(vehicle_types, n_policies, p=[0.40, 0.30, 0.20, 0.10]),
    "coverage_type": np.random.choice(coverage_types, n_policies, p=[0.35, 0.45, 0.20]),
    "deductible": np.random.choice([500, 1000, 2000], n_policies, p=[0.35, 0.45, 0.20])
})

policies["age_band"] = pd.cut(
    policies["customer_age"],
    bins=[17, 24, 34, 49, 64, 100],
    labels=["18-24", "25-34", "35-49", "50-64", "65+"]
)

base_premium = 1200

vehicle_factor = policies["vehicle_type"].map({
    "Sedan": 1.00,
    "SUV": 1.10,
    "Truck": 1.20,
    "Sports Car": 1.60
})

coverage_factor = policies["coverage_type"].map({
    "Basic": 0.85,
    "Standard": 1.00,
    "Premium": 1.35
})

age_factor = policies["age_band"].map({
    "18-24": 1.65,
    "25-34": 1.20,
    "35-49": 1.00,
    "50-64": 0.90,
    "65+": 1.10
}).astype(float)

region_factor = policies["region"].map({
    "Lower Mainland": 1.15,
    "Vancouver Island": 0.95,
    "Interior BC": 1.05,
    "Northern BC": 1.25
})

noise = np.random.normal(1.00, 0.08, n_policies)

policies["annual_premium"] = (
    base_premium * vehicle_factor * coverage_factor * age_factor * region_factor * noise
).round(2)

claims = []

for _, row in policies.iterrows():
    claim_lambda = 0.10

    if row["age_band"] == "18-24":
        claim_lambda += 0.16
    if row["vehicle_type"] == "Sports Car":
        claim_lambda += 0.14
    if row["region"] == "Northern BC":
        claim_lambda += 0.08
    if row["coverage_type"] == "Premium":
        claim_lambda += 0.05

    claim_count = np.random.poisson(claim_lambda)

    for _ in range(claim_count):
        severity_base = 2500

        if row["vehicle_type"] == "Sports Car":
            severity_base *= 1.55
        if row["coverage_type"] == "Premium":
            severity_base *= 1.35
        if row["deductible"] == 2000:
            severity_base *= 0.85

        claim_amount = np.random.lognormal(
            mean=np.log(severity_base),
            sigma=0.70
        )

        claims.append({
            "policy_id": row["policy_id"],
            "claim_amount": round(claim_amount, 2),
            "claim_type": np.random.choice(
                ["Collision", "Theft", "Weather", "Liability", "Glass", "Vandalism"],
                p=[0.42, 0.10, 0.18, 0.15, 0.10, 0.05]
            ),
            "at_fault": np.random.choice(["Yes", "No"], p=[0.60, 0.40])
        })

claims = pd.DataFrame(claims)
claims.insert(0, "claim_id", range(1, len(claims) + 1))

policies.to_csv(data_dir / "policies.csv", index=False)
claims.to_csv(data_dir / "claims.csv", index=False)

print(f"Created {len(policies)} policies")
print(f"Created {len(claims)} claims")
print("Files saved in the data folder.")