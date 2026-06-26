import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ─────────────────────────────────────────────
# TOOL DEFINITIONS
# These tell the AI what functions exist
# and when to use them
# ─────────────────────────────────────────────
tools = [
    {
        "type": "function",
        "function": {
            "name": "generate_recipe",
            "description": "Generate a complete recipe when user asks for a recipe, meal, dish, or food to cook",
            "parameters": {
                "type": "object",
                "properties": {
                    "dish_name": {
                        "type": "string",
                        "description": "The name of the dish or type of meal requested"
                    },
                    "dietary_requirements": {
                        "type": "string",
                        "description": "Any dietary requirements like vegan, gluten-free, etc. Empty string if none"
                    }
                },
                "required": ["dish_name", "dietary_requirements"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_substitute",
            "description": "Suggest ingredient substitutes when user asks what can replace an ingredient",
            "parameters": {
                "type": "object",
                "properties": {
                    "ingredient": {
                        "type": "string",
                        "description": "The ingredient that needs to be substituted"
                    },
                    "reason": {
                        "type": "string",
                        "description": "Why they need a substitute e.g. allergy, unavailable, dietary"
                    }
                },
                "required": ["ingredient", "reason"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "general_chat",
            "description": "Handle general cooking questions and conversation that don't need a recipe or substitute",
            "parameters": {
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string",
                        "description": "The user message to respond to"
                    }
                },
                "required": ["message"]
            }
        }
    }
]

# ─────────────────────────────────────────────
# TOOL FUNCTIONS
# The actual logic that runs when AI picks a tool
# ─────────────────────────────────────────────

def generate_recipe(dish_name: str, dietary_requirements: str) -> str:
    """Generates a complete recipe for the requested dish"""
    dietary_text = f"dietary requirements: {dietary_requirements}" if dietary_requirements else "no specific dietary requirements"
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a professional chef. Generate detailed, easy to follow recipes."
            },
            {
                "role": "user",
                "content": f"Generate a complete recipe for {dish_name} with {dietary_text}. Include ingredients with measurements and step by step instructions."
            }
        ]
    )
    return response.choices[0].message.content

def get_substitute(ingredient: str, reason: str) -> str:
    """Suggests substitutes for a given ingredient"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a professional chef and nutritionist. Suggest practical ingredient substitutes."
            },
            {
                "role": "user",
                "content": f"What are the best substitutes for {ingredient}? Reason: {reason}. Give 3-4 options with explanation of how each affects the dish."
            }
        ]
    )
    return response.choices[0].message.content

def general_chat(message: str) -> str:
    """Handles general cooking conversation"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a friendly and knowledgeable cooking assistant. Help with any cooking questions."
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )
    return response.choices[0].message.content

# ─────────────────────────────────────────────
# TOOL CALLING LOGIC
# This is the core — AI picks which tool to use
# ─────────────────────────────────────────────

def process_message(user_message: str) -> dict:
    """
    Main function — sends message to AI with tools.
    AI decides which tool to call based on the message.
    Then we execute that tool and return the result.
    """
    import json

    # Step 1 — Send message to AI with available tools
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are ChatRecipe, an AI cooking assistant. Use the available tools to help users with recipes and cooking questions."
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        tools=tools,
        tool_choice="auto"  # AI automatically picks the right tool
    )

    message = response.choices[0].message

    # Step 2 — Check if AI chose a tool
    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments)

        # Step 3 — Execute the chosen tool
        if tool_name == "generate_recipe":
            result = generate_recipe(
                tool_args["dish_name"],
                tool_args["dietary_requirements"]
            )
            return {"tool_used": "Recipe Generator", "response": result}

        elif tool_name == "get_substitute":
            result = get_substitute(
                tool_args["ingredient"],
                tool_args["reason"]
            )
            return {"tool_used": "Ingredient Substitute", "response": result}

        elif tool_name == "general_chat":
            result = general_chat(tool_args["message"])
            return {"tool_used": "Cooking Assistant", "response": result}

    # Fallback if no tool was called
    return {
        "tool_used": "Cooking Assistant",
        "response": message.content or "I am here to help with recipes and cooking questions!"
    }