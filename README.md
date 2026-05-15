# Dag-Monitor

A Dagster AI Monitoring Dashboard that tracks and visualizes DAG (Directed Acyclic Graph) execution metrics, job performance, and asset runs in real-time.

## Overview

Dag-Monitor is a comprehensive monitoring solution for Dagster pipelines that provides:
- Real-time dashboard for monitoring Dagster job executions
- Success/failure rate tracking
- Job performance analytics
- Run history visualization
- Event log tracking and analysis

## Getting Started

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/mmahesh09/Dag-Monitor.git
cd Dag-Monitor
```

2. Install the project and dependencies:
```bash
pip install -e ".[dev]"
```

This will install:
- **Core Dependencies**: `dagster`, `dagster-cloud`
- **Dashboard Dependencies**: `pandas`, `plotly`, `streamlit`
- **Development Dependencies**: `dagster-webserver`, `pytest`

### Running the Project

#### Start Dagster Development Server
```bash
dagster dev
```
This will start the Dagster UI at `http://localhost:3000`

#### Launch the Monitoring Dashboard
In a separate terminal, run:
```bash
streamlit run monitor_dashboard.py
```
The Streamlit dashboard will be available at `http://localhost:8501`

## Project Structure

```
Dag-Monitor/
├── monitor_dashboard.py          # Streamlit dashboard for real-time monitoring
├── langchain_monitor_agent.py    # LangChain integration for AI-powered monitoring
├── pyproject.toml                # Project configuration and dependencies
├── README.md                      # This file
└── monitoring_data/              # Directory for event logs (auto-created)
    └── dagster_run_events.jsonl  # Dagster run event logs
```

## Features

### Dashboard Metrics
- **Total Runs**: Count of all executed jobs
- **Successful Runs**: Count of completed jobs
- **Failed Runs**: Count of failed jobs
- **Success Rate**: Percentage of successful runs

### Visualizations
1. **Run Status Counts**: Bar chart showing distribution of run statuses
2. **Runs Over Time**: Line chart tracking run frequency over time
3. **Runs by Job/Asset**: Breakdown of runs per job with status indicators
4. **Latest Monitoring Events**: Detailed table of recent events

## Configuration

### Event Log Location
The dashboard looks for monitoring data at:
```
monitoring_data/dagster_run_events.jsonl
```

This directory is automatically created if it doesn't exist.

### Data Format
Events should be stored in JSONL (JSON Lines) format with the following fields:
```json
{
  "timestamp": "2026-05-15T10:30:00Z",
  "status": "SUCCESS",
  "job_name": "example_job",
  "run_id": "12345"
}
```

## Development

### Adding New Dependencies

Edit `pyproject.toml` and add your dependencies to the `dependencies` list:
```toml
dependencies = [
    "existing-package",
    "new-package",
]
```

Then reinstall:
```bash
pip install -e "."
```

### Running Tests

Run the test suite using pytest:
```bash
pytest
```

### Schedules and Sensors

To enable Dagster Schedules or Sensors, ensure the Dagster Daemon is running:
```bash
dagster daemon run
```

## Deployment

### Deploy on Dagster+

The easiest way to deploy your Dagster project is to use [Dagster+](https://dagster.io/dagster-plus).

1. Create a Dagster+ account
2. Follow the [Dagster+ deployment guide](https://docs.dagster.io/dagster-plus/)
3. Configure your code location
4. Deploy your project

### Local Deployment

For production-like local deployment:
```bash
dagster dev --host 0.0.0.0 --port 3000
streamlit run monitor_dashboard.py --server.port 8501 --server.address 0.0.0.0
```

## Troubleshooting

### Dashboard shows "No monitoring data found"
- Ensure Dagster jobs are running and generating events
- Verify the `monitoring_data/` directory exists
- Check that event logs are being written to the correct location

### Missing dependencies
- Run `pip install -e ".[dev]"` to ensure all dependencies are installed
- Update `pyproject.toml` with any new required packages

### Connection errors
- Ensure Dagster server is running on `localhost:3000`
- Check that Streamlit is running on `localhost:8501`
- Verify no port conflicts with other services

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is part of the Dagster ecosystem. See [Dagster License](https://github.com/dagster-io/dagster/blob/master/LICENSE) for details.

## Support

- [Dagster Documentation](https://docs.dagster.io/)
- [Dagster Community Slack](https://dagster.io/community)
- [GitHub Issues](https://github.com/mmahesh09/Dag-Monitor/issues)

## Resources

- [Dagster Official Website](https://dagster.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Visualization Guide](https://plotly.com/python/)
- [Pandas Documentation](https://pandas.pydata.org/)

---

**Last Updated**: May 15, 2026
