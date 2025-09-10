# main.py
import argparse
from schema_mapper import generate_mapping

def main():
    parser = argparse.ArgumentParser(
        description="Generate schema + FK mapping for given Postgres tables"
    )
    parser.add_argument(
        "tables",
        metavar="T",
        type=str,
        nargs="+",
        help="List of table names (space separated)"
    )
    parser.add_argument(
        "--out",
        type=str,
        default=None,
        help="Optional output file to save the result"
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format: text (default) or json"
    )
    args = parser.parse_args()

    result = generate_mapping(args.tables, out_format=args.format)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"✅ Mapping written to {args.out}")
    else:
        print(result)

if __name__ == "__main__":
    main()
