# CampusPe QA Assignment - Software Testing Internship (Round 1)

Application under test: https://preprod-5927.campuspe.com/ (pre-production only, synthetic data, no real applications submitted).

| Required item | Where to find it |
|---|---|
| Test plan | `CampusPe_QA_Report.xlsx` -> sheet "Test Plan" |
| Test cases and execution results | `CampusPe_QA_Report.xlsx` -> sheet "Test Cases" (+ "Execution Summary") |
| Bug reports with evidence | `CampusPe_QA_Report.xlsx` -> sheet "Bug Report"; screenshots in `evidence/` |
| Automation scripts + setup + results | `automation/` (see below); results in `automation/execution_results/` |
| API report / Postman collection | sheet "API Report" and `postman/CampusPe_API.postman_collection.json` |
| UI/UX findings | sheet "UI-UX Findings" and sheet "Lighthouse" |
| Security/storage review | sheet "Security Review" |
| Corrections to earlier notes | sheet "Corrections Log" |
| Final QA summary | `02_QA_Summary.md` and sheet "QA Summary" |
| AI tool disclosure | `03_AI_Disclosure.md` |

## Status labels used
- **Verified by me = Yes**: I reproduced it and have evidence in `evidence/`.
- **Agent-observed**: first noticed by an AI browser assistant; not confirmed unless "Verified by me" says Yes.
- **Not Executed / Blocked**: not performed, with a reason in the sheet.

## Run the automation
```bash
cd automation
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest                            # writes report.html
```
Tests marked `xfail` document known defects and are expected to fail until fixed. Copy `report.html` and the terminal output into `automation/execution_results/`.

## Postman
Import the collection, set the `token` variable from your own authorized session (never commit it), and run.
