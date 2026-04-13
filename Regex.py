import re
import json

raw_data = """

Gig0/0 10.0.0.1 up Uplink to ISP
Gig0/1 192.168.10.1 up User Gateway
Gig0/3 unassigned down Not Used
"""

pattern = re.compile(
    r"^(?P<intf>\S+)\s+"
    r"(?P<ip>\S+)\s+"
    r"(?P<status>\S+)\s+"
    r"(?P<desc>.+)$",
    re.MULTILINE
)

rows = [match.groupdict() for match in pattern.finditer(raw_data)]

print(json.dumps(rows, indent=2))