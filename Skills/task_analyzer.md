---
name: Task Analyzer
description: Extracts and prioritizes tasks from file content.
triggers: After basic_file_handler or summarize_file provides content.
priority: high
version: 1.0
---

# Skill: Task Analyzer

## Purpose
Extract concrete tasks, actions, reminders from content; assign priorities and due dates.

## When to Activate
- After content is extracted/ summarized.
- File contains notes, emails, requests, lists.

## Step-by-Step Execution
1. Review raw/summarized content.
2. Identify 0-5 key tasks/actions (use bullet detection, keywords like "do", "prepare", "meeting").
3. For each task: title, description, priority (High/Medium/Low based on urgency/keywords like "urgent", "tomorrow").
4. Extract due dates if mentioned (e.g., "tomorrow" → calculate date).
5. Flag sensitive tasks (money, delete, personal data) → suggest needs_approval.
6. Output structured list.
7. Log analysis to audit_log.md.
8. Reference [[Company_Handbook]] priorities and approval rules.

## Output Format
JSON:
{
  "tasks": [
    {
      "title": "Prepare meeting notes",
      "description": "...",
      "priority": "Medium",
      "due_date": "2026-02-14",
      "needs_approval": false
    }
  ],
  "overall_priority": "Medium",
  "sensitive_flags": ["money mention detected"]
}

## Examples
- Simple note: "Buy groceries tomorrow" → output.
- Sensitive: "Transfer 5000 to account" → flag approval.

## Error Handling
- No tasks found: log + create low-priority "review" task in Needs_Action.
- Unclear content: flag for human clarification.