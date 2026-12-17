import asyncio
from sqlalchemy import text
from sqlalchemy.engine import Result
from scripts.models.app_config import app_config, DBConfig
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine, async_sessionmaker


class MysqlClientManager:

    def __init__(self, db_config: DBConfig):
        self.db_config = db_config
        self.engine: AsyncEngine | None = None
        self.session_factory: async_sessionmaker | None = None

    def _get_asyncmy_url(self):
        return (f"mysql+asyncmy://{self.db_config.user}:"
                f"{self.db_config.password}@{self.db_config.host}:"
                f"{self.db_config.port}/{self.db_config.database}?"
                f"charset=utf8mb4")

    def init(self):
        self.engine = create_async_engine(url=self._get_asyncmy_url(), echo=True)
        self.session_factory = async_sessionmaker(bind=self.engine, autobegin=True, autoflush=True, expire_on_commit=False)

    async def close(self):
        if self.engine:
            await self.engine.dispose()


dw_mysql_client_manager = MysqlClientManager(db_config=app_config.db_dw)
meta_mysql_client_manager = MysqlClientManager(db_config=app_config.db_meta)


if __name__ == "__main__":

    async def test_dw():
        dw_mysql_client_manager.init()

        try:
            async with dw_mysql_client_manager.session_factory() as dw_session:
                result: Result = await dw_session.execute(text("SELECT MD5('abc')"))
                print(result.scalar_one())
        finally:
            await dw_mysql_client_manager.close()

    asyncio.run(test_dw())
