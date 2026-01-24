# infer.py
import argparse
from src.soul_detector import get_soul_score

parser = argparse.ArgumentParser()
parser.add_argument("--code", type=str, required=True, help="Code snippet to score")
args = parser.parse_args()

score = get_soul_score(args.code)
print(f"Soul Score: {score}/100  →  {'HIGHLY HUMAN' if score > 70 else 'Suspected AI / Soulless'}")
