import asyncio
import uuid
from typing import Union
from qdrant_client.http.models import VectorParams, Distance, PointStruct, UpdateResult, UpdateStatus, QueryResponse, \
    ScoredPoint
from app.shared.clients.embedding_client_manager import embedding_client_manager
from scripts.models.app_config import app_config, QdrantConfig
from qdrant_client import AsyncQdrantClient


class QdrantClientManager:

    def __init__(self, qdrant_config: QdrantConfig):
        self.qdrant_config = qdrant_config
        self.qdrant_client: Union[AsyncQdrantClient, None] = None

    def init(self):
        self.qdrant_client = AsyncQdrantClient(self._get_qdrant_url())

    def _get_qdrant_url(self):
        return f"http://{self.qdrant_config.host}:{self.qdrant_config.port}"

    async def close(self):
        if self.qdrant_client:
            await self.qdrant_client.close()


qdrant_client_manager = QdrantClientManager(qdrant_config=app_config.qdrant)


if __name__ == "__main__":
    qdrant_client_manager.init()
    qdrant_client = qdrant_client_manager.qdrant_client

    embedding_client_manager.init()
    embedding_client = embedding_client_manager.embedding_client

    collection_name = "qdrant_test"


    async def test_async_collection():
        if await qdrant_client.collection_exists(collection_name=collection_name):
            await qdrant_client.delete_collection(collection_name=collection_name)
            print("删除旧集合")

        if await qdrant_client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(
                    size=1024,
                    distance=Distance.COSINE
                )
        ):
            print("集合已创建")
        else:
            print("集合创建失败")

        # await qdrant_client.close()


    # asyncio.run(test_async_collection())

    async def test_async_upsert():
        vector1: list[float] = await embedding_client.aembed_query("苹果")
        vector2: list[float] = await embedding_client.aembed_query("香蕉")
        vector3: list[float] = await embedding_client.aembed_query("鸡蛋")
        vector4: list[float] = await embedding_client.aembed_query("鸡肉")
        vector5: list[float] = await embedding_client.aembed_query("AI开发程序员")

        operation_info: UpdateResult = await qdrant_client.upsert(
            collection_name=collection_name,
            points=[
                PointStruct(id=uuid.uuid4(), vector=vector1, payload={"category": "水果"}),
                PointStruct(id=uuid.uuid4(), vector=vector2, payload={"category": "水果"}),
                PointStruct(id=uuid.uuid4(), vector=vector3, payload={"category": "蛋类"}),
                PointStruct(id=uuid.uuid4(), vector=vector4, payload={"category": "肉类"}),
                PointStruct(id=uuid.uuid4(), vector=vector5, payload={"category": "岗位"}),
            ],
        )

        if operation_info.status == UpdateStatus.COMPLETED:
            print("在集合中插入新点向量成功")

    async def test_async_search():
        question_vector: list[float] = await embedding_client.aembed_query("丑苹果")

        query_response: QueryResponse = await qdrant_client.query_points(
            collection_name="qdrant_test",
            query=question_vector,
            limit=5,
            score_threshold=0.3
        )

        points_list:list[ScoredPoint] = query_response.points

        for scored_point_item in points_list:
            print(scored_point_item)
            print(scored_point_item.payload)

    async def main():
        await test_async_collection()
        await test_async_upsert()
        await test_async_search()
        await qdrant_client_manager.close()

    asyncio.run(main())