import asyncio
from elastic_transport import ObjectApiResponse
from scripts.models.app_config import app_config, ESConfig
from elasticsearch import AsyncElasticsearch, ApiError


class ESClientManager:
    def __init__(self, es_config: ESConfig):
        self.es_config = es_config
        self.es_client: AsyncElasticsearch | None = None

    def _get_es_url(self):
        return f"http://{self.es_config.host}:{self.es_config.port}"

    def init(self):
        self.es_client = AsyncElasticsearch(hosts=self._get_es_url())

    async def close(self):
        if self.es_client:
            await self.es_client.close()


es_client_manager = ESClientManager(app_config.es)

if __name__ == "__main__":
    INDEX = "products"
    DOC_ID = "1"


    # ---------- 索引级：建 / 删索引 ----------
    async def create_index(es: AsyncElasticsearch):
        if await es.indices.exists(index=INDEX):
            await es.indices.delete(index=INDEX)
        resp: ObjectApiResponse = await es.indices.create(
            index=INDEX,
            mappings={
                "properties": {
                    "title": {"type": "text", "analyzer": "ik_max_word", "search_analyzer": "ik_max_word"},
                    "brand": {"type": "keyword"},
                    "images": {"type": "keyword", "index": False},
                    "price": {"type": "integer"},
                }
            },
        )
        print("① 建索引:", resp.body)


    # ---------- C：插入文档 ----------
    async def create_doc(es: AsyncElasticsearch):
        resp: ObjectApiResponse = await es.index(
            index=INDEX,
            id=DOC_ID,
            document={"title": "小米手机", "brand": "小米", "images": ["a.jpg"], "price": 3999},
        )
        print("② 插入:", resp.body)  # {'_id': '1', 'result': 'created', 'version': 1, ...}


    # ---------- R：按 id 查 + 条件搜索 ----------
    async def read_doc(es: AsyncElasticsearch):
        resp: ObjectApiResponse = await es.get(index=INDEX, id=DOC_ID)
        print("③ 按id查:", resp.body["_source"])

        resp = await es.search(index=INDEX, query={"match": {"title": "手机"}})
        print("④ 搜索命中:", resp.body["hits"]["total"], "条")
        for hit in resp.body["hits"]["hits"]:
            print("   ", hit["_id"], hit["_score"], hit["_source"])


    # ---------- U：局部更新文档 ----------
    async def update_doc(es: AsyncElasticsearch):
        resp: ObjectApiResponse = await es.update(
            index=INDEX,
            id=DOC_ID,
            doc={"price": 2999},  # 只改 price，其他字段保留
        )
        print("⑤ 更新:", resp.body)  # {'result': 'updated', 'version': 2, ...}


    # ---------- D：按 id 删 + 按条件删 ----------
    async def delete_doc(es: AsyncElasticsearch):
        resp: ObjectApiResponse = await es.delete(index=INDEX, id=DOC_ID)
        print("⑥ 删除:", resp.body)  # {'result': 'deleted', ...}

        # 按条件批量删（可选）
        # await es.delete_by_query(index=INDEX, query={"term": {"brand": "小米"}})


    async def main():
        es_client_manager.init()
        es = es_client_manager.es_client
        try:
            await create_index(es)
            await create_doc(es)
            await read_doc(es)
            await update_doc(es)
            await delete_doc(es)
        except ApiError as e:
            print(f"ES 错误: status={e.status_code}, msg={e.message}")
        finally:
            await es_client_manager.close()


    asyncio.run(main())
