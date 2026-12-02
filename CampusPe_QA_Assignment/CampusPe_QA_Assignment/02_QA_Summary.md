# Final QA Summary - CampusPe Pre-production

**Status: preliminary.** Items marked "Agent-observed" in the workbook are confirmed only when "Verified by me" = Yes.

## Critical / high-impact issues (to confirm before submit)
1. No visible feedback on Sign In / Sign Up / Forgot Password errors (BUG-01).
2. "Ask CampusPe anything..." search box shows no observable effect and fires no Fetch/XHR (BUG-04); may be feature-flagged in pre-prod.
3. Filter sidebar overlaps job cards at 768x1024 (BUG-05).

## Other issues
- 17 of 35 footer links are `#` placeholders (BUG-02).
- "Explore Colleges" leads to `/coming-soon/college` (BUG-03).
- Job-card truncation on mobile (BUG-06); contrast failures reported by Lighthouse (BUG-07).

## Observations (not defects until verified)
- `/api/jobs/live` returned 20 records (`limit=20`); the UI header shows 4,304 jobs. The source of the total is not yet identified.
- Lighthouse (agent-reported, Jobs/mobile): Performance 39, Accessibility 91, Best Practices 73, SEO 61. Other pages/devices not run. A low SEO score on a pre-prod site is expected if indexing is disabled.

## Blocked / Not executed
- Employer and College Admin role testing (no accounts).
- Authenticated storage/session review; logout then Back; session persistence after refresh.
- Sign-up special-character and over-length tests.
- Lighthouse on homepage and desktop.
- Real job applications and payments (out of scope by rules).

## Security observations
Only a guest session was inspected (`__zs_uid = 0`); no conclusions about token storage or cookie flags can be drawn.

## Limitations
Single account/session, pre-prod only, initial exploration was AI-assisted, and several findings still need manual confirmation with screenshots.

## Recommendations
1. Show inline validation and server error messages on all auth forms.
2. Make the search box work, or label it as unavailable.
3. Use a collapsible filter drawer on tablet/mobile.
4. Replace or hide placeholder links.
5. Fix contrast issues and reduce main-thread blocking.
6. Expose a total-count field in the jobs API; add API input-validation tests.

## Production-readiness
Not production-ready on current evidence (unfinished flows and missing auth feedback). Final verdict after manual confirmation.
