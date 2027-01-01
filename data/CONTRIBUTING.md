# Proposing a study

Start with a public description of the question, comparison and proposed materials. Keep participant files off public issues and pull requests.

1. Prepare a versioned study directory with a README, citation, study description, results, limitations, reproduction instructions and checksums. Record how observations relate to earlier releases.
2. Apply the [privacy review](PRIVACY.md) and verify the terms for every asset. Document which results can be checked using each file.
3. Check the final ZIPs in a separate workspace. Record the checks performed, failures and remaining gaps. Publish only approved attachments under their own study tag.
4. Add the approved study to [CATALOG.json](CATALOG.json). Each entry identifies `id`, `version`, `status`, `path` and the SHA-256 of the exact `STUDY.json` bytes. Use a one-level directory name containing letters, digits, underscores or hyphens.
5. Refresh the index and verify downloads through the Workbench. Give revised files a new version so older analyses retain their original sources.
