import os

LINE = "Sorry I'm late: 47 minutes on a bike at No. 12, one screw left over. Kid calls me Dad now — I do the school run. You're 'the other one.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
