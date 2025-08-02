# pyairtable-ai

Combined AI Service for PyAirtable platform, integrating LLM Orchestrator and MCP Server.

## Features
- Google Gemini 2.0 Flash integration
- Model Context Protocol (MCP) support
- Tool execution framework
- Session management
- Cost tracking
- Rate limiting

## Architecture
This service combines:
- **LLM Orchestrator**: Manages chat sessions and Gemini integration
- **MCP Server**: Implements Model Context Protocol for tool execution

## Quick Start

### Development
```bash
# Install dependencies
make deps

# Run locally
make dev

# Run tests
make test
```

### Docker
```bash
# Build image
docker build -t pyairtable-ai .

# Run container
docker run -p 8091:8091 --env-file .env pyairtable-ai
```

## API Endpoints
- `POST /chat/completions` - Chat completion
- `GET /chat/sessions/{session_id}` - Get session
- `POST /mcp/execute` - Execute MCP tool
- `GET /mcp/tools` - List available tools

## Configuration
See .env.example for required environment variables.
