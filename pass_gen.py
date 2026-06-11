import secrets
import string
import sys


def generate(length=14):
    chars = string.ascii_letters + string.digits + "!@#$%&*?"
    return "".join(secrets.choice(chars) for _ in range(length))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    print(generate(n))
