#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/midmar"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/midmar" --title "Reviewed BLUP implementation" --label "roadmap" --body "Scope: implement Reviewed BLUP implementation for Midmar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/midmar" --title "RFID adapter" --label "roadmap" --body "Scope: implement RFID adapter for Midmar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/midmar" --title "ECAHO scoring rules versioning" --label "roadmap" --body "Scope: implement ECAHO scoring rules versioning for Midmar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/midmar" --title "farm sync conflict resolution" --label "roadmap" --body "Scope: implement farm sync conflict resolution for Midmar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/midmar" --title "photo comparison accessibility" --label "roadmap" --body "Scope: implement photo comparison accessibility for Midmar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
