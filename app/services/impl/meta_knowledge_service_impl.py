from app.repositories.impl.es.value_es_repository_impl import ValueESRepositoryImpl
from app.repositories.impl.qdrant.column_qdrant_repository_impl import ColumnQdrantRepositoryImpl
from app.repositories.impl.qdrant.metric_qdrant_repository_impl import MetricQdrantRepositoryImpl
from app.repositories.impl.sql.dw_sql_repository_impl import DwSqlRepositoryImpl
from app.repositories.impl.sql.meta_sql_repository_impl import MetaSqlRepositoryImpl

from langchain_huggingface import HuggingFaceEndpointEmbeddings


class MetaKnowledgeServiceImpl:

    def __init__(self, embedding_client: HuggingFaceEndpointEmbeddings,
                 value_es_repository_impl: ValueESRepositoryImpl,
                 column_qdrant_repository_impl: ColumnQdrantRepositoryImpl,
                 metric_qdrant_repository_impl: MetricQdrantRepositoryImpl,
                 dw_sql_repository_impl: DwSqlRepositoryImpl,
                 meta_sql_repository_impl: MetaSqlRepositoryImpl):

        """封装业务所需【嵌入式模型客户端 | 持久层对象 es qdrant sqlsession】"""
        self.embedding_client = embedding_client
        self.value_es_repository_impl = value_es_repository_impl
        self.column_qdrant_repository_impl = column_qdrant_repository_impl
        self.metric_qdrant_repository_impl = metric_qdrant_repository_impl
        self.dw_sql_repository_impl = dw_sql_repository_impl
        self.meta_sql_repository_impl = meta_sql_repository_impl



    pass

    async def build(self):
        pass
