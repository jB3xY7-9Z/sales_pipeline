import dlt

# Sales Expectations

sales_rules = {
    'rule_1' : 'sales_id IS NOT NULL',
}

# Empty Streaming Table

dlt.create_streaming_table(
    name = 'sales_stg',
    expect_all_or_drop = sales_rules
)

# Creating East Sales Flow

@dlt.append_flow(target='sales_stg')

def east_sales():
    df = spark.readStream.table('practice_catalog.source.sales_east')
    return df

# Creating West Flow

@dlt.append_flow(target='sales_stg')

def west_sales():
    df = spark.readStream.table('practice_catalog.source.sales_west')
    return df