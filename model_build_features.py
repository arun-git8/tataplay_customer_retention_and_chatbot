import os
import pandas as pd

print("Load cleaned data:")
subscribers = pd.read_csv("data/clean/subscribers.csv")
recharges = pd.read_csv("data/clean/recharges.csv")

print("Earlier to 2026-04-01: recharge summary per subscriber as per churn window:")
pre_cutoff = recharges[recharges["recharge_date"] < "2026-04-01"].copy()

rec_summary = (
    pre_cutoff.groupby("subscriber_id")
    .agg(
        pre_cutoff_recharges_count=("recharge_id", "count"),
        pre_cutoff_success_count=("status", lambda s: (s == "success").sum()),
        pre_cutoff_failed_count=("status", lambda s: (s == "failed").sum()),
        pre_cutoff_success_amount_inr=(
            "amount_inr",
            lambda amt: amt[pre_cutoff.loc[amt.index, "status"] == "success"].sum(),
        ),
    )
    .reset_index()
)

df = subscribers.merge(rec_summary, on="subscriber_id", how="left")
for col in [
    "pre_cutoff_recharges_count",
    "pre_cutoff_success_count",
    "pre_cutoff_failed_count",
    "pre_cutoff_success_amount_inr",
]:
    df[col] = df[col].fillna(0)

print("Drop leaky columns & raw uncleaned city/ID columns before modeling:")
leaky_or_id_cols = [
    "subscriber_id",
    "city",
    "closure_request_logged",
    "next_cycle_recharge_inr",
]
cols_to_drop = [c for c in leaky_or_id_cols if c in df.columns]
model_df = df.drop(columns=cols_to_drop)

os.makedirs("data/processed", exist_ok=True)
model_df.to_csv("data/processed/modeling_features.csv", index=False)

print("Saved data/processed/modeling_features.csv")
print("Shape:", model_df.shape)
print("Dropped columns:", cols_to_drop)
print("Columns kept:", list(model_df.columns))
