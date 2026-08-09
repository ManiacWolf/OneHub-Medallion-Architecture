# Databricks notebook source
from pyspark.sql.functions import (
    col,
    current_timestamp,
    lit,
    when
)

def transform_table(file_path, table_name, key_column, output_path):

    print("=" * 70)
    print(f"Processing {table_name}")
    print("=" * 70)

    df = (
        spark.read
             .option("header", True)
             .option("inferSchema", True)
             .csv(file_path)
    )

    initial_rows = df.count()

    df = df.dropDuplicates([key_column])

    df = df.fillna({
        "volume_metric": 0
    })

    df = (
        df.withColumn(
            "last_updated",
            col("last_updated").cast("timestamp")
        )
        .withColumn(
            "processed_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_system",
            lit("SAP")
        )
        .withColumn(
            "data_quality_status",
            when(
                col("volume_metric") > 0,
                "VALID"
            ).otherwise("INVALID")
        )
    )

    final_rows = df.count()

    print(f"Rows Before : {initial_rows}")
    print(f"Rows After  : {final_rows}")

    (
        df.write
          .mode("overwrite")
          .option("header", True)
          .csv(output_path)
    )

    return df

# COMMAND ----------

from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

BRONZE_PATH = "/Volumes/onehub-medallion-architecture/bronze/bronze/"
SILVER_PATH = "/Volumes/onehub-medallion-architecture/silver/silver/"

# COMMAND ----------

mara_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{BRONZE_PATH}MARA.csv")
)

# COMMAND ----------

display(mara_df.limit(10))

# COMMAND ----------

initial_rows = mara_df.count()

print(f"Initial Rows : {initial_rows}")

# COMMAND ----------

mara_df = mara_df.dropDuplicates(["material_no"])

# COMMAND ----------

after_duplicate_rows = mara_df.count()

print(f"Rows Before : {initial_rows}")
print(f"Rows After  : {after_duplicate_rows}")
print(f"Duplicates Removed : {initial_rows - after_duplicate_rows}")

# COMMAND ----------

mara_df = mara_df.fillna({
    "volume_metric": 0
})

# COMMAND ----------

display(mara_df.limit(10))

# COMMAND ----------

from pyspark.sql.functions import col

mara_df = (
    mara_df
        .withColumn(
            "last_updated",
            col("last_updated").cast("timestamp")
        )
)

# COMMAND ----------

from pyspark.sql.functions import current_timestamp

mara_df = (
    mara_df
        .withColumn(
            "processed_timestamp",
            current_timestamp()
        )
)

# COMMAND ----------

from pyspark.sql.functions import lit

mara_df = (
    mara_df
        .withColumn(
            "source_system",
            lit("SAP")
        )
)

# COMMAND ----------

from pyspark.sql.functions import when

mara_df = (
    mara_df
        .withColumn(
            "data_quality_status",
            when(
                col("volume_metric") > 0,
                "VALID"
            ).otherwise("INVALID")
        )
)

# COMMAND ----------

display(
    mara_df.select(
        "material_no",
        "volume_metric",
        "last_updated",
        "processed_timestamp",
        "source_system",
        "data_quality_status"
    )
)

# COMMAND ----------

# Create silver schema and volume if they don't exist
spark.sql("""
    CREATE SCHEMA IF NOT EXISTS `onehub-medallion-architecture`.silver
""")

spark.sql("""
    CREATE VOLUME IF NOT EXISTS `onehub-medallion-architecture`.silver.silver
""")

(
    mara_df.write
           .mode("overwrite")
           .option("header", True)
           .csv(f"{SILVER_PATH}MARA")
)

# COMMAND ----------

silver_mara_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{SILVER_PATH}MARA")
)

display(silver_mara_df)

# COMMAND ----------

print("Bronze Schema")
mara_df.printSchema()

print("\nSilver Schema")
silver_mara_df.printSchema()

# COMMAND ----------

mara_df = transform_table(
    f"{BRONZE_PATH}MARA.csv",
    "MARA",
    "material_no",
    f"{SILVER_PATH}MARA"
)

# COMMAND ----------

vbap_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{BRONZE_PATH}VBAP.csv")
)

print(vbap_df.columns)

# COMMAND ----------

vbap_df = transform_table(
    f"{BRONZE_PATH}VBAP.csv",
    "VBAP",
    "sales_document",
    f"{SILVER_PATH}VBAP"
)

# COMMAND ----------

vbrk_df = (
    spark.read
         .option("header", True)
         .option("inferSchema", True)
         .csv(f"{BRONZE_PATH}VBRK.csv")
)

print(vbrk_df.columns)

# COMMAND ----------

vbrk_df = transform_table(
    f"{BRONZE_PATH}VBRK.csv",
    "VBRK",
    "billing_document",
    f"{SILVER_PATH}VBRK"
)

# COMMAND ----------

summary = [
    ("MARA", mara_df.count(), len(mara_df.columns)),
    ("VBAP", vbap_df.count(), len(vbap_df.columns)),
    ("VBRK", vbrk_df.count(), len(vbrk_df.columns))
]

summary_df = spark.createDataFrame(
    summary,
    ["Table", "Rows", "Columns"]
)

display(summary_df)