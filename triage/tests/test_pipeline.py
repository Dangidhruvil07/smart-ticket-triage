import asyncio

import pytest

from src.pipeline import triage_ticket

@pytest.mark.asyncio
async def test_billing_ticket_is_checked():
    # asyncio.run drives the async pipeline from a plain sync test
    result = await triage_ticket({"id": 1, "text": "I was charged twice"})
    assert result["category"] == "billing"
    assert result["priority"] == 4
    assert result["checked"] is True

@pytest.mark.asyncio
async def test_unclear_ticket_goes_to_a_person():
    result = await triage_ticket({"id": 4, "text": "How do I change my password?"})
    assert result["checked"] is False
    assert result["category"] == "other"
    assert result["priority"] == 3

