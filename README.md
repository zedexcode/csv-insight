# csv-insight

A tiny, dependency-free CLI that profiles a CSV file: row/column counts,
missing values, numeric ranges, means, and the most common values per column.
Built to learn data profiling without heavy libraries.

## Usage
```bash
python3 csv_insight.py data.csv
python3 csv_insight.py data.csv --top 3
```

## Example
```
$ python3 csv_insight.py sample.csv
Rows: 4  Columns: 3
- name: text, missing 0, unique 4, top: Ali (1)
- age: numeric, missing 0, min 21, max 30, mean 25.50
```

## Tests
```bash
python3 -m unittest discover -s tests
```
MIT licensed.
