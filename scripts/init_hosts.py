#!/usr/bin/env python3
"""Developer/CI fixture utility; user initialization uses fufu-neko init.

Requires Python 3.11+. Default/--check is read-only. Use --apply to write.
Unknown host paths require --skills-dir (and optionally --instructions).
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
try:
    import tomllib
except ModuleNotFoundError:
    raise SystemExit("Python 3.11+ required; run with py -3.11 (or a newer Python).")

SKILL = Path(__file__).resolve().parents[1] / "fufu-neko"
BEGIN = "<!-- fufu-neko:ask BEGIN -->"
END = "<!-- fufu-neko:ask END -->"
FLAG = "default_mode_request_user_input"
TOOLS = {"codex": "request_user_input", "claude-code": "AskUserQuestion"}


def ask_block(host: str) -> str:
    target = f"`{TOOLS[host]}`" if host in TOOLS else "the capability-matched native question tool"
    return (
        f"{BEGIN}\n"
        f"When the fufu-neko skill needs user dialogue or a decision, bind ASK to {target} "
        "when exposed and allowed by the current host. Follow SKILL.md ASK binding and the tool schema. "
        "Do not silently ask in text while an allowed native tool is available. "
        "If absent or rejected for availability/policy, explain once and use the host-permitted text fallback. "
        "Rebind after mode/tool changes. Higher-priority host restrictions still apply. "
        "Do not manufacture approval gates for authorized work. "
        "`fufu probe` only reports binding/status/reason; detection is not a verified call.\n"
        f"{END}\n"
    )


def upsert_block(old: str, block: str) -> str:
    if old.count(BEGIN) != old.count(END) or old.count(BEGIN) > 1:
        raise ValueError("malformed/duplicate ASK markers; repair them before applying")
    if BEGIN in old:
        start, end = old.index(BEGIN), old.index(END)
        if end < start:
            raise ValueError("ASK markers are reversed")
        end += len(END)
        if old[end:end + 2] == "\r\n":
            end += 2
        elif old[end:end + 1] == "\n":
            end += 1
        return old[:start] + block + old[end:]
    return old + ("" if not old else "\n" if old.endswith("\n") else "\n\n") + block


def enable_codex_flag(old: str) -> str:
    """Conservatively edit only [features]; parse before/after to preserve values."""
    parsed = tomllib.loads(old)
    features = parsed.get("features", {})
    if not isinstance(features, dict):
        raise ValueError("features is not a TOML table")
    if features.get(FLAG) is True:
        return old
    # Inline/dotted/quoted tables are valid TOML, but cannot safely be patched
    # with this section editor. Preserve them and report a manual edit.
    section = re.search(r"(?m)^\s*\[features\][ \t]*(?:#[^\r\n]*)?\r?$", old)
    line = f"{FLAG} = true\n"
    if section:
        tail = old[section.end():]
        next_section = re.search(r"(?m)^\s*\[", tail)
        end = section.end() + (next_section.start() if next_section else len(tail))
        body = old[section.end():end]
        key = re.compile(rf"(?m)^[ \t]*{FLAG}[ \t]*=[^\r\n]*")
        if key.search(body):
            body = key.sub(f"{FLAG} = true", body, count=1)
        else:
            body = "\n" + line + body.lstrip("\r\n")
        new = old[:section.end()] + body + old[end:]
    elif "features" in parsed:
        raise ValueError("inline/dotted/quoted features table: enable the flag manually")
    else:
        new = old + ("\n\n" if old else "") + "[features]\n" + line
    expected = dict(parsed)
    expected["features"] = {**features, FLAG: True}
    if tomllib.loads(new) != expected:
        raise ValueError("config edit would change unrelated values")
    return new


def flag_support(executable: str) -> str:
    # npm installs an extensionless POSIX shim beside codex.cmd on Windows.
    # subprocess cannot execute that shim; use the matching Windows launcher.
    resolved = shutil.which(executable) or executable
    if os.name == "nt" and not Path(resolved).suffix:
        windows_launcher = Path(str(resolved) + ".cmd")
        if windows_launcher.is_file():
            resolved = str(windows_launcher)
    try:
        result = subprocess.run([resolved, "features", "list"], capture_output=True,
                                text=True, timeout=15, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    if result.returncode:
        return "unknown"
    for line in result.stdout.splitlines():
        parts = line.split()
        if parts and parts[0] == FLAG:
            return "removed" if "removed" in parts or "deprecated" in parts else "supported"
    return "unsupported"


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8-sig") if path.exists() else ""


def safe_target(path: Path) -> None:
    for ancestor in (path, *path.parents):
        if ancestor.is_symlink() or getattr(ancestor, "is_junction", lambda: False)():
            raise ValueError(f"linked target: {path}; update its source explicitly")


def commit(changes: list[tuple[Path, bytes]], backup_root: Path) -> None:
    """Keep unique backups outside skill discovery; replace each file atomically."""
    backup = backup_root / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    for index, (path, data) in enumerate(changes):
        safe_target(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            backup.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, backup / f"{index}-{path.name}")
            with (backup / "manifest.txt").open("a", encoding="utf-8") as manifest:
                manifest.write(f"{index}-{path.name}\t{path}\n")
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temp = Path(stream.name)
            stream.write(data)
        try:
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)
    if backup.exists():
        print(f"Backups: {backup}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=["auto", "codex", "claude-code", "workbuddy", "teleagent", "generic"], default="auto")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    parser.add_argument("--home", type=Path, help="test/alternate home; ignores CODEX_HOME")
    parser.add_argument("--skills-dir", type=Path, help="verified host skill root")
    parser.add_argument("--instructions", type=Path, help="verified always-loaded instruction file")
    parser.add_argument("--enable-codex-ask", action="store_true", help="opt in to the supported experimental flag")
    parser.add_argument("--codex-bin", default="codex")
    args = parser.parse_args()
    if args.host == "auto" and (args.skills_dir or args.instructions):
        parser.error("explicit paths require an explicit --host")
    if args.enable_codex_ask and args.host != "codex":
        parser.error("--enable-codex-ask requires --host codex")
    home = (args.home or Path.home()).resolve()
    codex_home = home / ".codex" if args.home else Path(os.environ.get("CODEX_HOME") or home / ".codex")
    known = {
        "codex": (codex_home, home / ".agents" / "skills", codex_home / "AGENTS.md"),
        "claude-code": (home / ".claude", home / ".claude" / "skills", home / ".claude" / "CLAUDE.md"),
        "workbuddy": (home / ".workbuddy", None, None),
        "teleagent": (home / ".config" / "TeleAgent", None, None),
        "generic": (None, None, None),
    }
    hosts = [args.host] if args.host != "auto" else [h for h, (d, _, _) in known.items() if d and d.is_dir()]
    if not hosts:
        print("No known host directory found. Supply --host generic --skills-dir <verified path>.")
    changes: list[tuple[Path, bytes]] = []
    try:
        for host in hosts:
            _, skills, instructions = known[host]
            skills, instructions = args.skills_dir or skills, args.instructions or instructions
            print(f"[{host}] ASK hint: {TOOLS.get(host, 'match live tool description')}; runtime untested")
            if skills:
                dest = skills.resolve() / "fufu-neko"
                safe_target(skills)
                safe_target(dest)
                if dest == SKILL.resolve() or SKILL.resolve() in dest.parents or dest in SKILL.resolve().parents:
                    raise ValueError("installation target overlaps source")
                count = 0
                for source in sorted(SKILL.rglob("*")):
                    if not source.is_file() or "__pycache__" in source.parts or source.suffix in {".pyc", ".pyo"}:
                        continue
                    relative = source.relative_to(SKILL)
                    if relative.parts[0] == "soul" and relative.as_posix() not in {"soul/core.md", "soul/voice.md"}:
                        continue
                    target, data = dest / relative, source.read_bytes()
                    safe_target(target)
                    if not target.exists() or target.read_bytes() != data:
                        changes.append((target, data))
                        count += 1
                print(f"  skill: {count} files need update (extra installed files preserved)")
            else:
                print("  skill: path unverified; supply --skills-dir")
            if instructions:
                safe_target(instructions)
                old = read(instructions)
                new = upsert_block(old, ask_block(host))
                if old != new:
                    changes.append((instructions, new.encode("utf-8")))
                print(f"  instructions: {'needs update' if old != new else 'ok'}")
            else:
                print("  instructions: path unverified; relying on SKILL.md")
            if host == "codex":
                support = flag_support(args.codex_bin)
                print(f"  Default-mode flag support: {support}")
                config = codex_home / "config.toml"
                features = tomllib.loads(read(config)).get("features", {})
                if not isinstance(features, dict):
                    raise ValueError("features is not a TOML table")
                configured = features.get(FLAG, False)
                print(f"  configured Default-mode flag: {configured is True} (not proof of live tool access)")
                if args.enable_codex_ask:
                    if support != "supported":
                        raise ValueError("installed Codex does not confirm flag support; no files changed")
                    safe_target(config)
                    old = read(config)
                    new = enable_codex_flag(old)
                    if old != new:
                        changes.append((config, new.encode("utf-8")))
                    print(f"  flag: {'needs update' if old != new else 'enabled'}")
        if args.apply:
            commit(changes, home / ".fufu-neko" / "backups")
            print(f"Applied {len(changes)} file updates.")
        else:
            print(f"Read-only check: {len(changes)} proposed file updates; use --apply to write.")
        print("Next: fresh target-host session, invoke Fufu, then fufu probe. Verify ASK with a real decision and tool events.")
        return 0
    except (OSError, ValueError) as exc:
        # Do not print parser source fragments or captured CLI config output.
        detail = "invalid TOML; repair config before retrying" if isinstance(exc, tomllib.TOMLDecodeError) else str(exc)
        print(f"ERROR: {detail}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
