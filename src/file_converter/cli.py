import argparse
import logging
from file_converter.converter import json_to_csv, csv_to_json

# Setup logger
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="File Converter")

    parser.add_argument("input_file", help="Input file")
    parser.add_argument("output_file", help="Output file")
    parser.add_argument(
        "--mode",
        choices=["json_to_csv", "csv_to_json"],
        required=True,
        help="Conversion mode",
    )

    args = parser.parse_args()

    logger.info(f"Starting conversion: {args.mode}")
    logger.info(f"Input file: {args.input_file}")
    logger.info(f"Output file: {args.output_file}")

    try:
        if args.mode == "json_to_csv":
            json_to_csv(args.input_file, args.output_file)
        elif args.mode == "csv_to_json":
            csv_to_json(args.input_file, args.output_file)

        logger.info("Conversion completed successfully")

    except Exception as e:
        logger.error(f"Conversion failed: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
