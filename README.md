# PyWatchdog

PyWatchdog is a Python utility for monitoring files and calculating their hashes. It can be used to track changes, verify file integrity, and automate file management tasks.

## Features
- Calculate file hashes (SHA-256)
- Monitor file changes
- Easy to use and extend

## Requirements
- Python 3.6+

## Usage
1. Clone the repository:
   ```
   git clone https://github.com/ranjithxploit/PyWatchdog.git
   ```
2. Install dependencies (if any):
   ```
   pip install -r requirements.txt
   ```
3. Run the main script:
   ```
   python app.py
   ```

## Example
```python
from app import hash_calc

file_hash = hash_calc('path/to/your/file.txt')
print(f"SHA-256: {file_hash}")
```

## License
This project is licensed under the MIT License.
