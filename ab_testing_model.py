import sqlite3
from pathlib import Path
import pandas as pd
from scipy import stats

DATA_FILE = Path("ab_test_ml_results.csv")
DB_FILE = Path("ab_testing_analytics.db")

REQUIRED = {
    "user_id", "ab_test_group", "tenure_months", "monthly_spend",
    "session_count", "conversion_probability", "converted",
    "revenue_generated", "churn_risk_score", "ml_prediction"
}


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_FILE)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df


def assign_risk(row: pd.Series) -> str:
    # Simple, transparent portfolio scoring rule; not a trained ML model.
    score = 0
    if row["tenure_months"] < 12:
        score += 40
    elif row["tenure_months"] < 24:
        score += 20
    if row["session_count"] < 15:
        score += 30
    elif row["session_count"] < 25:
        score += 15
    if row["monthly_spend"] < 100:
        score += 30
    elif row["monthly_spend"] < 150:
        score += 15
    if score >= 60:
        return "High Risk"
    if score >= 30:
        return "Medium Risk"
    return "Low Risk"


def main() -> None:
    df = load_data()
    df["risk_category_recalculated"] = df.apply(assign_risk, axis=1)

    print("=== A/B TEST SUMMARY ===")
    summary = df.groupby("ab_test_group").agg(
        users=("user_id", "count"),
        conversions=("converted", "sum"),
        conversion_rate=("converted", "mean"),
        revenue=("revenue_generated", "sum"),
    )
    summary["conversion_rate"] *= 100
    print(summary.round(2))

    contingency = pd.crosstab(df["ab_test_group"], df["converted"])
    chi2, p_value, dof, _ = stats.chi2_contingency(contingency)
    print("\n=== CHI-SQUARE TEST ===")
    print(contingency)
    print(f"chi2={chi2:.4f}, dof={dof}, p_value={p_value:.6g}")
    print("Interpretation:", "Evidence of a difference between groups." if p_value < 0.05 else "No statistically significant difference detected at alpha=0.05.")

    print("\n=== RISK DISTRIBUTION ===")
    print(df["risk_category_recalculated"].value_counts())

    with sqlite3.connect(DB_FILE) as conn:
        db_tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table'", conn)
    print("\nSQLite tables:", db_tables["name"].tolist())


if __name__ == "__main__":
    main()
