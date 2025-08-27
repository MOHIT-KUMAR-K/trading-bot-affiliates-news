# Databricks DLT: Gold — event extraction stub
import dlt
import pyspark.sql.functions as F

@dlt.table
def affiliate_events_gold():
    df = dlt.read("news_silver")
    # TODO: event extraction, polarity, materiality
    return df.select("article_id","published_at","company_id").withColumn("event_type", F.lit("unknown"))
