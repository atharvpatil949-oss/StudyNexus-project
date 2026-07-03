---
name: manage-schedule
description: |
  Handles querying and scheduling calendar events and tasks. 
  Use this skill when the user asks about their daily schedule, tasks, or wants to add an event.
  Do NOT use for financial transactions.
version: 1.0.0
---
# Manage Schedule

## When to use
- Checking the daily dashboard
- Adding a task
- Scheduling a meeting

## Workflow
1. Use `query_tasks` or `query_schedule` to fetch data.
2. To provide a visual summary, use `get_daily_dashboard` which returns an A2UI schema.
3. For adding tasks, use `add_task`.

## Scripts
- Use `scripts/time_utils.py` to parse complex date strings before scheduling.
