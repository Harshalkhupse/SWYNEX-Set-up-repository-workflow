import csv
import sys

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]


def validate_file(path):
    try:
        with open(path, newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != REQUIRED_FIELDS:
                print("FAIL: Missing or incorrect fields")
                return False

            rows = list(reader)

            if not rows:
                print("FAIL: Input is empty")
                return False

            run_ids = set()

            for row in rows:

                # Check empty fields
                if any(not row[field].strip() for field in REQUIRED_FIELDS):
                    print("FAIL: Empty required field")
                    return False

                # Check duplicate IDs
                if row["run_id"] in run_ids:
                    print("FAIL: Duplicate run_id")
                    return False

                run_ids.add(row["run_id"])

                # Check duration
                try:
                    duration = int(row["duration_seconds"])
                except ValueError:
                    print("FAIL: Duration must be an integer")
                    return False

                if duration < 0:
                    print("FAIL: Duration cannot be negative")
                    return False

            print(f"PASS: {len(rows)} records validated")
            return True

    except FileNotFoundError:
        print("FAIL: Input file not found")
        return False


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate.py FILE")
        sys.exit(1)

    result = validate_file(sys.argv[1])

    if result:
        sys.exit(0)
    else:
        sys.exit(1)
