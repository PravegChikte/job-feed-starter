- **What broke:**
  - `normalize_city` did a case-sensitive lookup in `CITY_ALIASES`, failing on `"Bangalore"`.
  - `min_years` returned `nums[-1]` (max years) instead of the lowest number, dropping `"0-2 yrs"` and `"1-3 years"` posts.
  - `dedupe` matched raw `(company, title, city)` strings, keeping case-variant duplicates.
  
- **What I changed:**
  - Lowercased inputs in `normalize_city` and `dedupe` (using normalized city names for alias-aware deduping).
  - Changed `min_years` to return `min(int(n) for n in nums)`.
  - Added `search()` in `jobfeed/feed.py` (newest-first) and exposed `GET /jobs` via FastAPI in `app.py`.
- **What I threw away:** Nothing removed; kept all original function signatures intact for hidden tests.