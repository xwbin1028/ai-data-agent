from sqlalchemy.ext.asyncio import AsyncSession


class MetaSqlRepositoryImpl:
    """Sql持久层"""

    def __init__(self, meta_session: AsyncSession):
        self.meta_session = meta_session
