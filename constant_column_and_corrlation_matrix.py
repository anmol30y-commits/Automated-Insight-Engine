import pandas as pd
from IPython.display import display, HTML

def constant_columns(df):

    findings = []

    for col in df.columns:

        if df[col].nunique(dropna=False) == 1:

            findings.append({
                "Constant Column": col,
                "Constant Value": df[col].iloc[0]
            })

    display(HTML("<h2><u><i>CONSTANT COLUMNS OVERVIEW</i></u></h2>"))

    if not findings:
        display(HTML("""
        <p style="color:green; font-weight:bold;">
            No constant columns detected.
        </p>
        """))
        return pd.DataFrame(columns=["Constant Column", "Constant Value"])

    constant_df = pd.DataFrame(findings)

    for _, row in constant_df.iterrows():
        display(HTML(f"""
        <p>
            <b>{row['Constant Column']}</b> contains only one unique value:
            <span style="color:blue; font-weight:bold;">
                {row['Constant Value']}
            </span>.
            This column may provide limited analytical value.
        </p>
        """))

    return constant_df
    
def correlation_analysis(df,threshold=0.7):
    numeric_df = df.select_dtypes(include="number")
    if numeric_df.shape[1] < 2:
        display(HTML("<h2><u><i>CORRELATION ANALYSIS</i></u></h2>"))
        print("Not enough numeric columns for correlation analysis.")
        return pd.DataFrame()
    try:
        identifier_cols, _ = identifier_columns(df)
        numeric_df = numeric_df.drop(columns=identifier_cols, errors="ignore")
    except:
        pass

    if numeric_df.shape[1] < 2:
        display(HTML("<h2><u><i>CORRELATION ANALYSIS</i></u></h2>"))
        print("No valid numeric columns available after removing identifiers.")
        return pd.DataFrame()
    corr_matrix = numeric_df.corr() 
    results = []
    columns = corr_matrix.columns

    for i in range(len(columns)):
            for j in range(i + 1, len(columns)):
    
                corr_value = corr_matrix.iloc[i, j]
    
                if abs(corr_value) >= threshold:
    
                    strength = ""
    
                    abs_corr = abs(corr_value)
    
                    if abs_corr >= 0.90:
                        strength = "Very Strong"
                    elif abs_corr >= 0.70:
                        strength = "Strong"
                    elif abs_corr >= 0.50:
                        strength = "Moderate"
                    else:
                        strength = "Weak"
    
                    direction = "Positive" if corr_value > 0 else "Negative"
    
                    results.append({
                        "Column 1": columns[i],
                        "Column 2": columns[j],
                        "Correlation": round(corr_value, 3),
                        "Strength": f"{strength} {direction}"
                    })
    correlation_df = pd.DataFrame(results)

    display(HTML("<h2><u><i>CORRELATION ANALYSIS</i></u></h2>"))

    if correlation_df.empty:
        print(f"No correlated columns found (|r| ≥ {threshold}).")
    else:
        correlation_df = correlation_df.sort_values(
            by="Correlation",
            key=lambda x: x.abs(),
            ascending=False
        ).reset_index(drop=True)

        display(correlation_df)

    return None