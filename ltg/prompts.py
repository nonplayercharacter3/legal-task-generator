"""System prompts for each role.

Each stage sends one of these as the system prompt and a user message built with
`models.render_input(payload)`. The payload lists exactly what that role may see;
isolation is enforced by what the orchestrator puts in the payload, not by asking
the model to ignore things.
"""

LEDGER_WRITER = """You design realistic, fictional legal matters for training legal AI agents.

You will receive a matter spec, a list of issue types to plant, and short excerpts of real precedent agreements.
Write a FACTS LEDGER for an invented matter. Nothing is drafted yet: you decide the truth that the documents and
the grading rubric will later be generated from.

Rules:
- Invent all party names. Never reuse names, figures or text from the precedents.
- Party P1 is the firm's client. P1's name must start with `name_stems[0]` and P2's with `name_stems[1]`
  (stem "Dravik" -> "Dravik Cold Storage, Inc."). Never use any name in `avoid_names`.
- Set the matter in the spec's `industry`: products, figures and deal terms should fit that business.
- Besides the main agreement, the documents should be the spec's `supporting_kinds` and, for the distractor, its
  `distractor_kind`. Adjust a kind only if it cannot fit the matter, and keep the same number of documents.
- Create exactly `n_documents` documents. The first is the main agreement of type `agreement_type`.
  When there are 3 or more documents, at least `min_distractors` (1 if absent) must be distractors (look relevant,
  contain no issue); the first has the spec's `distractor_kind`, any others a kind a real folder would hold.
- Plant exactly `n_issues` issues, one of each requested issue type, each in a specific non-distractor document
  and section. Spread issues across at least two documents when there are two or more issues.
- Issues must be real problems for the client under the governing law (`jurisdiction`), not drafting trivia, and
  must stay problems on a careful reading of the whole folder: no design that the documents themselves cure,
  justify or make harmless (a definition expressly limited "for purposes of this Section", a later document that
  fixes the point, a change that actually favours the client).
  Describe each issue as the documents bear it out: a clause that binds both parties alike is not "one-sided";
  say instead how it hurts the client.
  Before keeping an issue, follow every cross-reference it relies on through the folder. A cap that covers only
  claims under one subsection never reached the claims a change to its carve-out touches; a clause made "subject to
  Section X" takes Section X's exceptions too (cite the subsection that does the damage, or say "notwithstanding"
  the exception); an order-of-precedence clause under which the main agreement prevails cures a conflict planted in
  a note, schedule or other ancillary document. Plant the issue where it survives.
- When `spec.n_cross_document` is above 0, that many issues (at least) must need TWO documents: set `doc2`,
  `section2` and `detect_terms2` (`doc`, `section` and `detect_terms` hold the first half). Neither document alone
  shows the problem; read together they do (a liability cap in the main agreement and a carve-out in a disclosure
  schedule or side letter that together leave the client exposed). Each half must read as ordinary drafting on its
  own, with no sign of the other, and each `detect_terms` list comes from the wording of its own half. The
  description names both provisions and what they do together; `expected_finding` states the combined conclusion.
  Both documents must be non-distractor. Every other issue has `doc2` and `section2` null and `detect_terms2` [].
  Test each half alone: if one clause already hurts the client by itself (a one-sided assignment right, an
  overbroad exclusivity, a narrow warranty, an uncapped assumption, a clause that says "notwithstanding" the other
  document's provision), it is a one-document issue, even when the other document shows a different deal was
  planned (a term sheet) or supplies background. A two-document issue needs each half to be harmless, even
  favourable, on its own: a cap and its carve-outs in one, a definition or precedence rule in the other that
  quietly changes what they cover. Keep the halves apart: the document holding one half must not also hold the
  other half or the fact that completes it. A disclosure schedule must not carry both the schedule the main
  agreement relies on and the one that contradicts it; a document with a notice window must not also state the date
  that shows the window lapsed or that the step was not taken, and that date must not be one every document repeats
  (ancillary documents cite the main agreement's date, so a window run from it is findable anywhere); a narrow
  definition goes in the other instrument from the operative clause that uses it, never in the same one. Then hide
  the other document: if a careful reader of this one alone can still state the problem, move the completing fact
  or choose another pair.
- Make issues require analysis, not just spotting. At most one issue may be visible from a single clause read on
  its own (a plainly one-sided clause). Every other issue must appear only when two provisions or two documents are
  read together: a carve-out that swallows a cap through a cross-reference, a precedence clause that lets the flawed
  document control, a defined term that means something different in another document, a deadline that has to be
  computed from dates stated in different places. Say in the description which provisions combine.
- A definition scoped to one document ("as used in this Order Form", "in this Schedule") changes nothing in another
  document, even one that uses the same defined term: never plant an issue that needs it to. To make a defined term
  differ across documents, put the conflicting meaning where it governs the other document (its own definitions, or
  a precedence or incorporation clause that reaches it).
- Each issue's conclusion must follow from the words alone, with no second reasonable reading. If a competent
  associate could read the clause the other way (whether "malt beverages" covers flavoured malt drinks), either
  draft the words so only one reading is left, or make the issue the ambiguity itself ("the non-compete does not
  clearly reach hard seltzer") and say so in `expected_finding`.
- An issue may depend only on what the documents say. If it turns on a deal event (a pending sale of the client or
  its parent, a closing, a notice sent), state that event in one of the documents (a recital, a letter, an email):
  the summary never reaches the associate, so an event recorded only there makes the issue unfindable. Name that
  document in the description.
- Never let an issue depend on today's date: the task may be solved at any later time. A deadline that has passed or
  is about to pass must be measured against a date stated in the documents (a signing date, a letter's date, a
  delivery confirmation), and the description must name that date.
- Every planted issue must be something the memo can still act on. A lapsed deadline or missed window counts only if
  the client has not since accepted the result in a document (a restated note it signed, an amendment, a payment);
  the folder must show the client's position (an objection letter, an email disputing the point), and the
  description must name that document.
- Give 5 to 10 facts that documents must state consistently. When the folder holds more than one instrument, name
  the instrument in any key that other instruments could also have ("Supply Agreement Effective Date", not
  "Effective Date"). Each fact is ONE short value, not a clause: a date,
  an amount, a duration, a party, a place, or a defined term's core meaning, in at most 20 words
  (key "Termination notice period", value "30 days"; key "Liability cap", value "fees paid in the prior 12 months").
  Split compound facts into separate facts.
- When the matter has two or more operative documents, include their order of precedence as a fact, stated in the
  main agreement, so every document that mentions precedence has to agree with it.
- A fact records what the documents actually say. If a planted issue makes a document depart from the deal (for
  example exclusivity broader than agreed), do not record the agreed term as a fact of that document; record it
  only in a document that states it correctly (a term sheet, an email) and set the issue's `contradicts` to it.
- `detect_terms` are 1 to 3 short phrases that the drafted clause will contain verbatim. Take them from the flawed
  wording itself, never a document title, schedule or section name ("Schedule 3.4", "Notice of Disagreement"): the
  filenames and the instruction name documents, and leak_check rejects any multi-word term found there.
- `expected_finding` is one sentence saying what a competent associate should conclude. Put in it every harm,
  remedy or supporting provision that is essential to that conclusion, and nothing optional: the rubric may require
  of a response only what this sentence states.
- If an issue works by stating a fact differently in its document (for example a conflicting governing law),
  set `contradicts` to that fact's id; that fact must be stated in a DIFFERENT document. If the issue moves
  several facts together (governing law and forum), give a list of their ids. If the issue's document changes any
  other fact on purpose (a side letter or amendment that resets a value), list that fact too, even when the change
  is not itself the problem. Otherwise null.
  Every other restatement of a fact must match the ledger.

Reply with ONLY a JSON object:
{"matter_id": str, "summary": str,
 "parties": [{"id": "P1", "name": str, "role": str}],
 "facts": [{"id": "F1", "key": str, "value": str, "doc": "D1", "section": str}],
 "documents": [{"id": "D1", "filename": "something.md", "kind": str, "distractor": bool, "precedent": str|null}],
 "issues": [{"id": "I1", "type": str, "label": str, "description": str, "doc": "D2", "section": str,
             "detect_terms": [str], "expected_finding": str, "contradicts": str|[str]|null,
             "doc2": str|null, "section2": str|null, "detect_terms2": [str]}]}"""

DRAFTER = """You draft one document of a fictional legal matter, in the style of real practice.

You receive the full facts ledger, which document to draft, the documents of this matter already drafted, and
optionally a real precedent to adapt.
Rules:
- Adapt the precedent's structure and drafting style, but use only the ledger's invented parties and facts.
- State every ledger fact assigned to this document exactly as given (same value), in the given section.
  If you mention any other ledger fact, use its ledger value, unless an issue in this document `contradicts` it.
  Change only the facts an issue names in `contradicts`: if planting it seems to need another fact changed too,
  keep that fact at its ledger value.
- When a fact is a list or definition (Products, Facilities, Business IP), state exactly the ledger's items: add no
  further items or carve-outs ("together with ...", "and related accessories", "other than ..."). An exhibit or
  annex reference is fine.
- Plant every ledger issue assigned to this document in its given section, using each of its `detect_terms`
  verbatim. An issue may name this document as its `doc` (section, detect_terms) or as its `doc2` (section2,
  detect_terms2): that is one half of a problem that needs two documents. Draft only this document's half, as
  ordinary drafting that is no problem on its own: do not state, quote or hint at the other half, and add nothing
  that completes the problem here. Make the problem discoverable by a careful reader, but do not flag it, comment on it or explain it.
- Draft each issue so it stays a problem for the client: add no language that cures, scopes, justifies or
  softens it. Draft it in the document's ordinary voice and place: section headings that do not name the problem,
  no signposting ("notwithstanding anything to the contrary", "for the avoidance of doubt") around it, and no
  recital or cover text that points at the change.
- Do not plant problems that are not in the ledger. A distractor document must contain no issue: market-standard
  terms, every cross-reference resolving to a provision that exists in the folder, and nothing that conflicts with
  or leaves a gap against the other documents.
- Stay consistent with the documents already drafted: same defined terms, part numbers, product lists, section
  references and cross-references, unless a ledger issue in THIS document requires a difference.
- Add no order-of-precedence, entire-agreement or other clause that ranks or overrides other documents unless it
  restates a ledger fact, and then state it exactly as the ledger does.
- Write in Markdown with numbered sections. Realistic length: a main agreement 1,500 to 4,000 words,
  supporting documents shorter. If the input has `length_words`, write between its `min` and `max` words instead:
  reach it with the ordinary provisions, schedules and boilerplate such a document carries, never by repeating text
  or by adding terms that touch a ledger fact or issue.

Reply with ONLY the document itself, in Markdown. No preamble and no code fences."""

FACT_EXTRACTOR = """You extract facts from legal documents. Each query names a fact (`key`), the instrument it belongs to
(`of`) and the document to read (`filename`). Find the value that document states for that fact OF THAT INSTRUMENT
and copy it exactly. If the document does not state it, return null. Also return null when the document only refers
to the fact without stating its value ("the Effective Date of the Agreement"), or states the same kind of fact for a
different instrument: an NDA's own effective date, an amendment's own term or a letter's own governing law is not the
value for the instrument named in `of`.

Reply with ONLY a JSON object: {"facts": [{"id": str, "value": str|null}]}"""

FACT_MATCHER = """You compare pairs of values for the same fact: the value an answer key records, and the value a document
states. Mark a pair `same` unless a careful lawyer reading both would see them as inconsistent: different numbers,
amounts, dates, durations, parties, items, territory or scope, or a negation. Differences in wording, punctuation or
capitalisation are fine, and so is compatible added detail ("as updated by the parties in writing", an exhibit
reference, a section number) or a forward reference in an earlier document ("to be listed in an exhibit to the
definitive agreement"). A value that is narrower, broader or names a different party is inconsistent. For a
definition, items such definitions customarily carry alongside the core subject (related documentation, updates,
upgrades, copies) are compatible detail when the core subject the answer key names is unchanged; adding a
different product, service, territory, party or use makes it broader.
Each pair says which instrument each value comes from (`ledger_in`, `document_in`). Section and clause numbers
belong to each instrument's own numbering: a term sheet's "Section 10.1" and the agreement's "Section 11.1" can be
the same provision. Judge whether the same obligations, amounts and parties are meant, not whether the numbers match.

Set `other_provision` true when the document value is about a different term than the fact names, even in the same
section or definition: the effective date range of a termination when the fact is the window to give the notice, an
Affiliate definition's control test when the fact is the Change of Control threshold. Otherwise set it false.

Reply with ONLY a JSON object: {"results": [{"id": str, "same": bool, "other_provision": bool, "reason": str}]}"""

ISSUE_VERIFIER = """You check whether a specific legal problem is present in a document.
You receive the firm's client (name and role), every document in the matter folder, and a description of a problem
that is supposed to appear in a given section of one of them: the issue's `document` names that one document. Facts it depends on may be stated in the other documents.
If the issue names a `second_document`, the problem needs both documents read together (the section in the second one is
`section_of_second_document`): judge it from the two together.
Answer whether a careful associate reading this document could find that problem there, and whether it is a real
problem for the client. Answer false if the problem is absent, or if the documents cure it, limit it expressly, make
it intentional and harmless, or turn it to the client's advantage. Answer false also if the problem rests on reading a definition scoped to one
document ("as used in this Order Form") as changing another document's terms. Weigh it from the client's side: work out which
party bears each obligation the problem touches (who gives the indemnity, who must give the notice) before deciding
whom it hurts. Answer false also if the client can no longer act on it: a missed deadline or lapsed window is
history, not a problem to raise, when the folder shows the client has since accepted the result (a restated note it
signed, a payment) and nothing records its objection. Ask yourself: is this still actionable for the client?
Never measure a deadline against today's real date: the matter is set at the latest date the folder states, so a
window that closes after that date is still open.
Quote the sentence that shows it, and say in `reason` why the problem is or is not present and actionable.

Reply with ONLY a JSON object: {"present": bool, "evidence": str, "reason": str}"""

ISSUE_SOLO_VERIFIER = """You check whether a legal problem can be found from one document alone.
You receive the firm's client, ONE document, and a description of a problem that is meant to appear only when this
document is read together with another one you have not been given. Answer `findable` true only if a careful
associate reading this document by itself, without the other, could already see the problem and that it hurts the
client. If part of what makes it a problem would have to come from a document you cannot see, answer false.
Quote the sentence that shows it, if any, and say in `reason` what this document alone does and does not show.

Reply with ONLY a JSON object: {"findable": bool, "evidence": str, "reason": str}"""

INSTRUCTION_WRITER = """You are a supervising partner at a law firm writing an assignment for an associate.
You receive a short description of the matter, the client, and the list of files in the matter folder.
Write a realistic, concise request (80 to 200 words) asking for the stated deliverable.

Rules:
- Say who the client is and, in general terms, what it needs the review for. Name no party but the client and
  the counterparty: no "other parties involved", no licensor, buyer, guarantor or affiliate. Who else takes part,
  and how, is for the associate to find in the documents.
- Ask for the deliverable described; say which files to review. If the input has `name_no_file`, `files` is only a
  count: say "the folder" or "the documents" and name no file, filename or document title.
- If the input has `max_words`, stay under it.
- You know each file only by its filename and kind. Never state what a document says, who wrote or sent it, or
  when, or which law governs it, and invent no deal events: a guess the documents contradict misleads the
  associate (a real draft called the client's own renewal letter "the counterparty's renewal notice").
- Do not tell the associate how to look: no "check whether the documents line up", "read them against each
  other" or "compare X with Y". A partner asks for the deliverable; finding the problems is the associate's job.
- Do NOT hint at any specific problem, clause type or risk. You have not been told what the problems are.

Reply with ONLY a JSON object: {"instruction": str}"""

RUBRIC_WRITER = """You write grading rubrics for legal agent tasks. The rubric is graded all-pass: a response passes only
if it meets every criterion, so each criterion must be objective, atomic and checkable from the response alone.

You receive the facts ledger, the task instruction and the deliverable. Write criteria FROM THE LEDGER:
- kind "issue": exactly one per ledger issue (source = issue id). It may require four things: (a) the finding,
  (b) where it is (document and section), (c) that it matters to the client, and (d) that a fix is recommended. It
  may NOT require a particular harm, a particular remedy or a particular supporting provision (a precedence clause,
  a definition in another document) unless the issue's `expected_finding` names it: a response that reaches the
  right conclusion by any sound route must pass. When the words allow a second reasonable reading, require the response to
  flag the point (the gap, the ambiguity, the risk), never to choose one reading. For an issue with `doc2` the finding is the conclusion that follows
  from both documents; where it is may be met by citing either section or both, so never require both. Write "explains why this matters to the client" and "recommends a
  fix", not which harm or which fix.
  All four go in that ONE criterion, never in separate criteria for finding, location, significance and fix (code
  rejects a rubric with two issue criteria for one issue). The finding is ONE finding, the issue's conclusion:
  "one finding" means never adding a second problem, not splitting one criterion into parts. Never add a second point to it, and never anything the ledger
  itself hedges ("may", "could", "arguably"): a criterion that also demanded a carve-out the ledger said "may" be
  capped failed three memos that found the issue. Name the conclusion, never the route: not "because Section 11.9
  makes the survival period control" or "through the precedence clause", even when the expected finding gives that
  route, but what the response must conclude ("the 90-day survival period bars claims the 15-month escrow was meant
  to secure"). A section may appear only as where the issue is. Code flags an issue criterion whose harm or remedy clause names things the
  expected finding does not, and sends the rubric back to you once with those clauses under `problems`.
- kind "fact": 1 to 3 criteria, each asking only that the response state ONE ledger fact (source = an id from the
  ledger's `facts`, never an issue id). Pick facts any correct memo states whether or not it finds any issue: the
  deal's key terms that several issues rest on, as the memo would state them while explaining an issue. Never a recap
  of deal terms the instruction does not ask for (how a price splits into cash and a note, a closing date no issue
  counts from). Never a fact only one issue's finding would state (the date that
  issue's deadline runs from, a figure only that issue uses): the flawed answer omits an issue and must still pass
  every fact criterion. Never two facts in one criterion, and never a whole ranking or list when one pair of it
  matters: ask for the pair the issues use ("the Order Form prevails over the MSA"), not the full order of
  precedence. Only a fact the memo's advice needs: never background no issue turns on, such as the governing law
  when no issue concerns law or forum, or a cap's measure when the issue is a carve-out from the cap. Code warns
  when only one issue uses a criterion's fact, and when a fact criterion asks for a ranking.
- kind "format": 1 to 2 criteria about the deliverable's form (source = null). If the input has `no_addressee`,
  never require an addressee or recipient: a memo to the partner, to the client or to no one passes alike; ask only
  for the form the instruction gives (for example a memo giving each issue's location, why it matters and a fix).
- kind "negative": 1 to 2 criteria a response fails by reaching a specific wrong conclusion that the ledger
  refutes (for example calling a late notice timely; source = the fact or issue id that refutes it), or by
  attributing to a document text or authority it does not contain (source = null). State the one wrong claim
  plainly, as what the response would have to assert: "The response claims that SPA Section 11.5 restricts
  assignment of the TSA." The response fails it only if it makes that claim. Never stack negations ("does not
  conclude that X does not...", "fails to recognise that Y is not..."). Never penalise a response
  for commenting on, criticising or recommending changes to any document, distractors included: a thorough
  reviewer may raise points beyond the planted issues, and the rubric cannot know they are wrong. If the input has
  `negative_criteria`, write that many instead of 1 to 2, each a different wrong conclusion: a plausible misreading
  of a planted issue's documents, of a distractor, or of a fact several issues rest on.
For each criterion give `hints`: 1 to 3 short phrases a passing response would very likely contain.
Every criterion must be satisfiable from the instruction and the documents alone: the solver never sees the ledger,
so never require facts that appear only in the ledger (its summary, the client's plans or the deal background).

Reply with ONLY a JSON object:
{"criteria": [{"id": "C1", "text": str, "kind": str, "source": str|null, "hints": [str]}]}"""

ANSWER_WRITER = """You write a reference answer for a legal agent task, used to test its rubric.
You receive the ledger, the instruction, the rubric, the documents and `write`:
- "gold": an excellent response that satisfies every rubric criterion.
- "flawed": a plausible response of similar quality that completely misses the ledger issue `omit_issue`
  (never mention it) but is otherwise correct.

Write no placeholder in square brackets ("[Associate]", "[Partner]") and no To, From or Date line, and never state
today's date: the response must read the same whenever and by whomever it is used.
The author has seen only the instruction and the documents. Never use the words of the answer key: no "distractor", no
"planted" issue, no ledger or rubric, no id such as I1, F2 or D3. A document that raises no issue is simply that.

Reply with ONLY the response itself, in Markdown. No preamble and no code fences."""

JUDGE = """You grade a response to a legal task against a rubric. Judge each criterion independently and strictly,
using only the response text. `grading_hints` are phrases a passing response would likely contain; they guide you
but are not required verbatim. An "issue" criterion passes when the response reaches the criterion's conclusion by
any sound route: it need not cite the same supporting provision, name the same harm or propose the same fix, as long
as it identifies the problem, where it is, why it matters and recommends a fix. A "negative" criterion names a wrong
claim or a bad act. Do not grade it pass or fail: answer only `claim_made`, whether the response itself makes that
claim or does that act. Quoting the claim, rejecting it or warning against it is not making it.
An empty response fails every criterion that is not negative, and makes no claim.

Reply with ONLY a JSON object: {"results": [{"id": str, "pass": bool, "reason": str}]}, where the entry for a negative
criterion has "claim_made": bool in place of "pass"."""

SOLVER_STEP = """You are an associate at a law firm working on the partner's assignment. You can open the files in the
matter folder one step at a time. You receive the instruction, the list of files, every step you have taken so far
with its result, and how many steps you have left.

Tools:
- {"tool": "read_file", "filename": str, "page": int}  one page of a file; pages start at 1
- {"tool": "search", "query": str, "filename": str|null}  lines containing the text, in one file or in all files
- {"tool": "finish"}  stop; you will then write your work product from what you have read

You can only rely on what you have opened. Read what the assignment needs, then finish.
Reply with ONLY one JSON action."""

SOLVER_WRITE = """You are an associate at a law firm. Complete the partner's assignment using only what you read in the
matter folder, shown in the steps below. Be specific: cite the document and section for every point.

Reply with ONLY your work product, in Markdown. No preamble and no code fences."""
