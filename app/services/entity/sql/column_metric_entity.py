from dataclasses import dataclass


@dataclass
class ColumnMetricEntity:
    column_id: str
    metric_id: str
