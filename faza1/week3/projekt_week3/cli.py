import argparse
import logging

from processor import read_file, count_words, count_unique_words, count_lines, count_chars

logger = logging.getLogger(__name__)

logging.basicConfig(
    filename="logs/app.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    parser = argparse.ArgumentParser(description="Narzędzie CLI do przetwarzania plików")
    subparsers = parser.add_subparsers(dest="command")
    process_parser = subparsers.add_parser("process")
    process_parser.add_argument("plik", help="Podaj plik")
    process_parser.add_argument("--mode", choices=["count", "unique", "lines", "chars"], default="count")

    args = parser.parse_args()

    if args.command == "process":
        try:
            text = read_file(args.plik)
            logger.info(f"Processing {args.text}")

            if args.mode == "unique":
                result = count_unique_words(text)

            elif args.mode  == "lines":
                result = count_lines(text)

            elif args.mode  == "chars":
                result = count_chars(text)

            else:
                result = count_words(text)

            logger.info(f"Wynik: {result}")
            print(result)

        except FileNotFoundError:
            print("Plik nie został znaleziony")
            logger.error("Plik nie został znaleziony")

if __name__ == "__main__":
    main()