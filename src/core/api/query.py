from fastapi import APIRouter
from core.graph import create_graph
from fastapi.responses import StreamingResponse
import json
from core.api.model.query import QueryRequest
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from config.db import db_session
from config.llm_config import get_llm
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent

router = APIRouter()
llm = get_llm()


async def stream_query(question: str):
    graph = create_graph()
    for step in graph.stream({"question": question}, stream_mode="updates"):
        try:
            # Convert step to a serializable format
            serializable_step = {}
            for key, value in step.items():
                if isinstance(value, dict):
                    serializable_step[key] = value
                else:
                    serializable_step[key] = str(value)

            step_json = json.dumps(serializable_step, indent=2)
            yield f"data: {step_json}\n\n"
        except Exception as e:
            error_data = {"error": str(e), "step": str(step)}
            step_json = json.dumps(error_data, indent=2)
            yield f"data: {step_json}\n\n"
    yield "data: [DONE]\n\n"


async def stream_query_with_agent(question: str):
    toolkit = SQLDatabaseToolkit(db=db_session, llm=llm)
    tools = toolkit.get_tools()
    system_message = """
    You are an agent designed to interact with a SQL database.
    Given an input question, create a syntactically correct {dialect} query to run,
    then look at the results of the query and return the answer. Unless the user
    specifies a specific number of examples they wish to obtain, always limit your
    query to at most {top_k} results.

    You can order the results by a relevant column to return the most interesting
    examples in the database. Never query for all the columns from a specific table,
    only ask for the relevant columns given the question.

    You MUST double check your query before executing it. If you get an error while
    executing a query, rewrite the query and try again.

    DO NOT make any DML statements (INSERT, UPDATE, DELETE, DROP etc.) to the
    database.

    To start you should ALWAYS look at the tables in the database to see what you
    can query. Do NOT skip this step.

    Then you should query the schema of the most relevant tables.
    """.format(
        dialect="SQLite",
        top_k=5,
    )
    agent_executor = create_react_agent(llm, tools, prompt=system_message)

    try:
        for step in agent_executor.stream(
            {"messages": [HumanMessage(content=question)]},
            stream_mode="values",
        ):
            # Extract the last message and convert to serializable format
            last_message = step["messages"][-1]
            message_data = {
                "type": last_message.__class__.__name__,
                "content": last_message.content,
                "timestamp": str(last_message.additional_kwargs.get("timestamp", "")),
            }
            step_json = json.dumps(message_data, indent=2)
            yield f"data: {step_json}\n\n"
    except Exception as e:
        error_data = {"error": str(e), "type": "agent_error"}
        step_json = json.dumps(error_data, indent=2)
        yield f"data: {step_json}\n\n"

    yield "data: [DONE]\n\n"


@router.post("/query")
async def query(request: QueryRequest):
    return StreamingResponse(
        stream_query(request.question),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"},
    )


@router.post("/query_with_agent")
async def query_with_agent(request: QueryRequest):
    return StreamingResponse(
        stream_query_with_agent(request.question),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"},
    )
