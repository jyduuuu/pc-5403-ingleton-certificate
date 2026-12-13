# Discovery trajectory

`discovery.jsonl` is a selected export of 33 Codex tool calls with paired output excerpts, in time order with original UTC timestamps. Pairs 1–6 cover the baseline and sources, 7–18 the model and search, 19–28 coefficient recovery and exact verification, and 29–33 the comparison and compression. Each pair has a locally assigned index. Calls that launched a job can have empty initial output. Later calls collect the corresponding result. Original directory names in commands are relative to the research workspace. Use the package README for runnable paths.

The export omits unrelated tasks, messages, private metadata, repeated status reads, long excerpts from third-party materials, machine identifiers and private paths. Some compound calls retain only the relevant command and output portions. The retained code shows intermediate errors as they occurred. The checked files are in the package root and submission directory.
