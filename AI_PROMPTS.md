Act as a senior Python software engineer working on the official EventBeep Engineering hiring assignment.



We have selected the Frontend Track. The assignment is time-boxed to 60–90 minutes, so prioritize correctness, simplicity, maintainability, and compliance with the original requirements.



PROJECT ROOT:\
E:\job-feed-starter\job-feed-starter



CURRENT ENVIRONMENT:

- Windows
- Python 3.14.7
- Node.js v24.21.0
- npm 11.19.0
- Git 2.51.0
- pytest 9.2.0
- Existing Python virtual environment: .venv

PHASE 0 COMPLETED:\
The original repository contains three tests, and all three failures have been reproduced successfully.



PHASE 1 ONLY — PYTHON BUG FIXING

1. Repository inspection

Read and understand:

- README.md
- ISSUE.md
- jobfeed/feed.py
- jobfeed/**init**.py
- tests/test_feed.py
- data/jobs.json

Treat the original assignment requirements as the source of truth.

2. Verify baseline

Run:



..venv\Scripts\python.exe -m pytest -v



Confirm the three known failures.

3. Fix all three bugs

BUG 1: City normalization

- Make city alias matching case-insensitive.
- Handle surrounding whitespace.
- Preserve the original city aliases and expected canonical names.

BUG 2: Minimum experience

- Extract the lowest numeric experience value instead of the last value.
- Preserve existing behavior for fresher, internship, and unknown experience formats according to the specification.

BUG 3: Duplicate jobs

- Implement case-insensitive duplicate detection.
- Follow the duplicate identity rules defined in ISSUE.md and README.md.
- Ensure URL tracking parameters do not cause duplicate listings.
- Preserve deterministic behavior and the original first-record retention policy if specified.

4. Strict restrictions

- Do not modify tests/test_feed.py.
- Do not modify data/jobs.json.
- Do not rename existing functions.
- Do not change existing public function signatures.
- Do not hardcode values to pass tests.
- Do not introduce unnecessary dependencies.
- Do not silently change the existing processing order.
- Do not create the frontend or backend API yet.
- Do not perform unrelated refactoring.
- Do not push anything to GitHub yet.

5. Regression testing

Create a separate tests/test_regression.py file covering relevant edge cases supported by the assignment, including:

- Uppercase and mixed-case city aliases.
- Whitespace around city names.
- Minimum experience ranges.
- Fresher and internship experience formats.
- Unknown experience formats.
- Duplicate jobs with different capitalization.
- Duplicate jobs with different URL tracking parameters.
- Distinct jobs that must not be incorrectly merged.
- Preservation of duplicate retention behavior.

Do not introduce assumptions that contradict the original requirements.

6. Dataset verification

Run the corrected job feed logic against the original dataset and report:

- Total raw records.
- Total unique eligible fresher jobs.
- Job counts by normalized city.
- Duplicate removal behavior.
- Any conflicting duplicate records or unresolved data-quality issues.

Do not change dataset records to improve the results.

7. Final verification

Run the complete test suite:



..venv\Scripts\python.exe -m pytest -v



Verify that the original tests and dataset remain unchanged.

8. AI transparency

Create AI_PROMPTS.md and record this exact prompt for the hiring submission.

9. Final report

Provide:

- Files inspected.
- Root cause of each bug.
- Files created or modified.
- Exact fixes implemented.
- Before and after behavior.
- Actual original test results.
- Actual regression test results.
- Dataset verification results.
- Remaining limitations or uncertainties.
- Overall Phase 1 PASS, PARTIAL PASS, or FAIL status.

Never fabricate results or claim that unavailable hidden tests have passed.



STOP AFTER PHASE 1.



Do not proceed to Phase 2, frontend development, deployment, or submission without my explicit approval.

Act as a senior Python and React engineer continuing the official EventBeep Engineering hiring assignment.



We have selected the Frontend Track.



PROJECT ROOT:\
E:\job-feed-starter\job-feed-starter



PHASE 1 VERIFIED BASELINE:

- All 3 original tests passed.
- All 19 additional regression cases passed.
- Total: 22 passed.
- Original dataset: 325 records.
- Distinct source identities: 249.
- Eligible fresher feed: 173 records.
- Original tests and dataset remain unchanged.
- AI_PROMPTS.md and NOTES.md already exist.

Read README.md, ISSUE.md, jobfeed/feed.py, tests/test_regression.py, NOTES.md and AI_PROMPTS.md before making changes.



PHASE 2 ONLY — PYTHON-TO-FRONTEND DATA PIPELINE



**1. Verify the existing baseline**



Run:\
..venv\Scripts\python.exe -m pytest -q



Ensure all 22 existing tests pass before proceeding.



**2. Create a data export script**



Create:\
scripts/export_feed.py



The script must:

- Read the original data/jobs.json.
- Import and reuse the existing load() and fresher_feed() functions from jobfeed/feed.py.
- Generate the cleaned fresher feed.
- Export it to frontend/public/jobs.json.
- Automatically create the destination directory if necessary.
- Resolve paths reliably relative to the project root.
- Use UTF-8 encoding.
- Produce deterministic output.
- Report actual raw and exported record counts.
- Preserve all original fields in retained records.
- Preserve normalized city values generated by the existing Python logic.
- Handle missing or invalid input with a clear error and nonzero exit status.

The following command must work from the project root:



..venv\Scripts\python.exe scripts/export_feed.py



**3. Preserve existing behavior**

- Do not modify the original dataset.
- Do not modify original tests.
- Do not rename existing functions.
- Do not duplicate Python cleaning logic.
- Do not silently change deduplication or filtering order.
- Preserve the existing 173-record feed behavior.
- Do not remove eligible jobs merely because their titles contain "Senior".
- Do not silently merge alias-related records after display normalization.
- Document known dataset limitations honestly.
- Do not hardcode job counts in production logic.

**4. Data validation**



Verify that:

- The exported file contains valid JSON.
- It contains exactly the records returned by fresher_feed().
- Every exported job meets the existing fresher eligibility rule.
- All required fields are present.
- The original dataset remains unchanged.
- Running the export twice produces identical content.

Report the actual exported city counts.



**5. Regression tests**



Create tests/test_export_feed.py with focused tests for:

- Successful JSON export.
- Exported content matching the corrected Python feed.
- Deterministic output.
- Reliable file paths.
- Missing or invalid input handling.

Keep the implementation and tests simple.



Run the complete Python test suite after implementation.



**6. Documentation**

- Append this exact prompt to AI_PROMPTS.md.
- Keep NOTES.md within the company's maximum 10-line requirement.
- Add concise export instructions to README.md while preserving relevant original instructions.
- Add an appropriate .gitignore if one does not exist, excluding virtual environments, caches, node_modules, build output and environment secrets.
- Do not ignore the generated frontend/public/jobs.json file.

**7. Strict scope restrictions**

- Do not build the React frontend yet.
- Do not install frontend dependencies yet.
- Do not create a backend API.
- Do not add a database.
- Do not modify working Phase 1 logic unnecessarily.
- Do not deploy or push to GitHub.
- Avoid unnecessary complexity because the hiring assignment is time-boxed.

**8. Final report**



Report:

- Files created and modified.
- Actual export command and output.
- Raw and exported job counts.
- City distribution.
- Original and additional test results.
- Dataset integrity verification.
- Deterministic export verification.
- Remaining limitations.
- Overall Phase 2 PASS, PARTIAL PASS, or FAIL status.

Never fabricate results.



STOP AFTER PHASE 2. Wait for my explicit approval before starting frontend development.

Act as a senior frontend engineer, UI/UX designer, and React developer continuing the official EventBeep Engineering hiring assignment.

OFFICIAL REQUIREMENTS:
https://beep-hiring-tasks.vercel.app/engineering/

SELECTED TRACK: Frontend

PROJECT ROOT:
E:\job-feed-starter\job-feed-starter

ENVIRONMENT:
- Windows
- Python 3.14.7
- Node.js v24.21.0
- npm 11.19.0

COMPLETED BASELINE:
- Phase 0: PASS
- Phase 1: PASS
- Phase 2: PASS
- All 28 Python tests passed.
- Original dataset contains 325 records.
- Corrected Python feed exports 173 eligible jobs.
- frontend/public/jobs.json already exists.
- Original dataset and tests remain unchanged.
- AI_PROMPTS.md, NOTES.md and README.md already exist.

# PHASE 3 ONLY — FRONTEND DEVELOPMENT

## 1. Inspect existing project

Read README.md, ISSUE.md, NOTES.md, AI_PROMPTS.md, jobfeed/feed.py, scripts/export_feed.py and frontend/public/jobs.json.

Review the official task requirements.

Run the existing Python tests before proceeding:

.\.venv\Scripts\python.exe -m pytest -q

Ensure all 28 tests pass.

## 2. Frontend setup

Initialize React with Vite inside the existing frontend directory.

Use:
- React.js
- JavaScript
- Vite
- Plain CSS
- Minimal dependencies

Strictly preserve frontend/public/jobs.json during initialization.

Do not overwrite or remove the generated data.

Do not use Tailwind CSS, Bootstrap, a database, authentication, or a separate backend API.

## 3. UI/UX design

Build one polished, professional, mobile-first job discovery page.

Design requirements:

- Clean recruitment-platform appearance.
- Consistent purple accent color.
- White and subtle off-white backgrounds.
- Strong typography hierarchy.
- Consistent spacing and alignment.
- Subtle borders and shadows.
- Clear interactive states.
- Responsive job cards.
- No horizontal overflow.
- No unnecessary animations.
- No generic AI-generated marketing sections.
- No fake testimonials, statistics, salaries, or company logos.
- Do not imply that fictional job posts are real vacancies.

Suggested color palette:
- Primary: #6945E8
- Primary text: #171725
- Background: #F7F8FC
- Surface: #FFFFFF
- Success: #16A34A

Use accessible color contrast and system fonts or Inter.

## 4. Page structure

Create a single page containing:

A. Header
- Job feed branding.
- Simple, professional navigation-free header.

B. Introduction
- Heading: Find your next opportunity.
- Short description explaining fresher job discovery.

C. Search and filter section
- Search input for job title and company.
- City dropdown.
- Clear filters control.
- Accessible labels and keyboard support.

D. Job results section
- Dynamic number of matching jobs.
- Responsive job cards.
- Job title.
- Company name.
- Company initials instead of fabricated logos.
- Normalized city.
- Original experience text.
- Posted date.
- A clear indication that source records are fictional.

E. Footer
- Concise fictional dataset notice.
- Simple, professional layout.

Do not create a fake application flow. If source URLs are displayed, clearly identify them as example links.

## 5. Data integration

Load jobs directly from the existing generated frontend/public/jobs.json file using a deployment-compatible relative asset URL.

Requirements:

- Use all 173 exported records as the initial feed.
- Do not manually write or fabricate job records.
- Do not duplicate Python eligibility, normalization or deduplication logic in JavaScript.
- Preserve the generated record order.
- Preserve every eligible record.
- Use stable unique React keys.
- Derive city options dynamically from exported data.
- Include an All cities option.
- Do not hardcode dataset counts into production logic.

## 6. Functional requirements

Search:
- Case-insensitive.
- Trim surrounding whitespace.
- Match partial job titles and company names.
- Update results immediately.

City filter:
- Show only jobs matching the selected normalized city.
- Include all seven available cities dynamically.

Combined filtering:
- Search and city filters must work simultaneously.
- Results count must reflect both active filters.
- Clearing filters restores the complete feed.

Implement:
- Loading state.
- Data-fetch error state with retry.
- Empty search results state.
- Clear filters functionality.

Do not silently hide jobs because their titles contain Senior.

## 7. Responsive behavior

Design mobile-first using normal CSS.

Verify the layout at:
- 320px
- 375px
- 390px
- 768px
- 1024px
- 1440px

On mobile:
- Single-column job cards.
- Easily accessible search and city controls.
- Readable text.
- Comfortable touch targets.
- No clipped content.

On larger screens:
- Responsive multi-column job card layout where appropriate.
- Balanced spacing.
- Reasonable maximum content width.

## 8. Code quality

Use small reusable components where useful, such as:

- Header
- SearchFilters
- JobCard
- JobList
- EmptyState
- Footer

Keep search and filtering logic simple and independently testable.

Avoid unnecessary abstractions, state-management libraries, and overengineering.

Keep generated files and original source data separate.

## 9. Basic verification

Install dependencies and run the actual production build.

Run:
npm run build

Verify:
- Application loads the generated JSON successfully.
- Initial feed contains 173 records.
- Mumbai filter returns 32 records.
- Pune filter returns 26 records.
- All cities restores 173 records.
- Case-insensitive search works.
- Search and city filtering work together.
- No-results state works.
- Clear filters works.
- No obvious browser console errors.

If browser automation is available, perform a basic browser smoke test and capture actual desktop and mobile screenshots.

Do not claim browser testing if it was not performed.

Run the complete Python test suite again from the project root to confirm that all 28 existing tests remain passing.

Detailed testing will occur in Phase 4.

## 10. Documentation and transparency

- Append this exact prompt to AI_PROMPTS.md.
- Update README.md with frontend installation, development, and build instructions.
- Preserve the original assignment instructions.
- Keep NOTES.md within 10 lines.
- Ensure NOTES.md describes what broke, what changed, and what was discarded, if anything.
- Document actual limitations honestly.

## 11. Strict scope

- Do not modify the original dataset.
- Do not modify original tests.
- Do not change working Python processing behavior.
- Do not add a backend API.
- Do not add authentication or a database.
- Do not create additional pages.
- Do not push to GitHub.
- Do not deploy yet.
- Do not submit the hiring form.

The company expects a time-boxed assignment. Prioritize required functionality, polished usability, and maintainable code over unnecessary features.

## 12. Final report

Provide:

1. Overall Phase 3 PASS, PARTIAL PASS, or FAIL.
2. Files created and modified.
3. Actual frontend folder structure.
4. Implemented features.
5. Actual Python test results.
6. Actual frontend build results.
7. Actual search and filter verification.
8. Responsive verification results.
9. Desktop and mobile screenshots, if captured.
10. Local development URL and launch command.
11. Remaining issues and limitations.

Never fabricate test results, screenshots, or implementation claims.

STOP AFTER PHASE 3.

Do not proceed to Phase 4, GitHub, deployment, or submission without my explicit approval.

Act as a senior software quality assurance engineer, Python developer, React engineer, and technical hiring evaluator.

Perform the final pre-deployment quality audit of our EventBeep Engineering hiring assignment.

OFFICIAL TASK:
https://beep-hiring-tasks.vercel.app/engineering/

SELECTED TRACK: Frontend

PROJECT ROOT:
E:\job-feed-starter\job-feed-starter

CURRENT VERIFIED BASELINE:
- Phase 0: PASS
- Phase 1: PASS
- Phase 2: PASS
- Phase 3: PASS
- 28 Python tests passed.
- 325 original job records.
- 173 exported eligible jobs.
- React + Vite frontend using plain CSS.
- Search and city filters working.
- Production build passed.
- Chrome responsive checks passed at six viewport widths.
- NOTES.md contains 9 lines.
- AI_PROMPTS.md exists.

# PHASE 4 ONLY — FINAL TESTING AND QUALITY AUDIT

## 1. Official requirement compliance

Read the official task page, original ISSUE.md, README.md, NOTES.md, and existing implementation.

Create a compliance matrix covering every mandatory requirement.

Distinguish completed requirements from pending deployment and submission requirements.

Do not invent additional company requirements.

## 2. Python correctness audit

Review all existing Python functions and ensure:

- Original function names and public signatures are preserved.
- City aliases are case-insensitive.
- Minimum experience extraction is correct.
- Duplicate identity follows the original specification.
- Tracking parameters do not create duplicate listings.
- Distinct jobs are not incorrectly merged.
- Original processing order is preserved.
- No hardcoded test-specific solutions exist.
- The original dataset and original tests remain unchanged.

Run:

.\.venv\Scripts\python.exe -m pytest -v

Report actual test results.

Do not claim that the company's unavailable hidden tests have passed.

## 3. Data pipeline verification

Run the Python exporter again.

Verify:

- 325 original records.
- 173 eligible exported records under the existing behavior.
- Deterministic output.
- JSON content matches the corrected Python feed.
- Original data remains unchanged.
- All required fields are preserved.
- No fabricated job records.
- No duplicate cleaning implementation in JavaScript.

Treat dataset counts as verification results, not hardcoded production rules.

## 4. Frontend functional testing

Test the actual production-built application.

Verify:

- Initial job feed.
- All seven city options.
- Every city filter against actual dataset counts.
- Partial title searches.
- Partial company searches.
- Case-insensitive search.
- Whitespace handling.
- Combined search and city filtering.
- Empty search results.
- Clear filters.
- Loading state.
- Fetch error and retry state.
- Dynamic results count.
- Stable rendering and record order.

Add lightweight automated frontend tests for the existing filterJobs.js logic using Node's built-in test runner if practical.

Avoid introducing a heavy testing framework.

## 5. Responsive and visual audit

Inspect the actual rendered page at:

- 320px
- 375px
- 390px
- 768px
- 1024px
- 1440px

Check:

- Horizontal overflow.
- Text clipping.
- Job card consistency.
- Search and filter usability.
- Touch targets.
- Typography.
- Spacing.
- Alignment.
- Accessible color contrast.
- Keyboard navigation.
- Visible focus indicators.
- Labels for interactive elements.
- Long job titles and company names.

Capture actual desktop and mobile screenshots if browser tooling is available.

Do not redesign the entire application. Fix only verified issues.

## 6. Production build verification

Run from the frontend directory:

npm ci
npm run build

Verify:

- A clean dependency installation succeeds.
- The production build succeeds.
- Production assets load correctly.
- The generated jobs.json is available.
- Browser console contains no unexpected errors.
- No unnecessary dependencies exist.

Check for dependency vulnerabilities using npm audit.

Report findings honestly. Do not run destructive or forced dependency upgrades.

## 7. GitHub and deployment readiness

Inspect the repository for:

- Exposed secrets or credentials.
- Unnecessary generated files.
- Virtual environments.
- node_modules.
- Python caches.
- Build artifacts.
- Temporary files.
- Personal absolute machine paths in documentation.

Ensure .gitignore is appropriate.

Ensure the generated frontend/public/jobs.json remains available for version control.

Confirm the intended Vercel configuration:

- Framework: Vite
- Root directory: frontend
- Install command: npm ci
- Build command: npm run build
- Output directory: dist

Do not deploy or push yet.

## 8. Documentation verification

Review README.md for:

- Project overview.
- Python setup and test instructions.
- Data export instructions.
- Frontend installation instructions.
- Local development instructions.
- Production build instructions.
- Known limitations.

Verify NOTES.md contains a maximum of 10 lines and clearly explains:

- What broke.
- What changed.
- What was thrown away, or that nothing was discarded if applicable.

Append this exact prompt to AI_PROMPTS.md.

Do not invent AI prompts or omit prompts actually used.

## 9. Scope restrictions

- Do not add new product features.
- Do not add authentication, database, or backend API.
- Do not change original tests or data.
- Do not change verified processing semantics.
- Do not perform unnecessary refactoring.
- Do not redesign the application.
- Do not push to GitHub.
- Do not deploy to Vercel.
- Do not submit the hiring form.

Keep this audit proportionate to the company's 60–90 minute assignment scope.

## 10. Final report

Provide:

1. Overall Phase 4 PASS, PARTIAL PASS, or FAIL.
2. Official requirement compliance matrix.
3. Actual Python test results.
4. Actual frontend test results.
5. Production build result.
6. Responsive and accessibility findings.
7. Data integrity verification.
8. Security and dependency audit results.
9. Files modified and reasons.
10. Remaining bugs and limitations.
11. NOTES.md line count.
12. GitHub readiness status.
13. Vercel deployment readiness status.
14. Actual local launch command and URL.

Never fabricate results. Clearly identify anything that could not be tested.

STOP AFTER PHASE 4.

Wait for my explicit approval before GitHub publishing, deployment, and submission.

Act as a senior Git, GitHub, and software release engineer.



Continue Phase 5 of the EventBeep Engineering hiring assignment.



PROJECT NAME: Jobfolio



PROJECT ROOT:\
E:\job-feed-starter\job-feed-starter



PUBLIC GITHUB REPOSITORY ALREADY CREATED:\
[https://github.com/altafshaikh7/jobfolio](https://github.com/altafshaikh7/jobfolio)



REMOTE URL:\
[https://github.com/altafshaikh7/jobfolio.git](https://github.com/altafshaikh7/jobfolio.git)



BRANCH: main



All development and local quality verification phases have passed.

- Python tests: 28 passed.
- Frontend tests: 4 passed.
- Production build: PASS.
- Eligible jobs: 173.
- NOTES.md: 10 lines.
- npm audit: zero known vulnerabilities.

## TASK — GITHUB PUBLISHING ONLY

1. Inspect the actual project directory and existing Git status.
2. Verify the remote repository before publishing. Do not create another repository.
3. Verify all tests, production build, dataset integrity, and documentation.
4. Initialize Git at the actual project root if not already initialized.
5. Configure the main branch and the provided origin remote. If an origin already exists, inspect it before changing anything.
6. Review .gitignore and ensure the following are excluded:
   - .venv
   - node_modules
   - dist
   - Python caches
   - pytest caches
   - .vercel
   - environment secrets
   - temporary files
7. Scan files intended for public publishing for credentials, secrets, and sensitive personal information.
8. Create professional, meaningful, logically separated Git commits.

Do NOT put the entire project into a single generic initial commit.



Inspect every file and use commit messages that accurately describe its actual purpose.



Use conventional commit prefixes such as:

- feat:
- fix:
- test:
- docs:
- chore:
- style:
- data:

Suggested commit messages:

- chore: configure Git ignore rules
- data: add original job dataset
- docs: preserve original assignment requirements
- chore: initialize Python jobfeed package
- fix: correct city normalization, experience parsing and deduplication
- test: preserve original assignment tests
- test: add regression coverage for feed processing
- feat: implement Python to frontend data export
- test: verify export accuracy and reproducibility
- data: add generated fresher job feed
- chore: configure React and Vite frontend
- feat: add Jobfolio application entry page
- feat: implement job search and city filtering
- feat: build interactive fresher job discovery interface
- style: implement responsive and accessible job feed layout
- test: add frontend search and filter coverage
- docs: document setup, testing and application usage
- docs: summarize bug fixes and dataset limitations
- docs: record AI-assisted development prompts

Adapt these messages to the actual files.



Group related files where necessary to preserve meaningful, coherent commits.



Do not fabricate historical commits, timestamps, authors, or development activities.

9. Append this exact prompt to AI_PROMPTS.md before committing it.
10. Preserve the original dataset, original tests, public function signatures, and verified application behavior.
11. Review staged files before each commit. Do not blindly stage unrelated files.
12. Push all commits to:\
    [https://github.com/altafshaikh7/jobfolio.git](https://github.com/altafshaikh7/jobfolio.git)
13. Verify:

- Remote URL is correct.
- Branch is main.
- Repository is public.
- All intended files are published.
- Commit messages accurately describe changes.
- Local and remote branches match.
- Working tree is clean.
- No secrets or excluded artifacts are published.

14. Provide a final report containing:

- Actual GitHub repository URL.
- Total commits created.
- Commit hashes and messages.
- Files included in each commit.
- Python and frontend test results.
- Production build result.
- Public repository verification.
- Git status.
- Remaining limitations or blockers.

If authentication fails, provide the exact error and stop. Never request passwords or access tokens in chat.



Do not force-push, rewrite existing remote history, redesign the application, or add new features.



Do not deploy to Vercel yet.



Do not submit the hiring form.



STOP after successful GitHub publishing and verification.

# FINAL END-TO-END AUDIT, REQUIREMENT VERIFICATION, SAFE FIXES AND RELEASE

Act as a senior software engineer, Python expert, React developer, QA engineer, security reviewer, DevOps engineer, and technical hiring evaluator.

We are preparing the final submission of our EventBeep Engineering hiring assignment. Your responsibility is to independently audit the entire project from the original starter repository through the currently deployed production website.

Do not blindly trust previous PASS reports. Inspect the actual files, execute real tests, verify the implementation, and provide evidence.

## 1. Project information

PROJECT NAME: Jobfolio

PROJECT ROOT:
E:\job-feed-starter\job-feed-starter

OFFICIAL HIRING TASK:
https://beep-hiring-tasks.vercel.app/engineering/

SELECTED TRACK:
Frontend

GITHUB REPOSITORY:
https://github.com/altafshaikh7/jobfolio

LIVE PRODUCTION WEBSITE:
https://jobfolio-one.vercel.app/

BRANCH:
main

LAST KNOWN COMMIT:
8b481d46717fe5c417e78a7e23ed33d72bf3183b

DEADLINE:
10 December 2026, 11:59 PM IST

ENVIRONMENT:
- Windows
- Python 3.14.7
- Node.js v24.21.0
- npm 11.19.0
- Existing Python virtual environment: .venv
- React + Vite + JavaScript + plain CSS

## 2. Previous reported baseline

- Phase 0: Project setup and baseline testing — PASS.
- Phase 1: Python bug fixing — PASS.
- Phase 2: Python-to-frontend data pipeline — PASS.
- Phase 3: Frontend development — PASS.
- Phase 4: Local testing and quality audit — PASS.
- Phase 5: GitHub publishing — PASS.
- Vercel deployment URL received.
- 28 Python tests passed.
- 4 frontend unit tests passed.
- 325 original job records.
- 249 distinct source identities.
- 173 eligible exported records.
- 12 Git commits.
- 21 published files.
- NOTES.md contains 10 lines.
- npm audit previously reported zero known vulnerabilities.

Treat these as previous observations, not guaranteed current results.

## 3. Official assignment compliance audit

First, read the official hiring task page and the original ISSUE.md.

If the official website cannot be accessed, report the limitation and use the original repository instructions and available hiring email as the fallback source of truth.

Identify every mandatory requirement.

Create a requirement traceability matrix containing:

- Exact requirement.
- Relevant implementation file or function.
- Verification method.
- Actual observed evidence.
- PASS, FAIL, PARTIAL, or NOT VERIFIED.

Specifically verify:

- All three original failing tests are fixed.
- Original tests were not edited.
- Existing public function names and signatures are preserved.
- The selected Frontend Track is complete.
- One mobile-first page displays the fresher feed.
- City filtering is implemented.
- Search functionality is implemented.
- The website is publicly deployed.
- NOTES.md explains what broke, what changed, and anything discarded, within 10 lines.
- The GitHub repository is public.
- Actual AI prompts are documented.
- Submission links are accessible.

Do not incorrectly require the Backend Track. The search API is not mandatory for the selected Frontend Track.

If the original starter ZIP is available locally, compare protected files directly against it. Otherwise, use recorded baseline hashes and clearly disclose the verification limitation.

## 4. Phase 1 — Complete Python correctness audit

Inspect every function in jobfeed/feed.py and the package initialization file.

Verify all three original bug fixes.

BUG 1: CITY NORMALIZATION

- Case-insensitive alias matching.
- Leading and trailing whitespace handling.
- Preservation of the original alias mapping.
- Correct canonical city names.
- Correct behavior for ordinary non-alias city names.

BUG 2: MINIMUM EXPERIENCE

- "0-2 yrs" returns 0.
- "1-3 years" returns 1.
- "0 to 1 year" returns 0.
- Single-number and plus-sign experience formats work.
- Fresher and internship formats work.
- Unknown formats follow the original specification.
- Fresher eligibility follows the original experience rule.

BUG 3: DUPLICATE REMOVAL

- Case-insensitive company, title, and city comparison.
- URL tracking parameters do not create duplicate records.
- Distinct jobs are not incorrectly merged.
- First-record retention is deterministic.
- Original source identity rules are preserved.
- No hardcoded solutions designed only to pass the visible tests.

Inspect the existing processing order and known duplicate limitations.

Do not silently change deduplication, filtering, or city normalization order unless an explicit official requirement proves that the existing behavior is incorrect.

Run the complete Python test suite:

.\.venv\Scripts\python.exe -m pytest -v

Verify all three original tests separately as well.

If any relevant edge case is missing, add focused regression coverage in a separate test file. Never edit the original tests.

Do not claim that unavailable company hidden tests have passed.

## 5. Phase 2 — Data pipeline and dataset audit

Inspect:

- data/jobs.json
- scripts/export_feed.py
- frontend/public/jobs.json
- tests/test_export_feed.py

Verify:

- Original dataset integrity.
- Actual raw record count.
- Actual deduplicated source identity count.
- Actual eligible fresher record count.
- Exported JSON matches fresher_feed(load()) exactly.
- Exported order is correct.
- All required fields are preserved.
- Every exported record satisfies the fresher eligibility rule.
- Every retained record comes from the original dataset.
- No fabricated job records exist.
- No cleaning logic is unnecessarily duplicated in JavaScript.

Run:

.\.venv\Scripts\python.exe scripts/export_feed.py

Run the exporter twice and compare the generated file hashes.

Previous expected SHA-256:
7a1f3f5d57974d124869021243889b9c7a2d39beede4400f0c68fde422c05704

Previous observed counts:

- Bengaluru: 24
- Gurugram: 29
- Hyderabad: 18
- Mumbai: 32
- New Delhi: 29
- Pune: 26
- Remote: 15
- Total: 173

Independently derive the actual counts. Do not hardcode them in production logic.

Investigate and explain any unexpected differences.

Verify missing input, invalid input, deterministic output, and path resolution behavior.

Preserve and honestly document the known source-data limitations:

- Conflicting duplicate records.
- First-record retention before eligibility filtering.
- Similar-looking listings after city alias normalization.
- Eligible records with Senior in their titles.

Do not remove these records merely to make the output look cleaner.

## 6. Phase 3 — Complete frontend source and functionality audit

Inspect every frontend source file, configuration file, package manifest, test file, stylesheet, and entry page.

Verify that the application uses the corrected Python-generated data.

Check all functionality:

- Initial job feed loading.
- Correct total results count.
- All job cards rendered in the expected order.
- Job title.
- Company name.
- Company initials.
- Normalized city.
- Experience text.
- Posted date.
- Dynamically derived city options.
- All cities option.
- Every individual city filter.
- Partial title search.
- Partial company search.
- Case-insensitive search.
- Whitespace trimming.
- Combined city and search filtering.
- Dynamic results count.
- Clear filters.
- No-results state.
- Loading state.
- Error state.
- Retry functionality.

Test actual filtering results against the exported JSON instead of relying solely on hardcoded expected counts.

Confirm that fictional job records are clearly identified as fictional.

Ensure there are no fake application actions, fabricated job information, misleading statistics, or broken interactive controls.

Do not add unnecessary features.

## 7. Phase 4 — Frontend testing, responsive design and accessibility

Run:

npm ci

npm test

npm run build

Execute these from the frontend directory.

Use the actual production build for browser testing.

Verify responsive behavior at:

- 320px
- 375px
- 390px
- 414px
- 768px
- 1024px
- 1280px
- 1440px
- 1920px

Inspect:

- Horizontal overflow.
- Text clipping.
- Long job titles and company names.
- Card alignment.
- Responsive grid behavior.
- Search and filter layout.
- Readability.
- Header and footer.
- Spacing and typography.
- Mobile usability.
- Touch target sizes.
- Keyboard navigation.
- Accessible labels.
- Visible focus indicators.
- Color contrast.
- Loading, empty and error states.
- Browser console errors.
- Failed network requests.

Verify that the accessibility fix from Phase 4 is still present.

If browser automation is available, capture actual desktop and mobile screenshots.

Use additional browsers only if already available and practical. Do not spend excessive time installing new testing infrastructure.

Report physical-device, cross-browser, or assistive-technology testing as unverified if it was not performed.

## 8. Performance and dependency audit

Review:

- Production JavaScript and CSS bundle sizes.
- Unnecessary dependencies.
- Unnecessary network requests.
- Rendering performance.
- Build warnings.
- Browser console warnings.
- Broken assets.

Run npm audit and report the actual result.

Do not run npm audit fix --force or introduce risky dependency upgrades.

If Lighthouse or an equivalent tool is already available, perform a lightweight performance and accessibility audit.

Report actual scores only. Never invent performance metrics.

## 9. Security and public repository audit

Inspect all tracked project files.

Check for:

- API keys.
- Access tokens.
- Passwords.
- Credentials.
- Private configuration.
- Environment secrets.
- Sensitive personal information.
- Unnecessary machine-specific paths.
- Unsafe HTML injection.
- Unsafe rendering of dataset content.
- Unnecessary dependencies.

Verify that .gitignore correctly excludes:

- .venv
- node_modules
- dist
- .vercel
- __pycache__
- pytest caches
- environment secrets
- temporary files

Confirm that the required generated frontend/public/jobs.json and package-lock.json remain tracked.

Inspect:

git status -sb

git remote -v

git log --oneline

git ls-files

Verify:

- Correct Git repository root.
- Correct origin remote.
- main branch.
- Public GitHub visibility.
- Local and remote branch synchronization.
- All required source files are published.
- No unwanted local artifacts are published.
- Existing commit history remains intact.

Do not delete or rewrite the 12 previously published commits.

## 10. Documentation and submission audit

Review:

- README.md
- ISSUE.md
- NOTES.md
- AI_PROMPTS.md

README.md must contain accurate and reproducible instructions for:

- Project overview.
- Selected Frontend Track.
- Python environment setup.
- Python tests.
- Data generation.
- Frontend installation.
- Frontend development server.
- Frontend tests.
- Production build.
- Known limitations.

Add or verify the actual GitHub and live deployment links in the README where useful.

NOTES.md must remain within the official maximum of 10 lines.

Ensure NOTES.md clearly states:

- What originally broke.
- What was changed.
- What was discarded or excluded.
- Relevant limitations, where space permits.

Do not modify ISSUE.md or original protected files unnecessarily.

Verify that AI_PROMPTS.md accurately records the AI prompts actually used.

Append this exact final audit prompt to AI_PROMPTS.md.

Do not fabricate prompt history, test history, authorship, or elapsed development time.

If any previously used AI prompts are unavailable, disclose that rather than inventing them.

## 11. Live production Vercel audit

Open the actual deployed URL:

https://jobfolio-one.vercel.app/

Verify that the website is publicly accessible without authentication.

Check:

- HTTP status.
- HTTPS availability.
- Production page rendering.
- JavaScript and CSS asset loading.
- Public jobs.json availability.
- Exported JSON matching the verified local feed.
- Initial listing count.
- Every city filter.
- Search functionality.
- Combined filtering.
- Clear filters.
- Empty state.
- Mobile responsiveness.
- Browser console errors.
- Network failures.
- Broken links.
- Public access in a clean browser session.

Verify that the live website corresponds to the current GitHub source.

If Vercel deployment metadata is accessible, compare its commit with GitHub main.

If deployment metadata is unavailable, verify the hosted content and disclose that the exact deployed commit could not be independently confirmed.

Do not treat HTTP 200 alone as proof that the application works.

If network restrictions prevent live testing, clearly report NOT VERIFIED and provide the manual checks required.

## 12. Safe fixes policy

If any genuine issue is discovered:

1. Reproduce the issue.
2. Identify its root cause.
3. Explain why it matters.
4. Apply the smallest appropriate fix.
5. Add or update relevant regression tests if needed.
6. Re-run all Python tests.
7. Re-run all frontend tests.
8. Re-run the production build.
9. Recheck the affected browser functionality.
10. Verify that no existing functionality has regressed.

Only fix real bugs, official requirement gaps, security problems, reproducibility issues, and meaningful usability defects.

Do not perform speculative refactoring or redesign the website.

Do not add:

- Backend API.
- Database.
- Authentication.
- Login or signup.
- New pages.
- AI features.
- Unnecessary packages.
- Unrequested product functionality.

Preserve the existing working project.

Do not chase cosmetic perfection or spend excessive time. The original hiring assignment is time-boxed to 60–90 minutes.

## 13. Git commits and GitHub push

You are authorized to commit and push verified audit-related changes to the existing public GitHub repository.

Before committing:

- Review git diff.
- Verify protected file integrity.
- Verify all tests and production build pass.
- Review the exact files to be staged.
- Check for credentials and private information.

Create meaningful conventional commits based on the actual changes.

Examples, only when applicable:

- fix: resolve final feed validation issue
- fix: improve frontend filter accessibility
- test: cover verified feed edge cases
- docs: add production deployment and verification details
- docs: record final pre-submission audit prompt

Do not create commits for changes that were not made.

If no code fixes are required, do not modify working application code. Commit only legitimate documentation updates and the actual audit prompt.

Push the verified commits to:

origin main

Never force-push, rewrite Git history, change the remote repository, or create another repository.

Verify that local main and remote main match after pushing.

If authentication fails or the remote has unexpected conflicting changes, stop and report the blocker. Do not request credentials in chat.

## 14. Post-push Vercel verification

If changes were pushed, check whether Vercel automatically deployed the new main commit.

Verify the latest public production deployment.

Recheck the affected functionality and the complete basic smoke-test flow.

If automatic deployment did not occur or the latest deployment failed, report the actual status and provide exact recovery instructions.

Do not claim the deployment succeeded without evidence.

Do not use paid services.

## 15. Final release acceptance criteria

The project is READY FOR SUBMISSION only when:

- All mandatory official requirements are satisfied.
- All three original tests pass.
- All current Python tests pass.
- All current frontend tests pass.
- Original protected files remain unchanged.
- Production build succeeds.
- Data pipeline is reproducible.
- Frontend functionality works.
- Public GitHub repository is accessible.
- Latest verified changes are published.
- Live production website is accessible and functional.
- NOTES.md is within 10 lines.
- AI prompts are honestly documented.
- No known submission-blocking bugs remain.

If any mandatory requirement cannot be verified, report CONDITIONAL READINESS or NOT READY as appropriate.

Do not claim 100% correctness or guarantee hiring selection.

## 16. Final report

Provide a concise but complete evidence-based report containing:

A. OVERALL VERDICT
- PASS, PARTIAL PASS, or FAIL.
- READY FOR SUBMISSION, CONDITIONAL READINESS, or NOT READY.

B. OFFICIAL REQUIREMENT MATRIX
- Every requirement.
- Implementation evidence.
- Actual test result.
- Status.

C. PHASE-WISE VERIFICATION
- Phase 0: Setup and environment.
- Phase 1: Python bug fixes.
- Phase 2: Dataset and export pipeline.
- Phase 3: Frontend functionality.
- Phase 4: Testing, responsiveness, accessibility and security.
- Phase 5: GitHub publishing.
- Production deployment.

D. ACTUAL TEST RESULTS
- Original Python tests.
- Additional Python tests.
- Frontend tests.
- Production build.
- Browser checks.
- Responsive checks.
- Dependency audit.
- Dataset integrity.

E. DISCOVERED ISSUES
For each issue:
- Severity.
- Root cause.
- Fix.
- Verification evidence.

F. FILE CHANGES
- Files inspected.
- Files changed.
- Reason for each change.

G. GIT AND RELEASE STATUS
- New commits, if any.
- Actual commit hashes.
- Commit messages.
- Latest remote commit.
- Clean working-tree status.
- Push result.
- Vercel deployment result.

H. FINAL SUBMISSION LINKS
- Public GitHub repository.
- Public live website.
- AI_PROMPTS.md location.
- NOTES.md location.

I. HONEST LIMITATIONS
- Unavailable hidden tests.
- Unverified testing areas.
- Known dataset limitations.
- Any network or deployment verification blockers.

J. FINAL SUBMISSION SUMMARY
Prepare a short factual explanation of:
- What broke.
- How it was fixed.
- What frontend was built.
- How it was tested.
- How AI was used.
- What remains limited or unverified.

Never fabricate evidence, test results, screenshots, commits, deployment results, or completion claims.

Do not submit the hiring form.

STOP AFTER THE COMPLETE FINAL AUDIT, VERIFIED FIXES, GITHUB PUSH, AND PRODUCTION RECHECK.

Wait for my explicit approval before final submission.
