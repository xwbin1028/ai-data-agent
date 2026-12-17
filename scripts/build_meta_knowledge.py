from argparse import ArgumentParser
from pathlib import Path
import yaml

from app.shared.runtime.log import logger
from app.shared.clients.embedding_client_manager import embedding_client_manager
from app.shared.clients.es_client_manager import es_client_manager
from app.shared.clients.mysql_client_manager import dw_mysql_client_manager
from app.shared.clients.mysql_client_manager import meta_mysql_client_manager
from app.shared.clients.qdrant_client_manager import qdrant_client_manager
from app.services.impl.meta_knowledge_service_impl import MetaKnowledgeServiceImpl
from app.repositories.impl.es.value_es_repository_impl import ValueESRepositoryImpl
from app.repositories.impl.qdrant.column_qdrant_repository_impl import ColumnQdrantRepositoryImpl
from app.repositories.impl.qdrant.metric_qdrant_repository_impl import MetricQdrantRepositoryImpl
from app.repositories.impl.sql.dw_sql_repository_impl import DwSqlRepositoryImpl
from app.repositories.impl.sql.meta_sql_repository_impl import MetaSqlRepositoryImpl

# 定义 build 函数，接收一个 Path 类型的参数 config_path
async def build(config_path: Path):
    # 打印日志，提示正在构建元知识
    logger.info("Building meta knowledge...")

    # with config_path.open("r", encoding="utf-8") as f:
    #     config = yaml.safe_load(f)
    # logger.info("config: {}", config.get("metrics"))

    # 嵌入式模型客户端
    embedding_client_manager.init()

    # es 客户端
    es_client_manager.init()

    # qdrant 客户端
    qdrant_client_manager.init()

    # sqlsession 工厂
    dw_mysql_client_manager.init()
    meta_mysql_client_manager.init()


    try:
        # 创建 sqlsession
        async with (
            dw_mysql_client_manager.session_factory() as dw_session,
            meta_mysql_client_manager.session_factory() as meta_session,
        ):
            try:
                # 依次装配业务层所需【嵌入式模型客户端 | 持久层对象 es qdrant sqlsession】
                meta_knowledge_service_impl = MetaKnowledgeServiceImpl(
                    embedding_client=embedding_client_manager.embedding_client,
                    value_es_repository_impl=ValueESRepositoryImpl(es_client_manager.es_client),
                    column_qdrant_repository_impl=ColumnQdrantRepositoryImpl(qdrant_client_manager.qdrant_client),
                    metric_qdrant_repository_impl=MetricQdrantRepositoryImpl(qdrant_client_manager.qdrant_client),
                    dw_sql_repository_impl=DwSqlRepositoryImpl(dw_session),
                    meta_sql_repository_impl=MetaSqlRepositoryImpl(meta_session),
                )

                await meta_knowledge_service_impl.build()

                await dw_session.commit()
                await meta_session.commit()
            except Exception:
                await dw_session.rollback()
                await meta_session.rollback()
                raise
    finally:
        await es_client_manager.close()
        await qdrant_client_manager.close()
        await dw_mysql_client_manager.close()
        await meta_mysql_client_manager.close()

if __name__ == '__main__':
    # print(sys.path)
    # logger.info(sys.argv)

    # 创建一个命令行参数解析器对象
    parser = ArgumentParser(
        prog='python -m app.scripts.build_meta_knowledge',
        description='通过脚本+额外脚本(-c 传递)参数实现',
        epilog='==========结束==========')

    # 添加一个可选参数，支持短选项 -c 和长选项 --conf
    # 该选项用于接收配置文件的路径
    parser.add_argument('-c', '--conf')

    # 解析命令行传入的所有参数，并将结果存入 args 对象
    args = parser.parse_args()

    # 将命令行参数中获取的配置文件路径字符串，转换为 Path 对象
    config_path = Path(args.conf)

    # 调用 build 函数，传入解析后的配置文件路径
    build(config_path)
