#!/usr/bin/env python3
"""
Main entry point for the SQL Agent application.
"""

import os
import sys
from pathlib import Path

src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))
from core.graph import create_graph
from core.graph import display_graph

# Add the src directory to the Python path


if __name__ == "__main__":
    graph = create_graph()
    result = graph.invoke(
        {"question": "Get top 10 referees with highest reward claimed"}
    )
    print(result)
