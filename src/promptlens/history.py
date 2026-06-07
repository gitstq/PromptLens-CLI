#!/usr/bin/env python3
"""
History Manager - 提取历史记录管理
Manages extraction history with SQLite-like JSON storage.
"""

import json
import os
from datetime import datetime


class HistoryManager:
    """Manages extraction history records."""

    def __init__(self, data_dir=None):
        self._data_dir = data_dir or os.environ.get(
            "PROMPTLENS_DATA_DIR",
            os.path.expanduser("~/.promptlens/data")
        )
        self._history_file = os.path.join(self._data_dir, "history.json")
        self._ensure_dir()
        self._records = self._load()

    def _ensure_dir(self):
        """Ensure data directory exists."""
        if not os.path.exists(self._data_dir):
            os.makedirs(self._data_dir, exist_ok=True)

    def _load(self):
        """Load history from file."""
        if os.path.exists(self._history_file):
            try:
                with open(self._history_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def _save(self):
        """Save history to file."""
        with open(self._history_file, "w", encoding="utf-8") as f:
            json.dump(self._records, f, indent=2, ensure_ascii=False)

    def save(self, extraction_result):
        """Save an extraction result to history."""
        record = {
            "id": len(self._records) + 1,
            "timestamp": extraction_result.timestamp,
            "model": extraction_result.model,
            "strategy": extraction_result.strategy,
            "confidence": extraction_result.confidence,
            "word_count": extraction_result.word_count,
            "char_count": extraction_result.char_count,
            "hash": extraction_result.hash,
            "extracted_prompt": extraction_result.extracted_prompt,
            "prompt_used": extraction_result.prompt_used,
        }
        self._records.append(record)
        self._save()
        return record

    def list(self, limit=20):
        """List recent history entries (without full prompt text)."""
        entries = []
        for record in reversed(self._records[-limit:]):
            entry = {k: v for k, v in record.items() if k != "extracted_prompt"}
            entries.append(entry)
        return entries

    def get(self, record_id):
        """Get a specific history entry by ID."""
        for record in self._records:
            if record.get("id") == record_id:
                return record
        return None

    def clear(self):
        """Clear all history records."""
        count = len(self._records)
        self._records = []
        self._save()
        return count

    def export_all(self):
        """Export all history records."""
        return list(self._records)

    def count(self):
        """Return total number of records."""
        return len(self._records)
