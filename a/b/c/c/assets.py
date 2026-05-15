import dagster as dg


@dg.asset
def sample_data(context: dg.AssetExecutionContext):
    context.log.info("Creating sample data...")
    data = [1, 2, 3, 4, 5]
    context.log.info(f"Sample data: {data}")
    return data


@dg.asset(deps=[sample_data])
def processed_data(context: dg.AssetExecutionContext):
    context.log.info("Processing sample data...")
    result = "Sample Dagster run completed successfully"
    context.log.info(result)
    return result
