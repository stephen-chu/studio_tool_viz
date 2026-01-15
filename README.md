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

Open Studio and select graph from dropdown in the top left: `standard` or `demo`

## Standard Graph

<!-- TODO: Add screenshot -->
![Standard Mode](screenshots/standard_mode.png)

## Demo Graph

<!-- TODO: Add screenshot -->
![Demo Mode](screenshots/demo_mode.png)
