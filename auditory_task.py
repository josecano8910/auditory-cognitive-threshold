
import random
import time

# Auditory stimulus settings
NUMBERS = list(range(1, 10))

def generate_sequence(length=10):
    """
    Generate a randomized sequence of auditory stimuli.
    """
    sequence = [
        random.choice(NUMBERS)
        for _ in range(length)
    ]

    return sequence


def display_sequence(sequence):
    """
    Temporarily display stimuli for initial testing.
    Audio presentation will be added next.
    """
    print("\nBeginning stimulus presentation...\n")

    for number in sequence:
        print(f"Stimulus: {number}")
        time.sleep(1)

    print("\nStimulus presentation complete.")


if __name__ == "__main__":

    test_sequence = generate_sequence(10)

    print("Generated sequence:", test_sequence)

    display_sequence(test_sequence)
