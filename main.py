import argparse

from example import hello

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Example script")
    parser.add_argument("--name", type=str, default="World", help="Name to greet")
    args = parser.parse_args()

    print(hello(args.name))
