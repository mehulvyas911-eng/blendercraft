#!/usr/bin/env python3
"""Install Blender Art Director into one or more agent skill directories."""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path

TARGETS = {
    "cursor": Path(".cursor/skills"),
    "claude": Path(".claude/skills"),
    "codex": Path(".agents/skills"),
    "kiro": Path(".kiro/skills"),
}
SKILL = Path(".agents/skills/blender-art-director")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=[*TARGETS, "all"], default="all")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project root")
    parser.add_argument("--force", action="store_true", help="Replace an existing installed copy")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / SKILL
    if not (source / "SKILL.md").is_file():
        raise SystemExit(f"Canonical skill not found: {source}")
    clients = TARGETS if args.client == "all" else {args.client: TARGETS[args.client]}
    for client, root in clients.items():
        target = args.project.expanduser().resolve() / root / "blender-art-director"
        if target.exists():
            if not args.force:
                print(f"SKIP {client}: {target} exists (use --force to replace)")
                continue
            shutil.rmtree(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target)
        print(f"Installed {client}: {target}")

if __name__ == "__main__":
    main()
