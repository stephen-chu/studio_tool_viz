# Tool Node Decomposition Demo

Demonstrates how to decompose a single `ToolNode` into individual tool nodes for better visualization in LangGraph Studio.

## Graphs

| Graph | Description |
|-------|-------------|
| `standard` | Single `tools` node |
| `demo` | Individual tool nodes visible in graph |

## Usage

```bash
# Install dependencies
pip install langgraph langchain-openai

# Set your API keys in .env
OPENAI_API_KEY=your-key
LANGSMITH_API_KEY=your-key

# Run
langgraph dev
```

Open Studio and select graph from dropdown: `standard` or `demo`

## Standard Graph

<!-- TODO: Add screenshot -->
![Standard Mode](screenshots/standard-mode.png)

## Demo Graph

<!-- TODO: Add screenshot -->
![Demo Mode](screenshots/demo-mode.png)

## How It Works

**Standard mode** — one node handles all tools:
```python
g.add_node("tools", ToolNode(TOOLS))
g.add_conditional_edges("agent", tools_condition)
```

**Demo mode** — each tool is its own node:
```python
for t in TOOLS:
    g.add_node(f"{t.name}_tool", ToolNode([t]))

def route(state):
    # Route to specific tool node based on LLM's tool call
    return [f"{call['name']}_tool" for call in tool_calls]

g.add_conditional_edges("agent", route, [...])
```

The key insight: `ToolNode([single_tool])` works just as well as `ToolNode([all_tools])`. The only extra work is custom routing to dispatch to the right node.
