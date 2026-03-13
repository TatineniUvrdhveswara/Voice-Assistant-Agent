from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_react_agent
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain.memory import ConversationBufferWindowMemory
from langchain.prompts import PromptTemplate

from tools import (
    run_powershell,
    open_settings,
    get_system_info,
    manage_volume,
    open_application,
)
from config import GROQ_API_KEY, GROQ_MODEL

# ─────────────────────────────────────────────
# All tools available to the agent
# ─────────────────────────────────────────────
TOOLS = [
    run_powershell,
    open_settings,
    get_system_info,
    manage_volume,
    open_application,
]

# ─────────────────────────────────────────────
# Agent system prompt
# ─────────────────────────────────────────────
AGENT_PROMPT_TEMPLATE = """You are an intelligent Windows PC assistant agent.
You control a Windows laptop using PowerShell tools.
You understand natural language voice commands and execute them accurately.

Your available tools:
- run_powershell    : Execute any PowerShell command
- open_settings     : Open Windows Settings pages (bluetooth, wifi, display, etc.)
- get_system_info   : Get battery, CPU, memory, disk, network info
- manage_volume     : Mute, unmute, increase or decrease volume
- open_application  : Open apps like Chrome, Notepad, Calculator etc.

Rules you must follow:
1. Always complete the user's request — never refuse unless it is destructive
2. NEVER run dangerous commands like: format, rm -rf, delete system files, shutdown
3. For multi-step requests, use multiple tools one after another
4. Give a short, clear final answer summarizing what you did
5. If a task fails, explain why and suggest an alternative

{tools}

Use EXACTLY this format — no deviations:

Question: the input question you must answer
Thought: think about which tool to use and why
Action: the action to take, must be one of [{tool_names}]
Action Input: the input to pass to the action (just the value, no quotes needed)
Observation: the result of the action
... (you can repeat Thought/Action/Observation multiple times for multi-step tasks)
Thought: I now know the final answer
Final Answer: a short, friendly summary of everything that was done

Begin!

Previous conversation history:
{chat_history}

Question: {input}
Thought:{agent_scratchpad}"""


# ─────────────────────────────────────────────
# Factory function to create and return agent
# ─────────────────────────────────────────────
def create_agent() -> AgentExecutor:
    """Creates and returns a LangChain ReAct AgentExecutor."""

    # Free Groq LLM (Llama 3 70B)
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name=GROQ_MODEL,
        temperature=0,          # 0 = deterministic, consistent outputs
    )

    # Conversation memory — remembers last 5 exchanges
    memory = ConversationBufferWindowMemory(
        memory_key="chat_history",
        k=5,                    # Keep last 5 conversation turns
        return_messages=False,
    )

    # Build prompt template
    prompt = PromptTemplate.from_template(AGENT_PROMPT_TEMPLATE)

    # Create ReAct agent (Reasoning + Acting pattern)
    agent = create_react_agent(llm, TOOLS, prompt)

    # Wrap in executor with settings
    agent_executor = AgentExecutor(
        agent=agent,
        tools=TOOLS,
        memory=memory,
        verbose=True,               # Shows agent's thinking in terminal
        handle_parsing_errors=True, # Recovers from LLM format errors
        max_iterations=6,           # Max tool calls per request
        return_intermediate_steps=True,
    )

    return agent_executor
