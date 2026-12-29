
import csv
import statistics
from pathlib import Path
from collections import defaultdict

DATA_DIR = Path("data")
OUTPUT_DIR = Path("analysis")

OUTPUT_DIR.mkdir(exist_ok=True)


def analyze_file(filename):
    results = defaultdict(list)

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            key = (
                row["participant_id"],
                row["condition"]
            )
            results[key].append(row)

    summaries = []

    for (participant_id, condition), trials in results.items():

        outcomes = [trial["outcome"] for trial in trials]

        hits = outcomes.count("hit")
        misses = outcomes.count("miss")
        false_alarms = outcomes.count("false_alarm")
        correct_rejections = outcomes.count("correct_rejection")

        total_trials = len(trials)

        accuracy = (
            (hits + correct_rejections) / total_trials
            if total_trials else 0
        )

        target_trials = hits + misses
        non_target_trials = false_alarms + correct_rejections

        hit_rate = (
            hits / target_trials
            if target_trials else 0
        )

        false_alarm_rate = (
            false_alarms / non_target_trials
            if non_target_trials else 0
        )

        reaction_times = []

        for trial in trials:
            if trial["outcome"] == "hit" and trial["reaction_time"]:
                reaction_times.append(
                    float(trial["reaction_time"])
                )

        mean_reaction_time = (
            statistics.mean(reaction_times)
            if reaction_times else None
        )

        summaries.append({
            "participant_id": participant_id,
            "condition": condition,
            "total_trials": total_trials,
            "hits": hits,
            "misses": misses,
            "false_alarms": false_alarms,
            "correct_rejections": correct_rejections,
            "accuracy_percent": round(accuracy * 100, 2),
            "hit_rate_percent": round(hit_rate * 100, 2),
            "false_alarm_rate_percent": round(
                false_alarm_rate * 100, 2
            ),
            "mean_hit_reaction_time_seconds": (
                round(mean_reaction_time, 3)
                if mean_reaction_time is not None
                else ""
            )
        })

    return summaries


def main():
    files = list(DATA_DIR.glob("*_results.csv"))

    if not files:
        print("No participant result files found.")
        return

    all_summaries = []

    for filename in files:
        print(f"Analyzing: {filename.name}")
        all_summaries.extend(analyze_file(filename))

    output_file = OUTPUT_DIR / "condition_summary.csv"

    fieldnames = all_summaries[0].keys()

    with open(output_file, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )
        writer.writeheader()
        writer.writerows(all_summaries)

    print("\nAnalysis complete.")

    for summary in all_summaries:
        print(
            f"{summary['participant_id']} | "
            f"{summary['condition']} | "
            f"Accuracy: {summary['accuracy_percent']}% | "
            f"Hits: {summary['hits']} | "
            f"Misses: {summary['misses']}"
        )

    print(f"\nSummary saved to: {output_file}")


if __name__ == "__main__":
    main()
