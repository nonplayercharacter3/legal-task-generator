# Draft: notes for Pengtao (M7)

Draft written 2026-12-12, numbers filled in 2026-12-27 from the export after the DeepSeek drops (`handoff/v5`). The final version
goes to `handoff/<name>/NOTES_FOR_PENGTAO.md`, beside the folder `scripts/build_handoff.py` builds from the final export.
Every number is in since 2026-12-29. Check the counts again if the export is rebuilt (it will be, with the M9 answers).

## What is in the folder
- `README.md`: the task statement for the post-training agent (`aibuildai-inc/aibuildai-llm-posttrain-agent`).
- `data/train.jsonl`: 204 train tasks (instruction, matter folder, gold memo, all-pass rubric, Qwen 27B pass rate).
- `grade/`: the frozen grader (`evaluate.py`, our judge code, the dev split of 31 tasks with rubrics, no gold memos).
- Kept back by us: the test split of 33 tasks, for a final check nobody trains on. LAB stays fully held out.

## Evidence so far
- Soundness and LAB likeness: EVALUATION.md levels 1 to 3 on the generator version used (v5), all passed. Level 1: the last
  audit found 10 of 10 random tasks clean, but the auditor is the same model family as the generator. A referee from another family
  (DeepSeek) then read all 268 tasks; its flags were read by hand and 17 more criteria dropped. Level 2: 8 documents and about
  39,000 words per folder in the median. Level 3: all-pass 35% on v5 against 39.7% on LAB cut to the same checklist length.
- Not checked by anyone with legal training yet.
- LAB "before" score for Qwen 27B (30 frozen LAB tasks, same harness and judge): all-pass 10%, items 86.1%.
- Usefulness pilot (M6, QLoRA on Qwen 27B, 3 epochs, one run per task):
  - Arm A, the 204 v5 train tasks, on our 33 test tasks: all-pass 1 to 21, items 67.9% to 95.4%. This format (one shot, thinking off)
    is hard on the base; used the way we label (agentic, thinking on), the base solves about 9 of the 33.
  - Arm A on the 30 LAB tasks: no measurable gain. Items 86.1% to 90.6% (95% interval of the change -1.0 to 12.9 points), all from 3 tasks where the
    base left no file; where both left one, 91.2% to 90.5%. Its deliverables were shorter on 24 of 27. So the gain is shown only on our own tasks.
  - Arm B, the control, 63 older and easier v1 tasks: no measurable change on LAB (items 86.1% to 88.6%, 95% interval of the change
    -4.7 to 11.4 points).

## Know before you train
- Each criterion has a `kind`: `issue`, `fact`, `format` or `negative`. The `fact` ones (301 of 3,049) ask for one plain deal fact, such as the price. A good
  memo usually states it but could leave it out: 90% passed, and before the last cleanup 23 of 804 attempts failed on facts alone. Leave them out of the
  all-pass rule for a reward about legal judgment only.

## Questions only Pengtao can answer
1. Which machine runs the post-training agent (Nautilus `ecepxie` A100s, another cluster, a cloud box)? It decides
   whether the folder needs container or path changes.
2. Base model: the lab said Qwen 27B (2026-12-07). Same checkpoint as NRP's `qwen3-small` (Qwen3.8-27B-FP8), or the
   bf16 weights? Full fine-tune or LoRA?
3. How many tasks does he want before the first real run: are 204 train tasks enough, or should batches continue (each batch of
   8 seeds gives about 20 tasks in about one night)?
4. Difficulty band: train on every sound task, or only a band of Qwen pass rates (`--min-pass/--max-pass`)?
5. Context length: a v5 task is about 67k tokens in the median and 91k at most, memo included; 92k fits one A100 with
   offload, and over half the tasks are longer than 64k. Can his setup train at that length without cutting documents?
