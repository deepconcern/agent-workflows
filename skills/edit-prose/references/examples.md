# Check the contract before shortening it

- “The worker may retry when appropriate.” Keep the permission. Ask which failures qualify and when it must stop. “Retry three times” invents both a requirement and a limit.
- “The robust new save path should prevent data loss.” If a test only verifies disk-full propagation, say “Save reports a full disk to the caller. Recovery after interruption remains untested.”
- Remove “increment the index” beside an increment. Keep “Preserve row positions because bookmarks store indices” when the consumer confirms that constraint. If a branch reorders rows, flag the conflict before editing.
