#!/usr/bin/env python3
"""Convert between hex, RGB, and HSL color values. Stdlib only."""
import argparse, colorsys, sys

def parse_hex(s):
    s = s.strip().lstrip('#')
    if len(s) == 3:
        s = ''.join(c*2 for c in s)
    if len(s) != 6:
        raise ValueError("hex must be 3 or 6 characters")
    try:
        r, g, b = (int(s[i:i+2], 16) for i in (0,2,4))
    except ValueError:
        raise ValueError('hex contains non-hex characters')
    return r, g, b

def to_hex(r,g,b):
    return f"#{r:02x}{g:02x}{b:02x}"

def main():
    p = argparse.ArgumentParser(description="Convert hex <-> RGB <-> HSL")
    p.add_argument("value", nargs="?", help="hex like #1a2b3c or rgb like 26,43,60")
    p.add_argument("--rgb", help="RGB as R,G,B")
    args = p.parse_args()
    try:
        if args.rgb:
            parts = [int(x) for x in args.rgb.split(",")]
            if len(parts)!=3 or any(not 0<=x<=255 for x in parts):
                raise ValueError("RGB needs three 0-255 values")
            r,g,b = parts
        elif args.value:
            r,g,b = parse_hex(args.value)
        else:
            p.print_help(); return 2
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr); return 1
    h,l,s = colorsys.rgb_to_hls(r/255,g/255,b/255)
    print(f"hex: {to_hex(r,g,b)}")
    print(f"rgb: {r}, {g}, {b}")
    print(f"hsl: {round(h*360)}, {round(s*100)}%, {round(l*100)}%")
    return 0

if __name__ == "__main__":
    sys.exit(main())
