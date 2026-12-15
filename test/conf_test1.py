from omegaconf import OmegaConf


# 字典创建DictConfig类
conf = OmegaConf.create(obj={"k" : "v", "list" : [1, {"a": "1", "b": "2", 3: "c"}]})

# DictConfig类
print(type(conf))
print(conf)
print(conf["list"])
print(conf.get("list"))

# 字典转yaml
print(OmegaConf.to_yaml(cfg=conf))


