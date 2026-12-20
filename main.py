import os

LINE = "Mom, first text, to the 28-person family chat: 'Dear Kevin, I sold your bike for $40. Please do not tell Kevin.'"


def main() -> None:
    assert len(LINE) <= 120, f"line is {len(LINE)} characters, over the 120 limit"
    assert LINE == LINE.strip() and "\n" not in LINE, "entry must be a single clean line"
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
