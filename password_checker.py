
import math
import re
import getpass

COMMON_PASSWORDS = {
    "password", "password123", "123456", "123456789",
    "qwerty", "admin", "letmein", "welcome",
    "iloveyou", "abc123", "monkey", "dragon"
}


def calculate_entropy(password):
    """Estimate password entropy in bits."""
    pool_size = 0

    if re.search(r"[a-z]", password):
        pool_size += 26
    if re.search(r"[A-Z]", password):
        pool_size += 26
    if re.search(r"[0-9]", password):
        pool_size += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        pool_size += 32

    if pool_size == 0:
        return 0

    return len(password) * math.log2(pool_size)


def evaluate_password(password):
    score = 0
    feedback = []

    # 1. Length
    if len(password) >= 16:
        score += 30
    elif len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
    else:
        feedback.append("Use at least 12 characters.")

    # 2. Character variety
    checks = [
        (r"[a-z]", "lowercase letters"),
        (r"[A-Z]", "uppercase letters"),
        (r"[0-9]", "numbers"),
        (r"[^a-zA-Z0-9]", "special characters")
    ]

    variety = sum(bool(re.search(pattern, password))
                  for pattern, _ in checks)

    score += variety * 10

    if variety < 4:
        missing = [
            name for pattern, name in checks
            if not re.search(pattern, password)
        ]
        feedback.append(
            "Consider including: " + ", ".join(missing)
        )

    # 3. Common password check
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("This is a commonly used password!")

    # 4. Repeated characters
    if re.search(r"(.)\1{2,}", password):
        score -= 15
        feedback.append("Avoid repeating the same character.")

    # 5. Sequential patterns
    sequences = [
        "abcdefghijklmnopqrstuvwxyz",
        "0123456789",
        "qwertyuiop"
    ]

    lower_password = password.lower()

    for sequence in sequences:
        if any(sequence[i:i+4] in lower_password
               for i in range(len(sequence) - 3)):
            score -= 15
            feedback.append("Avoid predictable sequences.")
            break

    # 6. Entropy estimate
    entropy = calculate_entropy(password)

    if entropy >= 80:
        score += 10
    elif entropy < 40:
        feedback.append("Consider increasing password complexity.")

    score = max(0, min(100, score))

    # Strength classification
    if score >= 80:
        strength = "Very Strong"
    elif score >= 60:
        strength = "Strong"
    elif score >= 40:
        strength = "Moderate"
    elif score >= 20:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return score, strength, entropy, feedback


def main():
    print("=" * 45)
    print("       PASSWORD STRENGTH EVALUATOR")
    print("=" * 45)

    while True:
        password = getpass.getpass(
            "\nEnter a password (or 'exit' to quit): "
        )

        if password.lower() == "exit":
            print("Goodbye!")
            break

        if not password:
            print("Password cannot be empty.")
            continue

        score, strength, entropy, feedback = (
            evaluate_password(password)
        )

        print("\n--- Evaluation Results ---")
        print(f"Strength: {strength}")
        print(f"Score: {score}/100")
        print(f"Estimated entropy: {entropy:.2f} bits")

        if feedback:
            print("\nRecommendations:")
            for item in feedback:
                print(f"- {item}")
        else:
            print("\nNo obvious weaknesses detected.")

        print("-" * 45)


if __name__ == "__main__":
    main()

