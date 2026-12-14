import os

line = "Our AI set the thermostat to 'character building'; Dad now brings it tea before requesting one degree."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
