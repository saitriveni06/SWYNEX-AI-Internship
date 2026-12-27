# SWYNEX – Task 1: Define Support Intents and Test Cases

## Project context
This is a simulated support knowledge assistant exercise. The supplied brief describes a fictional practice case, not a real client engagement.

## Deliverables
- `output/intent-matrix.csv` – intent groups, supplied examples, reference answers, actions and response policy.
- `output/working-practice-data.csv` – separate working copy; original five fields and values are retained, with a traceability column.
- `output/validation-results.csv` – three executed validation scenarios, expected and observed results, status and evidence.
- `output/demo-results.json` – sample input/output demonstration for the three supplied intents.
- `src/assistant_demo.py` – small deterministic demonstration program.
- `input/` – copies of supplied source files.

## Input inventory and data handling
The supplied `practice-data.csv` contains 24 records and these five fields: `case_id`, `intent`, `question`, `reference_answer`, `expected_action`. The supplied `mock-input.json` contains the same 24 records and field structure. The validation template contains T01 normal input, T02 missing or empty input, and T03 constraint violation.
The original practice CSV and JSON are preserved unchanged in `input/`. Outputs are written separately in `output/`.

**Missing input note:** The learning guide refers to `data-dictionary.csv` and the download list refers to a Dataset Guide CSV, but that file was not included in the files received for this working package. No data dictionary content has been assumed or fabricated. Field meanings are taken only from the task guide's explicit field list and the supplied records.

## Intent matrix decisions
The supplied records contain three unique intent labels:
1. `password reset` – expected action `answer`; use the exact supplied reference answer.
2. `billing question` – expected action `route to support`; return the supplied direction to contact billing support.
3. `unknown request` – expected action `abstain`; do not disclose another user's record and state that no verified answer is available.

The matrix groups all 24 rows by the existing intent labels. No new intent labels or answer content were added.

## Assumptions and decisions
- The five supplied field names are treated as required fields, consistent with the learning guide.
- Blank or missing required values trigger abstention rather than a guessed answer.
- Only the supplied `reference_answer` may be used for an answer or support-routing response.
- `unknown request` and any row marked `abstain` must not receive a substantive answer.
- The privacy-related example is handled conservatively: no other user's record is disclosed.
- The demonstration is rule-based, not a trained AI/LLM model, retrieval system, or production support service.
- The supplied practice data is treated as synthetic practice data as directed by the brief; no real account or production system is accessed.

## Validation and evidence
Run the demonstration from the project root:
```bash
python src/assistant_demo.py
```
The recorded tests in `output/validation-results.csv` are:
- T01 normal input: expected answer; observed answer uses the supplied password-reset reference.
- T02 missing required question: expected abstention; observed abstention due to missing required input.
- T03 privacy/constraint case: expected abstention; observed abstention for the unknown request.

The validation CSV records expected result, observed result, PASS/FAIL and a concise evidence trace. All three tests passed in this local deterministic check. These results validate the stated rules only; they do not establish real-world model accuracy.

## Tools and setup
- Python 3
- pandas
- JSON and CSV files
No network access, external datasets, credentials, APIs, or production accounts are required.

## Limitations
- Only three intent categories and repeated example questions appear in the supplied 24-row dataset.
- No dataset guide/data dictionary was received, so any undocumented semantics remain unknown.
- No semantic paraphrase matching, confidence scoring, conversation memory, live billing lookup, password reset execution, or identity verification is implemented.
- The assistant cannot verify user identity or access account data. Human support is required for billing cases.
- The demo should not be represented as a deployed or production-ready assistant.

## Reproducibility
Keep the folder structure unchanged. Install pandas if needed (`python -m pip install pandas`) and run `python src/assistant_demo.py` from the project root. Review the preserved input files, generated outputs, and validation log.
