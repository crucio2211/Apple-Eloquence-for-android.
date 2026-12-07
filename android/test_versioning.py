"""Check Apple Eloquence release version ordering."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
manifest = ET.parse(root / 'android/AndroidManifest.xml').getroot()
android = '{http://schemas.android.com/apk/res/android}'
version = manifest.get(android + 'versionName')
code = int(manifest.get(android + 'versionCode'))
match = re.fullmatch(r'(\d+)\.(\d+)\.(\d+)', version or '')
assert match, version
major, minor, patch = map(int, match.groups())
# UpdateData.candidate() adds a 10,000,000 release epoch to 1.1+ versions, so
# 2.0.0 is 12,000,000 and 2.1.0 is 12,010,000. Installed 1.2.6 clients use the
# same formula when comparing versions, which keeps newer releases ordered.
base = major * 1_000_000 + minor * 10_000 + patch
expected = base + 10_000_000 if (major, minor) >= (1, 1) else base
assert code == expected, (version, code, expected)
assert code > 11_020_006, 'must be newer than the installed 1.2.6 version code'
print(f'Android version {version}: code {code}; release ordering checked')
