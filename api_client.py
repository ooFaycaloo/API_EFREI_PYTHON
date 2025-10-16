import aiohttp
import asyncio
import os
from typing import Dict, Any
from models import RandomUser, CreditCard, Quote, Joke

RANDOMMER_API_KEY = os.getenv("RANDOMMER_API_KEY", "b4a95ecc867f4c6496b36e35bb43e654")


async def fetch_random_user() -> RandomUser:
    async with aiohttp.ClientSession() as session:
        async with session.get("https://randomuser.me/api/") as resp:
            data = await resp.json()
            result = data["results"][0]
            return RandomUser(
                name=f"{result['name']['first']} {result['name']['last']}",
                email=result["email"],
                gender=result["gender"],
                location=f"{result['location']['city']}, {result['location']['country']}",
                picture=result["picture"]["large"],
            )


async def fetch_phone_number() -> str:
    headers = {"X-Api-Key": RANDOMMER_API_KEY}
    params = {"CountryCode": "FR", "Quantity": "1"}
    async with aiohttp.ClientSession() as session:
        async with session.get("https://randommer.io/api/Phone/Generate", headers=headers, params=params) as resp:
            text = await resp.text()
            cleaned = text.strip().lstrip('[').rstrip(']').strip('"')
            return cleaned


async def fetch_iban() -> str:
    headers = {"X-Api-Key": RANDOMMER_API_KEY}
    async with aiohttp.ClientSession() as session:
        async with session.get("https://randommer.io/api/Finance/Iban/FR", headers=headers) as resp:
            text = await resp.text()
            return text.strip().strip('"')


async def fetch_credit_card() -> CreditCard:
    headers = {"X-Api-Key": RANDOMMER_API_KEY}
    params = {"type": "visa"}
    async with aiohttp.ClientSession() as session:
        async with session.get("https://randommer.io/api/Card", headers=headers, params=params) as resp:
            data = await resp.json()
            # randommer returns fields similar to the Rust version
            year = data.get("date", "2026").split("-")[0]
            month = "12"
            return CreditCard(
                card_number=data.get("cardNumber") or data.get("card_number") or data.get("card_number", ""),
                card_type=data.get("type") or data.get("r#type") or data.get("r#type", ""),
                expiration_date=f"{month}/{year}",
                cvv=data.get("cvv", ""),
            )


async def fetch_random_name() -> str:
    headers = {"X-Api-Key": RANDOMMER_API_KEY}
    params = {"nameType": "firstname", "quantity": "1"}
    async with aiohttp.ClientSession() as session:
        async with session.get("https://randommer.io/api/Name", headers=headers, params=params) as resp:
            data = await resp.json()
            return data[0]


async def fetch_pet() -> str:
    headers = {"X-Requested-With": "XMLHttpRequest", "Content-Type": "application/x-www-form-urlencoded"}
    async with aiohttp.ClientSession() as session:
        async with session.post("https://randommer.io/pet-names", headers=headers, data={"animal": "Dog", "number": "1"}) as resp:
            text = await resp.text()
            cleaned = text.strip().lstrip('[').rstrip(']').strip('"')
            return cleaned


async def fetch_quote() -> Quote:
    async with aiohttp.ClientSession() as session:
        async with session.get("https://zenquotes.io/api/random") as resp:
            data = await resp.json()
            q = data[0]
            return Quote(content=q.get("q", ""), author=q.get("a", ""))


async def fetch_joke() -> Joke:
    url = "https://v2.jokeapi.dev/joke/Programming,Miscellaneous,Pun"
    params = {"blacklistFlags": "nsfw,religious,political,racist,sexist,explicit", "type": "single"}
    async with aiohttp.ClientSession() as session:
        async with session.get(url, params=params) as resp:
            data = await resp.json()
            return Joke(r_type=data.get("category", ""), content=data.get("joke", ""))
