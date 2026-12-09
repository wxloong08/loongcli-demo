# mdtable

Parse, format and inspect GitHub-flavored Markdown tables.

```
python -m mdtable format examples/fruit.md
python -m mdtable stats examples/fruit.md
python -m mdtable format --json examples/fruit.md
python -m mdtable stats --json examples/fruit.md
python -m pytest
```

Both commands accept `--json` to print machine-readable output instead of the
text rendering.

This is a small demo project: the sessions in which [loongcli](https://github.com/wxloong08/loongcli) works on it are published as offline replays.
