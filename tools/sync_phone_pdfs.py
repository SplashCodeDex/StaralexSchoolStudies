#!/usr/bin/env python3
"""Incrementally sync StaralexSchoolStudies PDFs to an Android phone over ADB.

Usage:
    .venv\\Scripts\\python.exe tools\\sync_phone_pdfs.py
    .venv\\Scripts\\python.exe tools\\sync_phone_pdfs.py --dry-run
    .venv\\Scripts\\python.exe tools\\sync_phone_pdfs.py --export-mocks
    .venv\\Scripts\\python.exe tools\\sync_phone_pdfs.py --target 10.79.49.188:5555
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import os
import pathlib
import shlex
import shutil
import subprocess
import tempfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_TARGET = "10.79.49.188:5555"
DEFAULT_REMOTE_ROOT = "/sdcard/StaralexSchoolStudies"
SKIP_DIRS = {".venv", ".git", "__pycache__", "node_modules"}

DUPLICATE_CURRICULUM: dict[str, str] = {}

HARVESTED_SUBJ_MAP = {
    "Mathematics": "Mathematics",
    "Computing_ICT": "Computing-ICT",
    "CAD": "CAD",
}

MOCK_DOCX_SOURCES = [
    "BECE_MOCK_PAPERS/data/sample_mock_paper/cad_mock_set2/Staralex_CAD_Mock2_2027_Candidates_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/cad_mock_set2/Staralex_CAD_Mock2_2027_Marking_Scheme.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/cad_mock_set2/Staralex_CAD_Mock2_2027_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/computing/Staralex_Computing_Mock_2027_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/computing_mock_set2/Staralex_Computing_Mock2_2027_Candidates_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/computing_mock_set2/Staralex_Computing_Mock2_2027_Marking_Scheme.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/computing_mock_set2/Staralex_Computing_Mock2_2027_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/creative_arts_and_design/CDT_CAD_Staralex_Mock_Oct2026_Paper1and2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/maths_topic_mock_set1/Staralex_Mathematics_Mock_2027_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/maths_topic_mock_set2/Staralex_Mathematics_Mock2_2027_Candidates_Paper1_and_2.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/maths_topic_mock_set2/Staralex_Mathematics_Mock2_2027_Marking_Scheme.docx",
    "BECE_MOCK_PAPERS/data/sample_mock_paper/maths_topic_mock_set2/Staralex_Mathematics_Mock2_2027_Paper1_and_2.docx",
]


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def map_dest(rel: pathlib.Path) -> pathlib.Path | None:
    """Map a repo-relative PDF path to its organized destination under remote root."""
    parts = rel.parts
    name = rel.name
    if len(parts) == 2 and parts[0] in ("CAD", "Computing", "Mathematics"):
        return pathlib.Path("01-Lesson-Plans-and-Trackers") / name
    if parts[:2] == ("curriculum", "Upper-Primary"):
        return pathlib.Path("02-Curriculum-NaCCA/Upper-Primary-Maths") / name
    if parts[:2] == ("curriculum", "JHS-B7-B9"):
        return pathlib.Path("02-Curriculum-NaCCA/JHS-B7-B9") / name
    if parts[:3] == ("BECE_MOCK_PAPERS", "data", "curriculum"):
        return pathlib.Path("02-Curriculum-NaCCA/JHS-B7-B9") / name
    if parts[0] == "Upper-Primary" and "Lessons" in parts:
        return pathlib.Path("03-Mathematics-Lessons/Upper-Primary") / parts[1] / name
    if parts[0] == "Mathematics" and len(parts) >= 5:
        # Mathematics/<Strand>/Grade<7|8|9>/<Substrand>/<Lesson>/<file>.pdf
        strand, grade, substrand = parts[1], parts[2], parts[3]
        return pathlib.Path("03-Mathematics-Lessons") / strand / grade / substrand / name
    if parts[0] == "Computing" and len(parts) >= 4:
        # Computing/<Strand>/Grade<7|8|9>/<Lesson>/<file>.pdf
        strand, grade = parts[1], parts[2]
        return pathlib.Path("04-Computing-Lessons") / strand / grade / name
    if parts[0] == "CAD" and len(parts) >= 4:
        # CAD/<Section>/Grade<7|8|9>/<Lesson>/<file>.pdf
        section, grade = parts[1], parts[2]
        return pathlib.Path("05-CAD-Lessons") / section / grade / name
    if parts[:3] == ("BECE_MOCK_PAPERS", "data", "sample_mock_paper"):
        return pathlib.Path("06-BECE-and-Mock-Exams/Staralex-Sample-Mock") / name
    if parts[:3] == ("BECE_MOCK_PAPERS", "data", "harvested"):
        return pathlib.Path("06-BECE-and-Mock-Exams") / HARVESTED_SUBJ_MAP[parts[3]] / name
    raise ValueError(f"Unmapped PDF in repo: {rel}")


def build_manifest(repo_root: pathlib.Path, remote_root: str) -> dict[str, pathlib.Path]:
    """Discover all repo PDFs and return {remote_path: local_path}, verifying deduplication."""
    manifest: dict[str, pathlib.Path] = {}
    lower_seen: dict[str, str] = {}
    for root, dirs, files in os.walk(repo_root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fname in sorted(files):
            if not fname.lower().endswith(".pdf"):
                continue
            local = pathlib.Path(root) / fname
            rel = local.relative_to(repo_root)
            dst_rel = map_dest(rel)
            if dst_rel is None:
                rel_posix = rel.as_posix()
                dup_target = DUPLICATE_CURRICULUM.get(rel_posix)
                if not dup_target or sha256_file(local) != sha256_file(repo_root / dup_target):
                    raise ValueError(f"Unexpected or mismatched duplicate curriculum PDF: {rel_posix}")
                continue
            remote_path = f"{remote_root.rstrip('/')}/{dst_rel.as_posix()}"
            rp_lower = remote_path.lower()
            if remote_path in manifest:
                raise ValueError(f"Destination path collision: {remote_path}")
            if rp_lower in lower_seen:
                raise ValueError(
                    f"Case-insensitive destination path collision on /sdcard: "
                    f"{lower_seen[rp_lower]} vs {remote_path}"
                )
            lower_seen[rp_lower] = remote_path
            manifest[remote_path] = local
    return manifest


def export_mocks_via_word(repo_root: pathlib.Path, out_dir: pathlib.Path, remote_root: str) -> dict[str, pathlib.Path]:
    """Export the Staralex mock .docx files (Set 1 & Set 2) to PDF in out_dir using Word COM.

    Stages clean copies without sibling ~$ owner lock files, strips Zone.Identifier
    streams via Unblock-File, and uses OpenNoRepairDialog to avoid headless modal hangs.
    """
    existing_srcs = [repo_root / rel for rel in MOCK_DOCX_SOURCES if (repo_root / rel).exists()]
    if not existing_srcs:
        return {}
    stage_dir = out_dir / "_docx_stage"
    stage_dir.mkdir(parents=True, exist_ok=True)
    staged_list: list[str] = []
    for src in existing_srcs:
        staged = stage_dir / src.name
        shutil.copy2(src, staged)
        staged_list.append(str(staged.resolve()))
    ps = r"""
$ErrorActionPreference = 'Stop'
$outDir = [System.IO.Path]::GetFullPath($env:MOCK_OUT_DIR)
$srcs = $env:MOCK_SRCS -split '\|'
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
$w.ScreenUpdating = $false
$w.AutomationSecurity = 3
$w.Options.ConfirmConversions = $false
try {
    foreach ($src in $srcs) {
        $absSrc = [System.IO.Path]::GetFullPath($src)
        Unblock-File -Path $absSrc -ErrorAction SilentlyContinue
        $dst = [System.IO.Path]::GetFullPath((Join-Path $outDir ([System.IO.Path]::GetFileNameWithoutExtension($absSrc) + '.pdf')))
        $doc = $null
        try {
            $doc = $w.Documents.OpenNoRepairDialog($absSrc, $false, $true, $false)
            $doc.ExportAsFixedFormat($dst, 17)
        } finally {
            if ($doc) {
                $doc.Close($false)
                [System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
            }
        }
    }
} finally {
    if ($w) {
        $w.Quit()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
    }
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
}
"""
    env = os.environ.copy()
    env["MOCK_OUT_DIR"] = str(out_dir.resolve())
    env["MOCK_SRCS"] = "|".join(staged_list)
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], env=env, check=True, timeout=180)
    return {
        f"{remote_root.rstrip('/')}/06-BECE-and-Mock-Exams/Staralex-Sample-Mock/{p.name}": p
        for p in sorted(out_dir.glob("*.pdf"))
    }


def ensure_connected(target: str | None) -> str:
    r_devs = subprocess.run(["adb", "devices"], check=True, capture_output=True, text=True)
    online = [
        line.split("\t", 1)[0].strip()
        for line in r_devs.stdout.splitlines()[1:]
        if "\tdevice" in line
    ]
    if target and target in online:
        return target
    if not target and online:
        return online[0]
    cand = target or DEFAULT_TARGET
    if ":" in cand:
        subprocess.run(["adb", "connect", cand], capture_output=True, text=True, timeout=8)
    r = subprocess.run(["adb", "-s", cand, "get-state"], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip() == "device":
        return cand
    if online:
        return online[0]
    raise RuntimeError(f"ADB target {cand} not ready: {r.stderr.strip() or r.stdout.strip()}")


def fetch_phone_hashes(target: str, remote_root: str) -> dict[str, str]:
    cmd = f"mkdir -p {shlex.quote(remote_root)} && find {shlex.quote(remote_root)} -type f -print0 | xargs -0 -r sha256sum"
    r = subprocess.run(["adb", "-s", target, "shell", cmd], check=True, capture_output=True, text=True, encoding="utf-8")
    hashes: dict[str, str] = {}
    for line in r.stdout.splitlines():
        if "  " in line:
            h, path = line.split("  ", 1)
            hashes[path] = h
    return hashes


@dataclass(frozen=True)
class SyncPlan:
    to_relocate: list[tuple[str, str, str]]
    to_case_rename: list[tuple[str, str, str]]
    to_pre_remove: list[str]
    to_push: list[tuple[pathlib.Path, str, str]]
    to_prune: list[str]
    up_to_date: int


def plan_sync(
    manifest: dict[str, pathlib.Path],
    local_hashes: dict[str, str],
    phone_hashes: dict[str, str],
    preserved_mocks: set[str],
    *,
    no_prune: bool = False,
) -> SyncPlan:
    """Compute a case-insensitive-safe sync plan for Android /sdcard filesystems.

    Android /sdcard (FUSE/sdcardfs/exFAT) treats paths differing only in letter case
    as the same file. Therefore:
      - Identical-hash case-only renames use a two-step temp-file ``mv`` (``to_case_rename``)
        instead of ``cp`` + post-push ``rm``.
      - Changed-content case-only variants are removed *before* push/relocate
        (``to_pre_remove``) so the new target casing sticks without post-push deletion.
      - ``to_prune`` excludes any path whose ``.lower()`` matches ``allowed_remote``,
        guaranteeing post-push pruning can never delete a freshly pushed or kept file.
    """
    hash_to_existing: dict[str, str] = {}
    lower_to_phone: dict[str, list[str]] = {}
    for rpath, rhash in sorted(phone_hashes.items()):
        hash_to_existing.setdefault(rhash, rpath)
        lower_to_phone.setdefault(rpath.lower(), []).append(rpath)

    to_relocate: list[tuple[str, str, str]] = []
    to_case_rename: list[tuple[str, str, str]] = []
    to_pre_remove_set: set[str] = set()
    to_push: list[tuple[pathlib.Path, str, str]] = []
    up_to_date = 0

    for remote_path, local_path in sorted(manifest.items()):
        local_hash = local_hashes[remote_path]
        if phone_hashes.get(remote_path) == local_hash:
            up_to_date += 1
            continue

        case_twins = [rp for rp in lower_to_phone.get(remote_path.lower(), []) if rp != remote_path]
        same_hash_twin = next((rp for rp in case_twins if phone_hashes.get(rp) == local_hash), None)
        if same_hash_twin is not None:
            to_case_rename.append((same_hash_twin, remote_path, local_hash))
            for other in case_twins:
                if other != same_hash_twin:
                    to_pre_remove_set.add(other)
            continue

        existing_remote = hash_to_existing.get(local_hash)
        if existing_remote and existing_remote != remote_path and existing_remote.lower() != remote_path.lower():
            to_relocate.append((existing_remote, remote_path, local_hash))
            to_pre_remove_set.update(case_twins)
        else:
            to_push.append((local_path, remote_path, local_hash))
            to_pre_remove_set.update(case_twins)

    # Never pre-remove a path that is needed as a case-rename source
    case_rename_srcs = {src for src, _, _ in to_case_rename}
    to_pre_remove = sorted(to_pre_remove_set - case_rename_srcs)

    allowed_remote = set(manifest.keys()) | preserved_mocks
    allowed_lower = {rp.lower() for rp in allowed_remote}
    to_prune = (
        []
        if no_prune
        else sorted(
            rp
            for rp in phone_hashes
            if rp not in allowed_remote and rp.lower() not in allowed_lower
        )
    )

    return SyncPlan(
        to_relocate=to_relocate,
        to_case_rename=to_case_rename,
        to_pre_remove=to_pre_remove,
        to_push=to_push,
        to_prune=to_prune,
        up_to_date=up_to_date,
    )


def main() -> None:
    p = argparse.ArgumentParser(description="Sync StaralexSchoolStudies PDFs incrementally over ADB.")
    p.add_argument("--target", default=None, help=f"ADB serial or IP:port (auto-detects active device, fallback: {DEFAULT_TARGET})")
    p.add_argument("--remote-root", default=DEFAULT_REMOTE_ROOT, help=f"Remote folder (default: {DEFAULT_REMOTE_ROOT})")
    p.add_argument("--export-mocks", action="store_true", help="Also export and sync all Staralex mock .docx papers (Set 1 & Set 2) via Word")
    p.add_argument("--no-prune", action="store_true", help="Do not delete stale remote files or empty directories")
    p.add_argument("--dry-run", action="store_true", help="Print pending relocations, case renames, pushes, and prunes without modifying the phone")
    args = p.parse_args()

    manifest = build_manifest(REPO_ROOT, args.remote_root)
    preserved_mocks = {
        f"{args.remote_root.rstrip('/')}/06-BECE-and-Mock-Exams/Staralex-Sample-Mock/{pathlib.Path(s).stem}.pdf"
        for s in MOCK_DOCX_SOURCES
    }

    with tempfile.TemporaryDirectory(prefix="staralex_mocks_") as tmp:
        if args.export_mocks:
            manifest.update(export_mocks_via_word(REPO_ROOT, pathlib.Path(tmp), args.remote_root))

        target = ensure_connected(args.target)
        phone_hashes = fetch_phone_hashes(target, args.remote_root)
        local_hashes = {rp: sha256_file(lp) for rp, lp in manifest.items()}
        plan = plan_sync(manifest, local_hashes, phone_hashes, preserved_mocks, no_prune=args.no_prune)

        print(
            f"Target: {target} | Manifest: {len(manifest)} PDFs | Up-to-date: {plan.up_to_date} | "
            f"Relocate: {len(plan.to_relocate)} | Case-rename: {len(plan.to_case_rename)} | "
            f"Pre-remove case: {len(plan.to_pre_remove)} | To push: {len(plan.to_push)} | "
            f"To prune: {len(plan.to_prune)}"
        )
        if args.dry_run:
            for src_rp, dst_rp, _ in plan.to_relocate:
                print(f"  [RELOCATE] {src_rp} -> {dst_rp}")
            for src_rp, dst_rp, _ in plan.to_case_rename:
                print(f"  [CASE-RENAME] {src_rp} -> {dst_rp}")
            for rp in plan.to_pre_remove:
                print(f"  [PRE-REMOVE-CASE] {rp}")
            for local_path, remote_path, _ in plan.to_push:
                print(f"  [PUSH] {local_path} -> {remote_path}")
            for rp in plan.to_prune:
                print(f"  [PRUNE] {rp}")
            return

        all_target_dirs = sorted(
            {rp.rsplit("/", 1)[0] for _, rp, _ in plan.to_relocate}
            | {rp.rsplit("/", 1)[0] for _, rp, _ in plan.to_case_rename}
            | {rp.rsplit("/", 1)[0] for _, rp, _ in plan.to_push}
        )
        if all_target_dirs:
            subprocess.run(
                ["adb", "-s", target, "shell", "mkdir -p " + " ".join(shlex.quote(d) for d in all_target_dirs)],
                check=True,
            )

        # 1. Stage relocations first while all existing source files are still intact.
        #    If a destination has a case-variant twin on /sdcard, stage to a temp path first.
        pre_remove_lower = {rp.lower() for rp in plan.to_pre_remove}
        staged_relocates: list[tuple[str, str]] = []
        if plan.to_relocate:
            cp_steps: list[str] = []
            for src, dst, _ in plan.to_relocate:
                if dst.lower() in pre_remove_lower:
                    tmp_dst = f"{dst}.__sync_tmp__"
                    cp_steps.append(f"cp -f {shlex.quote(src)} {shlex.quote(tmp_dst)}")
                    staged_relocates.append((tmp_dst, dst))
                else:
                    cp_steps.append(f"cp -f {shlex.quote(src)} {shlex.quote(dst)}")
            subprocess.run(["adb", "-s", target, "shell", " && ".join(cp_steps)], check=True)

        # 2. Remove stale case-variant files *before* finalizing staged relocates and pushing
        #    so the exact target casing is created cleanly on case-insensitive /sdcard.
        if plan.to_pre_remove:
            pre_rm_cmd = "rm -f " + " ".join(shlex.quote(rp) for rp in plan.to_pre_remove)
            subprocess.run(["adb", "-s", target, "shell", pre_rm_cmd], check=True)
            for rp in plan.to_pre_remove:
                print(f"  [PRE-REMOVED-CASE] {rp}")

        if staged_relocates:
            mv_staged = " && ".join(f"mv -f {shlex.quote(tmp_p)} {shlex.quote(dst)}" for tmp_p, dst in staged_relocates)
            subprocess.run(["adb", "-s", target, "shell", mv_staged], check=True)

        for _, dst_rp, _ in plan.to_relocate:
            print(f"  [RELOCATED] {dst_rp}")

        # 3. Execute same-hash case-only renames atomically via an intermediate temp filename.
        if plan.to_case_rename:
            rename_steps: list[str] = []
            for src, dst, _ in plan.to_case_rename:
                tmp_rp = f"{src}.__case_tmp__"
                rename_steps.append(
                    f"mv -f {shlex.quote(src)} {shlex.quote(tmp_rp)} && "
                    f"mv -f {shlex.quote(tmp_rp)} {shlex.quote(dst)}"
                )
            subprocess.run(["adb", "-s", target, "shell", " && ".join(rename_steps)], check=True)
            for src_rp, dst_rp, _ in plan.to_case_rename:
                print(f"  [CASE-RENAMED] {src_rp} -> {dst_rp}")

        # 4. Push new or updated PDFs.
        for local_path, remote_path, _ in plan.to_push:
            rel_arg = os.path.relpath(local_path, REPO_ROOT) if local_path.is_relative_to(REPO_ROOT) else str(local_path)
            r = subprocess.run(["adb", "-s", target, "push", rel_arg, remote_path], cwd=REPO_ROOT, capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(f"Push failed for {local_path}: {r.stderr.strip() or r.stdout.strip()}")
            print(f"  [PUSHED] {remote_path}")

        # 5. Prune genuinely stale remote files (guaranteed never to case-collide with allowed_remote).
        if plan.to_prune:
            rm_cmd = "rm -f " + " ".join(shlex.quote(rp) for rp in plan.to_prune)
            subprocess.run(["adb", "-s", target, "shell", rm_cmd], check=True)
            for rp in plan.to_prune:
                print(f"  [PRUNED] {rp}")

        # Always sweep empty directories inside remote_root when pruning is enabled
        if not args.no_prune:
            empty_cmd = f"find {shlex.quote(args.remote_root)} -depth -type d -empty -delete"
            subprocess.run(["adb", "-s", target, "shell", empty_cmd], check=True)

        if plan.to_relocate or plan.to_case_rename or plan.to_pre_remove or plan.to_push or plan.to_prune:
            updated_hashes = fetch_phone_hashes(target, args.remote_root)
            verified_targets = (
                [(dst, h) for _, dst, h in plan.to_relocate]
                + [(dst, h) for _, dst, h in plan.to_case_rename]
                + [(dst, h) for _, dst, h in plan.to_push]
            )
            mismatched = [rp for rp, lh in verified_targets if updated_hashes.get(rp) != lh]
            if mismatched:
                raise RuntimeError(f"Checksum mismatch after sync: {mismatched}")
            print(
                f"Verified {len(plan.to_relocate)} relocated + {len(plan.to_case_rename)} case-renamed + "
                f"{len(plan.to_push)} pushed file(s) by SHA-256 (pruned {len(plan.to_prune)} stale file(s))."
            )


if __name__ == "__main__":
    main()
