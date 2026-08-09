import random
import pandas as pd

from config import NUMBER_OF_ROWS

from helpers import (
    random_datetime,
    random_volume,
    random_material_number,
    random_customer,
    random_vendor,
    random_invoice,
    random_invoice_status,
    random_payment_term,
    random_currency,
    random_plant,
    random_shift,
    random_operator,
    random_status
)

def generate_invoice_line_item():

    rows = []

    invoice_ids = random.sample(
        range(100000, 1000000),
        NUMBER_OF_ROWS["INVOICE_LINE_ITEM"]
    )

    for i in range(NUMBER_OF_ROWS["INVOICE_LINE_ITEM"]):

        dt=random_datetime()

        qty=random.randint(1,50)
        price=round(random.uniform(100,5000),2)
        tax=round(price*0.18,2)

        rows.append({

            "invoice_id": invoice_ids[i],

            "invoice_number": random_invoice(),

            "customer_id": random_customer(),

            "material_no": random_material_number(),

            "quantity": qty,

            "unit_price": price,

            "tax": tax,

            "total_amount": round(qty*price+tax,2),

            "invoice_date": dt,

            "due_date": dt,

            "invoice_status": random_invoice_status(),

            "currency": random_currency(),

            "volume_metric": random_volume(),

            "created_date": dt,

            "last_updated": dt

        })

    return pd.DataFrame(rows)


def generate_producing_stat_ratio_detail():

    rows = []

    production_ids = random.sample(
        range(100000, 1000000),
        NUMBER_OF_ROWS["PRODUCING_STAT_RATIO_DETAIL"]
    )

    for i in range(NUMBER_OF_ROWS["PRODUCING_STAT_RATIO_DETAIL"]):

        dt=random_datetime()

        rows.append({

            "production_id": production_ids[i],

            "plant": random_plant(),

            "machine_id": f"MC-{random.randint(100,999)}",

            "production_date": dt,

            "shift": random_shift(),

            "efficiency_ratio": round(random.uniform(80,99),2),

            "rejection_ratio": round(random.uniform(0,5),2),

            "output_quantity": random.randint(100,1000),

            "downtime_minutes": random.randint(0,120),

            "operator": random_operator(),

            "volume_metric": random_volume(),

            "created_date": dt,

            "last_updated": dt,

            "remarks": "Production Completed",

            "status": random_status()

        })

    return pd.DataFrame(rows)


def generate_costlist():

    rows = []

    cost_ids = random.sample(
        range(100000, 1000000),
        NUMBER_OF_ROWS["COSTLIST"]
    )

    for i in range(NUMBER_OF_ROWS["COSTLIST"]):

        dt=random_datetime()

        material=round(random.uniform(500,2000),2)
        freight=round(random.uniform(100,500),2)
        labor=round(random.uniform(200,800),2)
        overhead=round(random.uniform(100,700),2)

        rows.append({

            "cost_id": cost_ids[i],

            "material_no": random_material_number(),

            "vendor": random_vendor(),

            "unit_cost": material,

            "freight_cost": freight,

            "labor_cost": labor,

            "overhead_cost": overhead,

            "total_cost": round(material+freight+labor+overhead,2),

            "currency": random_currency(),

            "plant": random_plant(),

            "effective_date": dt,

            "volume_metric": random_volume(),

            "created_date": dt,

            "last_updated": dt,

            "status": random_status()

        })

    return pd.DataFrame(rows)

