import unittest

from scripts.summarize_changes import compare_plugins_for_message, count_changes


def plugin(owner, *versions):
    return {
        "name": "example",
        "host": f"https://github.com/{owner}/example",
        "versions": {version: [{}] for version in versions},
    }


class TestSameNamePlugins(unittest.TestCase):
    def test_release_on_first_host(self):
        first = plugin("first", "1.0")
        second = plugin("second", "1.0")
        old = {"plugins": [first, second]}
        new = {"plugins": [plugin("first", "1.0", "1.1"), second]}

        self.assertEqual(count_changes(old, new)["releases_added"], 1)
        self.assertEqual(compare_plugins_for_message(old, new), [
            "## New releases", "- [example](https://github.com/first/example): 1.1",
        ])
        self.assertEqual(compare_plugins_for_message(old, {"plugins": [second, first]}), [])

    def test_second_host_can_enter_and_leave(self):
        first = plugin("first", "1.0")
        second = plugin("second", "2.0")
        one = {"plugins": [second]}
        both = {"plugins": [first, second]}

        self.assertEqual(count_changes(one, both)["plugins_added"], 1)
        self.assertEqual(compare_plugins_for_message(one, both), [
            "## New plugins", "- [example](https://github.com/first/example) (1.0)",
        ])
        self.assertEqual(count_changes(both, one)["plugins_removed"], 1)
        self.assertEqual(compare_plugins_for_message(both, one), [
            "## Removed plugins", "- [example](https://github.com/first/example)",
        ])

    def test_unique_plugin_can_still_change_hosts(self):
        old = {"plugins": [plugin("first", "1.0")]}
        new = {"plugins": [plugin("second", "1.0")]}
        self.assertEqual(compare_plugins_for_message(old, new), [
            "## Changes", "- [example](https://github.com/second/example):",
            "  - host changed: first/example → second/example",
        ])
