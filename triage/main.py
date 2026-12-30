import asyncio
import  json
import logging
from src.pipeline import triage_ticket

from src.schemas import Triage

logging.basicConfig(filename="run.log", filemode="w", level=logging.INFO,
                    format="%(name)s %(levelname)s %(message)s")

async def main():
    result = []
    with open("tickets.json") as f:
        tickets = json.load(f)
    # for ticket in tickets:
    #     triaged_ticket = await triage_ticket(ticket)
    #     asyncio.gather(result.append(triaged_ticket))
    result = await asyncio.gather(*[triage_ticket(ticket) for ticket in tickets])
    with open("results.json", "w") as f:
        json.dump(result,f,indent=2)


if __name__ == "__main__":
    asyncio.run(main())