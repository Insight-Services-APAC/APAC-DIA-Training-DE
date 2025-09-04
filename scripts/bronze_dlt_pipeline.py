import datetime
import dlt
import numpy
import pandas
from dlt.sources.filesystem import filesystem
import pyarrow as pa
from schemas.schemas import *
from scripts.load_to_bronze import write_delta

# Configure destinations
duckdb_dest = dlt.destinations.duckdb(
    credentials="duckdb/warehouse.duckdb"
)

parquet_dest = dlt.destinations.filesystem(
    bucket_url="lake/bronze/parquet",
    file_format="parquet"
)

#Define sources and resources:

@dlt.source(name="retail_bronze")
def retail_source(raw_path: str = "data_raw"):
    
    @dlt.resource(
        name="customers",
        write_disposition="replace",
        columns=customers_schema  # Use PyArrow schema
    )
    def load_customers():
        # Read CSV and yield data
        # DLT handles schema validation automatically
        pass
    
    @dlt.resource(
        name="orders",
        write_disposition="append",
        primary_key="order_id",
        merge_key="order_id"
    )
    def load_orders():
        # Incremental loading with automatic dedup
        pass
    
    @dlt.transformer(
        data_from=load_customers,
        write_disposition="replace"
    )
    def add_audit_columns(record):
        # Add ingestion_ts, src_filename, etc.
        return {
            **record,
            "ingestion_ts": datetime.utcnow(),
            "src_filename": dlt.current.source_state().get("file")
        }
    
    return [
        add_audit_columns,
        load_orders,
        # ... other resources
    ]
    
