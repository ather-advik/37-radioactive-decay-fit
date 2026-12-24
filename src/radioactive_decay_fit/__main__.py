import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Estimate half-life from two positive count measurements under exponential decay.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
