import sys

current_tag = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    try:
        tag, value = line.split("\t")
        value = int(value)
    except:
        continue

    if tag == current_tag:
        current_count += value
    else:
        if current_tag is not None:
            print(f"{current_tag}\t{current_count}")
        current_tag = tag
        current_count = value

if current_tag is not None:
    print(f"{current_tag}\t{current_count}")





