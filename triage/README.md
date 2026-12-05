# Triage of ignored URLs

This directory holds the notes of a daily review of new entries in `ignored-urls.txt`. Each run runs `hcli plugin lint` on the new URLs. It keeps a log in `triage/<date>.md` and keeps hints for plugin authors in `triage/drafts/`. Each log gives the last `v1` commit that it reviewed. The next run starts from that commit.

The review sorts each URL into one of two groups. An author mistake is an archive that tries to be a plugin but fails validation, while no release of that plugin is in the index. These get a draft hint. Expected noise needs no follow-up: releases from before the author added `ida-plugin.json`, extra assets next to a valid release, and source zips of repositories that publish valid release zips.

The proxy of a cloud session returns 403 for codeload.github.com URLs of repositories that are not attached to the session. To lint such a commit zip, fetch the commit with `git fetch --depth 1 https://github.com/<owner>/<repo> <sha>` into an empty repository, build the zip with `git archive --format=zip --prefix=<owner>-<repo>-<sha7>/ -o <file> <sha>`, and run `hcli plugin lint <file>`. Before you decide that a plugin has no release in the index, search `plugin-repository.json` for the repository URL with no output limit.

The report of each run gives complete URLs that open in a browser. For each author mistake, it gives the URL of the plugin's GitHub repository, for example `https://github.com/<owner>/<repo>`, and the URL of the new draft, in the form `https://github.com/HexRaysSA/plugin-repository/blob/claude/triage-ignored-urls/triage/drafts/<file>.md`. It also gives the URL of the log of the run.

When a hint is reported to the plugin's repository, the log of its run records this. A later run that finds the same defect in the same plugin does not write a new draft. It writes in its log that the defect is already reported, and it reports a mistake only when the defect is new.
