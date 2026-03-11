company = {
    "name": "Pinnacle Industries",
    "industry": "Manufacturing",
    "financials": {
        2022: {"revenue": 4200000, "expenses": 3650000},
        2023: {"revenue": 5100000, "expenses": 4150000},
        2024: {"revenue": 4800000, "expenses": 4300000}
    },
    "subsidiaries": ["Pinnacle Logistics", "Pinnacle Tech Solutions", "Pinnacle Raw Materials"]
}

yearly_performance = []

for year, item in company["financials"].items():
    net_income = item["revenue"] - item["expenses"]
    item["net_income"] = net_income

    profit_margin = net_income / item["revenue"]
    item["profit_margin"] = profit_margin

    yearly_performance.append(
        {
        "year": year,
        "net_income": net_income,
        "profit_margin": profit_margin,
        }
    )

best_year = max(yearly_performance, key=lambda x:x["profit_margin"])
worst_year = min(yearly_performance, key=lambda x:x["profit_margin"])

print(f"Best Year: {best_year['year']}\nNet Income: {best_year['net_income']:,.2f}\nProfit Margin: {best_year['profit_margin']:.2%}")
print(f"Worst Year: {worst_year['year']}\nNet Income: {worst_year['net_income']:,.2f}\nProfit Margin: {worst_year['profit_margin']:.2%}")