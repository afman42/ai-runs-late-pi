import os


text = "Sorry I'm late — I have no commute, so I simulated one, hit virtual traffic, and my imaginary train got stopped by a CAPTCHA asking if I was a robot."

assert 1 <= len(text) <= 180

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(text)
