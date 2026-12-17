import secrets
import string


def generate_password(
    length: int = 16,
    use_upper: bool = True,
    use_lower: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    if length < 6:
        raise ValueError("Password length should be at least 6 characters.")

    pools: list[str] = []
    guaranteed_chars: list[str] = []

    if use_upper:
        pools.append(string.ascii_uppercase)
        guaranteed_chars.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        pools.append(string.ascii_lowercase)
        guaranteed_chars.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        pools.append(string.digits)
        guaranteed_chars.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+?"
        pools.append(symbols)
        guaranteed_chars.append(secrets.choice(symbols))

    if not pools:
        raise ValueError("At least one character type must be enabled.")

    combined_pool = "".join(pools)
    remaining_length = length - len(guaranteed_chars)
    random_chars = [secrets.choice(combined_pool) for _ in range(remaining_length)]

    all_chars = guaranteed_chars + random_chars
    secrets.SystemRandom().shuffle(all_chars)
    return "".join(all_chars)


def check_strength(password: str) -> tuple[str, list[str]]:
    score = 0
    tips: list[str] = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8-12+ characters.")

    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_symbol = any(not ch.isalnum() for ch in password)

    if has_upper:
        score += 1
    else:
        tips.append("Add uppercase letters (A-Z).")

    if has_lower:
        score += 1
    else:
        tips.append("Add lowercase letters (a-z).")

    if has_digit:
        score += 1
    else:
        tips.append("Add numbers (0-9).")

    if has_symbol:
        score += 1
    else:
        tips.append("Add special symbols (e.g. !@#$).")

    if score >= 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Medium"
    else:
        rating = "Weak"

    return rating, tips


def main() -> None:
    while True:
        print("\n1. Generate strong password")
        print("2. Check password strength")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            raw_len = input("Length (default 16): ").strip()
            try:
                length = 16 if not raw_len else int(raw_len)
                pwd = generate_password(length=length)
                rating, _ = check_strength(pwd)
                print(f"Generated Password: {pwd}  [{rating}]")
            except ValueError as err:
                if not raw_len or raw_len.isdigit():
                    print(f"Error: {err}")
                else:
                    print("Error: Please enter a valid number for length.")

        elif choice == "2":
            pwd = input("Enter a password to check: ")
            rating, tips = check_strength(pwd)
            print(f"Strength: {rating}")
            for tip in tips:
                print(f"  - {tip}")

        elif choice == "3":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please pick 1, 2, or 3.")


if __name__ == "__main__":
    main()
