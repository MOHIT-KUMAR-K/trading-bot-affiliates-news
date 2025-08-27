# Databricks DLT: Bronze ingestion (stub)
import dlt
import pyspark.sql.functions as F

@dlt.table
def news_bronze():
    # Replace cloudFiles path with your feed
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "json")
            .load("/mnt/news-feed/"))
