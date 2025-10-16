from dataclasses import dataclass, asdict


@dataclass
class RandomUser:
    name: str
    email: str
    gender: str
    location: str
    picture: str


@dataclass
class CreditCard:
    card_number: str
    card_type: str
    expiration_date: str
    cvv: str


@dataclass
class Quote:
    content: str
    author: str


@dataclass
class Joke:
    r_type: str
    content: str


@dataclass
class UserProfile:
    user: RandomUser
    phone_number: str
    iban: str
    credit_card: CreditCard
    random_name: str
    pet: str
    quote: Quote
    joke: Joke

    def to_dict(self):
        d = asdict(self)
        # normalize joke field name to match Rust output (type -> type)
        if "joke" in d and "r_type" in d["joke"]:
            d["joke"]["type"] = d["joke"].pop("r_type")
        return d
