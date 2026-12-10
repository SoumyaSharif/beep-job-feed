Beep Backend Assignment – AI Prompt & Assistance Log

1. Debugging the Existing Code

AI assistance requested:

- Identify and fix the three failing tests without modifying the provided tests.
- Explain case-insensitive city normalization.
- Correctly parse minimum experience requirements from ranges such as 0-2 yrs, 1-3 years and 5+ years.
- Improve duplicate detection to handle capitalization differences.

Code sections changed:

- normalize_city() – added case-insensitive alias matching and whitespace trimming.
- min_years() – added input validation and selected the lowest number from experience ranges.
- is_fresher() – used the minimum experience value to identify fresher-friendly jobs.
- dedupe() – normalized company, title and city values before checking for duplicates.

2. Inspecting the Job Data

I asked for guidance on inspecting the job records before implementing search functionality.

Command used: Get-Content .\data\jobs.json -TotalCount 60

Observed fields: id, title, company, city, experience, posted_on and url.

This helped identify the correct fields for filtering and sorting.

3. Implementing Search Functionality

AI assistance requested:

- Implement search with city, role and fresher filters.
- Filter jobs by city and role keywords.
- Apply fresher-only filtering by default.
- Sort results by posted date, newest first.

Added the search function to jobfeed/feed.py.

4\. Building the HTTP API

AI assistance requested:

- Expose search functionality through a GET /jobs endpoint using FastAPI.
- Support optional city and q query parameters.
- Return filtered job results as JSON.

Installed FastAPI and Uvicorn using pip.

Created app.py to connect FastAPI with the existing load and search functions.

5. Testing and Verification

- Ran the original test suite using python -m pytest -q.
- Result: 3 passed in 0.02s.
- Ran additional checks for fresher filtering, city filtering, role matching and newest-first sorting.
- Tested the API through [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs?utm_source=chatgpt.com).
- Verified that API requests completed successfully and returned the expected results.

6. Code Review and Improvements

I shared my final feed.py and app.py implementations for review.

Suggestions incorporated:

- Used optional type annotations for API query parameters.
- Added safe string handling for job titles during role matching.

7. Scope and Approach

- Preserved the existing project structure and test files.
- Avoided unnecessary refactoring.
- Used AI for debugging guidance, implementation suggestions and code review.
- Reviewed, tested and integrated the changes myself.