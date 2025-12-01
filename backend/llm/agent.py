import openai
import logging
import json
from typing import Dict, Any, List
from backend.core.config import settings
from backend.llm.tools_calendar import tool_get_today_events, tool_create_meeting
from backend.llm.tools_email import tool_get_latest_emails
from backend.llm.tools_os import (
    tool_open_zoom, tool_open_calendar, tool_open_url,
    tool_open_spotify, tool_open_slack, tool_open_terminal,
    tool_analyze_screen
)

logger = logging.getLogger(__name__)

# Tool definitions for function calling
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_today_events",
            "description": "Get today's calendar events",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_unread_emails",
            "description": "Get unread emails from inbox",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of emails to return",
                        "default": 10
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_calendar_event",
            "description": "Create a new calendar event",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Event title"},
                    "date": {"type": "string", "description": "Event date (YYYY-MM-DD)"},
                    "time": {"type": "string", "description": "Event time (HH:MM)"},
                    "duration_minutes": {"type": "integer", "description": "Duration in minutes", "default": 60}
                },
                "required": ["title", "date", "time"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "run_os_action",
            "description": "Execute an operating system action",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "description": "Action to perform"},
                    "parameters": {"type": "object", "description": "Action parameters"}
                },
                "required": ["action"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_screen",
            "description": "Take a screenshot and analyze what's currently displayed on the screen",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]

async def run_agent(user_input: str) -> str:
    """
    Run the AI agent with tool calling capabilities.

    Args:
        user_input: User's text input

    Returns:
        Agent's response as a string
    """
    try:
        client = openai.AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

        system_prompt = """You are Nova, a helpful AI assistant with access to calendar, email, and system tools. Use tools when appropriate to help users.

IMPORTANT: ALWAYS respond in English, even if the user's input or recognized text is in another language. Be concise, helpful, and conversational."""

        logger.info("🗣️ Nova agent configured to respond in English only.")

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]

        response = await client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )

        message = response.choices[0].message

        # Check if the model wants to call tools
        if message.tool_calls:
            logger.info(f"Agent decided to call {len(message.tool_calls)} tool(s)")

            tool_results = []

            # Execute tool calls
            for tool_call in message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = tool_call.function.arguments
                logger.info(f"Executing tool: {tool_name} with args: {tool_args}")

                try:
                    # Parse arguments
                    args = json.loads(tool_args) if tool_args else {}

                    # Call the appropriate tool function
                    if tool_name == "get_today_events":
                        result = tool_get_today_events()
                    elif tool_name == "create_calendar_event":
                        result = tool_create_meeting(
                            title=args.get("title", "Meeting"),
                            date=args.get("date", ""),
                            time=args.get("time", ""),
                            duration_minutes=args.get("duration_minutes", 60)
                        )
                    elif tool_name == "get_unread_emails":
                        result = tool_get_latest_emails()
                    elif tool_name == "run_os_action":
                        action = args.get("action", "").lower()
                        if action == "open_zoom":
                            result = tool_open_zoom()
                        elif action == "open_calendar":
                            result = tool_open_calendar()
                        elif action == "open_spotify":
                            result = tool_open_spotify()
                        elif action == "open_slack":
                            result = tool_open_slack()
                        elif action == "open_terminal":
                            result = tool_open_terminal()
                        elif action == "open_url":
                            url = args.get("parameters", {}).get("url", "")
                            if url:
                                result = tool_open_url(url)
                            else:
                                result = "No URL provided for open_url action"
                        elif action == "analyze_screen":
                            result = tool_analyze_screen()
                        else:
                            result = f"Unknown OS action: {action}"
                    elif tool_name == "analyze_screen":
                        result = tool_analyze_screen()
                    else:
                        result = f"Unknown tool: {tool_name}"

                    tool_results.append(result)
                    logger.info(f"Tool {tool_name} executed successfully")

                except Exception as e:
                    error_msg = f"Error executing tool {tool_name}: {str(e)}"
                    tool_results.append(error_msg)
                    logger.error(error_msg)

            # Combine all tool results
            if tool_results:
                return "\n".join(tool_results)
            else:
                return "I executed some tools but got no results."

        else:
            # No tools needed, just return the response
            return message.content or "I understand, but I'm not sure how to respond to that yet."

    except Exception as e:
        logger.error(f"Agent error: {e}", exc_info=True)
        return f"Sorry, I encountered an error: {str(e)}"
