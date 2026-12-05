from pyspark.sql.functions import col


def get_failed_payments(df):
    return df.filter(col("status") == "FAILED")
