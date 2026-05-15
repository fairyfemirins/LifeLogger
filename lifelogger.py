#!/usr/bin/env python3
"""
LifeLogger: A lightweight CLI tool to track daily activities, habits, or expenses.
"""

import argparse
import sqlite3
from datetime import datetime
import os

# Database setup
DB_PATH = os.path.expanduser("~/.lifelogger.db")


def init_db():
    """Initialize the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            entry TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def log_entry(entry: str):
    """Log a new entry."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO logs (entry) VALUES (?)", (entry,))
    conn.commit()
    conn.close()
    print(f"Logged: {entry}")


def view_summary(days: int = 7):
    """View summary of logs for the last N days."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT timestamp, entry FROM logs WHERE timestamp >= datetime('now', ?)", 
        (f"-{days} days",)
    )
    logs = cursor.fetchall()
    conn.close()
    
    if not logs:
        print("No logs found.")
        return
    
    print(f"\nLast {days} days:")
    for timestamp, entry in logs:
        print(f"{timestamp} - {entry}")


def export_data(format: str = "csv"):
    """Export logs to CSV or JSON."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, entry FROM logs")
    logs = cursor.fetchall()
    conn.close()
    
    if not logs:
        print("No logs to export.")
        return
    
    if format == "csv":
        import csv
        export_path = os.path.expanduser("~/lifelogger_export.csv")
        with open(export_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Entry"])
            writer.writerows(logs)
        print(f"Exported to {export_path}")
    elif format == "json":
        import json
        export_path = os.path.expanduser("~/lifelogger_export.json")
        with open(export_path, "w") as f:
            json.dump([{"timestamp": ts, "entry": entry} for ts, entry in logs], f, indent=2)
        print(f"Exported to {export_path}")
    else:
        print("Unsupported format. Use 'csv' or 'json'.")


def search_entries(keyword: str):
    """Search logs by keyword."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, entry FROM logs WHERE entry LIKE ?", (f"%{keyword}%",))
    logs = cursor.fetchall()
    conn.close()
    
    if not logs:
        print("No matching logs found.")
        return
    
    print(f"\nResults for '{keyword}':")
    for timestamp, entry in logs:
        print(f"{timestamp} - {entry}")


def main():
    init_db()
    
    parser = argparse.ArgumentParser(description="LifeLogger: Track your daily activities.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Log command
    log_parser = subparsers.add_parser("log", help="Log a new entry")
    log_parser.add_argument("entry", type=str, help="Entry to log")
    
    # Summary command
    summary_parser = subparsers.add_parser("summary", help="View summary of logs")
    summary_parser.add_argument("--last", type=int, default=7, help="Number of days to summarize")
    
    # Export command
    export_parser = subparsers.add_parser("export", help="Export logs to CSV or JSON")
    export_parser.add_argument("--format", type=str, default="csv", choices=["csv", "json"], help="Export format")
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search logs by keyword")
    search_parser.add_argument("keyword", type=str, help="Keyword to search for")
    
    args = parser.parse_args()
    
    if args.command == "log":
        log_entry(args.entry)
    elif args.command == "summary":
        view_summary(args.last)
    elif args.command == "export":
        export_data(args.format)
    elif args.command == "search":
        search_entries(args.keyword)


if __name__ == "__main__":
    main()