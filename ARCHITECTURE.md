# System Architecture & Design

## Overview

Multi-tool agentic system orchestrated by LangGraph with Claude as the reasoning backbone.

## Architecture

```
User Input (WhatsApp/Email/API)
         ↓
   LangGraph Agent
   ├─ Request Parsing
   ├─ Calendar Query
   ├─ Conflict Detection
   └─ Confirmation
         ↓
   Claude LLM (Reasoning)
         ↓
   Tool Execution
   ├─ Calendar APIs
   ├─ Email/SMS
   └─ Database
         ↓
   Response to User
```

## Workflow

1. **Receive Request** - Parse user's natural language
2. **Check Availability** - Query calendar systems
3. **Detect Conflicts** - Prevent double-booking
4. **Present Options** - Show 3-5 available slots
5. **Confirm Choice** - User selects preferred time
6. **Book Appointment** - Lock slot & update calendars
7. **Send Confirmations** - Email + SMS notifications
8. **Schedule Reminders** - Background job for future reminders

## Tools

- `parse_scheduling_request()` - NLU
- `check_calendar_availability()` - Calendar API
- `confirm_appointment()` - Booking
- `send_confirmation_email()` - Notifications
- `send_reminder_sms()` - Reminders

## Calendar Integration

**Providers:**
- Google Calendar API
- Outlook Calendar API
- Custom calendar providers (extensible)

**Logic:**
1. Connect to professional's calendar
2. Fetch busy blocks
3. Apply buffer times (15 min default)
4. Filter by user preferences
5. Return top 5 options

## Timezone Handling

```
User Input (Local Time)
    ↓
Convert to UTC
    ↓
Query Calendar (UTC)
    ↓
Convert back to User's Timezone
    ↓
Display to User
```

## Error Handling

| Scenario | Response |
|----------|----------|
| No slots available | Suggest alternatives or next week |
| Timezone ambiguous | Ask for clarification |
| API unavailable | Provide fallback options |
| Double-booking detected | Suggest alternatives |

## Security

✓ HIPAA-compliant encryption
✓ Secure credential handling
✓ Audit logging
✓ PII masking
✓ OAuth 2.0 for APIs

## Deployment

- Docker container ready
- Kubernetes scalable
- Background jobs for reminders
- Database for persistence
