#!/usr/bin/env python3
"""
Journaling CLI App - A simple command-line tool for personal journaling

This application allows users to create, list, search, and delete journal entries
from the command line. All entries are stored in a JSON file for easy backup.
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
        """Add a new journal entry"""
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

    def list_entries(self):
        """List all journal entries in reverse chronological order"""
        if not self.entries:
            print("No journal entries found. Add your first entry with: journal add \"Your thoughts here\"")
            return

        # Sort by timestamp, newest first
        sorted_entries = sorted(self.entries, key=lambda x: x['timestamp'], reverse=True)
        
        for entry in sorted_entries:
            # Format timestamp for display
            dt = datetime.fromisoformat(entry['timestamp'])
            formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S")
            
            print(f"\n[{entry['id']}] {formatted_date}")
            print(f"{entry['content']}")
            print("-" * 50)

    def search_entries(self, keyword):
        """Search entries by keyword (case-insensitive)"""
        keyword_lower = keyword.lower()
        matches = [entry for entry in self.entries 
                  if keyword_lower in entry['content'].lower()]
        
        if not matches:
            print(f"No entries found containing '{keyword}'")
            return

        print(f"Found {len(matches)} entries containing '{keyword}':\n")
        
        # Sort by timestamp, newest first
        sorted_matches = sorted(matches, key=lambda x: x['timestamp'], reverse=True)
        
        for entry in sorted_matches:
            dt = datetime.fromisoformat(entry['timestamp'])
            formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S")
            
            # Highlight keyword in content (simple approach)
            highlighted_content = entry['content'].replace(
                keyword, f"**{keyword}**"
            )
            
            print(f"[{entry['id']}] {formatted_date}")
            print(f"{highlighted_content}")
            print("-" * 50)

    def delete_entry(self, entry_id):
        """Delete an entry by ID"""
        original_count = len(self.entries)
        self.entries = [entry for entry in self.entries if entry['id'] != entry_id]
        
        if len(self.entries) < original_count:
            if self.save_entries():
                print(f"✓ Entry {entry_id} deleted successfully")
            else:
                print("✗ Failed to save changes")
        else:
            print(f"✗ Entry with ID '{entry_id}' not found")

    def show_help(self):
        """Display help information"""
        help_text = """
Journal CLI App - Personal Journaling Tool

USAGE:
    journal <command> [arguments]

COMMANDS:
    add "<text>"        Add a new journal entry
    list               List all entries (newest first)
    search "<keyword>" Search entries containing keyword
    delete <id>        Delete entry by ID
    help               Show this help message

EXAMPLES:
    journal add "Had a great day at work today!"
    journal list
    journal search "work"
    journal delete a1b2c3d4

Your journal entries are stored in 'journal.json' in this directory.
        """
        print(help_text.strip())


def main():
    app = JournalApp()
    
    if len(sys.argv) < 2:
        app.show_help()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide content for your journal entry")
            print("Usage: journal add \"Your entry content here\"")
            return
        content = " ".join(sys.argv[2:])
        app.add_entry(content)

    elif command == "list":
        app.list_entries()

    elif command == "search":
        if len(sys.argv) < 3:
            print("Error: Please provide a search keyword")
            print("Usage: journal search \"keyword\"")
            return
        keyword = " ".join(sys.argv[2:])
        app.search_entries(keyword)

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Please provide entry ID to delete")
            print("Usage: journal delete <entry-id>")
            return
        entry_id = sys.argv[2]
        app.delete_entry(entry_id)

    elif command == "help":
        app.show_help()

    else:
        print(f"Error: Unknown command '{command}'")
        print("Run 'journal help' to see available commands")


if __name__ == "__main__":
    main()