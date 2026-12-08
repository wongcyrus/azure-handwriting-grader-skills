# Workflow and human gates

Answer sheets, preflight, rubric extraction and optional search-grounded
review, region review, grading, reports, AI analysis and gated distribution
are implemented. Formatting and cache coverage differ from the notebooks.

## Required stages and add-on decisions

Follow the [non-skippable core stages](../SKILL.md#non-skippable-core-stages):
input validation, rubric approval, region approval, the metadata identity gate,
grading, and human score review/approval. Reuse valid current evidence; do not
offer skip for these stages. If a required action is declined, pause or stop.
Configured attendance and selected paid/analysis/email/cleanup stages retain
their applicable non-skippable approval and consent gates.

Use grouped add-on menus from the [add-on checklist](../SKILL.md#required-task-checklist):
preparation extras, review aids, post-approval outputs, and retention at finish.
Offer each milestone menu once, not a skip question per step. Explain that an
explicit multi-select submission declines unselected listed extras; silence,
defaults or missing configuration do not. Record decisions once in the existing
private session/index and reuse them. Unanswered extras do not block unrelated
mandatory work. Explain blocked dependencies without downstream skip questions.
Before reporting the workflow complete, core stages must be complete/current,
never skipped; account for add-on decisions and pending work separately.
Azure has no planner or choice-recording CLI; do not invent one.

## Supported stage flow

1. **Answer sheets:** include generation from a roster and DOCX in the preparation
   menu before scans; ask the teacher to verify identities and pagination before printing.
2. **Azure profile and preflight:** inspect existing configurations and approvals
   first. Use known valid stage selections and read-only `discover-foundry` when
   deployment or pricing metadata is needed. Ask only for unresolved decisions
   required by the current stage; offer embedding and image tasks proactively,
   but defer their settings until selected.
   Image generation may use a separate Foundry resource in another region; discover
   it when requested rather than assuming it shares the grading resource.
   Preflight is offline and does not require the full Azure profile. Verify inputs;
   obtain confirmation of scan order, page layout and output location when not
   already established by valid, unchanged approvals.
   Configuration approval never substitutes
   for stage-specific paid consent. When attendance is configured, review and approve the
   complete list separately; see `attendance.md`.
   No required scan-marker stage or heuristic orientation/order check remains.
   Grading performs bounded offline registration before model calls; uncertainty
   stops with page/script diagnostics. Preserve raw and registered evidence;
   registration does not reorder pages or replace human review. Source corrections require a fresh
   output directory, preparation, review and approvals, not silent regeneration.
3. **Rubric:** extract the scheme and have a teacher approve questions,
   answers and maximum marks.
4. **Regions:** ask offline manual boxes or paid Azure suggestions; selected
   suggestions need separate explicit cost consent. Draw, move, resize, delete
   and label boxes in a local browser. Save original-image pixel coordinates in `annotations.json` and approve all
   layouts.
5. **Grading:** preview Azure endpoint/API version/deployments and request estimates,
   then obtain explicit `--confirm-cost`. Extract all students' ID/CLASS/NAME
   metadata before scanning or grading answers. IDs must be nonempty, unique
   and cover the expected PRESENT roster exactly; scan order need not match
   roster order and leading zeroes are preserved. A pass automatically continues.
   Otherwise stop and report exact 1-based source PDF page/script numbers from
   private `grading/id-check.json`; retain an incomplete metadata checkpoint,
   not a completed review workbook. This diagnostic is not approval. After
   source inspection, separately consented resume may re-extract missing/invalid
   saved metadata, bypass known-rejected cache and recheck all IDs before answers.
   Metadata-first original-run recovery enforces this gate. Child regrading uses
   current human-approved parent identity lineage and needs fresh child review.
   Default framework Executors wrap validation,
   existing grading and the human-review boundary; `workflow-grade` forces this path,
   `--orchestrator python` is the direct fallback. `--mode batch` is synchronous
   multi-image inference, not Azure asynchronous Batch. Requests contain at most
   50 images: up to 50 question scripts or 16 metadata scripts with three fields.
   Payload and deployment limits can still reject requests;
   comparisons are within groups, not guaranteed across a cohort. Item mode grades
   separate crops and moderates text; diagrams still need human image review.
   Roster-assisted OCR and blank filtering do not guarantee correctness. Bounded SDK
   retries may handle transient failures; disclose exhausted errors and obtain fresh
   consent for targeted retry or offer manual marking.
6. **Required grouping decision:** ask no grouping (skip), free word-overlap
   grouping or paid meaning-based grouping (embeddings) before score review.
   `cluster-answers --exam /private/exam.yaml` and
   `review-grading` default to offline grouping. For embeddings, preview with
   `--preview-embedding` and an optional separate `--model-config`; after explicit
   data/cost consent pass `--confirm-cost --revision` using the preview revision.
   Existing clusters are not overwritten. Caching is opt-in; explicitly configured
   shared caches retain sensitive answer data. See
   [configuration resolution](configuration.md#embedding-configuration-resolution).
7. **Score Review:** A teacher reviews IDs, OCR, exceptions, moderation flags and
   mark overrides in `review-grading`. Roster consistency cannot establish correct
   identity interpretation or other pages' order/completeness; review is mandatory.
8. **Required output decisions:** after score approval, ask proceed or skip for
   marked reports, statistics, AI feedback, Word/PPT, visual infographics,
   Moodle/LMS export and email. Do not execute free reports by default or hide
   paid choices until requested. Analysis approval is a prerequisite for Office
   reports and visuals, not a reason to omit their decisions. Before finishing,
   ask keep outputs (skip cleanup), preview archive, or preview `clean`.
9. **Distribution:** preview exact recipients, messages and attachments;
   require separate approval immediately before sending.

Keep human approval records separate from saved edits. Bind each decision to
the relevant artifact hashes; changed inputs invalidate dependent approvals.
Require verified backups before separately approved cleanup. Do not treat
skill instructions as a security boundary: executable stages must enforce
their own gates.

Migration must account for shared page layouts, duplicate annotation labels,
ID formatting, output path differences, stale caches and the original
reporting cleanup order. Do not send email or make live calls without
explicit authorization.
