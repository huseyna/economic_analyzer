from collections import defaultdict
from tabulate import tabulate


def average_gdp_report(rows: list[dict]) -> str:
    gdp_totals: dict[str, list[float]] = defaultdict(list)

    for row in rows:
        country = row["country"]
        gdp = float(row["gdp"])
        gdp_totals[country].append(gdp)

    averages = [
        (country, round(sum(values) / len(values), 2))
        for country, values in gdp_totals.items()
    ]
    averages.sort(key=lambda x: x[1], reverse=True)
    table = [
        (i + 1, country, f"{gdp:.2f}")
        for i, (country, gdp) in enumerate(averages)
    ]

    return tabulate(table, headers=["", "country", "gdp"], tablefmt="outline",floatfmt=".2f")