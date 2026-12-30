from urllib import error

from src.schemas import Triage,Ticket
from src.model import ask_model
from pydantic import BaseModel,Field,ValidationError
import logging

async def triage_ticket(ticket:dict)->dict:
    ans = await ask_model(ticket["text"])
    ticket_id = ticket["id"]
    message = ticket["text"]
    try:
        data = Triage.model_validate_json(ans)

    except ValidationError:
        logging.warning("ticket %s needs a person", ticket["id"])
        return {"id": ticket["id"],"category": "other", "priority": 3,"text":message,"checked": False}

    return {"id":ticket_id,**data.model_dump(),"text":message,"checked":True}

# async def ask_with_retry(text:str,retries:int=2):
#     for attempt in range(retries+1):
#         try:
#             return await ask_model(text)
#         except:
#             if attempt == retries:
#                 raise error
