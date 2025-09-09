import gspread
import pandas as pd
from google.oauth2.service_account import Credentials

# --- Configuracion inicial ---
SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets"
]

SERVICE_ACCOUNT_FILE = "credencials/gen-lang-client-0860135999-3d0060c980da.json"

SPREADSHEET_ID = "1focE8ROdrqBc-CbAh0lW8yROCS4iczLgwW-_-5N3_8Y"  # tu ID real
WORKSHEET_NAME = "REGLAS"  # nombre de la pestaña dentro del Sheets

def read_google_sheet():
    try:
        creds = Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPE
        )
        client = gspread.authorize(creds)

        print("Abriendo la hoja de cálculo por ID…")
        sheet = client.open_by_key(SPREADSHEET_ID).worksheet(WORKSHEET_NAME)

        records = sheet.get_all_records()
        df = pd.DataFrame(records)
        df["rule_when_value"] = df["rule_when_value"].astype(str)
        print("Datos leídos")
        return df

    except FileNotFoundError:
        print("No se encontró el archivo de credenciales.")
        return None
    except gspread.exceptions.WorksheetNotFound:
        print(f"No se encontró la pestaña '{WORKSHEET_NAME}'.")
        return None
    except gspread.exceptions.SpreadsheetNotFound:
        print("No se encontró el Spreadsheet (ID incorrecto o falta de permisos).")
        return None
    except Exception as e:
        print("Ocurrió un error inesperado:", repr(e))
        return None

if __name__ == "__main__":
    df = read_google_sheet()
    if df is not None:
        print(df.head())
