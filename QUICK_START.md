# Scheduling AI Agent - Quick Start

## 60-Second Setup

```bash
pip install langgraph langchain-core langchain-anthropic pydantic pytz
export ANTHROPIC_API_KEY="sk-..."
python agent.py
```

## What This Does

Customer: "Book me Tuesday morning"
Agent: Finds 3 slots → Customer picks one → Confirmed + email/SMS sent ✅

## Features

✅ Natural language understanding
✅ Google Calendar & Outlook integration  
✅ Timezone-aware scheduling
✅ Prevents double-booking
✅ Email + SMS reminders
✅ Analytics dashboard

## Files

- agent.py - Main agent logic
- calendar_integrations.py - Calendar APIs
- whatsapp_integration.py - Chat interface
- analytics.py - Metrics tracking

## Example Usage

```python
from agent import create_agent
from langchain_core.messages import HumanMessage

agent = create_agent()

state = {
    "messages": [
        HumanMessage(content="Book me a consultation next Tuesday morning")
    ]
}

result = agent.invoke(state)
```

## Next Steps

1. Read: ARCHITECTURE.md (understand design)
2. Study: agent.py (see the code)
3. Deploy: Run python agent.py
4. Monetize: Read PORTFOLIO_GUIDE.md

## Support

Questions? Check:
- ARCHITECTURE.md (how it works)
- README.md (complete guide)
- PORTFOLIO_GUIDE.md (how to sell)
