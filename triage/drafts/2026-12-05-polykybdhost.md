Hint to the author of thpoll83/PolyKybdHost

Hi, the Hex-Rays plugin repository found the IDA plugin in your repository, but it cannot index it yet. The file `ida-plugin/ida-plugin.json` (commit a5c081b) has an author entry with a name and no email. The metadata format requires an "email" field in each entry of "authors". To make the plugin appear in the repository, add an email address to the author entry, for example:

    "authors": [
      { "name": "PolyKybd", "email": "<your address, or your GitHub noreply address>" }
    ]

The repository finds plugins from the archives of GitHub releases and of commits. A GitHub release whose zip asset holds the `ida-plugin` directory gives users a versioned download. You can check an archive before you publish it with `hcli plugin lint <path-or-url-to-zip>`.
