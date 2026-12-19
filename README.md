# Last Cookie Excuse

A minimal Python entry that outputs a single-line excuse for eating the last cookie.

## Usage

```bash
python3 main.py
```

By default, the program creates `/output` if needed, writes the excuse followed by a newline to `/output/entry.txt`, and prints the same line to stdout.

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` to a different directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/last-cookie-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
