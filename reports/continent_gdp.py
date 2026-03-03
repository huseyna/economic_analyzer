from collections import defaultdict
from tabulate import tabulate


def continent_gdp_share_report(rows: list[dict]) -> str:
    continent_gdp: dict[str, float] = defaultdict(float)

    for row in rows:
        continent = row["continent"]
        gdp = float(row["gdp"])
        continent_gdp[continent] += gdp

    world_total = sum(continent_gdp.values())

    table_data = sorted(
        [
            (continent, round(total, 2), round(total / world_total * 100, 2))
            for continent, total in continent_gdp.items()
        ],
        key=lambda x: x[1],
        reverse=True,
    )

    table = [
        (i + 1, continent, f"{total:,.2f}", f"{share:.2f}%")
        for i, (continent, total, share) in enumerate(table_data)
    ]

    return tabulate(
        table,
        headers=["", "continent", "total gdp", "world share"],
        tablefmt="outline",
        floatfmt=".2f",
    )
