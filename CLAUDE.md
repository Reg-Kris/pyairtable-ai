# pyairtable-ai - Claude Context

## Service Purpose
Combined AI service providing LLM orchestration and MCP tool execution for PyAirtable.

## Key Components
1. **LLM Orchestrator**
   - Gemini 2.0 Flash integration
   - Session management
   - Cost tracking
   
2. **MCP Server**
   - Tool execution
   - Airtable operations
   - Search and calculation tools

## Technology Stack
- Language: Python 3.11
- Framework: FastAPI
- AI: Google Gemini
- Database: PostgreSQL
- Cache: Redis

## Development Workflow
1. All architectural changes must go through pyairtable-docs first
2. Follow established patterns from other Python services
3. Use async/await throughout

## Key Files
- src/main.py - FastAPI application
- src/services/gemini.py - LLM integration
- src/services/tool_executor.py - MCP tools
- src/models/mcp.py - MCP protocol models
