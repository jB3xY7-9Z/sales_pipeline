# import dlt

# # Creating Straming Table

# @dlt.table(
#     name = 'first_stream_table'
# )

# def first_stream_table():

#     df = spark.readStream.table("practice_catalog.source.orders")

#     return df

# # Creating Materialized View

# @dlt.table(
#     name = 'first_mat_view'
# )

# def first_mat_view():
#     df = spark.read.table("practice_catalog.source.orders")
#     return df

# # Create View

# @dlt.view(
#     name = 'first_batch_view'
# )

# def first_batch_view():
#     df = spark.read.table('practice_catalog.source.orders')
#     return df

# # Create Streaming View

# @dlt.view(
#     name = 'first_streaming_view'
# )

# def first_streaming_view():
#     df = spark.readStream.table('practice_catalog.source.orders')
#     return df



