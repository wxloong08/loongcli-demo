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

## Replays

Each one is a real, unedited loongcli session (model deepseek-flash, `--auto-permissions`), exported with `loongcli export-replay`. The note at the top of each page gives the recording conditions and anything the reader should know.

1. [Plan Mode — add `--json` output](https://wxloong08.github.io/loongcli-demo/replays/plan/): read-only research, a plan with acceptance criteria per step, approval in the terminal, then step-by-step execution. The planning guard blocks two attempts to run pytest.
2. [Context compaction — extract the display-width module, then add `--max-width`](https://wxloong08.github.io/loongcli-demo/replays/refactor/): one compaction in the middle of the task, and the agent finishes the work from the summary. The compaction threshold was lowered to 32K tokens for this demo (the default is about 1M).
3. [Fix a failing test — escaped pipes split into two cells](https://wxloong08.github.io/loongcli-demo/replays/fix/): reproduce, read, fix, run all tests. The note points out one check the agent reported without verifying it against the output.

The commit history follows the sessions: one commit per task, in the order they were recorded (fix → plan → refactor).
