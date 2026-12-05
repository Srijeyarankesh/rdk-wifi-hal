"""The repurposed private role of the HAL, taken from the production sources for the repurposed VAP
tests: its name and log macros (wifi_hal_priv.h) and its predicates (wifi_hal_nl80211_utils.c).
The tests compile it in place of wifi_hal_priv.h, which needs the hostapd headers."""
from pathlib import Path
import re

repo = Path(__file__).resolve().parents[2]


def define(text, name):
    """The #define of name, with its continuation lines."""
    return re.search(r"^#define %s\b(?:.*\\\n)*.*\n" % re.escape(name), text, re.M).group(0)


def function(text, name):
    """The definition of name; it ends at the closing brace at column 0."""
    start = text.index("bool " + name + "(")
    return text[start:text.index("\n}\n", start) + 3]


priv = (repo / "src/wifi_hal_priv.h").read_text()
utils = (repo / "src/wifi_hal_nl80211_utils.c").read_text()
ROLE_SOURCE = ("#include <stdbool.h>\n#include <string.h>\n#include \"wifi_hal.h\"\n" +
               "".join(define(priv, name) for name in (
                   "WIFI_REPURPOSED_PRIVATE_2G_NAME", "WIFI_REPURPOSED_LOG_TAG",
                   "wifi_hal_repurposed_info", "wifi_hal_repurposed_error")) +
               "".join(function(utils, name) for name in (
                   "wifi_hal_is_private_2g_target", "wifi_hal_is_repurposed_private_2g",
                   "wifi_hal_repurposed_private_2g_valid")))
