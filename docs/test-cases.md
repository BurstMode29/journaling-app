# Test Cases - Journaling CLI App

## TC001: Add Journal Entry - Happy Path
**Story:** 1.1.1 Add Journal Entry  
**Priority:** High  
**Type:** Functional

**Preconditions:**
- Application is installed and accessible
- User has write permissions in application directory

**Test Steps:**
1. Run command: `journal add "This is my first entry"`
2. Verify success message is displayed
3. Check journal.json file is created/updated
4. Verify entry contains ID, timestamp, and content

**Expected Result:**
- Success confirmation message
- journal.json contains new entry with auto-incremented ID
- Entry has current date/time
- File is valid JSON format

**Test Data:** `"This is my first entry"`

---

## TC002: Add Entry with Special Characters
**Story:** 1.1.1 Add Journal Entry  
**Priority:** Medium  
**Type:** Functional

**Test Steps:**
1. Run command: `journal add "Entry with symbols: !@#$%^&*()"`
2. Verify entry is saved correctly
3. Check special characters are preserved

**Expected Result:**
- Entry saved with all special characters intact
- No encoding or escaping issues

**Test Data:** `"Entry with symbols: !@#$%^&*()"`

---

## TC003: List Entries - Empty Journal
**Story:** 1.1.2 List All Entries  
**Priority:** High  
**Type:** Functional

**Preconditions:**
- No existing journal.json file OR empty journal

**Test Steps:**
1. Run command: `journal list`
2. Verify appropriate empty message

**Expected Result:**
- Message: "No journal entries found." or similar
- No error or crash

---

## TC004: List Entries - Multiple Entries
**Story:** 1.1.2 List All Entries  
**Priority:** High  
**Type:** Functional

**Preconditions:**
- Journal contains 3+ entries with different timestamps

**Test Steps:**
1. Add entries at different times (use test data)
2. Run command: `journal list`
3. Verify order is reverse chronological

**Expected Result:**
- Entries displayed newest first
- All entries show ID, date/time, content
- Formatting is readable

---

## TC005: Delete Entry - Valid ID
**Story:** 1.1.3 Delete Entry  
**Priority:** High  
**Type:** Functional

**Preconditions:**
- Journal contains at least 2 entries

**Test Steps:**
1. Note an existing entry ID
2. Run command: `journal delete <ID>`
3. Verify confirmation message
4. Run `journal list` to confirm deletion
5. Check journal.json file

**Expected Result:**
- Confirmation message displayed
- Entry no longer appears in list
- Other entries remain unchanged
- Valid JSON maintained

---

## TC006: Delete Entry - Invalid ID
**Story:** 1.1.3 Delete Entry  
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Run command: `journal delete 9999` (non-existent ID)
2. Verify error message

**Expected Result:**
- Clear error message: "Entry with ID 9999 not found" or similar
- No changes to journal.json
- Application doesn't crash

---

## TC007: Search - Found Results
**Story:** 1.2.1 Search Entry Content  
**Priority:** High  
**Type:** Functional

**Preconditions:**
- Journal contains entries with searchable keywords

**Test Steps:**
1. Add entry containing "meeting"
2. Add entry containing "vacation"
3. Run command: `journal search meeting`
4. Verify only matching entries returned

**Expected Result:**
- Only entries containing "meeting" displayed
- Search is case-insensitive
- Results show ID, date, and content

**Test Data:** Keywords: "meeting", "vacation"

---

## TC008: Search - No Results
**Story:** 1.2.1 Search Entry Content  
**Priority:** Medium  
**Type:** Functional

**Test Steps:**
1. Run command: `journal search nonexistentkeyword`
2. Verify appropriate message

**Expected Result:**
- Message: "No entries found matching 'nonexistentkeyword'" or similar
- No error or crash

---

## TC009: Help Command
**Story:** 1.3.1 Help System  
**Priority:** Medium  
**Type:** Functional

**Test Steps:**
1. Run command: `journal help`
2. Run command: `journal` (no arguments)
3. Verify help menu is displayed

**Expected Result:**
- Help menu shows all available commands
- Syntax examples are clear
- Information is concise and helpful

---

## TC010: Invalid Command
**Story:** 1.3.2 Error Handling  
**Priority:** Medium  
**Type:** Negative

**Test Steps:**
1. Run command: `journal invalidcommand`
2. Verify error handling

**Expected Result:**
- Clear error message about invalid command
- Help information displayed or referenced
- Application doesn't crash

---

## TC011: File Permissions Error
**Story:** 2.1.1 JSON Storage  
**Priority:** High  
**Type:** Error Handling

**Preconditions:**
- Remove write permissions from application directory

**Test Steps:**
1. Run command: `journal add "test entry"`
2. Verify error handling

**Expected Result:**
- Clear error message about file permissions
- Graceful handling, no crash
- User instructed how to resolve

---

## TC012: Corrupted JSON File
**Story:** 2.1.1 JSON Storage  
**Priority:** High  
**Type:** Error Handling

**Preconditions:**
- Create malformed journal.json file

**Test Steps:**
1. Run any journal command
2. Verify error handling and recovery

**Expected Result:**
- Error detected and reported
- Option to backup corrupted file
- Application continues to function

---

## TC013: Large Journal Performance
**Story:** Performance Test  
**Priority:** Low  
**Type:** Performance

**Preconditions:**
- Journal with 1000+ entries

**Test Steps:**
1. Run `journal list` command
2. Measure response time
3. Run `journal search common_word` command
4. Measure response time

**Expected Result:**
- List command completes within 2 seconds
- Search command completes within 3 seconds
- No memory issues

---

## TC014: Cross-Platform Compatibility
**Story:** Platform Test  
**Priority:** Medium  
**Type:** Compatibility

**Test Steps:**
1. Test on Windows CMD
2. Test on Linux terminal
3. Test on macOS terminal
4. Verify consistent behavior

**Expected Result:**
- Application works identically on all platforms
- File paths handled correctly
- Character encoding consistent

---

## TC015: Concurrent Access
**Story:** Edge Case Test  
**Priority:** Low  
**Type:** Edge Case

**Test Steps:**
1. Open two terminal windows
2. Run journal commands simultaneously
3. Verify data integrity

**Expected Result:**
- Data corruption does not occur
- Operations complete successfully
- File locking handled appropriately

## Test Execution Summary Template

| Test Case | Status | Result | Notes | Date |
|-----------|--------|---------|-------|------|
| TC001 | | | | |
| TC002 | | | | |
| ... | | | | |

**Status:** Pass/Fail/Blocked/Skip  
**Result:** Expected behavior observed  
**Notes:** Any deviations or observations  
**Date:** Execution date