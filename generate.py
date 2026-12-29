"""A secure random password generator using Python's secrets module (not random)."""
import argparse
import secrets
import string


def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True):
    pool = string.ascii_lowercase
    required = [secrets.choice(string.ascii_lowercase)]

    if use_upper:
        pool += string.ascii_uppercase
        required.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        pool += string.digits
        required.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}"
        pool += symbols
        required.append(secrets.choice(symbols))

    if length < len(required):
        raise ValueError(f"length must be at least {len(required)} to include all requested character types")

    remaining = [secrets.choice(pool) for _ in range(length - len(required))]
    chars = required + remaining
    # shuffle without random.shuffle (not cryptographically secure); Fisher-Yates with secrets
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]
    return "".join(chars)


def main():
    parser = argparse.ArgumentParser(description="Generate secure random passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="password length (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many passwords to generate")
    parser.add_argument("--no-upper", action="store_true", help="exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="exclude symbols")
    args = parser.parse_args()

    try:
        for _ in range(args.count):
            print(generate_password(
                length=args.length,
                use_upper=not args.no_upper,
                use_digits=not args.no_digits,
                use_symbols=not args.no_symbols,
            ))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
