from langchain_community.tools.sql_database.tool import QuerySQLDatabaseTool
from config.db import db_session
from core.state import State


def execute_query(state: State):
    """Execute SQL query."""
    execute_query_tool = QuerySQLDatabaseTool(db=db_session)
    return {"result": execute_query_tool.invoke(state["query"])}
