from omegaconf import OmegaConf
from pathlib import Path


# 获取配置路径
conf_path = Path(__file__).parents[0] / 'conf' / 'conf_test.yaml'

# 加载yaml文件内容
conf = OmegaConf.load(file_=conf_path)

# DictConfig类
print(type(conf))
print(conf)

