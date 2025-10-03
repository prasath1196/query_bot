from langgraph.graph import START, StateGraph
from core.state import State
from core.tools.query_writer import write_query
from core.tools.query_executor import execute_query
from core.tools.generate_answer import generate_answer
from IPython.display import Image, display


def create_graph():
    graph_builder = StateGraph(State).add_sequence(
        [write_query, execute_query, generate_answer]
    )
    graph_builder.add_edge(START, "write_query")
    graph = graph_builder.compile()
    return graph


def display_graph(graph):
    display(Image(graph.get_graph().draw_mermaid_png()))
