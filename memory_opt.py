from IPython.display import display, HTML
import pandas as pd 

import pandas as pd
from IPython.display import display, HTML


def memory_optimization(df, threshold=15):
    BOOLEAN_PAIRS = [
    {"true", "false"},
    {"yes", "no"},
    {"y", "n"},
    {"1", "0"},
    {"t", "f"},
    {"active", "inactive"},
    {"enabled", "disabled"},
    {"on", "off"},
    {"pass", "fail"},
    ]
    bool_mapping = {
    "true": True,
    "false": False,
    "yes": True,
    "no": False,
    "y": True,
    "n": False,
    "1": True,
    "0": False,
    "t": True,
    "f": False,
    "active": True,
    "inactive": False,
    "enabled": True,
    "disabled": False,
    "on": True,
    "off": False,
    "pass": True,
    "fail": False,
    }
    # Create a copy so the original dataframe remains unchanged
    df2 = df.copy()

    # Memory before optimization (MB)
    current_memory = df.memory_usage(deep=True).sum() / (1024 ** 2)

    # Store every optimization performed
    changes = []

    for col in df2.columns:

        original_dtype = str(df2[col].dtype)
  
        # OBJECT COLUMNS
        if df2[col].dtype == "object":

            unique_values = df2[col].nunique(dropna=True)
            missing = df2[col].isna().sum()
            value_set = set(
                df2[col]
                .dropna()
                .astype(str)
                .str.strip()
                .str.lower()
             )

            # Convert Yes/No, True/False type columns
            if unique_values == 2 and missing == 0 and value_set in BOOLEAN_PAIRS :

                try:
                    before = df2[col].memory_usage(deep=True)
                    temp = df2[col].astype("category")
                    after = temp.memory_usage(deep=True)
                    if after < before:
                        df2[col] = df2[col].astype(str).str.strip().str.lower().map(bool_mapping)
    
                        changes.append({
                            "Column": col,
                            "From": original_dtype,
                            "To": "bool",
                            "Reason": "Two unique values"
                        })

                except Exception:
                    pass

            # Convert low-cardinality object columns to category
            elif unique_values <= threshold:

                df2[col] = df2[col].astype("category")

                changes.append({
                    "Column": col,
                    "From": original_dtype,
                    "To": "category",
                    "Reason": f"Low cardinality ({unique_values} unique values)"
                })

        # INTEGER COLUMNS
        elif pd.api.types.is_integer_dtype(df2[col]):

            before = str(df2[col].dtype)

            if df2[col].min() >= 0:
                df2[col] = pd.to_numeric(df2[col], downcast="unsigned")
            else:
                df2[col] = pd.to_numeric(df2[col], downcast="integer")

            after = str(df2[col].dtype)

            if before != after:

                changes.append({
                    "Column": col,
                    "From": before,
                    "To": after,
                    "Reason": "Integer downcast"
                })
                
        # FLOAT COLUMNS
        elif pd.api.types.is_float_dtype(df2[col]):

            before = str(df2[col].dtype)

            df2[col] = pd.to_numeric(df2[col], downcast="float")

            after = str(df2[col].dtype)

            if before != after:

                changes.append({
                    "Column": col,
                    "From": before,
                    "To": after,
                    "Reason": "Float downcast"
                    
                })

    # MEMORY SUMMARY
    optimized_memory = df2.memory_usage(deep=True).sum() / (1024 ** 2)

    saving = current_memory - optimized_memory

    saving_percent = (
        (saving / current_memory) * 100
        if current_memory > 0
        else 0
    )
    memory_info = {
        "Total_Memory_Consumption" : current_memory,
        "Optimized_Memory" : optimized_memory,
        "Memory_Saving" : saving
    }

    memory_df = pd.DataFrame([memory_info])

    display(HTML("<h2><u><i>Memory Information</i></u></h2>"))
    display(memory_df)
    changes_df = pd.DataFrame(changes)
    display(HTML("<h2><u><i>Optimization Settings</i></u></h2>"))
    display(changes_df)

    return None


                
                

                
                
                
            