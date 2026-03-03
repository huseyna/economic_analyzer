import argparse
import sys

from csv_reader import read_files
from reports import REPORTS


def parse_args():
    parser = argparse.ArgumentParser(description="Macroeconomic data analyzer")
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with economic data",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=list(REPORTS.keys()),
        help=f"Report type. Available: {', '.join(REPORTS.keys())}",
    )
    return parser.parse_args()


def validate_files(file_paths: list[str]) -> list[str]:
    non_csv = [f for f in file_paths if not f.endswith(".csv")]
    if non_csv:
        raise ValueError(f"Only .csv files are accepted: {', '.join(non_csv)}")

    seen = set()
    unique = []
    for f in file_paths:
        if f not in seen:
            seen.add(f)
            unique.append(f)
        else:
            print(f"Warning: duplicate file ignored: {f}", file=sys.stderr)

    return unique


def main():
    args = parse_args()

    try:
        files = validate_files(args.files)
        rows = read_files(files)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    report_fn = REPORTS[args.report]
    print(report_fn(rows))


if __name__ == "__main__":
    main()