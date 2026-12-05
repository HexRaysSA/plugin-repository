Hint to the author of Pistonight/catppuccin-ida

Hi, thank you for adding an ida-plugin.json to catppuccin-ida. The Hex-Rays plugin repository found your v0.3.0 release, but it cannot index it yet. The release archive catppuccin-ida-v0.3.0.zip contains plugins/catppuccin/ida-plugin.json, and that file has an author entry with a name and no email. The metadata format requires an "email" field in each entry of "authors". To make the next release appear in the repository, add an email address to the author entry, for example:

    "authors": [
      { "name": "Pistonight", "email": "<your address, or your GitHub noreply address>" }
    ]

You can check an archive before you publish it with `hcli plugin lint <path-or-url-to-zip>`. A new release has a new URL, so the repository checks it again on the next sync.
