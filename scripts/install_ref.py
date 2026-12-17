# The argument for `hcli plugin install` for each plugin of the (community)
# HCLI index: hcli matches names case-insensitively and refuses a bare name
# shared by several plugins, so a shared name becomes `name@host`.

from collections import Counter


def install_refs(plugins: list[tuple[str, str]]) -> dict[tuple[str, str], str]:
    """Map each (name, host) to its install reference."""
    counts = Counter(name.lower() for name, _ in plugins)
    return {
        (name, host): f"{name}@{host}" if counts[name.lower()] > 1 else name
        for name, host in plugins
    }
