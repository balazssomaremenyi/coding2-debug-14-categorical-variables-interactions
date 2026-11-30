"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "003907fc642939c9f719f238110a7d4b"
GRADE_HASH = "602f3d8ca540e91fd6e3021b1deac2226d62eeba3572eda928646c0bb5c23471"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
