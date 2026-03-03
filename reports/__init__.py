from reports.average_gdp import average_gdp_report
from reports.continent_gdp import continent_gdp_share_report

REPORTS: dict = {
    "average-gdp": average_gdp_report,
    "continent-gdp-share": continent_gdp_share_report,
}