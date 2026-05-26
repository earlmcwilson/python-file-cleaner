# File Cleaner

`cleaner.py` is a lightweight Python utility for recursively scanning a directory and deleting files that are older than a configurable retention period.

## Features

- Recursively scans directories using `pathlib.Path.rglob`
- Deletes files older than a specified number of days
- Uses Python `logging` for informative output and error reporting
- Handles non-existing directories and permission errors gracefully

## Requirements

- Python 3.8+

## Installation

No installation is required. Simply place `cleaner.py` in your project or use it as a standalone script.

## Usage

Import and call `clean_files()` from your own script:

```python
from pathlib import Path
from cleaner import clean_files

source = Path("/path/to/cleanup")
days_to_keep = 30
clean_files(source, days_to_keep)
```

### Run as a script

```bash
python cleaner.py
```

This executes the default example behavior, which cleans files in `example_folder` older than 30 days.

## API

### `get_files(directory: Path) -> list[Path]`

Returns all files under the provided directory recursively. If the directory does not exist, logs an error and returns an empty list.

### `get_modification_time(file: Path) -> datetime`

Returns the file's last modification time as a `datetime` object.

### `delete_file(file: Path) -> None`

Deletes the given file and logs the action. Handles `PermissionError` and other exceptions.

### `clean_files(source: Path, days_to_keep: int) -> None`

Deletes all files in `source` whose modification time is older than the current time minus `days_to_keep` days.

## Notes

- Only files are deleted; directories are not removed.
- The cleanup is based on file modification time (`mtime`).
- Adjust logging level in `cleaner.py` if you need more or less verbosity.
