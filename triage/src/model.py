import asyncio
import os

async def ask_model(text:str) -> str:

    text = text.lower()
    if "charged" in text or "refund" in text:
        return '{"category":"billing","priority":4}'
    if "parcel" in text or "arrived" in text:
        return '{"category": "shipping", "priority": 3}'
    return "I am not sure how to sort this one."
