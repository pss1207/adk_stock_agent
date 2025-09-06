# stock_agent/yfinance_client.py
from typing import Optional
import yfinance as yf
import pandas as pd

class YFinanceClient:
    """A client for interacting with the yfinance library."""

    def _get_ticker(self, symbol: str):
        """Helper function to get a Ticker object and handle errors."""
        ticker = yf.Ticker(symbol)
        # yfinance lazy loads, so a quick check to see if it's a valid ticker
        if not ticker.history(period="1d").empty:
            return ticker
        return None

    def fetch_historical_data(self, symbol: str, start_date: str, end_date: str) -> dict:
        """Fetches historical OHLCV data for a given symbol and date range."""
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
        
        try:
            hist_df = ticker.history(start=start_date, end=end_date)
            if hist_df.empty:
                return {"error": f"No data found for {symbol} in the specified date range."}
            # Convert DataFrame to a more LLM-friendly format (list of dicts)
            hist_df.reset_index(inplace=True)
            hist_df['Date'] = hist_df['Date'].dt.strftime('%Y-%m-%d')
            return {"data": hist_df.to_dict('records')}
        except Exception as e:
            return {"error": f"An error occurred while fetching historical data: {e}"}

    def fetch_company_info(self, symbol: str) -> dict:
        """Fetches general company information."""
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
        
        info = ticker.info
        if not info:
            return {"error": f"Could not retrieve info for {symbol}."}
            
        # Extract a few key pieces of information
        return {
            "symbol": info.get("symbol"),
            "longName": info.get("longName"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "longBusinessSummary": info.get("longBusinessSummary")
        }

    def fetch_latest_news(self, symbol: str) -> dict:
        """Fetches the latest news articles for a symbol."""
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
        
        news = ticker.news
        if not news:
            return {"error": f"No news found for {symbol}."}
            
        # Format the news into a simple list of dictionaries
        formatted_news = [
            {
                "id": article["content"]['id'],
                "title": article["content"]['title'],
                "summary": article["content"]['summary'],
                "pubdate": article["content"]['pubDate'],
                "provider": article["content"]['provider'],

            }
            for article in news
        ]
        return {"articles": formatted_news}
        
    def fetch_income_statement(self, symbol: str, period: str = "yearly") -> dict:
        """
        Fetches the income statement data for a given symbol.
        
        Args:
            symbol (str): The stock symbol (e.g., 'AAPL')
            period (str): The period of the statement - 'yearly' or 'quarterly'
            
        Returns:
            dict: A dictionary containing the income statement data or an error message
        """
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
        
        try:
            # Get income statement data
            if period.lower() == "yearly":
                financials = ticker.financials
            else:
                financials = ticker.quarterly_financials
                
            if financials.empty:
                return {"error": f"No income statement data found for {symbol}"}
            
            # Convert the DataFrame to a more readable format
            # Convert dates to string format
            financials.columns = financials.columns.strftime('%Y-%m-%d')
            
            # Convert DataFrame to dictionary
            data = {}
            for index in financials.index:
                data[str(index)] = {
                    date: float(value) if pd.notnull(value) else None
                    for date, value in financials.loc[index].items()
                }
            
            return {
                "symbol": symbol,
                "period": period,
                "currency": ticker.info.get("currency", "USD"),
                "data": data
            }
            
        except Exception as e:
            return {"error": f"An error occurred while fetching income statement data: {e}"}
            
    def fetch_cashflow(self, symbol: str, period: str = "yearly") -> dict:
        """
        Fetches the cash flow statement data for a given symbol.
        
        Args:
            symbol (str): The stock symbol (e.g., 'AAPL')
            period (str): The period of the statement - 'yearly' or 'quarterly'
            
        Returns:
            dict: A dictionary containing the cash flow statement data or an error message.
                 The data includes operating activities, investing activities, financing
                 activities, and the net change in cash.
        """
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
        
        try:
            # Get cash flow statement data
            if period.lower() == "yearly":
                cashflow = ticker.cashflow
            else:
                cashflow = ticker.quarterly_cashflow
                
            if cashflow.empty:
                return {"error": f"No cash flow statement data found for {symbol}"}
            
            # Convert the DataFrame to a more readable format
            # Convert dates to string format
            cashflow.columns = cashflow.columns.strftime('%Y-%m-%d')
            
            # Convert DataFrame to dictionary
            data = {}
            for index in cashflow.index:
                data[str(index)] = {
                    date: float(value) if pd.notnull(value) else None
                    for date, value in cashflow.loc[index].items()
                }
            
            return {
                "symbol": symbol,
                "period": period,
                "currency": ticker.info.get("currency", "USD"),
                "data": data
            }
            
        except Exception as e:
            return {"error": f"An error occurred while fetching cash flow statement data: {e}"}
            
    def fetch_balance_sheet(self, symbol: str, period: str = "yearly") -> dict:
        """
        Fetches the balance sheet data for a given symbol.
        
        Args:
            symbol (str): The stock symbol (e.g., 'AAPL')
            period (str): The period of the statement - 'yearly' or 'quarterly'
            
        Returns:
            dict: A dictionary containing the balance sheet data or an error message
        """
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
        
        try:
            # Get balance sheet data
            if period.lower() == "yearly":
                balance_sheet = ticker.balance_sheet
            else:
                balance_sheet = ticker.quarterly_balance_sheet
                
            if balance_sheet.empty:
                return {"error": f"No balance sheet data found for {symbol}"}
            
            # Convert dates to string format
            balance_sheet.columns = balance_sheet.columns.strftime('%Y-%m-%d')
            
            # Convert DataFrame to dictionary
            data = {}
            for index in balance_sheet.index:
                data[str(index)] = {
                    date: float(value) if pd.notnull(value) else None
                    for date, value in balance_sheet.loc[index].items()
                }
            
            return {
                "symbol": symbol,
                "period": period,
                "currency": ticker.info.get("currency", "USD"),
                "data": data
            }
            
        except Exception as e:
            return {"error": f"An error occurred while fetching balance sheet data: {e}"}
            
    def fetch_financials(self, symbol: str, period: str = "yearly") -> dict:
        """
        Fetches all financial statements (income statement, balance sheet, and cash flow) 
        for a given symbol.
        
        Args:
            symbol (str): The stock symbol (e.g., 'AAPL')
            period (str): The period of the statements - 'yearly' or 'quarterly'
            
        Returns:
            dict: A dictionary containing all financial statements or an error message.
                 Includes income statement, balance sheet, and cash flow data.
        """
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
            
        try:
            # Fetch all financial statements
            income_stmt = self.fetch_income_statement(symbol, period)
            balance_sheet = self.fetch_balance_sheet(symbol, period)
            cashflow = self.fetch_cashflow(symbol, period)
            
            # Check for any errors
            for statement in [income_stmt, balance_sheet, cashflow]:
                if "error" in statement:
                    return statement
            
            return {
                "symbol": symbol,
                "period": period,
                "currency": ticker.info.get("currency", "USD"),
                "income_statement": income_stmt["data"],
                "balance_sheet": balance_sheet["data"],
                "cash_flow": cashflow["data"]
            }
            
        except Exception as e:
            return {"error": f"An error occurred while fetching financial statements: {e}"}
            
    def fetch_dividend(self, symbol: str, start_date: Optional[str] = None, end_date: Optional[str] = None) -> dict:
        """
        Fetches dividend information for a given symbol.
        
        Args:
            symbol (str): The stock symbol (e.g., 'AAPL')
            start_date (str, optional): Start date for dividend history in 'YYYY-MM-DD' format
            end_date (str, optional): End date for dividend history in 'YYYY-MM-DD' format
            
        Returns:
            dict: A dictionary containing dividend information including:
                - Dividend yield
                - Payment frequency
                - Recent dividend history
                - Dividend dates (ex-dividend, payment dates)
                Or an error message if the data cannot be retrieved
        """
        ticker = self._get_ticker(symbol)
        if not ticker:
            return {"error": f"Invalid or unknown symbol: {symbol}"}
            
        try:
            info = ticker.info
            
            # Get dividend info from info
            dividend_data = {
                "symbol": symbol,
                "dividend_yield": info.get("dividendYield"),
                "dividend_rate": info.get("dividendRate"),
                "payout_ratio": info.get("payoutRatio"),
                "five_year_avg_dividend_yield": info.get("fiveYearAvgDividendYield"),
                "trailing_annual_dividend_rate": info.get("trailingAnnualDividendRate"),
                "trailing_annual_dividend_yield": info.get("trailingAnnualDividendYield")
            }
            
            # Get dividend history
            if start_date or end_date:
                history = ticker.history(start=start_date, end=end_date)
            else:
                # Default to last 5 years if no dates specified
                history = ticker.history(period="5y")
            
            # Extract dividend data from history
            dividends_series = history['Dividends']
            dividends_series = dividends_series[dividends_series > 0]  # Filter out zero dividends
            
            if not dividends_series.empty:
                dividend_history = []
                for date, amount in dividends_series.items():
                    dividend_history.append({
                        "date": date.strftime('%Y-%m-%d'),
                        "amount": float(amount)
                    })
                
                dividend_data["dividend_history"] = dividend_history
                
                # Calculate payment frequency based on history
                if len(dividend_history) > 1:
                    payment_count = len(dividend_history)
                    years = (pd.to_datetime(dividend_history[0]["date"]) - 
                            pd.to_datetime(dividend_history[-1]["date"])).days / 365.25
                    frequency = round(payment_count / years) if years > 0 else 0
                    dividend_data["estimated_annual_frequency"] = frequency
            else:
                dividend_data["dividend_history"] = []
                dividend_data["estimated_annual_frequency"] = 0
            
            # Get upcoming dividend dates if available
            dividend_data["next_dividend_date"] = info.get("dividendDate")
            dividend_data["last_dividend_date"] = info.get("lastDividendDate")
            dividend_data["ex_dividend_date"] = info.get("exDividendDate")
            
            # Convert timestamps to dates where applicable
            for key in ["next_dividend_date", "last_dividend_date", "ex_dividend_date"]:
                if dividend_data[key]:
                    try:
                        dividend_data[key] = pd.to_datetime(dividend_data[key]).strftime('%Y-%m-%d')
                    except:
                        dividend_data[key] = None
            
            return dividend_data
            
        except Exception as e:
            return {"error": f"An error occurred while fetching dividend data: {e}"}