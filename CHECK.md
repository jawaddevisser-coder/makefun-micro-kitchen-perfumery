# Check

Gate: `/output/entry.txt` UTF-8 text, 1–800 characters. Entry text is 791 characters.

Local grader-style test (read-only repo copy, run as `nobody`, cwd `/`, `python3 -P -s`):

- Run 1: exit 0, `/output/entry.txt` written, 791 chars.
- Run 2: exit 0, output byte-identical to run 1 (sha256 match).
- Arithmetic: 0.6+0.6+0.6+0.9+0.6+0.9+0.9+0.3+0.6 = 6.0 g oils; +24.0 g alcohol = 30.0 g.
- All nine public notes present in correct layers; text ends with the patch-test safety note, nothing after it.

`main.py` is stdlib-only and writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, else `/output/entry.txt`, else beside the script, swallowing `OSError` per target.
