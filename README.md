# hex-converter

Convert between hex, RGB, and HSL color values from the terminal. Stdlib-only Python, no dependencies.

## How to run

```bash
python3 hex_converter.py "#1a2b3c"
python3 hex_converter.py 1a2b3c
python3 hex_converter.py --rgb 26,43,60
```

## Example output

```
$ python3 hex_converter.py "#1a2b3c"
hex: #1a2b3c
rgb: 26, 43, 60
hsl: 210, 40%, 17%
```

Short 3-digit hex (`#abc`) is expanded automatically. Invalid input exits with code 1 and an error message.
