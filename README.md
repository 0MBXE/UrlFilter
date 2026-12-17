# UrlFilter

A Python tool that checks URLs, follows HTTP redirects, and filters results based on HTTP status codes or page content.

## Requirements

- Python 3
- Dependencies listed in `requirements.txt`

## Installation

```bash
git clone <repository-url>
cd <repository-name>
pip install -r requirements.txt
```

## Usage

```bash
python3 redirect.py -l urls.txt
```

### Arguments

| Argument | Description |
|---|---|
| `-l`, `--list` | File containing URLs |
| `-o`, `--output` | Output file (default: `result.txt`) |
| `-sc`, `--status_code` | Skip specified HTTP status codes |
| `-d`, `--delay` | Delay between requests |
| `-time_out` | Request timeout (default: 10 seconds) |
| `-RT`, `--remove_text` | Skip pages containing specified text |

### Examples

```bash
python3 redirect.py -l urls.txt -o results.txt
```

```bash
python3 redirect.py -l urls.txt -sc 403,404
```

```bash
python3 redirect.py -l urls.txt -d 1 -time_out 15
```

```bash
python3 redirect.py -l urls.txt -RT "Page not found"
```

## Output

- `result.txt`: URLs that did not redirect.
- Redirected URLs: displayed in the terminal.

## Notes

- The tool follows HTTP redirects automatically.
- Only test URLs you own or have permission to assess.