from tools import analyze_tickets
import json


result = analyze_tickets()

print(json.dumps(result, indent=4))