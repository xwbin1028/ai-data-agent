from dataclasses import dataclass


@dataclass
class TableEntity:
    id: str
    name: str
    role: str
    description: str
