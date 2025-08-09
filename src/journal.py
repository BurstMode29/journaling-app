#!/usr/bin/env python3
"""
Journaling CLI App - User Story 1.1.1: Add Journal Entry

This implements the basic functionality to add journal entries with:
- Unique ID generation
- Automatic timestamp 
- JSON file storage
- Command confirmation
"""

import json
import sys
import os
from datetime import datetime
import uuid


class JournalApp:
    def __init__(self, journal_file="journal.json"):
        self.journal_file = journal_file
        self.entries = self.load_entries()

    def load_entries(self):
        """Load journal entries from JSON file"""
        if os.path.exists(self.journal_file):
            try:
                with open(self.journal_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading journal file: {e}")
                return []
        return []

    def save_entries(self):
        """Save journal entries to JSON file"""
        try:
            with open(self.journal_file, 'w', encoding='utf-8') as f:
                json.dump(self.entries, f, indent=2, ensure_ascii=False)
            return True
        except IOError as e:
            print(f"Error saving journal file: {e}")
            return False

    def add_entry(self, content):
        """Add a new journal entry - User Story 1.1.1"""
        entry = {
            "id": str(uuid.uuid4())[:8],
            "timestamp": datetime.now().isoformat(),
            "content": content
        }
        self.entries.append(entry)
        
        if self.save_entries():
            print(f"✓ Entry added successfully (ID: {entry['id']})")
        else:
            print("✗ Failed to save entry")


def main():
    app = JournalApp()
    
    if len(sys.argv) < 2:
        print("Journal CLI App - Add Entry Feature")
        print("Usage: journal add \"Your entry content here\"")
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide content for your journal entry")
            print("Usage: journal add \"Your entry content here\"")
            return
        content = " ".join(sys.argv[2:])
        app.add_entry(content)
    else:
        print(f"Feature not implemented yet: {command}")
        print("Available commands: add")
        print("Usage: journal add \"Your entry content here\"")


if __name__ == "__main__":
    main()