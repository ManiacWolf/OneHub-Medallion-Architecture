# Databricks notebook source
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

SILVER_PATH = "/Volumes/onehub-medallion-architecture/silver/silver/"
GOLD_PATH = "/Volumes/onehub-medallion-architecture/gold/gold/"

# COMMAND ----------

mara_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{SILVER_PATH}MARA")
)

vbap_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{SILVER_PATH}VBAP")
)

vbrk_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{SILVER_PATH}VBRK")
)

# COMMAND ----------

dataset_summary = [
    ("MARA", mara_df.count()),
    ("VBAP", vbap_df.count()),
    ("VBRK", vbrk_df.count())
]

summary_df = spark.createDataFrame(
    dataset_summary,
    ["Table", "Rows"]
)

display(summary_df)

# COMMAND ----------

import builtins
largest_dataset = builtins.max(dataset_summary, key=lambda x: x[1])

print("Largest Dataset:", largest_dataset)

# COMMAND ----------

dataset_map = {
    "MARA": mara_df,
    "VBAP": vbap_df,
    "VBRK": vbrk_df
}

gold_df = dataset_map[largest_dataset[0]]

# COMMAND ----------

gold_df = (
    gold_df
        .withColumn(
            "gold_selection_reason",
            lit("Largest SAP dataset")
        )
)

# COMMAND ----------

display(gold_df.limit(20))

# COMMAND ----------

print(f"Selected Dataset : {largest_dataset[0]}")
print(f"Total Records    : {gold_df.count()}")

display(gold_df.limit(20))

# COMMAND ----------

print("Number of Rows    :", gold_df.count())
print("Number of Columns :", len(gold_df.columns))

print("\nColumns")

for column in gold_df.columns:
    print(column)

# COMMAND ----------

from pyspark.sql.functions import avg, max, min, sum

gold_df.select(
    min("volume_metric").alias("Minimum Volume"),
    avg("volume_metric").alias("Average Volume"),
    max("volume_metric").alias("Maximum Volume"),
    sum("volume_metric").alias("Total Volume")
).display()

# COMMAND ----------

gold_df.groupBy("data_quality_status") \
       .count() \
       .display()

# COMMAND ----------

gold_df.groupBy("source_system") \
       .count() \
       .display()

# COMMAND ----------

gold_df.select(
    min("processed_timestamp").alias("First Processing"),
    max("processed_timestamp").alias("Latest Processing")
).display()

# COMMAND ----------

gold_df.groupBy("plant") \
       .count() \
       .orderBy("count", ascending=False) \
       .display()

# COMMAND ----------

from pyspark.sql import Row
from pyspark.sql.functions import current_timestamp

summary = [
    Row(
        selected_dataset=largest_dataset[0],
        total_rows=gold_df.count(),
        total_columns=len(gold_df.columns),
        selection_reason="Largest SAP dataset",
        processing_timestamp=str(current_timestamp())
    )
]

summary_df = spark.createDataFrame(summary)

display(summary_df)

# COMMAND ----------

# MAGIC %md
# MAGIC # ==============================
# MAGIC # Databricks Fundamentals - DataFrame Operations
# MAGIC # ==============================

# COMMAND ----------

vbrk_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv("/Volumes/onehub-medallion-architecture/silver/silver/VBRK")
)

display(vbrk_df)

# COMMAND ----------

print("Schema")

vbrk_df.printSchema()

print("\nColumns")

for column in vbrk_df.columns:
    print(column)

# COMMAND ----------

selected_df = vbrk_df.select(
    "billing_document",
    "customer_id",
    "billing_date",
    "gross_amount",
    "volume_metric"
)

display(selected_df)

# COMMAND ----------

filtered_df = (
    vbrk_df.filter(
        vbrk_df.gross_amount > 50000
    )
)

display(filtered_df)

# COMMAND ----------

where_df = (
    vbrk_df.where(
        "volume_metric > 100"
    )
)

display(where_df)

# COMMAND ----------

from pyspark.sql.functions import col

enhanced_df = (
    vbrk_df.withColumn(
        "discounted_amount",
        col("gross_amount") * 0.90
    )
)

display(enhanced_df)

# COMMAND ----------

drop_df = enhanced_df.drop("discounted_amount")

display(drop_df)

# COMMAND ----------

distinct_df = (
    vbrk_df.select("customer_id")
           .distinct()
)

display(distinct_df)

# COMMAND ----------

ordered_df = (
    vbrk_df.orderBy(
        col("gross_amount").desc()
    )
)

display(ordered_df)

# COMMAND ----------

limited_df = (
    ordered_df.limit(10)
)

display(limited_df)

# COMMAND ----------

business_df = (
    vbrk_df
        .filter(col("gross_amount") > 50000)
        .select(
            "billing_document",
            "customer_id",
            "billing_date",
            "gross_amount",
            "volume_metric"
        )
        .orderBy(col("gross_amount").desc())
        .limit(20)
)

display(business_df)

# COMMAND ----------

# MAGIC %md
# MAGIC # ==============================
# MAGIC # Databricks Fundamentals - Join Operations
# MAGIC # ==============================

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

print("VBRK Rows :", vbrk_df.count())
print("VBAP Rows :", vbap_df.count())

# COMMAND ----------

print("VBRK Columns")
print(vbrk_df.columns)

print("\nVBAP Columns")
print(vbap_df.columns)

# COMMAND ----------

joined_df = (
    vbrk_df.alias("header")
    .join(
        vbap_df.alias("item"),
        on="customer_id",
        how="inner"
    )
)

display(joined_df)

# COMMAND ----------

business_join_df = (
    joined_df.select(
        "customer_id",
        "billing_document",
        "sales_document",
        "billing_date",
        "material_no",
        "quantity",
        "gross_amount",
        "total_amount",
        col("header.volume_metric")
    )
)

display(business_join_df)

# COMMAND ----------

print("Joined Row Count:", business_join_df.count())

# COMMAND ----------

from pyspark.sql.functions import count

business_join_df.groupBy("customer_id") \
    .agg(count("*").alias("Transactions")) \
    .orderBy("Transactions", ascending=False) \
    .display()

# COMMAND ----------

left_join_df = (
    vbrk_df.alias("header")
    .join(
        vbap_df.alias("item"),
        on="customer_id",
        how="left"
    )
)

display(left_join_df)

# COMMAND ----------

right_join_df = (
    vbrk_df.alias("header")
    .join(
        vbap_df.alias("item"),
        on="customer_id",
        how="right"
    )
)

display(right_join_df)

# COMMAND ----------

full_join_df = (
    vbrk_df.alias("header")
    .join(
        vbap_df.alias("item"),
        on="customer_id",
        how="outer"
    )
)

display(full_join_df)

# COMMAND ----------

print("Inner Join :", joined_df.count())
print("Left Join  :", left_join_df.count())
print("Right Join :", right_join_df.count())
print("Full Join  :", full_join_df.count())

# COMMAND ----------

# MAGIC %md
# MAGIC ### **General Relation:** 
# MAGIC
# MAGIC Inner ≤ Left ≤ Full
# MAGIC
# MAGIC Inner ≤ Right ≤ Full

# COMMAND ----------

from pyspark.sql.functions import col

unmatched_df = (
    left_join_df.filter(
        col("sales_document").isNull()
    )
)

display(unmatched_df)

# COMMAND ----------

# MAGIC %md
# MAGIC # ==============================
# MAGIC # Databricks Fundamentals - Aggregations
# MAGIC # ==============================

# COMMAND ----------

print("Total Records:", business_join_df.count())

# COMMAND ----------

from pyspark.sql.functions import sum

business_join_df.select(
    sum("gross_amount").alias("Total Revenue")
).display()

# COMMAND ----------

from pyspark.sql.functions import avg

business_join_df.select(
    avg("gross_amount").alias("Average Revenue")
).display()

# COMMAND ----------

from pyspark.sql.functions import min, max

business_join_df.select(
    min("gross_amount").alias("Minimum Revenue"),
    max("gross_amount").alias("Maximum Revenue")
).display()

# COMMAND ----------

from pyspark.sql.functions import sum

customer_revenue_df = (
    business_join_df
        .groupBy("customer_id")
        .agg(
            sum("gross_amount").alias("Total Revenue")
        )
        .orderBy("Total Revenue", ascending=False)
)

display(customer_revenue_df)

# COMMAND ----------

from pyspark.sql.functions import count, sum, avg

customer_summary_df = (
    business_join_df
        .groupBy("customer_id")
        .agg(
            count("*").alias("Transactions"),
            sum("gross_amount").alias("Total Revenue"),
            avg("gross_amount").alias("Average Revenue")
        )
        .orderBy("Total Revenue", ascending=False)
)

display(customer_summary_df)

# COMMAND ----------

from pyspark.sql.functions import count

material_summary_df = (
    business_join_df
        .groupBy("material_no")
        .agg(
            count("*").alias("Number of Transactions")
        )
        .orderBy("Number of Transactions", ascending=False)
)

display(material_summary_df)

# COMMAND ----------

from pyspark.sql.functions import sum

plant_summary_df = (
    business_join_df
        .groupBy("material_no")
        .agg(
            sum("gross_amount").alias("Material Revenue")
        )
        .orderBy("Material Revenue", ascending=False)
)

display(plant_summary_df)

# COMMAND ----------

from pyspark.sql.functions import count, sum, avg, min, max

business_join_df.agg(
    count("*").alias("Total Rows"),
    sum("gross_amount").alias("Total Revenue"),
    avg("gross_amount").alias("Average Revenue"),
    min("gross_amount").alias("Minimum Revenue"),
    max("gross_amount").alias("Maximum Revenue")
).display()

# COMMAND ----------

# MAGIC %md
# MAGIC # ===========================
# MAGIC # Databricks Fundamentals - Spark Actions & Execution
# MAGIC # ===========================

# COMMAND ----------

business_join_df.show(5)

# COMMAND ----------

first_record = business_join_df.first()

print(first_record)

# COMMAND ----------

top_records = business_join_df.take(5)

for row in top_records:
    print(row)

# COMMAND ----------

all_records = business_join_df.collect()

print("Total Records Collected:", len(all_records))

print(all_records[:5])

# COMMAND ----------

lazy_df = (
    business_join_df
        .filter("gross_amount > 50000")
        .select("customer_id", "gross_amount")
        .orderBy("gross_amount", ascending=False)
)

print("Transformations created successfully.")

# COMMAND ----------

lazy_df.show()

# COMMAND ----------

transformed_df = (
    business_join_df
        .filter("gross_amount > 50000")
        .select(
            "customer_id",
            "gross_amount"
        )
)

print(type(transformed_df))

# COMMAND ----------

transformed_df.count()

# COMMAND ----------

lazy_df.explain()

# COMMAND ----------

# MAGIC %md
# MAGIC # =============================
# MAGIC # Databricks Fundamentals - Query Optimization
# MAGIC # =============================

# COMMAND ----------

simple_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv("/Volumes/onehub-medallion-architecture/silver/silver/VBRK")
)

simple_df.explain()

# COMMAND ----------

simple_df.select(
    "customer_id",
    "gross_amount"
).explain()

# COMMAND ----------

simple_df.filter(
    "gross_amount > 50000"
).explain()

# COMMAND ----------

joined_df.explain()