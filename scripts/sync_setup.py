"""Refresh known installer names only. Fail on missing assets or changed firmware format."""
import base64
import json
from pathlib import Path
import re
import subprocess

PLAYERS = Path("docs/players")
OUTPUT = Path("docs/assets/setup.json")
# Device, OS, CPU, files. Keep setup requirements separate from downloadable builds.
PACKAGES = {
    "switch-patcher": [("Nintendo Switch", "", "", "OpenPak-Switch-Patcher-Boot-{}.zip OpenPak-Switch-Patcher-{}.nsp")],
    "harbor": [
        ("Harbor", "Windows", "x64", "harbor-{}-windows-x86_64.zip"),
        ("Harbor", "Windows", "ARM64", "harbor-{}-windows-arm64.zip"),
        ("Harbor", "macOS", "Apple silicon", "harbor-{}-macos-arm64.dmg"),
        ("Harbor", "Linux", "x86_64", "harbor-{}-linux-x86_64.tar.zst"),
        ("Harbor", "Linux", "ARM64", "harbor-{}-linux-aarch64.tar.zst"),
        ("Harbor", "Android", "ARM64", "harbor-{}-android-legacy.apk"),
    ],
    "app": [("Companion app", "Android", cpu, f"app-{cpu}-release.apk")
            for cpu in ("arm64-v8a", "armeabi-v7a", "x86_64")],
    "ds-patcher": [("Nintendo DS", "", "", "OpenPak-DS-Patcher.nds")],
    "3ds-patcher": [("Nintendo 3DS", "", "", "nimbus.cia")],
    "wiiu-patcher": [("Wii U", "", "", "Inkay-openpak.wms")],
    "wii-patcher": [("Wii", "", "", "openpak-wfc-launcher.dol")],
    "ps3-patcher": [("PlayStation 3", "", "", "OpenPak-PS3-Patcher-{}.pkg")],
    "quay": [("Quay", os, cpu, f"quay-bin-{os.lower()}-{arch}-{{}}.zip")
             for os, cpu, arch in [("Windows","x64","x64"), ("macOS","Intel","x86_64"),
                                   ("macOS","Apple silicon","arm64"), ("Linux","x64","x64"),
                                   ("Linux","ARM","arm")]],
    "marina": [("Marina", os, cpu, "dolphin-openpak-{}-" + suffix)
               for os, cpu, suffix in [("Android","","android.apk"), ("Windows","x64","windows-x64.zip"),
                                        ("macOS","Apple silicon","macos-arm64.zip"), ("Linux","x86_64","linux-x86_64.tar.gz")]],
}


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", "repos/openpak/" + path]))


def check_switch_guides(readme, saves):
    # These requirements change independently of the general firmware list.
    guide = (PLAYERS / "setup/switch.md").read_text()
    boot = re.search(r"\[hekate\]\([^)]+\) \(([^)]+)\), \[(Atmosphère [\d.]+)\].*?\(corrected build (`[a-f0-9]+`)\)", readme)
    if not boot:
        raise ValueError("Check tagged hekate and Atmosphère requirements")
    hekate, atmosphere, build = boot.groups()
    required = ", ".join("v" + pair for pair in hekate.split(", "))
    if required not in " ".join(guide.split()) or f"**{atmosphere}** (corrected build {build})" not in guide:
        raise ValueError("Update Switch setup boot requirements from the patcher README")
    gate = re.search(r"Firmware gate\.\*\* .*?reports ([\d., or]+)\. The", saves)
    if not gate or f"On firmware **{gate[1]}**" not in guide or (
        f"Switch (firmware {gate[1]})" not in (PLAYERS / "cloud-saves.md").read_text()
    ):
        raise ValueError("Review Save Data Cloud firmware in both player guides")


def main():
    choices = []
    for repo, options in PACKAGES.items():
        release = api(repo + "/releases/latest")
        tag = release["tag_name"]
        if not re.fullmatch(r"v?\d+(?:\.\d+){1,3}", tag):
            raise ValueError(f"Review unexpected {repo} tag {tag!r}")
        names = {a["name"] for a in release["assets"] if a["state"] == "uploaded" and a["size"] > 0}
        for device, os, cpu, files in options:
            assets = [file.format(tag) for file in files.split()]
            if not names.issuperset(assets):
                raise ValueError(f"{repo} {tag} missing {set(assets) - names}")
            choices.append(dict(repo=repo, tag=tag, device=device, os=os, cpu=cpu, files=assets))
        if repo == "switch-patcher":
            readme = base64.b64decode(api(repo + "/contents/README.md?ref=" + tag)["content"]).decode()
            version = r"\d+\.\d+\.\d+"
            matches = re.findall(r"and firmware (" + version + r"(?:, " + version + r")* or " + version + r")\.", readme)
            if len(matches) != 1:
                raise ValueError("Check tagged Switch Patcher firmware requirements")
            firmware = matches[0]
            saves = api(repo + "/contents/docs/save-data-cloud.md?ref=" + tag)
            check_switch_guides(readme, base64.b64decode(saves["content"]).decode())
    old = json.loads(OUTPUT.read_text())["firmware"] if OUTPUT.exists() else "22.5.0, 23.0.0, 23.0.1, 23.5.0 or 23.6.0"
    updates = {}
    for file, count in [("setup/switch.md", 2), ("start-here.md", 1), ("troubleshooting.md", 2)]:
        path = PLAYERS / file
        text = path.read_text()
        if text.replace("`", "").count(old) != count:
            raise ValueError(f"Firmware list drift in {file}")
        def quoted(s):
            return re.sub(version, lambda m: "`" + m[0] + "`", s)
        updates[path] = text.replace(quoted(old), quoted(firmware)).replace(old, firmware)
    for path, text in updates.items():
        path.write_text(text)
    OUTPUT.write_text(json.dumps(dict(firmware=firmware, choices=choices), indent=2) + "\n")


if __name__ == "__main__":
    main()
