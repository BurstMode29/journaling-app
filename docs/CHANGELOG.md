# Changelog - Journaling CLI App

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Initial implementation of core journaling functionality
- Command-line interface for add, list, search, delete operations
- JSON file storage system
- Help system and error handling

## Release Guidelines

### Version Format: MAJOR.MINOR.PATCH

**MAJOR:** Incompatible API changes or major feature overhauls  
**MINOR:** New functionality added in a backwards compatible manner  
**PATCH:** Backwards compatible bug fixes

### Change Categories

**Added:** for new features  
**Changed:** for changes in existing functionality  
**Deprecated:** for soon-to-be removed features  
**Removed:** for now removed features  
**Fixed:** for any bug fixes  
**Security:** in case of vulnerabilities

### Example Entry Format:
```
## [1.0.0] - 2024-01-15
### Added
- [Story 1.1.1] Journal entry creation with `add` command
- [Story 1.1.2] Entry listing with `list` command
- JSON file storage system

### Changed
- Improved error messages for better user experience

### Fixed
- [Bug-001] Fixed special character encoding in entries
- [Bug-002] Resolved file permission error handling
```

### Commit Message Format
All commits should reference the story or bug being addressed:
- `[Story 1.1.1] Implement add command functionality`
- `[Bug-001] Fix special character encoding issue`
- `[Refactor] Improve JSON file handling`