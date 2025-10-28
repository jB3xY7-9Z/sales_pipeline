import dlt

# Create an empty streaming table

dlt.create_streaming_table(
    name='dim_products'
)

# AUTO cdc flow

dlt.create_auto_cdc_flow(
    target = "dim_products",
    source = "products_enr_view",
    keys = ["product_id"],
    sequence_by = "last_updated",
    stored_as_scd_type = 2
)

