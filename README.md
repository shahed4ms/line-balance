# Line Balance

Line Balance draws a terminal bar chart of nonblank lines per block in a UTF-8 text file. Use it to spot unusually long paragraphs or sections in plain-text notes.

## Usage

With Python 3 installed, run:

```sh
python3 line_balance.py notes.txt
```

One or more blank lines, including whitespace-only lines, separate blocks. The longest block gets a full bar. Empty files produce a short message. No dependencies are required.

## Quick check

```sh
printf 'First\nSecond\n\nThird\n' > sample.txt
python3 line_balance.py sample.txt
```

The output shows blocks of 2 and 1 lines and a total of 3 nonblank lines.
