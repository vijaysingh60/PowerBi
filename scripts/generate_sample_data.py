from __future__ import annotations

import csv
import math
import random
from datetime import date


def month_range(start_year: int, start_month: int, end_year: int, end_month: int):
    y, m = start_year, start_month
    while (y, m) <= (end_year, end_month):
        yield date(y, m, 1)
        if m == 12:
            y += 1
            m = 1
        else:
            m += 1


def war_shock_factor(d: date) -> float:
    if d < date(2022, 2, 1):
        return 0.0
    # Shock is highest in early months after war start, then gradually normalizes
    months_since = (d.year - 2022) * 12 + (d.month - 2)
    return max(0.0, 1.0 - (months_since / 30.0))


def write_csv(path: str, header: list[str], rows: list[list[object]]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def generate_oil_prices(dates: list[date]) -> list[list[object]]:
    rows: list[list[object]] = []
    for i, d in enumerate(dates):
        seasonal = 4 * math.sin(i / 3.0)
        base_brent = 68 + (i * 0.35) + seasonal
        shock = 42 * war_shock_factor(d)
        random_noise = random.uniform(-1.8, 1.8)
        brent = base_brent + shock + random_noise
        wti = brent - random.uniform(2.0, 5.0)
        rows.append([d.isoformat(), round(brent, 2), round(wti, 2)])
    return rows


def generate_commodity_prices(dates: list[date]) -> list[list[object]]:
    rows: list[list[object]] = []
    for i, d in enumerate(dates):
        wheat_base = 225 + (i * 1.1) + 18 * math.sin(i / 4.0)
        metal_base = 95 + (i * 0.45) + 6 * math.cos(i / 5.0)
        shock = war_shock_factor(d)
        wheat = wheat_base + (120 * shock) + random.uniform(-8, 8)
        metal = metal_base + (26 * shock) + random.uniform(-3, 3)
        rows.append([d.isoformat(), round(wheat, 2), round(metal, 2)])
    return rows


COUNTRY_METADATA = [
    ("United States", "North America", "High income"),
    ("Germany", "Europe", "High income"),
    ("United Kingdom", "Europe", "High income"),
    ("India", "Asia", "Lower middle income"),
    ("Japan", "Asia", "High income"),
    ("Brazil", "South America", "Upper middle income"),
    ("South Africa", "Africa", "Upper middle income"),
    ("Turkey", "Europe/Asia", "Upper middle income"),
    ("Egypt", "Africa", "Lower middle income"),
    ("Italy", "Europe", "High income"),
    ("France", "Europe", "High income"),
    ("Poland", "Europe", "High income"),
    ("Netherlands", "Europe", "High income"),
    ("China", "Asia", "Upper middle income"),
    ("Saudi Arabia", "Middle East", "High income"),
    ("Canada", "North America", "High income"),
]


ENERGY_DEPENDENCY = {
    "United States": 3.0,
    "Germany": 34.0,
    "United Kingdom": 5.0,
    "India": 2.0,
    "Japan": 9.0,
    "Brazil": 1.0,
    "South Africa": 4.0,
    "Turkey": 39.0,
    "Egypt": 12.0,
    "Italy": 30.0,
    "France": 17.0,
    "Poland": 41.0,
    "Netherlands": 22.0,
    "China": 8.0,
    "Saudi Arabia": 0.0,
    "Canada": 0.0,
}


COUNTRY_BASE_INFLATION = {
    "United States": 2.1,
    "Germany": 1.7,
    "United Kingdom": 2.0,
    "India": 4.8,
    "Japan": 0.5,
    "Brazil": 3.8,
    "South Africa": 4.1,
    "Turkey": 11.0,
    "Egypt": 6.2,
    "Italy": 1.4,
    "France": 1.3,
    "Poland": 2.2,
    "Netherlands": 1.6,
    "China": 2.2,
    "Saudi Arabia": 2.0,
    "Canada": 2.0,
}


def generate_inflation(dates: list[date]) -> list[list[object]]:
    rows: list[list[object]] = []
    for country, _, _ in COUNTRY_METADATA:
        base = COUNTRY_BASE_INFLATION[country]
        dependency = ENERGY_DEPENDENCY[country]
        for i, d in enumerate(dates):
            trend = i * 0.03
            seasonality = 0.35 * math.sin(i / 4.0)
            shock = war_shock_factor(d)
            # Countries with higher Russian energy dependency see stronger inflation shock
            dependency_multiplier = 0.05 * dependency
            inflation = (
                base
                + trend
                + seasonality
                + shock * (1.4 + dependency_multiplier)
                + random.uniform(-0.25, 0.25)
            )
            rows.append([country, d.isoformat(), round(inflation, 2)])
    return rows


STOCK_INDICES = {
    "S&P500": 3800.0,
    "NIFTY50": 11500.0,
    "FTSE100": 6700.0,
    "DAX": 12900.0,
}


def generate_stock_market(dates: list[date]) -> list[list[object]]:
    rows: list[list[object]] = []
    for idx_name, base in STOCK_INDICES.items():
        for i, d in enumerate(dates):
            drift = i * (5 if idx_name == "NIFTY50" else 3)
            seasonality = 120 * math.sin(i / 6.0)
            shock = war_shock_factor(d)
            # Immediate drawdown on war shock, then partial recovery
            drawdown = shock * random.uniform(220, 520)
            value = base + drift + seasonality - drawdown + random.uniform(-40, 40)
            rows.append([d.isoformat(), idx_name, round(value, 2)])
    return rows


def generate_trade_dependency() -> list[list[object]]:
    rows: list[list[object]] = []
    for country, pct in ENERGY_DEPENDENCY.items():
        rows.append([country, pct])
    return rows


def generate_country_metadata() -> list[list[object]]:
    return [list(row) for row in COUNTRY_METADATA]


def generate_winners_losers() -> list[list[object]]:
    rows: list[list[object]] = []
    for country, _, _ in COUNTRY_METADATA:
        dep = ENERGY_DEPENDENCY[country]
        if country in {"Saudi Arabia", "Canada"}:
            group = "Oil exporting countries"
            impact_score = round(random.uniform(55, 85), 1)
        elif dep >= 25:
            group = "Energy importing countries"
            impact_score = round(random.uniform(-80, -45), 1)
        elif country in {"Egypt", "India", "South Africa"}:
            group = "Food importing countries"
            impact_score = round(random.uniform(-60, -30), 1)
        else:
            group = "Energy companies"
            impact_score = round(random.uniform(20, 55), 1)
        rows.append([country, group, impact_score])
    return rows


def generate_event_timeline() -> list[list[object]]:
    return [
        ["2021-10-01", "Natural Gas Tightness in Europe", "Energy"],
        ["2022-02-01", "War Begins - Feb 2022", "War"],
        ["2022-03-01", "Sanctions and Supply Chain Shock", "Trade"],
        ["2022-06-01", "Global Food Price Spike", "Food"],
        ["2022-09-01", "European Energy Crisis Escalates", "Energy"],
        ["2023-03-01", "Partial Supply Rebalancing", "Recovery"],
        ["2024-01-01", "Inflation Moderation in Advanced Economies", "Inflation"],
    ]


def generate_date_dimension(dates: list[date]) -> list[list[object]]:
    rows: list[list[object]] = []
    for d in dates:
        quarter = f"Q{((d.month - 1) // 3) + 1}"
        rows.append([d.isoformat(), d.year, d.month, d.strftime("%b"), quarter])
    return rows


def generate_cause_effect() -> list[list[object]]:
    return [
        [
            "War",
            "Supply Disruption",
            "Price Increase",
            "Inflation",
            "Market Impact",
            "Russia-Ukraine war disrupts energy, grains, and metals exports",
        ]
    ]


def main() -> None:
    random.seed(42)
    dates = list(month_range(2020, 1, 2025, 12))

    write_csv(
        "data/Oil_Prices.csv",
        ["Date", "Brent_Oil_Price", "WTI_Oil_Price"],
        generate_oil_prices(dates),
    )
    write_csv(
        "data/Commodity_Prices.csv",
        ["Date", "Wheat_Price", "Metal_Index"],
        generate_commodity_prices(dates),
    )
    write_csv(
        "data/Inflation.csv",
        ["Country", "Date", "Inflation_Rate"],
        generate_inflation(dates),
    )
    write_csv(
        "data/Stock_Market.csv",
        ["Date", "Index_Name", "Index_Value"],
        generate_stock_market(dates),
    )
    write_csv(
        "data/Trade_Dependency.csv",
        ["Country", "Russian_Energy_Import_Percentage"],
        generate_trade_dependency(),
    )
    write_csv(
        "data/Country_Metadata.csv",
        ["Country", "Region", "Income_Level"],
        generate_country_metadata(),
    )
    write_csv(
        "data/Winners_Losers.csv",
        ["Country", "Segment", "Impact_Score"],
        generate_winners_losers(),
    )
    write_csv(
        "data/Event_Timeline.csv",
        ["Date", "Event", "Category"],
        generate_event_timeline(),
    )
    write_csv(
        "data/Date_Dimension.csv",
        ["Date", "Year", "Month_Number", "Month_Name", "Quarter"],
        generate_date_dimension(dates),
    )
    write_csv(
        "data/Cause_Effect.csv",
        ["Stage_1", "Stage_2", "Stage_3", "Stage_4", "Stage_5", "Narrative"],
        generate_cause_effect(),
    )


if __name__ == "__main__":
    main()
