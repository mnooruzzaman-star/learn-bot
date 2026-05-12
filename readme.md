# Learn Bot - Multi-Agent AI Learning Platform

A sophisticated multi-agent AI chatbot system built with LangGraph and FastAPI that intelligently routes queries to specialized agents for course information, FAQ support, and customer assistance.

## Overview

Learn Bot uses an agentic workflow to process user messages through multiple stages:
1. **Input Processing** - Receives and normalizes user input
2. **Safety Check** - Filters harmful content and prevents injection attacks
3. **Intent Classification** - Determines the user's intent (course, FAQ, or support)
4. **Agent Routing** - Routes to the appropriate handler agent
5. **Response Generation** - Returns intelligent, context-aware responses

## Architecture

### Core Components

#### Graph System (`app/graph/`)
- **builder.py** - Constructs the LangGraph workflow with nodes and edges
- **routing.py** - Implements conditional routing logic between agents
- **state.py** - Defines the shared state schema for the entire graph

#### Nodes (`app/graph/nodes/`)
- **receive_input.py** - Initial input processing node
- **safety_check.py** - Content safety validation
- **intent_classifier.py** - Determines user intent
- **course_handler.py** - Handles course-related queries
- **faq_handler.py** - Provides FAQ responses
- **support_handler.py** - Manages support requests
- **rejection_handler.py** - Handles unsafe or off-topic requests

#### Agents (`app/agents/`)
- **course_agent.py** - Specialized agent for course information
- **faq_agent.py** - Frequently asked questions agent
- **support_agent.py** - Customer support agent

#### Tools (`app/tools/`)
- **course_tool.py** - Course lookup and retrieval
- **faq_tool.py** - FAQ database access
- **support_tool.py** - Support ticket and information tools

#### Safety System (`app/safety/`)
- **injection_detection.py** - Detects prompt injection attempts
- **output_filter.py** - Filters and sanitizes responses

#### LLM Integration (`app/llm/`)
- **provider.py** - Language model provider configuration

#### API (`app/api/`)
- **routes.py** - REST API endpoint definitions

#### Prompts (`app/prompts/`)
- **course_prompts.py** - Prompt templates for course agent
- **faq_prompts.py** - Prompt templates for FAQ agent
- **support_prompts.py** - Prompt templates for support agent

#### Utilities (`app/utils/`)
- **helpers.py** - Helper functions and utilities
- **logger.py** - Logging configuration

#### Schemas (`app/schemas/`)
- **chat.py** - Request/response data models

## Getting Started

### Prerequisites
- Python 3.9 or higher
- pip or conda for package management

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd learn-bot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### API Usage

#### Chat Endpoint
**POST** `/chat`

Request body:
```json
{
  "message": "Your question here"
}
```

Response:
```json
{
  "response": "AI-generated response",
  "intent": "course|faq|support",
  "safety_status": "safe|unsafe"
}
```

Example:
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "How do I get started with Python?"}'
```

## Key Technologies

- **LangGraph** - Agentic workflow orchestration
- **LangChain** - LLM framework and tools
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation and serialization

## Project Structure

```
learn-bot/
├── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── agents/                 # Specialized agent implementations
│   ├── api/                    # API route definitions
│   ├── graph/                  # LangGraph workflow
│   │   ├── nodes/             # Workflow nodes
│   │   ├── builder.py         # Graph construction
│   │   ├── routing.py         # Routing logic
│   │   └── state.py           # State schema
│   ├── llm/                    # LLM provider
│   ├── prompts/                # Prompt templates
│   ├── safety/                 # Security features
│   ├── schemas/                # Data models
│   ├── tools/                  # Agent tools
│   └── utils/                  # Utilities
├── tests/                      # Test suite
├── requirements.txt            # Python dependencies
└── readme.md                   # This file
```

## Features

- ✅ **Multi-Agent Architecture** - Specialized agents for different domains
- ✅ **Safety Enforcement** - Built-in injection detection and content filtering
- ✅ **Intent Recognition** - Intelligent routing based on user intent
- ✅ **RESTful API** - Easy integration via FastAPI
- ✅ **Extensible** - Modular design for adding new agents and tools
- ✅ **Production-Ready** - CORS enabled, proper logging and error handling

## Development

### Testing
Run tests:
```bash
pytest tests/
```

### Adding New Agents
1. Create a new agent file in `app/agents/`
2. Implement the agent with LangChain
3. Create corresponding handler node in `app/graph/nodes/`
4. Add routing logic in `app/graph/routing.py`
5. Create prompt templates in `app/prompts/`

### Adding New Tools
1. Create tool file in `app/tools/`
2. Implement tool functions
3. Register with agents that need them

## Environment Variables

Configure the following as needed:
- `LLM_API_KEY` - Language model provider API key
- `LOG_LEVEL` - Logging verbosity (default: INFO)

## Security Considerations

- Injection detection is enabled by default
- All user inputs are validated through the safety check node
- Output filtering sanitizes responses before returning to users
- CORS is configured for cross-origin requests

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]

## Support

For issues or questions, please [add contact/support information].
