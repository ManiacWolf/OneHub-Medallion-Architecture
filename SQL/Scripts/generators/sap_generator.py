import random
import pandas as pd
from faker import Faker

from config import NUMBER_OF_ROWS

from helpers import (
    random_datetime,
    random_volume,
    random_material_number,
    random_material_description,
    random_material_type,
    random_plant,
    random_storage_location,
    random_purchasing_group,
    random_valuation_class,
    random_company_code,
    random_sales_org,
    random_country,
    random_currency,
    random_customer,
    random_billing_document,
    random_sales_document,
    random_item_number,
    random_base_unit,
    random_industry_sector
)

fake = Faker()


def generate_mara():

    rows = []

    for _ in range(NUMBER_OF_ROWS["MARA"]):

        last_updated = random_datetime()

        gross = round(random.uniform(5,100),2)
        net = round(gross-random.uniform(0.5,5),2)

        rows.append({

            "material_no": random_material_number(),

            "material_description": random_material_description(),

            "material_type": random_material_type(),

            "material_group": f"MG{random.randint(100,999)}",

            "industry_sector": random_industry_sector(),

            "plant": random_plant(),

            "storage_location": random_storage_location(),

            "base_unit": random_base_unit(),

            "purchasing_group": random_purchasing_group(),

            "valuation_class": random_valuation_class(),

            "manufacturer": fake.company(),

            "country_of_origin": random_country(),

            "gross_weight": gross,

            "net_weight": net,

            "volume_metric": random_volume(),

            "created_date": last_updated,

            "last_updated": last_updated

        })

    return pd.DataFrame(rows)


def generate_vbrk():

    rows=[]

    for _ in range(NUMBER_OF_ROWS["VBRK"]):

        last_updated=random_datetime()

        net=round(random.uniform(1000,50000),2)
        tax=round(net*0.18,2)

        rows.append({

            "billing_document":random_billing_document(),

            "billing_type":"F2",

            "company_code":random_company_code(),

            "sales_organization":random_sales_org(),

            "distribution_channel":"01",

            "division":"01",

            "customer_id":random_customer(),

            "billing_date":last_updated,

            "currency":random_currency(),

            "payment_terms":"NET30",

            "billing_status":"Completed",

            "tax_amount":tax,

            "net_amount":net,

            "gross_amount":net+tax,

            "volume_metric":random_volume(),

            "created_date":last_updated,

            "last_updated":last_updated

        })

    return pd.DataFrame(rows)


def generate_vbap():

    rows=[]

    for _ in range(NUMBER_OF_ROWS["VBAP"]):

        last_updated=random_datetime()

        qty=random.randint(1,100)
        price=round(random.uniform(100,1000),2)

        rows.append({

            "sales_document":random_sales_document(),

            "item_number":random_item_number(),

            "material_no":random_material_number(),

            "customer_id":random_customer(),

            "plant":random_plant(),

            "storage_location":random_storage_location(),

            "quantity":qty,

            "unit_price":price,

            "discount":round(price*0.05,2),

            "tax":round(price*0.18,2),

            "total_amount":round(qty*price,2),

            "currency":random_currency(),

            "volume_metric":random_volume(),

            "created_date":last_updated,

            "last_updated":last_updated

        })

    return pd.DataFrame(rows)