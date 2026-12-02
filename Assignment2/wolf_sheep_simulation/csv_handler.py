import csv

def save_csv(history, filename):
    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.writer(file)

        for snapshot in history:
            alive_count = 0

            for sheep_position in snapshot["sheep_pos"]:
                if sheep_position is not None:
                    alive_count += 1

            writer.writerow([
                snapshot["round_no"],
                alive_count
            ])