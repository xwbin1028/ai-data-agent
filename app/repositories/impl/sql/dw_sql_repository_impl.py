from sqlalchemy.ext.asyncio import AsyncSession


class DwSqlRepositoryImpl:
    """Sql持久层"""

    def __init__(self, dw_session: AsyncSession):
        self.dw_session = dw_session
