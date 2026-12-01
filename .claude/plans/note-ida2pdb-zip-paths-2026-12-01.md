Hi, thank you for packaging ida2pdb for the IDA Plugin Manager. The indexer of the Hex-Rays plugin repository rejects the release assets v1.0.0 and v1.0.1 (`ida2pdb.zip`), so ida2pdb does not show in the plugin repository.

The cause is the path separator in the zip file. The entries use backslashes, for example `ida2pdb-1.0.1\ida2pdb.dll`. The zip specification (APPNOTE 4.4.17) requires forward slashes, so other tools read each entry as one flat file name and not as a file in a directory. HCLI finds `ida-plugin.json` but cannot find `ida2pdb.dll` next to it.

    $ hcli plugin lint https://github.com/kweatherman/ida2pdb/releases/download/v1.0.1/ida2pdb.zip
    Error: ida2pdb-1.0.1\ida-plugin.json: ida-plugin.json validation failed: ('missing native entry point: %s', 'ida2pdb')

Windows PowerShell 5.1 `Compress-Archive` writes backslashes. 7-Zip or Python `zipfile` write forward slashes. I repacked your v1.0.1 asset with forward slashes and made no other changes, and `hcli plugin lint` accepts it. Your `ida-plugin.json` is correct.

Please publish a new release with a fixed zip. The indexer does not download the v1.0.0 and v1.0.1 assets again, so a new release or a new asset name is necessary. We recommend that you run `hcli plugin lint` on the zip before each release.
