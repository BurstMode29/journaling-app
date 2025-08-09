# Journaling CLI App

A simple command-line journaling application that helps you capture thoughts, track daily experiences, and manage personal notes efficiently from your terminal.

## Features

- **Quick Entry Creation**: Add journal entries with timestamps
- **List & Browse**: View all entries in chronological order  
- **Search**: Find entries by keyword
- **Delete**: Remove unwanted entries
- **JSON Storage**: Human-readable data format for easy backup

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd journaling-app
   ```

2. Make the journal script executable:
   ```bash
   chmod +x src/journal.py
   ```

## Usage

### Add a new entry
```bash
python src/journal.py add "Your journal entry here"
```

### List all entries
```bash
python src/journal.py list
```

### Search entries
```bash
python src/journal.py search "keyword"
```

### Delete an entry
```bash
python src/journal.py delete <entry-id>
```

### Show help
```bash
python src/journal.py help
```

## Data Storage

Journal entries are stored in `journal.json` in the application directory. This file is created automatically on first use and contains all your entries in JSON format for easy backup and portability.

## Development

This project follows Scrum methodology with comprehensive documentation in the `/docs` folder:

- Product Backlog and User Stories
- Test Plans and Test Cases  
- Definition of Done
- Bug tracking and changelog

## Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes and add tests
3. Commit with descriptive messages
4. Create a Pull Request

## License

This project is open source and available under the MIT License.