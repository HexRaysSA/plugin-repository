Hint to the author of yuyuko233/ScyllaHide-IDA9

Hi, thank you for adding an ida-plugin.json to ScyllaHide-IDA9. The Hex-Rays plugin repository found the release v1.4.769, but it cannot index the plugin yet. The ida-plugin.json in `ScyllaHide_IDA9.0_v1.4.769.zip`, in `ScyllaHide_IDA9.4_v1.4.769.zip` and in `ScyllaHideIDAProPlugin/ida-plugin.json` at commit 9642fa5 has three problems:

1. The metadata format requires "urls.repository".
2. It requires at least one entry in "authors" (or "maintainers") with an "email".
3. The archive contains only `ScyllaHideIDAProPlugin.dll`, a Windows x64 binary. Without "platforms", the repository expects a native entry point for each platform (`.so`, `.dylib` and `.dll`). Set "platforms" to `["windows-x86_64"]`.

The two zips are builds for different IDA versions, but both say `"idaVersions": ">=9.0"`. Give each zip the range that it supports, so that IDA users get the correct build. For example, for the 9.4 build:

    {
      "IDAMetadataDescriptorVersion": 1,
      "plugin": {
        "name": "ScyllaHide",
        "version": "1.4.769",
        "entryPoint": "ScyllaHideIDAProPlugin",
        "description": "Advanced usermode anti-anti-debugger plugin for IDA Pro 9.x",
        "idaVersions": ">=9.4",
        "platforms": ["windows-x86_64"],
        "urls": { "repository": "https://github.com/yuyuko233/ScyllaHide-IDA9" },
        "authors": [
          { "name": "yuyuko233", "email": "<your address, or your GitHub noreply address>" }
        ]
      }
    }

For the 9.0 build, use the range that you tested, for example `">=9.0,<=9.3"`. Keep "entryPoint" without the `.dll` extension. The "version" field is `1.4.0` now, but the release tag is `v1.4.769`. Use the same number in both, so that users can see which release they have. You can check an archive before you publish it with `hcli plugin lint <path-or-url-to-zip>`. The repository checks each new commit or release again on the next sync.
