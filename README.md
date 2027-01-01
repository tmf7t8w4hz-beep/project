# Word Counter

A small, open-source Python command-line tool that counts words in text files.

## Install

```bash
python -m pip install .
```

## Usage

```bash
wordcount example.txt
wordcount example.txt --lines --characters
wordcount example.txt --json
```

You can also read from standard input:

```bash
cat example.txt | wordcount
```

## Development

```bash
python -m pip install -e .
python -m unittest discover -s tests
```

## License

MIT
