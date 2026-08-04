import pandas as pd
from IPython.display import display, HTML
def column_quality(df):
    findings = []

    for col in df.columns:
        column_analysis = {
            "Column": col,
            "Missing Values": df[col].isnull().sum(),
            "Missing Percentage": round(
                (df[col].isnull().sum() / len(df)) * 100, 2
            ),
        }

        findings.append(column_analysis)

    sumDf = pd.DataFrame(findings)
    sumDf = sumDf[sumDf["Missing Values"] > 0]

    display(HTML("<h2><u><i>MISSING COLUMNS OVERVIEW</i></u></h2>"))

    if sumDf.empty:
        display(HTML("""
        <p style="color:green; font-weight:bold;">
            No missing values detected.
        </p>
        """))
        return

    for _, row in sumDf.iterrows():
        display(HTML(f"""
        <p>
            <b>{row['Column']}</b> has
            <span style="color:red; font-weight:bold;">
                {row['Missing Values']}
            </span>
            missing values, representing
            <span style="color:red; font-weight:bold;">
                {row['Missing Percentage']}%
            </span>
            of the column.
        </p>
        """))


def dataset_quality(df):

    duplicate_rows = df.duplicated().sum()
    duplicate_percent = round((duplicate_rows / len(df)) * 100, 2)

    display(HTML("<h2><u><i>DUPLICATE ROWS OVERVIEW</i></u></h2>"))

    if duplicate_rows == 0:
        display(HTML("""
        <p style="color:green; font-weight:bold;">
            No duplicate rows detected.
        </p>
        """))
        return

    display(HTML(f"""
    <p>
        <b>Uploaded Dataset</b> has
        <span style="color:red; font-weight:bold;">
            {duplicate_rows}
        </span>
        duplicate rows, representing
        <span style="color:red; font-weight:bold;">
            {duplicate_percent}%
        </span>
        of the dataset.
    </p>
    """))
