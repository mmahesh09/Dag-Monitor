import json
from datetime import datetime
from pathlib import Path

import dagster as dg


MONITOR_DIR = Path("monitoring_data")
MONITOR_DIR.mkdir(exist_ok=True)

EVENT_LOG_FILE = MONITOR_DIR / "dagster_run_events.jsonl"


def write_monitor_event(status: str, context):
    run = context.dagster_run

    event = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "run_id": run.run_id,
        "job_name": run.job_name,
        "status": status,
        "message": f"Dagster run {status}: {run.job_name}",
    }

    with open(EVENT_LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")


@dg.run_status_sensor(
    run_status=dg.DagsterRunStatus.SUCCESS,
    monitor_all_repositories=True,
    default_status=dg.DefaultSensorStatus.RUNNING,
)
def ai_monitor_success_sensor(context):
    write_monitor_event("SUCCESS", context)


@dg.run_status_sensor(
    run_status=dg.DagsterRunStatus.FAILURE,
    monitor_all_repositories=True,
    default_status=dg.DefaultSensorStatus.RUNNING,
)
def ai_monitor_failure_sensor(context):
    write_monitor_event("FAILURE", context)