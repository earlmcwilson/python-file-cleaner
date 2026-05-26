from pathlib import Path
from datetime import datetime, timedelta
import logging 

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_files(directory: Path):
    # checking if the file directory exists
    if not directory.exists():
        logging.error(f"Source directory does not exist: {directory}")
        return []
    
    files = [file for file in directory.rglob("*") if file.is_file()]
    return files

def get_modification_time(file: Path):
    # getting the unix timestamp of a file and making it readable using datetime
    timestamp = file.stat().st_mtime
    modification_time = datetime.fromtimestamp(timestamp)
    return modification_time

def delete_file(file: Path):
    try:
        logging.info(f"Deleting expired file: {file}")
        return file.unlink(missing_ok=True)
    except PermissionError:
        logging.error(f"Permission denied: {file}")
    except Exception as e:
        logging.error(f"Failed to delete {file}: {e}")

def clean_files(source: Path, days_to_keep: int):

    cutoff_time = datetime.now() - timedelta(days=days_to_keep)

    for file_path in get_files(source): 
        file_time = get_modification_time(file_path)
        
        if file_time < cutoff_time:
            delete_file(file_path)

if __name__ == "__main__":
    source = Path("example_folder")
    clean_files(source, days_to_keep=30)


