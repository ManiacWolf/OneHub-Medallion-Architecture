import random
import string
from datetime import datetime, timedelta

from config import LOOKBACK_DAYS

from master_data import (
    MATERIAL_TYPES,
    PLANTS,
    STORAGE_LOCATIONS,
    PURCHASING_GROUPS,
    VALUATION_CLASSES,
    COMPANY_CODES,
    SALES_ORGS,
    COUNTRIES,
    MATERIAL_DESCRIPTIONS,
    CURRENCIES
)


def random_datetime():
    """
    Generate a random datetime within the last LOOKBACK_DAYS.
    """

    now = datetime.now()

    random_days = random.randint(0, LOOKBACK_DAYS)

    random_seconds = random.randint(0, 86400)

    return now - timedelta(
        days=random_days,
        seconds=random_seconds
    )


def random_material_type():
    return random.choice(MATERIAL_TYPES)


def random_material_description():
    return random.choice(MATERIAL_DESCRIPTIONS)


def random_plant():
    return random.choice(PLANTS)


def random_storage_location():
    return random.choice(STORAGE_LOCATIONS)


def random_purchasing_group():
    return random.choice(PURCHASING_GROUPS)


def random_valuation_class():
    return random.choice(VALUATION_CLASSES)


def random_company_code():
    return random.choice(COMPANY_CODES)


def random_sales_org():
    return random.choice(SALES_ORGS)


def random_country():
    return random.choice(COUNTRIES)


def random_currency():
    return random.choice(CURRENCIES)

def random_material_number():
    return f"MAT-{random.randint(10000000,99999999)}"


def random_customer():
    return f"CUST-{random.randint(10000,99999)}"


def random_billing_document():
    return f"9{random.randint(100000000,999999999)}"


def random_sales_document():
    return f"5{random.randint(100000000,999999999)}"


def random_item_number():
    return random.choice([10,20,30,40,50])


def random_base_unit():
    from master_data import BASE_UNITS
    return random.choice(BASE_UNITS)


def random_industry_sector():
    from master_data import INDUSTRY_SECTORS
    return random.choice(INDUSTRY_SECTORS)

def random_volume():
    import random
    return round(random.uniform(50, 1000), 2)

def random_invoice():
    return f"INV-{random.randint(100000,999999)}"


def random_vendor():
    from master_data import VENDORS
    return random.choice(VENDORS)


def random_payment_term():
    from master_data import PAYMENT_TERMS
    return random.choice(PAYMENT_TERMS)


def random_invoice_status():
    from master_data import INVOICE_STATUS
    return random.choice(INVOICE_STATUS)


def random_shift():
    from master_data import SHIFTS
    return random.choice(SHIFTS)


def random_operator():
    from master_data import OPERATORS
    return random.choice(OPERATORS)


def random_status():
    from master_data import STATUS
    return random.choice(STATUS)