import argparse
import json
import sys
import yfinance as yf
import pandas as pd

# List of companies to monitor
COMPANIES = {
    "AAPL": "Apple",
    "GOOGL": "Alphabet",
    "MSFT": "Microsoft",
    "TSLA": "Tesla",
    "NVDA": "Nvidia"
}

# Function to query Yahoo Finance for a company's intraday data
def fetch_intraday_data(symbol):
    # Download intraday data for the last 1 day at 5-minute intervals
    
    data = yf.download(tickers=symbol, period="1d", interval="5m", progress=False,)
    
    return data

# Function to parse arguments (if any)
def parse_arguments(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--companycount", type=int, default=5, help="Number of companies to return"
    )
    return parser.parse_args(argv)

# Main function
def main(sys_argv=None):
    args = parse_arguments(sys_argv or sys.argv[1:])
    num_companies = args.companycount

    sys.stdout.write("<<<stocks:sep(0)>>>\n")

    # Limit the number of companies to fetch (based on --companycount)
    selected_companies = list(COMPANIES.items())[:num_companies]

    stock_data = {}

    # Fetch intraday data for selected companies
    for symbol, company_name in selected_companies:
        data = fetch_intraday_data(symbol)
        if not data.empty:
            data.index = data.index.astype(str)
            # Convert entire DataFrame to dictionary format
            stock_data[symbol] = data.to_dict(orient="index")
    
    sys.stdout.write(f"{json.dumps(stock_data)}\n")
    # Output the entire JSON object with all company data

if __name__ == "__main__":
    main()






