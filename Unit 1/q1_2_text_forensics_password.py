# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor
import re


def mask_sensitive(text):
    # Mask email addresses
    def mask_email(match):
        user, domain = match.group(1), match.group(2)
        if len(user) <= 2:
            masked_user = "*" * len(user)
        else:
            masked_user = user[0] + "*" * (len(user) - 2) + user[-1]
        return f"{masked_user}@{domain}"

    text = re.sub(r"\b([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b", mask_email, text)
    # Mask 10-digit phone numbers
    text = re.sub(r"\b(\d{2})\d{6}(\d{2})\b", r"\1******\2", text)
    return text


def analyze_text(paragraph):
    words = paragraph.split()
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    special = len(paragraph) - (upper + lower + digits + spaces)

    clean_words = [w.strip(".,!?;:\"'()[]{}") for w in words]
    palindromes = [w for w in clean_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]

    print("\n--- Text Forensics Report ---")
    print(f"Word Count     : {len(words)}")
    print(f"Sentence Count : {len(sentences)}")
    print(f"Character Breakdown -> Upper: {upper}, Lower: {lower}, Digits: {digits}, Spaces: {spaces}, Special: {special}")
    print(f"Palindrome Words: {palindromes if palindromes else 'None'}")
    print(f"Reversed Words  : {' '.join(reversed_words)}")
    print(f"Masked Preview  : {mask_sensitive(paragraph)}")


def audit_password(password):
    rules = {
        "Length >= 10": len(password) >= 10,
        "Mixed Case (Upper & Lower)": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains Digit": any(c.isdigit() for c in password),
        "Contains Special Symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No Spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    print("\n--- Password Policy Audit ---")
    for rule, passed in rules.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
    print(f"Strength Score: {score}/5")


def main():
    paragraph = input("Enter a multi-word paragraph (may include email/phone): ")
    password = input("Enter a candidate password: ")
    analyze_text(paragraph)
    audit_password(password)


if __name__ == "__main__":
    main()