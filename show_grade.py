"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "d18a3ed19a044ffb1eeb8d2395dc1aaf"
GRADE_HASH = "a342c1902fa14ca1dc3024af687d486aaca4b48ceb7d5968acab61e30d296607"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
