from config import SAP_FOLDER

from config import SQL_FOLDER

from writers import save_dataframe

from generators.sap_generator import (
    generate_mara,
    generate_vbrk,
    generate_vbap
)

mara_df = generate_mara()
vbrk_df = generate_vbrk()
vbap_df = generate_vbap()

from generators.sql_generator import (
    generate_invoice_line_item,
    generate_producing_stat_ratio_detail,
    generate_costlist
)

invoice_df = generate_invoice_line_item()
production_df = generate_producing_stat_ratio_detail()
costlist_df = generate_costlist()


save_dataframe(
    mara_df,
    SAP_FOLDER,
    "MARA.csv"
)

save_dataframe(
    vbrk_df,
    SAP_FOLDER,
    "VBRK.csv"
)

save_dataframe(
    vbap_df,
    SAP_FOLDER,
    "VBAP.csv"
)

save_dataframe(
    invoice_df,
    SQL_FOLDER,
    "INVOICE_LINE_ITEM.csv"
)

save_dataframe(
    production_df,
    SQL_FOLDER,
    "PRODUCING_STAT_RATIO_DETAIL.csv"
)

save_dataframe(
    costlist_df,
    SQL_FOLDER,
    "COSTLIST.csv"
)