from pathlib import Path

import pandas as pd
# pyrefly: ignore [missing-import]
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Dagster AI Monitoring Dashboard",
    layout="wide",
)

st.title("Dagster AI Monitoring Dashboard")

EVENT_LOG_FILE = Path("monitoring_data/dagster_run_events.jsonl")

if not EVENT_LOG_FILE.exists():
    st.warning("No monitoring data found yet. Run a Dagster materialization first.")
    st.stop()

df = pd.read_json(EVENT_LOG_FILE, lines=True)

if df.empty:
    st.warning("Monitoring file exists, but it has no events yet.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date
df["hour"] = df["timestamp"].dt.floor("h")

total_runs = len(df)
success_runs = len(df[df["status"] == "SUCCESS"])
failed_runs = len(df[df["status"] == "FAILURE"])
success_rate = round((success_runs / total_runs) * 100, 2) if total_runs else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Runs", total_runs)
col2.metric("Successful Runs", success_runs)
col3.metric("Failed Runs", failed_runs)
col4.metric("Success Rate", f"{success_rate}%")

st.divider()

status_counts = df["status"].value_counts().reset_index()
status_counts.columns = ["status", "count"]

fig_status = px.bar(
    status_counts,
    x="status",
    y="count",
    title="Run Status Counts",
)

st.plotly_chart(fig_status, use_container_width=True)

runs_over_time = df.groupby(["hour", "status"]).size().reset_index(name="count")

fig_timeline = px.line(
    runs_over_time,
    x="hour",
    y="count",
    color="status",
    markers=True,
    title="Runs Over Time",
)

st.plotly_chart(fig_timeline, use_container_width=True)

job_counts = df.groupby(["job_name", "status"]).size().reset_index(name="count")

fig_jobs = px.bar(
    job_counts,
    x="job_name",
    y="count",
    color="status",
    title="Runs by Job / Asset Job",
)

st.plotly_chart(fig_jobs, use_container_width=True)

st.subheader("Latest Monitoring Events")
st.dataframe(
    df.sort_values("timestamp", ascending=False),
    use_container_width=True,
)