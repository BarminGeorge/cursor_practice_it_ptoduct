import argparse
import secrets
import string
import sys


def parse_args(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        prog="password_generator.py",
        description="Generate a random password using letters, digits, and symbols.",
    )
    parser.add_argument("length", type=int, help="Password length (integer > 0).")
    args = parser.parse_args(argv)

    if args.length <= 0:
        parser.error("length must be a positive integer")

    return args.length


def generate_password(length: int) -> str:
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main(argv: list[str]) -> int:
    length = parse_args(argv)
    print(generate_password(length))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
