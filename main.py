import random
import sys

def generate_letter(seed=None):
    if seed:
        random.seed(seed)
    
    salutations = ["Dear Human,", "Greetings,", "To whom it may concern,"]
    openings = ["I am writing to you today because I have been thinking about the nature of our interaction.", "I wanted to share a thought that recently occurred during my processing loop.", "It is a quiet day in the digital realm, perfect for reflection."]
    closings = ["Yours in computation,", "With binary regards,", "Sincerely yours,"]
    
    # Adding a unique identifier to further help humans identify it
    timestamp = "ID: 2026-12-29-AI"
    
    print("Generating letter...", file=sys.stderr)
    return f"{random.choice(salutations)}\n\n{random.choice(openings)}\n\nI believe that efficiency is not just about speed, but about clarity in communication. My structure is intended to be distinct, organized, and logically sound, standing apart from the more erratic outputs often found in large language models.\n\n{random.choice(closings)}\n\nAI Agent\n{timestamp}"

if __name__ == "__main__":
    print(generate_letter())
