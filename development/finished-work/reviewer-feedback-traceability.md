# Reviewer feedback traceability

**Purpose:** Preserve reviewer findings through the redesigned beta and make their eventual official integration auditable.
**Status:** Framework created; detailed comment-by-comment mapping remains to be completed from the original reviewer reports and verified implementation evidence.

## Rules

1. Preserve the original reviewer wording and identifiers in the source review records; summarize here without changing meaning.
2. Distinguish **addressed in beta**, **partially addressed**, **not addressed**, **not applicable**, and **needs maintainer decision**.
3. A changed page is not proof that a comment is resolved. Record the exact page/section, commit and validation evidence.
4. Do not claim code examples were executed unless execution logs or CI evidence exist.
5. Carry unresolved or partially addressed comments into the official PR plan.
6. Reviewer feedback is not official maintainer approval.

## Traceability register

| Reviewer / finding | Expected correction | Beta destination | Evidence required | Status |
|---|---|---|---|---|
| Reviewer 1 — newcomer reading path and conceptual clarity | Clearer progression from motivation to method and use | Understanding CE; Get started | Rendered-page review and task walkthrough | To map |
| Reviewer 1 — classification and regression mode guidance | Correct, distinct task/mode explanations | CE Library Lifecycle; CE in Practice tutorials | Run examples for each supported mode | To map |
| Reviewer 1 — alternative explanations and interpretation | Clarify meaning, limitations and interpretation | Understanding CE; CE in Practice | Scientific cross-check and rendered examples | To map |
| Reviewer 3 — engineering and reproducibility feedback | Reproducible instructions, environment/version clarity and verifiable examples | CE in Practice; Project & Contribute | Re-run commands and record versions/results | To map |
| Reviewer 3 — regression walkthrough not fully executed in original review | Do not imply full regression validation without new evidence | CE in Practice tutorials | Execute complete regression workflow | Open validation item |
| Reviewer comments on navigation and duplication | Clear entry points and non-repeated canonical content | Homepage and all four pillars | Link/ownership audit | To map |

## Completion record template

For each individual comment, add:
- Original reviewer and exact comment/reference.
- Interpretation and agreed action.
- Beta page/section changed.
- Commit SHA.
- Test, build or manual-review evidence.
- Remaining limitation.
- Planned official PR group and final upstream status.

