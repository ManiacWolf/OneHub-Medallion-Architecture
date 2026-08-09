from pathlib import Path
from faker import Faker

fake = Faker()

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "data"
SAP_FOLDER = DATA_FOLDER / "sap"
SQL_FOLDER = DATA_FOLDER / "sql"

LOOKBACK_DAYS = 30
CURRENCY = "INR"

NUMBER_OF_ROWS = {
    "MARA": 800,
    "VBRK": 1200,
    "VBAP": 1800,
    "INVOICE_LINE_ITEM": 1000,
    "PRODUCING_STAT_RATIO_DETAIL": 1000,
    "COSTLIST": 1000
}