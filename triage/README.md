# Triage of ignored URLs

This directory holds the notes of a daily review of new entries in `ignored-urls.txt`. Each run runs `hcli plugin lint` on the new URLs. It keeps a log in `triage/<date>.md` and keeps hints for plugin authors in `triage/drafts/`. Each log gives the last `v1` commit that it reviewed. The next run starts from that commit.

The review sorts each URL into one of two groups. An author mistake is an archive that tries to be a plugin but fails validation, while no release of that plugin is in the index. These get a draft hint. Expected noise needs no follow-up: releases from before the author added `ida-plugin.json`, extra assets next to a valid release, and source zips of repositories that publish valid release zips.
