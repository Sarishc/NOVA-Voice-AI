"""
Agent interaction API routes for Nova Voice AI.
"""

import logging
from typing import Dict, Any, List

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.llm.agent import run_agent

router = APIRouter()
logger = logging.getLogger(__name__)

class CommandRequest(BaseModel):
    """Request model for agent commands."""
    text: str


@router.post("/command")
async def agent_command(request: CommandRequest) -> Dict[str, str]:
    """
    Send a command to the AI agent.

    Args:
        request: Command request with text

    Returns:
        Dict containing agent reply
    """
    try:
        logger.info(f"Processing agent command: {request.text[:100]}...")

        if not request.text.strip():
            raise HTTPException(status_code=400, detail="Command text cannot be empty")

        # Call the agent
        reply = await run_agent(request.text)

        logger.info(f"Agent command completed, reply length: {len(reply)}")

        return {"reply": reply}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Agent command failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Agent command failed: {str(e)}")


@router.post("/query", response_model=Dict[str, Any])
async def query_agent(query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Send a query to the AI agent.

    Args:
        query: User query text
        context: Additional context information

    Returns:
        Dict containing agent response
    """
    # TODO: Implement agent query processing
    # - Process natural language queries
    # - Use LLM for response generation
    # - Integrate with available tools (calendar, email, etc.)
    # - Handle conversation context
    return {"response": "TODO: Implement agent query", "tools_used": []}


@router.get("/capabilities", response_model=Dict[str, List[str]])
async def get_capabilities() -> Dict[str, List[str]]:
    """
    Get available agent capabilities and tools.

    Returns:
        Dict containing lists of available capabilities
    """
    # TODO: Implement capability listing
    # - Return available tools and functions
    # - Include supported integrations
    # - Provide capability descriptions
    return {
        "tools": ["TODO: calendar", "TODO: email", "TODO: os"],
        "integrations": ["TODO: gmail", "TODO: calendar", "TODO: mac_shortcuts"],
        "vision": ["TODO: screenshot", "TODO: vision_analysis"]
    }
