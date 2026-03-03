from reports.average_gdp import average_gdp_report
from reports import REPORTS

ROWS = [
    {"country": "United States", "year": "2023", "gdp": "25462", "gdp_growth": "2.1",
     "inflation": "3.4", "unemployment": "3.7", "population": "339", "continent": "North America"},
    {"country": "United States", "year": "2022", "gdp": "23315", "gdp_growth": "2.1",
     "inflation": "8.0", "unemployment": "3.6", "population": "338", "continent": "North America"},
    {"country": "China", "year": "2023", "gdp": "17963", "gdp_growth": "5.2",
     "inflation": "2.5", "unemployment": "5.2", "population": "1425", "continent": "Asia"},
    {"country": "China", "year": "2022", "gdp": "17734", "gdp_growth": "3.0",
     "inflation": "2.0", "unemployment": "5.6", "population": "1423", "continent": "Asia"},
    {"country": "Germany", "year": "2023", "gdp": "4086", "gdp_growth": "-0.3",
     "inflation": "6.2", "unemployment": "3.0", "population": "83", "continent": "Europe"},
]

def test_average_gdp_report_returns_string():
    result = average_gdp_report(ROWS)
    assert isinstance(result, str)


def test_average_gdp_report_contains_country_names():
    result = average_gdp_report(ROWS)
    assert "United States" in result
    assert "China" in result
    assert "Germany" in result


def test_average_gdp_report_correct_values():
    result = average_gdp_report(ROWS)
    assert "24388.50" in result
    assert "4086.00" in result


def test_average_gdp_report_single_row():
    rows = [{"country": "France", "gdp": "3000"}]
    result = average_gdp_report(rows)
    assert "France" in result
    assert "3000.00" in result


def test_average_gdp_report_empty_input():
    result = average_gdp_report([])
    assert isinstance(result, str)

def test_reports_registry_callable():
    for name, fn in REPORTS.items():
        assert callable(fn), f"Report '{name}' is not callable"