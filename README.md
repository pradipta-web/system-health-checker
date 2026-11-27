# Python System Health Checker

A lightweight Python application for monitoring computer system health, including CPU, RAM, disk usage, battery status, and system uptime.

## Features

- Monitor CPU usage percentage.
- Monitor RAM usage and capacity.
- Monitor disk usage and capacity.
- Display battery percentage and charging status.
- Display system uptime.
- Show operating system information.
- Generate overall system health status.
- Export health reports to CSV.
- Refresh system health information.

## Requirements

- Python 3.8 or higher.
- psutil

## Installation

Clone this repository:

```bash
git clone https://github.com/pradipta-web/python-system-health-checker.git
```

Navigate to the project directory:

```bash
cd python-system-health-checker
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
py app.py
```

## Available Options

| Option | Description |
|---|---|
| 1 | View system information |
| 2 | Check system health |
| 3 | Refresh system information |
| 4 | Export health report |
| 5 | Exit application |

## Health Status

| Status | Description |
|---|---|
| HEALTHY | Resource usage is below 75% |
| WARNING | At least one resource reaches 75% |
| CRITICAL | At least one resource reaches 90% |

## Technologies

- Python
- psutil
- platform
- datetime
- CSV

## Output

The application generates a `health_report.csv` file containing system health monitoring results.

## License

This project is licensed under the MIT License.

## Author

**Kinervaaa**