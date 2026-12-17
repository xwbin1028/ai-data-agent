from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from omegaconf import OmegaConf


@dataclass
class ColumnConfig:
    name: str
    role: str
    description: str
    alias: list[str]
    sync: bool


@dataclass
class TableConfig:
    name: str
    role: str
    description: str
    columns: list[ColumnConfig]


@dataclass
class MetricConfig:
    name: str
    description: str
    relevant_columns: list[str]
    alias: list[str]


@dataclass
class MetaConfig:
    tables: Optional[list[TableConfig]] = None
    metrics: Optional[list[MetricConfig]] = None


# 定义配置路径
config_file = Path(__file__).parents[1] / 'conf' / 'meta_config.yaml'

# 加载yaml文件内容
context = OmegaConf.load(config_file)

# 创建封装结构
schema = OmegaConf.structured(MetaConfig)

# 封装配置内容到配置对象中
meta_config: MetaConfig = OmegaConf.to_object(OmegaConf.merge(schema, context))