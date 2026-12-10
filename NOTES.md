# Implementation Notes

1. Fixed case-sensitive city alias normalization.
2. Fixed experience parsing to identify the minimum years required.
3. Fixed duplicate detection to ignore text capitalization differences.
4. Added `search()` with city, role and fresher filters.
5. Added newest-first sorting using `posted_on`.
6. Built a FastAPI GET `/jobs` endpoint returning JSON.
7. Verified all 3 original tests and additional search checks.
8. Used FastAPI and Uvicorn for the HTTP API.
9. Discarded unnecessary refactoring to preserve existing functionality.