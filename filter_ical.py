import sys, urllib.request
url = sys.argv[1]
raw = urllib.request.urlopen(url, timeout=10).read().decode("utf-8")
print("| Start UTC | Summary |\n| --- | --- |")
start = ""
for line in raw.splitlines():
    if line.startswith("DTSTART:") and line.endswith("Z"):
        start = line.split(":", 1)[1]
    elif line.startswith("SUMMARY:") and start:
        print(f"| {start} | {line.split(':', 1)[1]} |"); start = ""