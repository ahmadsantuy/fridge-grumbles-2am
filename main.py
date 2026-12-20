import os

ENTRY = (
    "You have opened me four times since midnight, the soup is awake, "
    "the cheese is nervous, and nothing new is coming."
)


def main():
    assert len(ENTRY.encode("utf-8")) <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
