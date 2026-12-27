# Draft: notes for Pengtao (M7)

Draft written 2026-12-12 while M4 waits on #77 and M6 waits for an A100. The final version goes to
`handoff/<name>/NOTES_FOR_PENGTAO.md`, beside the folder `scripts/build_handoff.py` builds from the final export.
Fill in the bracketed numbers then.

## What is in the folder
- `README.md`: the task statement for the post-training agent (`aibuildai-inc/aibuildai-llm-posttrain-agent`).
- `data/train.jsonl`: [N] train tasks (instruction, matter folder, gold memo, all-pass rubric, Qwen 27B pass rate).
- `grade/`: the frozen grader (`evaluate.py`, our judge code, the dev split of [N] tasks with rubrics, no gold memos).
- Kept back by us: the test split of [N >= 30] tasks, for a final check nobody trains on. LAB stays fully held out.

## Evidence so far
- Soundness and LAB likeness: EVALUATION.md levels 1 to 3 on the generator version used ([v5]): [numbers].
- LAB "before" score for Qwen 27B (30 frozen LAB tasks, same harness and judge): all-pass 10%, items 86.1%.
- Usefulness pilot (M6, QLoRA on Qwen 27B, arm B, 63 v1 train tasks): on our dev tasks all-pass 0 of 9 to 4 of 9,
  items 73.8% to 94.3% (memo format partly explains the base score). On LAB: [result of M6 (b)+(c)].

## Know before you train
- Each criterion has a `kind`: `issue`, `fact`, `format` or `negative`. The `fact` ones (301 of 3,049) ask for one plain deal fact, such as the price. A good
  memo usually states it but could leave it out: 90% passed, and before the last cleanup 23 of 804 attempts failed on facts alone. Leave them out of the
  all-pass rule for a reward about legal judgment only.

## Questions only Pengtao can answer
1. Which machine runs the post-training agent (Nautilus `ecepxie` A100s, another cluster, a cloud box)? It decides
   whether the folder needs container or path changes.
2. Base model: the lab said Qwen 27B (2026-12-07). Same checkpoint as NRP's `qwen3-small` (Qwen3.8-27B-FP8), or the
   bf16 weights? Full fine-tune or LoRA?
3. How many tasks does he want before the first real run: is [N] enough, or should batches continue (each batch of
   8 seeds gives about 20 tasks in about one night)?
4. Difficulty band: train on every sound task, or only a band of Qwen pass rates (`--min-pass/--max-pass`)?
5. Context length: a v5 task is about 67k tokens in the median and 91k at most, memo included; 92k fits one A100 with
   offload, and over half the tasks are longer than 64k. Can his setup train at that length without cutting documents?
