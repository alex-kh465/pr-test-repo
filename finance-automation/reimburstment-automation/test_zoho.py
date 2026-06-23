import asyncio
from backend.services.zoho import ZohoExpenseService
import httpx

async def run():
    z = ZohoExpenseService()
    async with httpx.AsyncClient() as client:
        res = await client.get(f"https://books.zoho.in/api/v3/chartofaccounts?organization_id={z.org_id}", headers={"Authorization": f"Zoho-oauthtoken {z.token}"})
        print(res.json())

asyncio.run(run())
