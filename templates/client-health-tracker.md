# Client Health Tracker — paste-ready

One row per client. The Client Health Scan (03) fills Score / Status / Next action each week.

| Client | MRR | Last touch | Score | Status | Next action | Priority |
|--------|-----|-----------|-------|--------|-------------|----------|
|  |  |  |  |  |  |  |

**Status values:** Healthy · Watch · At Risk · Expansion

**How to use**
- Update **Last touch** whenever you talk to the client (this drives the score heavily).
- After the weekly scan, paste in the new **Score / Status / Next action**.
- Any **At Risk** or **Expansion** row → run prompt `04-retention-expansion-plays.md` for that client.

CSV header: `client,mrr,last_touch,score,status,next_action,priority`
