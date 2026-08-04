import pandas as pd
def load_files(file_name):
    file_name = Path(file_name)
    if file_name.exists():
        extension  = file_name.suffix.lower()
        try:
            if extension == ".csv":
                df = pd.read_csv(file_name)
            elif extension == ".json":
                df = pd.read_json(file_name)
            elif extension == ".xlsx":
                df = pd.read_excel(file_name)
            elif extension == ".parquet":
                df = pd.read_parquet(file_name)
            elif extension == ".tsv":
                df = pd.read_csv(file_name, sep="\t")
            else:
                print("Please upload the supported file format")
                return None
        except pd.errors.EmptyDataError:
            print("No data inside the file")
            return None
        except Exception as e:
            print(f"Error while reading file: {e}")
            return None    
        if df.empty:
            print("Dataset contains columns but no rows")
            return None
    else:
        print("File does not exist")
        return None
        
    return df  