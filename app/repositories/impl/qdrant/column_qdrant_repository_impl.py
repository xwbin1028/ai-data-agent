from qdrant_client import AsyncQdrantClient


class ColumnQdrantRepositoryImpl:
    """Qdrant持久层"""

    coll_name = "data-agent-column"

    def __init__(self, qdrant_client: AsyncQdrantClient):
        self.qdrant_client = qdrant_client
