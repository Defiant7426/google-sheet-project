import pandas as pd

def transform_df_to_json(df: pd.DataFrame) -> dict:
    """
    adapter
    """
    if df.empty:
        return {}
    
    ep_info = df.iloc[0]
    final_json = {
        "episodes": {
            "_id": ep_info["ep_id"],
            "name": ep_info["ep_name"],
            "actions": {
                "_id": ep_info["act_id"],
                "code": ep_info["act_code"],
                "rulesVariations": []
            }
        }
    }

    for _, rule_row in df.iterrows():
        when_value = rule_row["rule_when_value"]
        if isinstance(when_value, str) and "," in when_value:
            try:
                processed_value = [int(v.strip()) for v in when_value.split(",")]
            except ValueError:
                processed_value = [v.strip() for v in when_value.split(",")]
        else:
            processed_value = when_value

        rule_variation = {
            "_id": rule_row["rule_id"],
            "when": {
                "code": rule_row["rule_when_code"],
                "operator": rule_row["rule_when_operator"],
                "value": processed_value
            },
            "then": {
                "result": rule_row["rule_then_result"],
                "cie10Code": rule_row["rule_then_cie10Code"],
                "description": rule_row["rule_then_description"],
                "obsrec": rule_row["rule_then_obsrec"]
            }
        }
        final_json["episodes"]["actions"]["rulesVariations"].append(rule_variation)

    return final_json