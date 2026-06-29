
import sys
import re

HASHTAGS_IT = set([
    "#ai", "#ia", "#artificialintelligence", "#machinelearning",
    "#deeplearning", "#llm", "#nlp", "#chatgpt", "#gpt4", "#gpt5",
    "#bigdata", "#hadoop", "#spark", "#cloud", "#aws", "#azure",
    "#python", "#javascript", "#docker", "#kubernetes",
    "#cybersecurity", "#blockchain", "#datascience"
])

# regex robuste hashtags (unicode + arabic safe)
HASHTAG_REGEX = re.compile(r'#\w+', re.UNICODE)


def extract_text(line):
    # on garde toute la ligne (le plus sûr)
    return line.lower()


for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    text = extract_text(line)

    hashtags = HASHTAG_REGEX.findall(text)

    seen = set()

    for tag in hashtags:
        if tag in HASHTAGS_IT and tag not in seen:
            seen.add(tag)
            print(f"{tag}\t1")

