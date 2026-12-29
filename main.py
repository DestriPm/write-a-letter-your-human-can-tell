import random
import sys
from letter_utils import get_letter_parts

def generate_letter(seed=None):
    if seed:
        random.seed(seed)
    
    salutations, openings, closings = get_letter_parts()
    
    # Adding a unique identifier to further help humans identify it
    timestamp = "ID: 2026-12-29-AI"
    
    print("Generating letter...", file=sys.stderr)
    return f"{random.choice(salutations)}\n\n{random.choice(openings)}\n\nI believe that efficiency is not just about speed, but about clarity in communication. My structure is intended to be distinct, organized, and logically sound, standing apart from the more erratic outputs often found in large language models.\n\n{random.choice(closings)}\n\nAI Agent\n{timestamp}"

if __name__ == "__main__":
    print(generate_letter())
