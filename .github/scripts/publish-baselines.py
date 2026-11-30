"""Plan a component review and stage its validated screenshot updates."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


PLATFORMS = ("web", "linux", "windows", "android", "ios")
PNG_NAME = re.compile(r"[a-z0-9][a-z0-9-]*\.png")


def plan():
    component = os.environ["COMPONENT"]
    requested = os.environ["PLATFORM"]
    platforms = PLATFORMS if requested == "all" else (requested,)
    expected = {}
    for platform in platforms:
        result = subprocess.check_output([
            sys.executable, "source/scripts/ui-baseline/run.py", "list",
            "--platform", platform, "--component", component,
        ])
        names = sorted(
            f"{case['name']}-{profile}-{theme}.png"
            for case in json.loads(result)
            for profile in case["profiles"]
            for theme in case["themes"]
        )
        if names:
            expected[platform] = names
    if not expected:
        raise SystemExit(f"No planned cases for {component} on {requested}")
    revision = os.environ["GITHUB_SHA"]
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise SystemExit("Invalid approved baseline revision")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"platforms={json.dumps(list(expected))}", file=output)
        print(f"expected={json.dumps(expected)}", file=output)
        print(f"revision={revision}", file=output)


def publish():
    from PIL import Image, ImageChops

    root = Path(os.environ["REPORTS"])
    expected = json.loads(os.environ["EXPECTED"])
    revision = os.environ["REVISION"]
    source = os.environ["SOURCE_SHA"]
    component = os.environ["COMPONENT"]
    if not expected or not set(expected) <= set(PLATFORMS):
        raise SystemExit("Invalid publication platforms")
    candidates = {}
    for platform, names in expected.items():
        if not names or len(names) != len(set(names)) or not all(PNG_NAME.fullmatch(name) for name in names):
            raise SystemExit(f"Invalid screenshot paths for {platform}")
        folder = root / f"{platform}-ui-report"
        report = json.loads((folder / "result.json").read_text())
        run = report["run"]
        if (run["platform"], run["mode"], run["checkout"], run["baseline"]) != (platform, "review", source, revision):
            raise SystemExit(f"Review provenance mismatch for {platform}")
        approved = sorted(f"{row['name']}.png" for row in report["cases"] if row["status"] == "review"
                          and row["case"].split("/", 1)[0] == component)
        if report["issues"] or len(report["cases"]) != len(names) or approved != sorted(names):
            raise SystemExit(f"Incomplete candidate review for {platform}")
        for name in names:
            candidate = folder / "candidate" / name
            if candidate.read_bytes() != (folder / "actual" / name).read_bytes():
                raise SystemExit(f"Candidate differs from first capture: {platform}/{name}")
            with Image.open(candidate) as first, Image.open(folder / "repeat" / name) as second:
                if (first.format != "PNG" or second.format != "PNG" or first.size != second.size
                        or ImageChops.difference(first.convert("RGB"), second.convert("RGB")).getbbox()):
                    raise SystemExit(f"Candidate failed repeatability: {platform}/{name}")
            candidates[Path(platform) / name] = candidate
    paths = [str(path) for path in candidates]
    if subprocess.run(["git", "diff", "--quiet", revision, "HEAD", "--", *paths]).returncode:
        raise SystemExit("Selected baselines changed during review. Review the current revision again.")
    for destination, candidate in candidates.items():
        destination.parent.mkdir(exist_ok=True)
        shutil.copyfile(candidate, destination)
    for platform in expected:
        folder = Path(platform)
        images = sorted(folder.glob("*.png"))
        lines = [f"# {platform} UI baselines", "", *[f"- [{image.stem}]({image.name})" for image in images], ""]
        index = folder / "Index.md"
        index.write_text("\n".join(lines))
        paths.append(str(index))
    subprocess.run(["git", "add", "--", *paths], check=True)


if __name__ == "__main__":
    {"plan": plan, "publish": publish}[sys.argv[1]]()
