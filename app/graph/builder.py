from langgraph.graph import (
    StateGraph,
    START,
    END
)

from app.graph.state import LearnBotState

from app.graph.nodes.receive_input import receive_input
from app.graph.nodes.safety_check import safety_check
from app.graph.nodes.intent_classifier import intent_classifier

from app.graph.nodes.course_handler import course_handler
from app.graph.nodes.support_handler import support_handler
from app.graph.nodes.faq_handler import faq_handler
from app.graph.nodes.rejection_handler import rejection_handler
from app.graph.nodes.synthesizer import synthesizer

from app.graph.routing import (
    safety_router,
    intent_router
)

builder = StateGraph(LearnBotState)

# Nodes
builder.add_node("receive_input", receive_input)

builder.add_node("safety_check", safety_check)

builder.add_node(
    "intent_classifier",
    intent_classifier
)

builder.add_node(
    "course_handler",
    course_handler
)

builder.add_node(
    "support_handler",
    support_handler
)

builder.add_node(
    "faq_handler",
    faq_handler
)

builder.add_node(
    "rejection_handler",
    rejection_handler
)
builder.add_node(
    "synthesizer",
    synthesizer
)

# Start
builder.add_edge(
    START,
    "receive_input"
)

# Main flow
builder.add_edge(
    "receive_input",
    "safety_check"
)

# Safety routing
builder.add_conditional_edges(
    "safety_check",
    safety_router,
    {
        "safe": "intent_classifier",
        "unsafe": "rejection_handler"
    }
)

# Intent routing
builder.add_conditional_edges(
    "intent_classifier",
    intent_router,
    {
        "course": "course_handler",
        "support": "support_handler",
        "faq": "faq_handler"
    }
)

# End edges
builder.add_edge(
    "course_handler",
    "synthesizer"
)

builder.add_edge(
    "support_handler",
    "synthesizer"
)

builder.add_edge(
    "faq_handler",
    "synthesizer"
)


builder.add_edge(
    "rejection_handler",
    "synthesizer"
)

builder.add_edge(
    "synthesizer",
    END
)

graph = builder.compile()

# --- Check Graph Image using Mermaid ---
# Print the mermaid diagram syntax
print("\n--- Mermaid Diagram ---")
print(graph.get_graph().draw_mermaid())

# Save the graph as a PNG image
graph_png = graph.get_graph().draw_mermaid_png()
with open("graph1.png", "wb") as f:
    f.write(graph_png)
print("Graph image saved as 'graph.png'")