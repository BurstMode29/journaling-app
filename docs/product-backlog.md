# Product Backlog - Journaling CLI App

## Epic 1: Core Journaling Functionality
**Goal:** Enable users to create, store, and manage personal journal entries via command line

### Feature 1.1: Note Management System
**Story Points:** 8

#### User Story 1.1.1: Add Journal Entry
**As a** user  
**I want to** quickly add a journal entry with a simple command  
**So that** I can capture thoughts without interrupting my workflow  

**Acceptance Criteria:**
- User can run `journal add "my note here"` to create an entry
- Each entry automatically gets a unique ID, timestamp, and date
- Entry is saved to journal.json file immediately
- Command provides confirmation of successful save

#### User Story 1.1.2: List All Entries
**As a** user  
**I want to** view all my journal entries in chronological order  
**So that** I can review my thoughts and track patterns over time  

**Acceptance Criteria:**
- User can run `journal list` to see all entries
- Entries are displayed in reverse chronological order (newest first)
- Each entry shows ID, date/time, and full content
- Empty journal displays appropriate message

#### User Story 1.1.3: Delete Entry
**As a** user  
**I want to** remove unwanted journal entries by ID  
**So that** I can keep my journal clean and relevant  

**Acceptance Criteria:**
- User can run `journal delete <ID>` to remove an entry
- System validates ID exists before deletion
- Provides confirmation message after successful deletion
- Error message for invalid IDs

### Feature 1.2: Search and Discovery
**Story Points:** 5

#### User Story 1.2.1: Search Entry Content
**As a** user  
**I want to** search for journal entries containing specific keywords  
**So that** I can quickly find relevant thoughts and memories  

**Acceptance Criteria:**
- User can run `journal search <keyword>` to find matching entries
- Search is case-insensitive and searches entry content
- Search results show ID, date, and content with keyword highlighted
- No matches displays appropriate message

### Feature 1.3: User Experience
**Story Points:** 3

#### User Story 1.3.1: Help System
**As a** user  
**I want to** see available commands when I need help  
**So that** I can learn how to use the application effectively  

**Acceptance Criteria:**
- Running `journal` or `journal help` shows help menu
- Help menu lists all available commands with syntax
- Help is concise and easy to understand

#### User Story 1.3.2: Error Handling
**As a** user  
**I want to** receive clear error messages for invalid commands  
**So that** I understand what went wrong and how to fix it  

**Acceptance Criteria:**
- Invalid commands show helpful error messages
- Missing arguments prompt for correct syntax
- File I/O errors are handled gracefully

## Epic 2: Data Management
**Goal:** Ensure reliable storage and retrieval of journal data

### Feature 2.1: File Storage System
**Story Points:** 3

#### User Story 2.1.1: JSON Storage
**As a** user  
**I want to** have my journal entries stored in a readable format  
**So that** I can backup or manually edit my journal if needed  

**Acceptance Criteria:**
- All entries stored in journal.json in app directory
- File is human-readable and properly formatted
- File is created automatically on first use
- Data integrity is maintained across sessions

## Sprint Planning

### Sprint 1 (MVP - Week 1)
- User Story 1.1.1: Add Journal Entry
- User Story 1.1.2: List All Entries  
- User Story 1.3.1: Help System
- User Story 2.1.1: JSON Storage

### Sprint 2 (Enhanced Features - Week 2)
- User Story 1.1.3: Delete Entry
- User Story 1.2.1: Search Entry Content
- User Story 1.3.2: Error Handling

## Definition of Ready
- User story has clear acceptance criteria
- Technical approach is understood
- Dependencies are identified
- Story can be completed in one sprint
- Testable scenarios are defined