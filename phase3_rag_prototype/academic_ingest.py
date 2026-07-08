import argparse
import json
import sys

try:
    from academic_rank import ACCEPTED_PATH, PENDING_PATH, candidate_key, read_jsonl, utc_now, write_jsonl
except ImportError:
    from .academic_rank import ACCEPTED_PATH, PENDING_PATH, candidate_key, read_jsonl, utc_now, write_jsonl


def load_pending():
    return read_jsonl(PENDING_PATH)


def load_accepted():
    return read_jsonl(ACCEPTED_PATH)


def save_pending(rows):
    write_jsonl(PENDING_PATH, rows)


def save_accepted(rows):
    write_jsonl(ACCEPTED_PATH, rows)


def accept_candidate(candidate_id):
    pending = load_pending()
    accepted = load_accepted()
    accepted_keys = {candidate_key(row) for row in accepted}
    chosen = None
    remaining = []
    for item in pending:
        if item.get("id") == candidate_id:
            chosen = item
        else:
            remaining.append(item)
    if not chosen:
        raise ValueError(f"Pending candidate not found: {candidate_id}")
    if candidate_key(chosen) not in accepted_keys:
        chosen = {**chosen, "accepted_at": utc_now()}
        accepted.append(chosen)
    save_pending(remaining)
    save_accepted(accepted)
    return chosen


def reject_candidate(candidate_id):
    pending = load_pending()
    remaining = [item for item in pending if item.get("id") != candidate_id]
    if len(remaining) == len(pending):
        raise ValueError(f"Pending candidate not found: {candidate_id}")
    save_pending(remaining)
    return candidate_id


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Accept or reject pending academic RAG candidates.")
    parser.add_argument("--accept", help="Accept a pending candidate id")
    parser.add_argument("--reject", help="Reject a pending candidate id")
    args = parser.parse_args()

    if args.accept:
        result = accept_candidate(args.accept)
    elif args.reject:
        result = {"rejected": reject_candidate(args.reject)}
    else:
        result = {"pending": load_pending(), "accepted": load_accepted()}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
