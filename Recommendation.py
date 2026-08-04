import pandas as pd
from IPython.display import display, HTML
from identifier import identifier_columns


def recommendations(df):

    insights = []

    # Lists
    constant_cols = []
    empty_cols = []

    # -------------------------
    # Identifier Columns
    # -------------------------
    identifier_list, _ = identifier_columns(df)

    # -------------------------
    # Constant & Empty Columns
    # -------------------------
    for col in df.columns:

        if df[col].isna().all():
            empty_cols.append(col)

        elif df[col].nunique(dropna=False) == 1:
            constant_cols.append(col)

    # -------------------------
    # Missing Values
    # -------------------------
    total_missing = df.isnull().sum().sum()
    missing_percentage = (total_missing / df.size) * 100

    if total_missing > 0:
        insights.append(
            f"The dataset contains "
            f"<b><span style='color:blue;'>{total_missing:,}</span></b> "
            f"missing values "
            f"(<b><span style='color:blue;'>{missing_percentage:.2f}%</span></b> of all values). "
            "Consider investigating the missing data before deciding whether to impute or remove it."
        )

    # -------------------------
    # Duplicate Rows
    # -------------------------
    duplicate_rows = df.duplicated().sum()

    if duplicate_rows > 0:
        insights.append(
            f"The dataset contains "
            f"<b><span style='color:blue;'>{duplicate_rows:,}</span></b> "
            "duplicate rows. Consider reviewing duplicate records before removing them."
        )

    # -------------------------
    # Empty Columns
    # -------------------------
    if empty_cols:
        insights.append(
            f"The following columns contain only missing values: "
            f"<b><span style='color:orange;'>{', '.join(empty_cols)}</span></b>. "
            "These columns provide no analytical value and may be removed."
        )

    # -------------------------
    # Constant Columns
    # -------------------------
    if constant_cols:
        insights.append(
            f"The following columns are constant: "
            f"<b><span style='color:orange;'>{', '.join(constant_cols)}</span></b>. "
            "These columns provide no analytical value and may be removed."
        )

    # -------------------------
    # Identifier Columns
    # -------------------------
    if identifier_list:
        insights.append(
            f"The following columns appear to be identifiers: "
            f"<b><span style='color:red;'>{', '.join(identifier_list)}</span></b>. "
            "Consider excluding them from statistical analysis or machine learning models."
        )

    # -------------------------
    # Memory Optimization
    # -------------------------
    memory_mb = df.memory_usage(deep=True).sum() / (1024 ** 2)

    if memory_mb >= 50:
        insights.append(
            f"The dataset currently uses "
            f"<b><span style='color:blue;'>{memory_mb:.2f} MB</span></b> "
            "of memory. Consider applying the memory optimization module to reduce memory usage by downcasting numeric types and converting suitable object columns to categorical or boolean types."
        )

    # -------------------------
    # Display
    # -------------------------
    display(HTML("<h2><u><i>RECOMMENDATIONS</i></u></h2>"))

    if insights:

        html = "<ol>"

        for insight in insights:
            html += f"<li>{insight}</li>"

        html += "</ol>"

        display(HTML(html))

    else:

        display(
            HTML(
                "<p style='color:green;font-weight:bold;'>"
                "✅ No recommendations generated."
                "</p>"
            )
        )