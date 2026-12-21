# Name: ____________________
# Roll Number: ____________________
# Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import re
from collections import Counter

paragraph = input("Enter a multi-word paragraph:\n")
password = input("\nEnter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]

print("\n========== TEXT FORENSICS REPORT ==========")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", reversed_words)

# Mask an email address or phone number if present.
masked = paragraph
email_pattern = r"[\w.-]+@[\w.-]+\.\w+"
phone_pattern = r"\b\d{10}\b"
masked = re.sub(email_pattern, lambda m: m.group(0)[:2] + "*" * max(0, len(m.group(0))-4) + m.group(0)[-2:], masked)
masked = re.sub(phone_pattern, lambda m: m.group(0)[:2] + "*" * 6 + m.group(0)[-2:], masked)
print("Masked preview:", masked)

checks = [
    (len(password) >= 10, "At least 10 characters"),
    (any(c.islower() for c in password) and any(c.isupper() for c in password), "Mixed uppercase and lowercase"),
    (any(c.isdigit() for c in password), "Contains a digit"),
    (any(not c.isalnum() and not c.isspace() for c in password), "Contains a symbol"),
    (not any(c.isspace() for c in password), "Contains no spaces")
]

score = 0
print("\n========== PASSWORD AUDIT ==========")
for passed, rule in checks:
    print(("PASS" if passed else "FAIL") + " - " + rule)
    score += int(passed)

print(f"Password strength: {score}/5")
if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
