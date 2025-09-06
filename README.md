# ADK Stock Agent

A financial data agent built with Google's Agent Development Kit (ADK) that provides comprehensive stock market information and analysis. This agent demonstrates how to build a sophisticated financial assistant using the ADK framework and yfinance API.

## Overview

This ADK-powered agent is designed to:
- Process natural language queries about stocks and financial data
- Provide context-aware responses through ADK's tool system
- Handle complex financial data requests with structured tool interactions
- Maintain conversation context for follow-up questions
- Leverage ADK's capabilities for enhanced user interactions

## Features

The agent provides tools for:
- **Market Data**: Historical prices, volumes, and OHLC data
- **Company Analysis**: Business summaries, sector information
- **News Integration**: Latest market news and company updates
- **Financial Reports**: 
  - Income Statements
  - Balance Sheets
  - Cash Flow Statements
- **Dividend Analysis**: Yields, history, and payment schedules

## Google ADK Integration

This agent showcases Google's Agent Development Kit capabilities for:
- Structured tool-based interactions
- Natural language query processing
- Dynamic tool selection and execution
- Error handling and validation
- Stateful conversation management
- Multi-turn dialogue support

## Setup

1. Clone the repository:
```bash
git clone https://github.com/pss1207/adk_stock_agent.git
cd adk_stock_agent
```

2. Install Google ADK:
```bash
pip install google-adk
```

3. Configure API Key:
- Create a `.env` file in the project root
- Add your Google API key:
```bash
GOOGLE_API_KEY=your_api_key_here
```
- You can obtain a Google API key from the [Google Cloud Console](https://console.cloud.google.com/)
- Make sure the API key has access to the necessary Google APIs

## Running the Agent

1. Start ADK Web:
```bash
adk web
```

2. Access the Agent:
- ADK Web interface will open automatically in your default browser
- The agent will be available in the chat interface
- You can also manually navigate to http://localhost:8080

## Using the Agent

Example queries you can try:

```
"Show me AAPL's stock price for the September 2024"
"What's the latest news about Tesla?"
"Get me Microsoft's yearly income statement"
"What's Apple's current dividend yield?"
```

The agent will:
1. Understand your query
2. Select appropriate tools
3. Fetch and process data
4. Present formatted results
```


## Key Components

### agent.py
- Defines the ADK agent behavior
- Handles conversation flow
- Manages tool selection and execution

### prompts.py
- Contains agent instructions
- Defines response formats
- Provides tool usage guidelines

### tools.py
- Implements ADK tool interfaces
- Defines data processing functions
- Handles error cases and validation

## Dependencies

Required packages:
- google-adk
- yfinance
- pandas
- python-dateutil




