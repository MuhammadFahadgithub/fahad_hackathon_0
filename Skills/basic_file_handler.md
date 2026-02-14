---
name: Basic File Handler
description: Detects file type, extracts content safely, and prepares for further processing.
triggers: New file placed in /Inbox/ directory.
priority: high
version: 1.0
---

# Skill: Basic File Handler

## Purpose
This skill handles initial file ingestion from the /Inbox/ directory by detecting file types, extracting content safely, and preparing the data for further processing by downstream skills.

## When to Activate
- A new file appears in the [[Inbox]] directory
- Supported file types: txt, md, pdf, image formats (jpg, png, gif)
- File size is within acceptable limits (under 10MB)

## Step-by-Step Execution
1. Monitor [[Inbox]] directory for new files.
2. Check file extension and size limits (max 10MB).
3. Read content based on file type: plain text for txt/md, extract text from pdf using PyPDF2 or similar, describe image content if OCR is supported.
4. On error (corrupted file, unsupported format): log error and move file to [[Needs_Action]].
5. Output structured JSON data for next skills containing raw_content, file_type, and metadata.
6. Always respect Company_Handbook privacy policies: no external storage or transmission of content.
7. Log all actions to [[Logs/audit_log.md]] with timestamp and file details.

## Output Format
```json
{
  "file_name": "example.pdf",
  "file_type": "pdf",
  "raw_content": "extracted text here...",
  "metadata": {"size": 12345, "created": "2026-02-13"},
  "status": "success|error",
  "error_reason": "if any"
}
```

## Examples
- Input: `tasks.txt` containing "Complete project proposal by Friday" → Output: JSON with file_type="txt", raw_content="Complete project proposal by Friday"
- Input: `report.pdf` with embedded tasks → Output: JSON with file_type="pdf", raw_content="extracted text from PDF including action items"

## Error Handling
- On file corruption: log error to [[Logs/audit_log.md]] and move file to [[Needs_Action]] with error note
- On unsupported format: log error and create note in [[Needs_Action]] with file details
- On size limit exceeded: log error and create note in [[Needs_Action]]
- Skill should never crash the watcher process, always handle exceptions gracefully