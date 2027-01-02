"""Writes build_info.py and BUILD.txt with the time of the last change (UTC), the same value in every build job."""
import os
import subprocess

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
stamp = subprocess.check_output(["git", "log", "-1", "--format=%cd", "--date=format-local:%Y%m%d-%H%M%S"],
                                cwd=here, env=dict(os.environ, TZ="UTC")).decode().strip()
with open(os.path.join(here, "build_info.py"), "w", encoding="utf-8") as f:
    f.write(f'BUILD = "{stamp}"\n')
with open(os.path.join(here, "BUILD.txt"), "w", encoding="utf-8") as f:
    f.write(stamp + "\n")
print("build", stamp)

# V1.8.0: the exe properties (Windows, right click > Properties > Details) name the maker and carry a copyright line
import re, time
m = re.search(r'^APP_VERSION = "([\d.]+)"', open(os.path.join(here, "archive.py"), encoding="utf-8").read(), re.M)
ver = m.group(1) if m else "0.0.0"
nums = ", ".join((ver.split(".") + ["0", "0", "0", "0"])[:4])
with open(os.path.join(here, "version_info.txt"), "w", encoding="utf-8") as f:
    f.write("""VSVersionInfo(
  ffi=FixedFileInfo(filevers=(%s), prodvers=(%s), mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),
  kids=[StringFileInfo([StringTable('040904B0', [
      StringStruct('CompanyName', 'EIGER VISUALS'),
      StringStruct('FileDescription', 'Property Investor by EIGER VISUALS V%s'),
      StringStruct('FileVersion', '%s'),
      StringStruct('LegalCopyright', 'Copyright %s EIGER VISUALS. All rights reserved.'),
      StringStruct('ProductName', 'Property Investor'),
      StringStruct('ProductVersion', '%s')])]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])])]
)
""" % (nums, nums, ver, ver, time.strftime("%Y"), ver))
print("version_info", ver)
