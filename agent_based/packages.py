import json
from collections.abc import Mapping
from typing import Any
from cmk.agent_based.v2 import (
    AgentSection,
    CheckPlugin,
    check_levels,
    CheckResult,
    DiscoveryResult,
    Metric,
    Result,
    Service,
    State,
    StringTable,
)

# Define the structure of the section (stock data mapping)
Section = Mapping[str, Any]

# Parsing function for the stock data
def parse_stock_data(string_table: StringTable) -> Section:
    section = json.loads(string_table[0][0])
    
    return section

agent_section_stocks = AgentSection(
        name="stocks",
        parse_function=parse_stock_data,
        )

# Discovery function to discover stock services (symbols)
def discover_stocks(section: Section) -> DiscoveryResult:
    for symbol, data in section.items():
        yield Service(item=symbol)

# Check function for individual stock data
def check_stock(item: str, params: Mapping[str, Any], section: Section) -> CheckResult:
    # Section should be a python dictionary
    stock_data = section.get(item)  # section.get(item) should return all the data of the given item (stock)
    if not stock_data:
        yield Result(state=State.UNKNOWN, summary=f"No data for stock: {item}")
        return

    # Extract the latest data based on the most recent timestamp
    latest_timestamp = max(stock_data.keys())
    latest_data = stock_data[latest_timestamp]

    # Extract stock price and volume 
    current_price = latest_data["Close"]
    volume = latest_data["Volume"]

    # Yield results for the current price and volume
    yield Result(state=State.OK, summary=f"Current price: {current_price}, Volume: {volume}")
    yield Metric("price", current_price)
    yield Metric("volume",volume)

    yield from check_levels(
    value=float(current_price),
    levels_lower=params["price_threshold"],
    metric_name="price",
    )
    yield from check_levels(
        value=float(volume),
        levels_lower=params["volume_threshold"],
        metric_name="volume",
    )
# Define the CheckPlugin for stock monitoring
check_plugin_stock = CheckPlugin(
    name="stocks",
    service_name="Stock Price %s",
    discovery_function=discover_stocks,
    check_function=check_stock,
    check_ruleset_name="stocks",
    check_default_parameters={"price_threshold": ("fixed",(200.0, 150.0)),"volume_threshold": ("fixed",(1000000.0, 500000.0))},  # Default warning and critical thresholds
)

