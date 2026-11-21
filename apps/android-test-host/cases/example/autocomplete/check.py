"""Exercise the installed proof through Android UI input and inspect its view tree."""

import os
from pathlib import Path
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET


SDK = Path(os.environ.get("ANDROID_HOME", Path.home() / "Library/Android/sdk"))
ADB = [str(SDK / "platform-tools/adb"), "-s", sys.argv[1]]
APP = "org.uicontracts.testhost"
DUMP = "/data/local/tmp/ui-contracts-autocomplete.xml"


def adb(*args):
    return subprocess.check_output([*ADB, *args], text=True, timeout=45)


def nodes():
    adb("shell", "uiautomator", "dump", DUMP)
    return list(ET.fromstring(adb("shell", "cat", DUMP)).iter("node"))


def find(tree, *, text=None, widget=None):
    return next(node for node in tree if
                (text is None or node.get("text") == text) and
                (widget is None or node.get("class") == widget))


def tap(node):
    left, top, right, bottom = map(int, re.findall(r"\d+", node.attrib["bounds"]))
    adb("shell", "input", "tap", str((left + right) // 2), str((top + bottom) // 2))


def replace_query(tree, value):
    field = find(tree, widget="android.widget.EditText")
    tap(field)
    length = len(field.get("text", ""))
    # Move to the end and delete the existing text before typing.
    adb("shell", "input", "keyevent", "123")
    if length:
        adb("shell", "input", "keyevent", *(["67"] * length))
    adb("shell", "input", "text", value)


def main():
    adb("shell", "am", "start", "-S", "-W", "-n", f"{APP}/.MainActivity")
    deadline = time.monotonic() + 45
    while True:
        initial = nodes()
        if any(node.get("package") == APP for node in initial):
            break
        if time.monotonic() >= deadline:
            raise RuntimeError("Autocomplete-Proof did not open")
        time.sleep(1)
    pid = adb("shell", "pidof", APP).strip()
    find(initial, text="Stadt auswählen")
    find(initial, text="Bestätigter Schlüssel: —")

    tap(find(initial, widget="android.widget.EditText"))
    adb("shell", "input text b; input text e")
    time.sleep(2)
    results = nodes()
    find(results, text="Bern")
    assert all(node.get("text") != "Basel" for node in results)
    find(results, text="Bestätigter Schlüssel: —")
    tap(find(results, text="Bern"))
    selected = nodes()
    find(selected, text="Bestätigter Schlüssel: bern")
    find(selected, text="Ausgewählt: Bern.")

    replace_query(selected, "zug")
    disabled = nodes()
    assert find(disabled, text="Zug").get("enabled") == "false"
    tap(find(disabled, text="Zug"))
    still_disabled = nodes()
    find(still_disabled, text="Bestätigter Schlüssel: bern")
    tap(find(still_disabled, text="Suche schliessen"))
    cancelled = nodes()
    find(cancelled, text="Bestätigter Schlüssel: bern")
    assert all(node.get("text") != "Zug" or node.get("class") != "android.widget.Button"
               for node in cancelled)

    replace_query(cancelled, "qqq")
    empty = nodes()
    find(empty, text="Keine Städte gefunden.")
    replace_query(empty, "'!'")
    find(nodes(), text="Städte konnten nicht geladen werden.")

    events = adb("logcat", "-d", "--pid=" + pid, "-s", "UIContracts:I", "*:S")
    assert "stale:b" in events
    assert events.count("value-change:") == 1
    assert "value-change:bern" in events
    print("Android: latest response, selection event, disabled result, cancel, empty and error passed")


if __name__ == "__main__":
    main()
