import argparse
import filecmp
import shutil
import sys
from pathlib import Path

HOSTS = {
    "abacus": ".abacusai/skills",
    "codex": ".agents/skills",
    "claude": ".claude/skills",
}

parser = argparse.ArgumentParser(description="Copy canonical skills to host discovery folders.")
parser.add_argument("--host", choices=(*HOSTS.keys(), "all"), required=True)
parser.add_argument("--target", type=Path, default=None, help="Target repo root (defaults to this repository).")
parser.add_argument("--skills", nargs="+", default=None, help="Optional subset of skill names to sync.")
parser.add_argument("--write", action="store_true", help="Copy missing skill files.")
parser.add_argument("--force", action="store_true", help="Replace differing copies when used with --write.")
args = parser.parse_args()
if args.force and not args.write:
    parser.error("--force requires --write")

source_root = Path(__file__).resolve().parent.parent
target_root = args.target.resolve() if args.target else source_root

all_skills = {
    p.name: p
    for p in sorted((source_root / "skills").iterdir())
    if p.is_dir() and (p / "SKILL.md").is_file()
}
if args.skills:
    unknown = [name for name in args.skills if name not in all_skills]
    if unknown:
        parser.error("unknown skill(s): " + ", ".join(unknown))
    skills = [all_skills[name] for name in args.skills]
else:
    skills = list(all_skills.values())

hosts = HOSTS if args.host == "all" else {args.host: HOSTS[args.host]}
issues = []
for host, folder in hosts.items():
    for skill in skills:
        source = skill / "SKILL.md"
        target = target_root / folder / skill.name / "SKILL.md"
        label = host + ":" + skill.name
        if not target.exists():
            if args.write:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
                print("copied " + label)
            else:
                print("missing " + label)
                issues.append(label)
        elif filecmp.cmp(source, target, shallow=False):
            print("current " + label)
        elif args.write and args.force:
            shutil.copy2(source, target)
            print("updated " + label)
        else:
            print("conflict " + label + " (review or use --write --force)")
            issues.append(label)
if issues:
    sys.exit(1)
print("Selected host copies match canonical skills.")
