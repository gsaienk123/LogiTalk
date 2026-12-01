import json
from datetime import datetime
from secrets import token_hex


class User:
    name: str
    id: str

    def __init__(self, name, id=None):
        if id is None:
            id = token_hex(16)
        self.name = name
        self.id = id

    def to_dict(self) -> dict:
        return {"name": self.name, "id": self.id}

    @classmethod
    def from_dict(cls, data) -> "User":
        return cls(name=data["name"], id=data.get("id"))


class Message:
    author: User
    text: str
    datetime: datetime
    id: str

    def __init__(self, author, text, datetime_=None, id=None):
        if datetime_ is None:
            datetime_ = datetime.now().strftime("%H:%M")
        if id is None:
            id = token_hex(16)

        self.author = author
        self.text = text
        self.datetime = datetime_
        self.id = id

    def to_bytes(self) -> bytes:
        data = {
            "author": self.author.to_dict(),
            "text": self.text,
            "datetime": self.datetime,
            "id": self.id,
        }
        return (json.dumps(data, ensure_ascii=False) + "\n").encode("utf-8")

    @classmethod
    def from_json(cls, raw) -> "Message":
        data = json.loads(raw)
        author = User.from_dict(data["author"])
        return cls(
            author=author,
            text=data["text"],
            datetime_=data["datetime"],
            id=data["id"],
        )
