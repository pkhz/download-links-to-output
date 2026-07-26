# download-links-to-output

A small Python script that downloads files from a list of URLs in `input.txt` and saves them to a `downloads/` folder.

## Requirements

- Python 3.8+
- Packages: 
    - `requests`
    -  `tqdm`

## Package Installation

```bash
pip install requests tqdm
```

## Usage

1. Put one URL per line in input.txt. (As example in input.txt)
2. If any URLs are relative paths, set BASE_URL in download.py.
3. Run:

```bash
python download.py
```

## Functions Summary
- Reads URLs from input.txt
- Creates downloads/ if it does not exist
- Downloads files in parallel using up to 16 threads
- Skips files that already exist in downloads/