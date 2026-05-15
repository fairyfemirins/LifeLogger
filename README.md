# LifeLogger

A lightweight, open-source CLI tool to track daily activities, habits, or expenses.

## Features
- Log timestamped entries (e.g., `LifeLogger log "Worked out for 30 minutes"`).
- View summaries of logs for the last N days (e.g., `LifeLogger summary --last 7`).
- Export logs to CSV or JSON (e.g., `LifeLogger export --format csv`).
- Search logs by keyword (e.g., `LifeLogger search "workout"`).

## Installation
```bash
pip install -r requirements.txt
```

## Usage
### Log an Entry
```bash
python lifelogger.py log "Your entry here"
```

### View Summary
```bash
python lifelogger.py summary --last 7  # Last 7 days
```

### Export Data
```bash
python lifelogger.py export --format csv  # or 'json'
```

### Search Entries
```bash
python lifelogger.py search "keyword"
```

## Technical Architecture
- **Language**: Python
- **Storage**: SQLite (file-based, no server required)
- **CLI**: `argparse` (built-in, no external dependencies)
- **Visualization**: `matplotlib` (optional, for generating graphs)

## License
MIT