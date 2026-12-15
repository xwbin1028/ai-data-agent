import asyncio
from typing import Union
from langchain_huggingface import HuggingFaceEndpointEmbeddings

from app.conf.app_config import app_config, EmbeddingConfig


class EmbeddedClientManager:

    def __init__(self, embedding_config: EmbeddingConfig):
        self.embedding_config = embedding_config
        self.embedding_client: Union[HuggingFaceEndpointEmbeddings, None] = None

    def _get_embedding_model_url(self):
        return f"http://{self.embedding_config.host}:{self.embedding_config.port}"

    def init(self):
        self.embedding_client = HuggingFaceEndpointEmbeddings(model=self._get_embedding_model_url())


embedding_client_manager = EmbeddedClientManager(embedding_config=app_config.embedding)

if __name__ == '__main__':
    embedding_client_manager.init()
    embedding_client = embedding_client_manager.embedding_client


    def test_sync():
        vectors: list[float] = embedding_client.embed_query("张三")
        print(vectors)

        vectors: list[list[float]] = embedding_client.embed_documents(["小明", "小白"])
        print(vectors)


    # test_sync()

    async def test_async():
        vectors: list[float] = await embedding_client.aembed_query("计算机")
        # print(vectors)

        vectors: list[list[float]] = await embedding_client.aembed_documents(["苹果", "香蕉"])
        print(vectors)


    # asyncio.run(test_async())

    async def test_batch_async():
        texts = ["香蕉", "苹果", "葡萄", "计算", "计算器", "书包", "你好"]
        vectors_list = []
        batch_size = 3

        for i in range(0, len(texts), batch_size):
            vectors: list[list[float]] = await embedding_client.aembed_documents(texts[i: i + batch_size])
            vectors_list.extend(vectors)

        print(vectors_list)
        print(len(vectors_list))

    asyncio.run(test_batch_async())

