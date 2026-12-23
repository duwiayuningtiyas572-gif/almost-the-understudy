import os

ENTRY = "Almost: Rudolph's understudy since 1964, still wearing a name tag Santa wrote in pencil, never inked."


def main():
    # Treat an empty or whitespace-only override as unset.
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    output_dir = configured if configured else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
