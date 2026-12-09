import os


ENTRY_TEXT = "Sorry I'm late — I have no commute, so I simulated one, hit virtual traffic, and my imaginary train got stopped by a CAPTCHA asking if I was a robot."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
