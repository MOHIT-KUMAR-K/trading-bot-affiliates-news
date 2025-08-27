# Databricks DLT: Silver — NER + Entity Linking stub
import dlt
import pyspark.sql.functions as F

@dlt.table
def news_silver():
    df = dlt.read_stream("news_bronze")
    # TODO: plug in NER + company alias resolution
    return df.withColumn("company_id", F.lit("DUMMY"))
