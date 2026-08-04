import pandas as pd
from IPython.display import display, HTML

def data_overview(df):
    display(HTML("<h2><u><i>DATASET OVERVIEW</i></u></h2><br>"))

    overview = {
        "Total Rows": len(df),
        "Total Columns": len(df.columns),
        "Total Missing Values": int(df.isnull().sum().sum()),
        "Total Duplicate Rows": int(df.duplicated().sum()),
        "Memory Usage(MB)": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2),
            2
        )
    }

    display(HTML(f"""
        <div style="
            border: 2px solid #4CAF50;
            border-radius: 10px;
            padding: 15px;
            background-color: #f9f9f9;
            color : black;
            font-family: Arial;
        ">

            <h3 style="color: #2E7D32; margin-top: 0;">
                📋 Dataset Summary
            </h3>

            <p>
                • The dataset contains
                <b>{overview['Total Rows']:,}</b> rows and
                <b>{overview['Total Columns']}</b> columns.
            </p>

            <p>
                • A total of
                <b>{overview['Total Missing Values']:,}</b>
                missing values were found across the dataset.
            </p>

            <p>
                • The dataset contains
                <b>{overview['Total Duplicate Rows']:,}</b>
                duplicate rows.
            </p>

            <p>
                • Total memory consumption is approximately
                <b>{overview['Memory Usage (MB)']} MB</b>.
            </p>

        </div>
    """))

def column_overview(df,identifier_cols):
    display(HTML("<h2><u><i>COLUMN OVERVIEW</i></u></h2><br>"))
    summary = []

    for col in df.columns:
        is_bool = pd.api.types.is_bool_dtype(df[col])
        is_numeric = ( pd.api.types.is_numeric_dtype(df[col])
                  and not is_bool)
    
        columns_summary = {
            "Column Name": col,
            "Data Type": str(df[col].dtype),
            "Missing Values": int(df[col].isnull().sum()),
            "Missing Percentage": round(
                (df[col].isnull().sum() / len(df)) * 100,
                2
            ),
            "Unique Values": int(df[col].nunique()),
            "Mean" : df[col].mean() if is_numeric else "N/A",
            "Median" : df[col].median() if is_numeric else "N/A",
            "Min" : df[col].min() if is_numeric else "N/A",
            "Max" : df[col].max() if is_numeric else "N/A",
            "Memory Usage(kb)" : round(df[col].memory_usage(deep=True) / (1024) , 1)
        }

        summary.append(columns_summary)

    summary_df = pd.DataFrame(summary)

    display(HTML(
        summary_df.to_html(
            index=False,
            border=0
        )
    ))
    display(HTML(f"""
    <br><p style="font-size:18px ; color:white">
    <b>Identifier Columns found ({len(identifier_cols)}):</b>
    {", ".join(identifier_cols)}<br>These columns appear to contain unique values for each record and are likely intended as identifiers rather than analytical features.
    </p>
    """))    