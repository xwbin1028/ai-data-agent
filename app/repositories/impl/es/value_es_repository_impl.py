from elasticsearch import AsyncElasticsearch


class ValueESRepositoryImpl:
    """ES持久层"""

    idx_name = "data-agent-column"
    es_index_mappings = {
        "dynamic": False,
        "properties": {
            "id": {"type": "keyword"},
            "value": {"type": "text", "analyzer": "ik_max_word", "search_analyzer": "ik_max_word"},
            "column_id": {"type": "keyword"}
        }
    }

    def __init__(self, es_client: AsyncElasticsearch):
        self.es_client = es_client
