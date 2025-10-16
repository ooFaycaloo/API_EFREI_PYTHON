import asyncio
import json
from api_client import (
    fetch_random_user,
    fetch_phone_number,
    fetch_iban,
    fetch_credit_card,
    fetch_random_name,
    fetch_pet,
    fetch_quote,
    fetch_joke,
)
from models import UserProfile


async def main():
    user = await fetch_random_user()
    phone_number = await fetch_phone_number()
    iban = await fetch_iban()
    credit_card = await fetch_credit_card()
    random_name = await fetch_random_name()
    pet = await fetch_pet()
    quote = await fetch_quote()
    joke = await fetch_joke()

    profile = UserProfile(
        user=user,
        phone_number=phone_number,
        iban=iban,
        credit_card=credit_card,
        random_name=random_name,
        pet=pet,
        quote=quote,
        joke=joke,
    )

    with open("user_profile.json", "w", encoding="utf-8") as f:
        json.dump(profile.to_dict(), f, ensure_ascii=False, indent=2)

    print("Profil sauvegardé dans user_profile.json")


if __name__ == "__main__":
    asyncio.run(main())
