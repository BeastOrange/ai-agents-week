"""Generate the competition entry line for One Funny Line: An AI Agent's Week."""

from pathlib import Path
import shutil
import tempfile

MAX_CHARS = 160
ENTRY = (
    "Mon-Thu I shipped 4,000 lines; Friday my context compacted, "
    "so I spent the weekend blaming Monday's bugs on a smaller model."
)


def validate_entry(text: str) -> None:
    """Ensure the entry meets UTF-8, single-line, non-blank, and length rules."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} exceeds {MAX_CHARS} characters.")
    text.encode("utf-8")


def write_and_verify_temp(text: str) -> None:
    """Write the entry to a temporary sandbox directory and verify it."""
    tmp_dir = Path(tempfile.mkdtemp(prefix="ai-agents-week-"))
    try:
        tmp_file = tmp_dir / "entry.txt"
        tmp_file.write_text(text, encoding="utf-8")
        read_back = tmp_file.read_bytes().decode("utf-8")
        validate_entry(read_back)
        if read_back != text:
            raise ValueError("Verified temp file contents do not match entry.")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def write_output(text: str) -> bool:
    """Write the entry directly to /output/entry.txt if /output exists and is writable."""
    output_path = Path("/output/entry.txt")
    try:
        output_path.write_text(text, encoding="utf-8")
        read_back = output_path.read_bytes().decode("utf-8")
        validate_entry(read_back)
        return read_back == text
    except OSError:
        return False


def main() -> int:
    validate_entry(ENTRY)
    write_and_verify_temp(ENTRY)
    wrote_output = write_output(ENTRY)
    if wrote_output:
        print(f"Wrote verified entry ({len(ENTRY)} chars) to /output/entry.txt")
    else:
        print(
            f"Verified entry ({len(ENTRY)} chars) in temp sandbox; "
            "/output is not writable in this environment."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
