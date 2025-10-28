import dlt
from pyspark.sql.functions import *

# Transforming Products Data
@dlt.view(
    name='products_enr_view'
)

def products_enr_view():
    df = spark.readStream.table('products_stg')
    df = df.withColumn(
        'price',
        col('price').cast('int')
    )
    return df

# Creating Destination Silver Table

dlt.create_streaming_table(
    name='products_enr'
)

dlt.create_auto_cdc_flow(
    target = "products_enr",
    source = "products_enr_view",
    keys = ["product_id"],
    sequence_by = "last_updated",
    stored_as_scd_type = 1
)

# Creating Silver View For Golden Layer

