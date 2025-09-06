# stock_agent/agent.py
from google.adk.agents import LlmAgent
from.tools import stock_tools
from.prompts import STOCK_AGENT_INSTRUCTION

# Define the LlmAgent, bringing together the model, instructions, and tools
stock_agent = LlmAgent(
    name="financial_data_assistant",
    instruction=STOCK_AGENT_INSTRUCTION,
    tools=stock_tools,
    model="gemini-1.5-flash",  # Or another suitable Gemini model
)

# The ADK runner expects a variable named 'root_agent'
root_agent = stock_agent