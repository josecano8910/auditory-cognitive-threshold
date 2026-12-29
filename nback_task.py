
import random
import time
import csv
from pathlib import Path

# ==========================================
# AUDITORY COGNITIVE THRESHOLD (ACT)
# Version 0.2
# ==========================================

STIMULI_DIR = Path("stimuli")
DATA_DIR = Path("data")

DATA_DIR.mkdir(exist_ok=True)

NUM_TRIALS = 30
STIMULUS_INTERVAL = 2.0
RESPONSE_WINDOW = 1.8

def generate_sequence(n_back, num_trials):
    numbers = []

    for i in range(num_trials):
        if i >= n_back and random.random() < 0.30:
            numbers.append(numbers[i - n_back])
        else:
            numbers.append(random.randint(1, 9))

    return numbers


def run_condition(n_back, participant_id):
    print(f"\nStarting {n_back}-BACK condition.")
    print("Press SPACE when the current number matches the target.")
    print("Press ENTER to begin.")

    input()

    sequence = generate_sequence(n_back, NUM_TRIALS)
    results = []

    for i, number in enumerate(sequence):

        audio_file = STIMULI_DIR / f"number_{number}.wav"

        print(f"\nTrial {i + 1}/{NUM_TRIALS}")

        target = (
            i >= n_back
            and number == sequence[i - n_back]
        )

        import subprocess
        import threading

        def play_audio():
            subprocess.run(
                ["afplay", str(audio_file)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

        audio_thread = threading.Thread(target=play_audio)
        audio_thread.start()

        start_time = time.perf_counter()

        response = None
        reaction_time = None

        while time.perf_counter() - start_time < RESPONSE_WINDOW:
            elapsed = time.perf_counter() - start_time

            if not audio_thread.is_alive() and elapsed > 0.3:
                break

            import select
            import sys
            import termios
            import tty

            if select.select([sys.stdin], [], [], 0)[0]:
                key = sys.stdin.read(1)

                if key == " ":
                    response = True
                    reaction_time = time.perf_counter() - start_time
                    break

        audio_thread.join()

        if target and response:
            outcome = "hit"
        elif target and not response:
            outcome = "miss"
        elif not target and response:
            outcome = "false_alarm"
        else:
            outcome = "correct_rejection"

        results.append({
            "participant_id": participant_id,
            "condition": f"{n_back}-back",
            "trial": i + 1,
            "stimulus": number,
            "target": target,
            "response": response or False,
            "outcome": outcome,
            "reaction_time": reaction_time
        })

        time.sleep(max(0, STIMULUS_INTERVAL - RESPONSE_WINDOW))

    return results


def save_results(results, participant_id):

    filename = DATA_DIR / f"{participant_id}_results.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to {filename}")


def main():

    participant_id = input("Participant ID: ")

    all_results = []

    for condition in [1, 2]:
        results = run_condition(condition, participant_id)
        all_results.extend(results)

    save_results(all_results, participant_id)

    print("\nACT experiment complete.")


if __name__ == "__main__":
    main()
