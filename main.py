
"""
Auditory Cognitive Threshold (ACT)
Version 0.1

Purpose:
Establish the initial Python environment
for an auditory attention experiment.
"""

import time
import random
import csv
from pathlib import Path

# Experiment configuration
EXPERIMENT_NAME = "Auditory Cognitive Threshold"
VERSION = "0.1"

# Participant identification
participant_id = input("Enter participant ID: ")

# Initial experiment parameters
difficulty_levels = [0, 1, 2, 3, 4]

print("=" * 40)
print(EXPERIMENT_NAME)
print(f"Version: {VERSION}")
print("=" * 40)

print(f"\nParticipant: {participant_id}")
print("Available difficulty levels:", difficulty_levels)

print("\nExperiment initialized successfully.")
