import sys
import os
import json

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from scripts.read_sheets import read_google_sheet
from backend.data_transformer import transform_df_to_json

def main():
    df = read_google_sheet()

    nested_json = transform_df_to_json(df)

    print(json.dumps(nested_json, indent = 4, ensure_ascii=False))


if __name__ == "__main__":
    main()