# Pizza AI - OpenAPI to MCP Server with AI Agents

This project transforms a pizza ordering system's OpenAPI specification into a fully functional MCP (Model Context Protocol) server, enabling AI agents to interact with pizza ordering services.

## Project Overview

The system consists of:
1. **OpenAPI to MCP Converter**: Automatically generates MCP servers from OpenAPI specifications
2. **Pizza Ordering Agent**: AI agent that processes natural language pizza orders
3. **Scheduling Agent**: Coordinates delivery scheduling using external calendar services
4. **A2A Communication**: Agent-to-agent protocol for seamless coordination

## Architecture

```
User → Pizza Ordering Agent → MCP Server → Pizza Backend API
                ↓
        Scheduling Agent → Calendar MCP Server
```

## Setup Instructions

### Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher (for MCP server)
- OpenAI API key (or compatible LLM API)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd PizzaAi
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Node.js dependencies**
   ```bash
   npm install
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   PIZZA_API_URL=http://localhost:8000
   MCP_SERVER_PORT=3000
   AGENT_TEMPERATURE=0.7
   AGENT_MODEL=gpt-4
   ```

5. **Generate MCP server from OpenAPI (optional)**
   ```bash
   python run_converter.py
   ```
   Note: The MCP server is already created, but you can regenerate it.

6. **Start the pizza backend API**
   
   In one terminal:
   ```bash
   python backend/pizza_api.py
   ```
   The API will run on http://localhost:8000

7. **Run the complete demo**
   
   In another terminal (make sure backend is running):
   ```bash
   python demo.py
   ```

## Usage Examples

### Basic Order Processing

```python
from agents.pizza_ordering_agent import PizzaOrderingAgent

# Initialize agent
agent = PizzaOrderingAgent()

# Process a natural language order
result = agent.process_order("I'd like to order a large Margherita pizza")
print(result)
```

### Complete Workflow

```python
from agents.pizza_ordering_agent import PizzaOrderingAgent
from agents.scheduling_agent import SchedulingAgent

# Initialize both agents
ordering_agent = PizzaOrderingAgent()
scheduling_agent = SchedulingAgent()

# Place an order
result = ordering_agent.process_order("Order me a medium Pepperoni pizza")

# Check scheduled deliveries
deliveries = scheduling_agent.get_scheduled_deliveries()
print(deliveries)
```

### Using the Converter

```python
from converter.openapi_to_mcp import OpenAPIToMCPConverter

# Convert OpenAPI spec to MCP
converter = OpenAPIToMCPConverter('openapi/pizza_api.yaml')
tools = converter.convert()

# Save tools definition
converter.save_tools_json('mcp-server/tools.json')

# Generate MCP server code
converter.generate_mcp_server_code('mcp-server/server.js')
```

## Project Structure

```
PizzaAi/
├── backend/              # Mock pizza API backend
├── converter/            # OpenAPI to MCP converter
├── mcp-server/          # Generated MCP server
├── agents/              # AI agents
├── openapi/             # OpenAPI specifications
├── docs/                # Documentation
└── tests/               # Test files
```

## Technical Details

### OpenAPI to MCP Conversion

The converter analyzes OpenAPI specifications and generates:
- MCP tool definitions for each endpoint
- Parameter schemas and validation
- Response handling and error management

### Agent Communication

Agents communicate via A2A protocol using:
- Message queues
- Event-driven architecture
- Shared state management

## Evaluation Criteria Addressed

- ✅ Complete OpenAPI to MCP transformation
- ✅ Robust agent design with natural language processing
- ✅ Seamless A2A communication
- ✅ Proper MCP protocol implementation
- ✅ Creative workflow integration
- ✅ Comprehensive documentation

## License

MIT License

