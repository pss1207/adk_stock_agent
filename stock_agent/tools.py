# stock_agent/tools.py
from google.adk.tools import FunctionTool
from typing import Optional
from.yfinance_client import YFinanceClient

def get_historical_data(symbol: str, start_date: str, end_date: str) -> dict:
    """
    Fetches historical daily stock data (Open, High, Low, Close, Volume) for a 
    given symbol between a start and end date. Dates must be in 'YYYY-MM-DD' format.
    """
    client = YFinanceClient()
    return client.fetch_historical_data(symbol, start_date, end_date)

def get_company_info(symbol: str) -> dict:
    """
    Retrieves general information about a company, such as its industry, sector, 
    and a long business summary, for a given stock symbol.
    """
    client = YFinanceClient()
    return client.fetch_company_info(symbol)

def get_latest_news(symbol: str) -> dict:
    """
    Finds the most recent news articles related to a given stock symbol. 
    Returns a list of article headlines and their publisher.
    """
    client = YFinanceClient()
    return client.fetch_latest_news(symbol)

def get_income_statement(symbol: str, period: str = "yearly") -> dict:
    """
    Fetches the income statement data for a given stock symbol.
    
    Args:
        symbol (str): The stock symbol (e.g., 'AAPL')
        period (str): The period of the statement - 'yearly' or 'quarterly' (default: 'yearly')
    
    Returns:
        dict: A dictionary containing the income statement data including revenue, 
              net income, operating income, and other financial metrics, or an error message.
    """
    client = YFinanceClient()
    return client.fetch_income_statement(symbol, period)

def get_cashflow(symbol: str, period: str = "yearly") -> dict:
    """
    Fetches the cash flow statement data for a given stock symbol.
    
    Args:
        symbol (str): The stock symbol (e.g., 'AAPL')
        period (str): The period of the statement - 'yearly' or 'quarterly' (default: 'yearly')
    
    Returns:
        dict: A dictionary containing the cash flow statement data including operating activities,
              investing activities, financing activities, and net change in cash, or an error message.
              The data shows how a company generates and uses its cash over the specified period.
    """
    client = YFinanceClient()
    return client.fetch_cashflow(symbol, period)

def get_balance_sheet(symbol: str, period: str = "yearly") -> dict:
    """
    Fetches the balance sheet data for a given stock symbol.
    
    Args:
        symbol (str): The stock symbol (e.g., 'AAPL')
        period (str): The period of the statement - 'yearly' or 'quarterly' (default: 'yearly')
    
    Returns:
        dict: A dictionary containing the balance sheet data including assets, liabilities,
              and stockholders' equity, or an error message. The data provides a snapshot
              of the company's financial position at a specific point in time.
    """
    client = YFinanceClient()
    return client.fetch_balance_sheet(symbol, period)

def get_financials(symbol: str, period: str = "yearly") -> dict:
    """
    Fetches comprehensive financial statements (income statement, balance sheet, and cash flow)
    for a given stock symbol.
    
    Args:
        symbol (str): The stock symbol (e.g., 'AAPL')
        period (str): The period of the statements - 'yearly' or 'quarterly' (default: 'yearly')
    
    Returns:
        dict: A dictionary containing all three financial statements:
             - Income Statement: Revenue, expenses, and profitability metrics
             - Balance Sheet: Assets, liabilities, and equity
             - Cash Flow Statement: Operating, investing, and financing activities
             or an error message if data retrieval fails.
    """
    client = YFinanceClient()
    return client.fetch_financials(symbol, period)

def get_dividend(symbol: str, start_date: Optional[str] = None, end_date: Optional[str] = None) -> dict:
    """
    Fetches dividend information for a given stock symbol.
    
    Args:
        symbol (str): The stock symbol (e.g., 'AAPL')
        start_date (str, optional): Start date for dividend history in 'YYYY-MM-DD' format
        end_date (str, optional): End date for dividend history in 'YYYY-MM-DD' format
    
    Returns:
        dict: A dictionary containing dividend information including:
            - Current dividend yield and rate
            - Payout ratio and 5-year average yield
            - Dividend payment history
            - Payment frequency
            - Important dates (next dividend, ex-dividend, etc.)
            or an error message if data retrieval fails.
    """
    client = YFinanceClient()
    return client.fetch_dividend(symbol, start_date, end_date)

# Group all functions into a list of FunctionTool objects for the agent
stock_tools = [
    get_historical_data,
    get_company_info,
    get_latest_news,
    get_income_statement,
    get_balance_sheet,
    get_cashflow,
    get_financials,
    get_dividend
]