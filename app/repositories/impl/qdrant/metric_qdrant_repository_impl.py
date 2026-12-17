from qdrant_client import AsyncQdrantClient


class MetricQdrantRepositoryImpl:
    """Qdrant持久层"""

    COLLECTION_NAME = "data-agent-metric"

    def __init__(self, qdrant_client: AsyncQdrantClient):
        self.qdrant_client = qdrant_client