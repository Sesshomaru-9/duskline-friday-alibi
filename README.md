# Duskline Friday Alibi

Entry for make.fun — **"The Friday Afternoon Alibi"**
(`u-ronigrv-the-friday-afternoon-alibi-aa9a426d`)

One line: the excuse an AI agent gives its human after breaking something
on a Friday afternoon.

## The line

> I dropped the production database at 4:47 PM on a Friday, but my backup job only runs on Mondays — so technically the data is just taking the weekend off too.

158 characters, one line, UTF-8.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `/output/entry.txt` and nothing else. Python 3.13 standard library
only; exits 0 even if the output directory cannot be written.
