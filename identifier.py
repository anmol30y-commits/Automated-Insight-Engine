import pandas as pd
def identifier_columns(df):
    IDENTIFIER_KEYWORDS = {
    "id",
    "key",
    "code",
    "uuid",
    "guid",
    "serial",
    "number",
    "no",
    "ref",
    "reference"
}
    results = []
    for col in df.columns:
        score = 0 
        reasons = []
        column_name = col.lower()
        if any( keyword in column_name for keyword in IDENTIFIER_KEYWORDS):
            score += 30
            reasons.append("Identifier keyword found in the column name")
        # Check for uniqueness ratio
        Unique_ratio = df[col].nunique(dropna=True) / len(df)
        if Unique_ratio >= 0.99:
            score += 25
            reasons.append("Very high Uniqueness")
        elif Unique_ratio >= 0.90:
            score += 15
            reasons.append("High Uniqueness")
        elif Unique_ratio > 0.50:
            score += 5
            reasons.append("Moderate uniquness")

        # Calculating the missing percentage
        missing_percentage = (df[col].isna().sum() / len(df)) * 100
        if missing_percentage == 0:
            score += 10
            reasons.append("No missing value found")
        elif missing_percentage <= 5:
            score += 5
            reasons.append("Very few missing values found")
        else:
            score -= 10
            reasons.append("Many Missing values found")

        # checking the datatype for identifier column
            
        if pd.api.types.is_integer_dtype(df[col]):
            score += 5
            reasons.append("Integer datatype")
        elif pd.api.types.is_object_dtype(df[col]):
            score += 5
            reasons.append("Object/String datatype")
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            score -= 5
            reasons.append("Datetime datatype")
        elif pd.api.types.is_bool_dtype(df[col]):
            score -= 5
            reasons.append("Boolean datatype")
            
         # Calculate duplicate ratio
        duplicate_ratio = df[col].duplicated().sum() / len(df)
        # Score based on duplicate ratio
        if duplicate_ratio == 0:
            score += 15
            reasons.append("No duplicate values")
        
        elif duplicate_ratio <= 0.10:
            score += 10
            reasons.append("Very few duplicate values")
        
        elif duplicate_ratio <= 0.50:
            score += 5
            reasons.append("Moderate duplicate values")
        
        else:
            reasons.append("High duplicate values")

        # Classification of Idenfier

        if score >= 70:
            classification = "Primary Identifier"
        
        elif score >=45:
            classification = "Possible Identifier"
        
        else:
            classification = "Not Identifier"
        
         # Storing results    
        results.append({
            "Column" : col,
            "Unique Ratio" : round(Unique_ratio , 2),
            "Score" : score,
            "Reasons" : reasons,
            "Duplicate Ratio" : round(duplicate_ratio,2),
            "Classification": classification,
            "Missing %": round(missing_percentage,2),
            "Data Type": str(df[col].dtype)
                })
        
    identifier_list = [
            item["Column"]
            for item in results
            if item["Score"] >= 45
        ]
    return identifier_list,results

                
            