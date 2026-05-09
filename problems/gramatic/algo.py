# Using re.finditer for regex matching
import re
text_regex = "GATATATGCATATACTT"
pattern_regex = "ATAT"
matches_regex = [(match.start(), match.end()) for match in re.finditer(pattern_regex, text_regex)]
print(f"Matches using regex: {matches_regex}")
