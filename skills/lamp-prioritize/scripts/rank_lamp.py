"""Sort employer records using second-edition LAMP priorities."""

import argparse
import json
from pathlib import Path
import sys


SCORES = {
    "motivation": {0: 0, 1: 1, 2: 2, 3: 3},
    "posting": {1: 1, 2: 2, 3: 3},
    "advocacy": {"N": 0, "Y": 1},
}


def rank_employers(employers):
    if not isinstance(employers, list):
        raise ValueError("Expected a JSON array of employers.")

    scored = []
    for index, employer in enumerate(employers, 1):
        if not isinstance(employer, dict):
            raise ValueError(f"Row {index}: expected a JSON object.")
        company = employer.get("company")
        if not isinstance(company, str) or not company.strip():
            raise ValueError(f"Row {index}: company is required.")

        sort_key = []
        pending = []
        for field, values in SCORES.items():
            value = employer.get(field)
            if value is None:
                pending.append(field)
                sort_key.append(-1)
                continue
            if type(value) not in (int, str) or value not in values:
                raise ValueError(f"Row {index}: invalid {field} value {value!r}.")
            sort_key.append(values[value])
        scored.append((sort_key, pending, employer))

    scored.sort(key=lambda item: item[0], reverse=True)
    return [
        {"rank": rank, "pending_fields": pending, "employer": employer}
        for rank, (_, pending, employer) in enumerate(scored, 1)
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file. Defaults to stdin.")
    args = parser.parse_args()
    try:
        raw = Path(args.input).read_bytes() if args.input else sys.stdin.buffer.read()
        ranked = rank_employers(json.loads(raw))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(ranked, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
