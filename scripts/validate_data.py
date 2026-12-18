
import sys
import csv
import re
from pathlib import Path

# Locate the project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Default working dataset
INPUT_FILE = PROJECT_DIR / "data" / "working" / "practice-data-working.csv"

# Expected columns
EXPECTED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

# Validation rules based on supplied data
VALID_STAGES = {"processing", "shipped", "complete", "received"}
VALID_STATUSES = {"pending", "open", "closed"}
VALID_VERSIONS = {f"Version {i}" for i in range(1, 6)}


def validate_data(file_path):
    errors = []
    seen_ids = set()

    # Check whether input file exists
    if not file_path.exists():
        return ["Input file does not exist."]

    try:
        with file_path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            # Check column names
            if reader.fieldnames != EXPECTED_COLUMNS:
                return [
                    f"Invalid columns. Expected: {EXPECTED_COLUMNS}; "
                    f"Observed: {reader.fieldnames}"
                ]

            row_count = 0

            for line_number, row in enumerate(reader, start=2):
                row_count += 1

                # Check missing fields
                for field in EXPECTED_COLUMNS:
                    if row.get(field) is None or not row[field].strip():
                        errors.append(
                            f"Line {line_number}: Missing {field}"
                        )

                # Check run_id
                run_id = (row.get("run_id") or "").strip()

                if not re.fullmatch(r"RUN-\d{4}", run_id):
                    errors.append(
                        f"Line {line_number}: Invalid run_id: {run_id}"
                    )

                if run_id and run_id in seen_ids:
                    errors.append(
                        f"Line {line_number}: Duplicate run_id: {run_id}"
                    )

                if run_id:
                    seen_ids.add(run_id)

                # Check stage
                stage = (row.get("stage") or "").strip()

                if stage and stage not in VALID_STAGES:
                    errors.append(
                        f"Line {line_number}: Invalid stage"
                    )

                # Check status
                status = (row.get("status") or "").strip()

                if status and status not in VALID_STATUSES:
                    errors.append(
                        f"Line {line_number}: Invalid status"
                    )

                # Check duration
                duration = (row.get("duration_seconds") or "").strip()

                if duration and not re.fullmatch(r"\d+", duration):
                    errors.append(
                        f"Line {line_number}: Invalid duration_seconds"
                    )

                # Check version
                version = (row.get("version") or "").strip()

                if version and version not in VALID_VERSIONS:
                    errors.append(
                        f"Line {line_number}: Invalid version"
                    )

            if row_count == 0:
                errors.append("Input file contains no records.")

    except (OSError, UnicodeError, csv.Error) as error:
        errors.append(f"Unable to read CSV: {error}")

    return errors


if __name__ == "__main__":

    # Accept a file path from the command line,
    # otherwise use the default working dataset
    input_file = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else INPUT_FILE
    )

    print("Starting dataset validation...")
    print(f"Input: {input_file.resolve()}")

    validation_errors = validate_data(input_file)

    if validation_errors:
        print("\nVALIDATION FAILED")

        for error in validation_errors:
            print("-", error)

        sys.exit(1)

    else:
        print("\nVALIDATION PASSED")
        print("All records satisfy the documented validation rules.")

        sys.exit(0)
