from dataclasses import dataclass


@dataclass
class ValueEntity:
    id: str
    value: str
    column_id: str
