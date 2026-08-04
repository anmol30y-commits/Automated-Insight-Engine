import pandas as pd
from IPython.display import display, HTML
from identifier import identifier_columns
import numpy as np
from constant_column_and_corrlation_matrix import constant_columns
def cols_need_attention(df):
    DATE_KEYWORDS = {
        "date",
        "time",
        "timestamp",
        "join",
        "created",
        "updated",
        "dob",
        "birth",
        "expiry",
        "expire",
        "start",
        "end"
    }

    _, results = identifier_columns(df)
    results = pd.DataFrame(results)

    constant_col = constant_columns(df)

    results_attention = []

    for col in df.columns:

        row = results[results["Column"] == col].iloc[0]
        issues = []

        # Primary Identifier
        if row["Classification"] == "Primary Identifier":
            issues.append("Primary Identifier")

        # Missing Values
        if row["Missing %"] > 10:
            issues.append(f"Missing Values ({row['Missing %']}%)")

        # Constant Columns
        if not constant_col.empty:
            if col in constant_col["Constant Column"].values:
                issues.append("Constant Column")

        # Numeric Column Checks
        if (
            pd.api.types.is_numeric_dtype(df[col])
            and not pd.api.types.is_bool_dtype(df[col])
        ):

            # Skewness
            skew = df[col].dropna().skew()

            if skew > 1:
                issues.append("Highly Right Skewed")
            elif 0.5 < skew <= 1:
                issues.append("Moderately Right Skewed")
            elif -1 <= skew < -0.5:
                issues.append("Moderately Left Skewed")
            elif skew < -1:
                issues.append("Highly Left Skewed")

            # Outlier Detection (IQR)
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)

            IQR = Q3 - Q1

            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR

            outlier_count = ((df[col] < lower) | (df[col] > upper)).sum()

            if outlier_count > 0:
                issues.append(f"Contains {outlier_count} Outliers")

        # Date Column Detection
        if any(keyword in col.lower() for keyword in DATE_KEYWORDS):

            parsed = pd.to_datetime(
                df[col],
                errors="coerce",
                format="mixed"
            )

            if parsed.notna().mean() > 0.8:
                issues.append("Datetime Column")

        # Near Constant Columns
        freq = df[col].value_counts(normalize=True, dropna=False).iloc[0]

        if freq >= 0.95 and df[col].nunique(dropna=False) > 1:
            issues.append(f"Near Constant ({freq:.1%} same values)")

        # Infinite Values
        if pd.api.types.is_numeric_dtype(df[col]):

            inf_count = np.isinf(df[col]).sum()

            if inf_count > 0:
                issues.append(f"Contains {inf_count} Infinite Values")

        # Add to Final Report
        if issues:
            results_attention.append({
                "Column": col,
                "Issues": ", ".join(issues)
            })

    attention_needed_cols = pd.DataFrame(results_attention)

    display(HTML("<h2><u><i>COLUMNS NEEDING ATTENTION</i></u></h2>"))

    if attention_needed_cols.empty:
        print("No columns require attention.")
    else:
        display(attention_needed_cols)

    return None