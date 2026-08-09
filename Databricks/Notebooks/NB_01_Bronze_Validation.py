# Databricks notebook source
print("Welcome to OneHub Medallion Architecture!")
print("Databricks is ready.")

# COMMAND ----------

spark

# COMMAND ----------

data = [
    (1, "MARA"),
    (2, "VBAP"),
    (3, "VBRK")
]

columns = ["id", "table_name"]

df = spark.createDataFrame(data, columns)

display(df)

# COMMAND ----------

mara_df = (
    spark.read
         .option("header", "true")
         .option("inferSchema", "true")
         .csv("/Volumes/onehub-medallion-architecture/bronze/bronze/MARA.csv")
)

# COMMAND ----------

display(mara_df)

# COMMAND ----------

mara_df.printSchema()

# COMMAND ----------

print("Total Records :", mara_df.count())

# COMMAND ----------

required_columns = [
    "volume_metric",
    "last_updated"
]

missing_columns = [
    col for col in required_columns
    if col not in mara_df.columns
]

if len(missing_columns) == 0:
    print("All required columns are present.")
else:
    print("Missing Columns:", missing_columns)

# COMMAND ----------

from pyspark.sql.functions import col, count, when

mara_df.select(
    [
        count(when(col(c).isNull(), c)).alias(c)
        for c in mara_df.columns
    ]
).display()

# COMMAND ----------

from pyspark.sql.functions import count

duplicates = (
    mara_df.groupBy("material_no")
           .count()
           .filter("count > 1")
)

display(duplicates)

# COMMAND ----------

from pyspark.sql.functions import col, count, when

def validate_table(file_path, table_name, key_column):
    print("=" * 70)
    print(f"Validating : {table_name}")
    print("=" * 70)

    df = (
        spark.read
             .option("header", "true")
             .option("inferSchema", "true")
             .csv(file_path)
    )

    print("\nTotal Records")
    print(df.count())

    print("\nSchema")
    df.printSchema()

    print("\nSample Data")
    display(df.limit(10))

    print("\nNull Analysis")
    display(
        df.select(
            [
                count(when(col(c).isNull(), c)).alias(c)
                for c in df.columns
            ]
        )
    )

    print("\nDuplicate Analysis")

    display(
        df.groupBy(key_column)
          .count()
          .filter("count > 1")
    )

    return df

# COMMAND ----------

mara_df = validate_table(
    "/Volumes/onehub-medallion-architecture/bronze/bronze/MARA.csv",
    "MARA",
    "material_no"
)

# COMMAND ----------

vbap_df = validate_table(
    "/Volumes/onehub-medallion-architecture/bronze/bronze/VBAP.csv",
    "VBAP",
    "sales_document"
)

# COMMAND ----------

vbrk_df = validate_table(
    "/Volumes/onehub-medallion-architecture/bronze/bronze/VBRK.csv",
    "VBRK",
    "billing_document"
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