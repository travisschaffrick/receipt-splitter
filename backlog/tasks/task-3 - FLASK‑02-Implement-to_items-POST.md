---
id: TASK-3
title: FLASK‑02 Implement /to_items POST
status: To Do
assignee: []
created_date: '2026-12-13T22:19:26Z'
labels: []
dependencies: []
priority: medium
type: task
ordinal: 3000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Accept a payload that contains a single string of tab-separated items, split it, construct Item objects, and return JSON.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 1. Client sends {"userInput":"Apple 2 1.5	Banana 1 0.5 0.5"} → 200 OK.
- [ ] #2 2. Response body is {"items":[{"title":"Apple","quantity":2,"price_each":1.5,"price_tot":3},{"title":"Banana","quantity":1,"price_each":0.5,"price_tot":0.5}]}
- [ ] #3 3. If userInput is missing or empty → 400 with {"error":"Missing userInput"}.
- [ ] #4 4. If parsing fails → 400 with {"error":"Invalid format: <details>"}
<!-- AC:END -->
