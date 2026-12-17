from dataclasses import dataclass


@dataclass
class MetricEntity:
    id: str
    name: str
    description: str
    relevant_columns: list[str]
    alias: list[str]
