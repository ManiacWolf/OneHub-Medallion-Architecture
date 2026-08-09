# Databricks notebook source
# MAGIC %md
# MAGIC # ==============================
# MAGIC # ADLS Integration
# MAGIC # Reading Data from Unity Catalog Volume
# MAGIC # ==============================

# COMMAND ----------

vbrk_adls_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv("/Volumes/onehub-medallion-architecture/silver/silver/VBRK")
)

display(vbrk_adls_df.limit(10))

# COMMAND ----------

vbrk_adls_df.printSchema()

# COMMAND ----------

print("Total Records :", vbrk_adls_df.count())

# COMMAND ----------

vbrk_adls_df.explain()

# COMMAND ----------

# MAGIC %md
# MAGIC # =========================
# MAGIC # Business Transformation Pipeline
# MAGIC # Reading Silver Layer Tables
# MAGIC # =========================

# COMMAND ----------

vbrk_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv("/Volumes/onehub-medallion-architecture/silver/silver/VBRK")
)

vbap_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv("/Volumes/onehub-medallion-architecture/silver/silver/VBAP")
)

# COMMAND ----------

print("VBRK Records :", vbrk_df.count())
print("VBAP Records :", vbap_df.count())

# COMMAND ----------

print("===== VBRK Schema =====")
vbrk_df.printSchema()

print("\n===== VBAP Schema =====")
vbap_df.printSchema()

# COMMAND ----------

high_value_invoice_df = (
    vbrk_df
        .filter(vbrk_df.gross_amount > 50000)
)

# COMMAND ----------

print("High Value Invoices:")

high_value_invoice_df.count()

# COMMAND ----------

selected_invoice_df = (
    high_value_invoice_df.select(
        "billing_document",
        "customer_id",
        "gross_amount",
        "currency",
        "billing_date"
    )
)

# COMMAND ----------

selected_invoice_df.printSchema()

# COMMAND ----------

business_df = (
    selected_invoice_df.join(
        vbap_df,
        selected_invoice_df.billing_document == vbap_df.sales_document,
        "inner"
    )
)

# COMMAND ----------

print("Joined Records:")

business_df.count()

# COMMAND ----------

display(business_df.limit(20))

# COMMAND ----------

display(
    selected_invoice_df.select("billing_document")
                       .distinct()
                       .limit(10)
)

# COMMAND ----------

display(
    vbap_df.select("sales_document")
           .distinct()
           .limit(10)
)

# COMMAND ----------

print(selected_invoice_df.schema["billing_document"].dataType)

print(vbap_df.schema["sales_document"].dataType)

# COMMAND ----------

business_df = (
    selected_invoice_df.join(
        vbap_df,
        on="customer_id",
        how="inner"
    )
)

# COMMAND ----------

print("Joined Records:")

business_df.count()

# COMMAND ----------

display(business_df)

# COMMAND ----------

sample_records = business_df.collect()

for index, row in enumerate(sample_records, start=1):
    print(f"Record {index}")
    print(row)
    print("-" * 80)

# COMMAND ----------

business_df.explain()

# COMMAND ----------

# MAGIC %md
# MAGIC # ===========================
# MAGIC # Business Aggregations
# MAGIC # Customer Revenue Summary
# MAGIC # ===========================

# COMMAND ----------

from pyspark.sql.functions import (
    count,
    sum,
    avg,
    max,
    round
)

customer_summary_df = (
    business_df
        .groupBy("customer_id")
        .agg(
            count("billing_document").alias("total_invoices"),

            round(
                sum("gross_amount"), 2
            ).alias("total_revenue"),

            round(
                avg("gross_amount"), 2
            ).alias("average_invoice_value"),

            round(
                max("gross_amount"), 2
            ).alias("highest_invoice_value")
        )
)

# COMMAND ----------

display(customer_summary_df)

# COMMAND ----------

customer_summary_df.printSchema()

# COMMAND ----------

print("Total Customers:")

customer_summary_df.count()

# COMMAND ----------

customer_summary_df.explain()

# COMMAND ----------

# MAGIC %md
# MAGIC # ============================
# MAGIC # Creating the Managed Gold Table
# MAGIC # ============================

# COMMAND ----------

print("Current Catalog:")
print(spark.catalog.currentCatalog())

print("\nCurrent Database:")
print(spark.catalog.currentDatabase())

# COMMAND ----------

spark.sql("USE CATALOG `onehub-medallion-architecture`")
spark.sql("CREATE SCHEMA IF NOT EXISTS gold")
spark.sql("USE gold")

# COMMAND ----------

print(spark.catalog.currentCatalog())
print(spark.catalog.currentDatabase())

# COMMAND ----------

customer_summary_df.write \
    .mode("overwrite") \
    .saveAsTable("customer_sales_summary")

# COMMAND ----------

spark.sql("SHOW TABLES").show(truncate=False)

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM customer_sales_summary
    """)
)

# COMMAND ----------

display(
    spark.sql("""
        SELECT
            customer_id,
            total_revenue,
            highest_invoice_value
        FROM customer_sales_summary
        ORDER BY total_revenue DESC
    """)
)

# COMMAND ----------

spark.sql("""
DESCRIBE EXTENDED customer_sales_summary
""").show(truncate=False)

# COMMAND ----------

# MAGIC %md
# MAGIC # ==========================
# MAGIC # Export Gold Table to ADLS Gold Layer
# MAGIC # ==========================

# COMMAND ----------

gold_df = spark.table("customer_sales_summary")

display(gold_df)

# COMMAND ----------

gold_output_path = "/Volumes/onehub-medallion-architecture/gold/gold/customer_sales_summary"

# COMMAND ----------

(
    gold_df.write
        .mode("overwrite")
        .option("header", True)
        .csv(gold_output_path)
)

# COMMAND ----------

exported_df = spark.read \
    .option("header", True) \
    .csv(gold_output_path)

display(exported_df)

# COMMAND ----------

print("Managed Gold Table:")

print(gold_df.count())

print("\nExported CSV:")

print(exported_df.count())

# COMMAND ----------

display(
    exported_df.orderBy(
        exported_df.total_revenue.cast("double").desc()
    )
)