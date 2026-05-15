import dagster as dg

from c.assets import processed_data, sample_data
from c.monitoring import ai_monitor_failure_sensor, ai_monitor_success_sensor


defs = dg.Definitions(
    assets=[sample_data, processed_data],
    sensors=[
        ai_monitor_success_sensor,
        ai_monitor_failure_sensor,
    ],
)