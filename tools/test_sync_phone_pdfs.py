"""Regression tests for tools/sync_phone_pdfs.py (case-insensitive /sdcard safety)."""
from __future__ import annotations

import pathlib

import pytest

from tools.sync_phone_pdfs import build_manifest, plan_sync


def test_plan_sync_same_hash_case_rename_does_not_prune() -> None:
    manifest = {"/sdcard/root/03-Mathematics-Lessons/Lesson_02_and_SSNIT.pdf": pathlib.Path("a.pdf")}
    local_hashes = {"/sdcard/root/03-Mathematics-Lessons/Lesson_02_and_SSNIT.pdf": "hash_same"}
    phone_hashes = {"/sdcard/root/03-Mathematics-Lessons/Lesson_02_And_SSNIT.pdf": "hash_same"}

    plan = plan_sync(manifest, local_hashes, phone_hashes, set(), no_prune=False)

    assert plan.up_to_date == 0
    assert plan.to_case_rename == [
        (
            "/sdcard/root/03-Mathematics-Lessons/Lesson_02_And_SSNIT.pdf",
            "/sdcard/root/03-Mathematics-Lessons/Lesson_02_and_SSNIT.pdf",
            "hash_same",
        )
    ]
    assert plan.to_relocate == []
    assert plan.to_pre_remove == []
    assert plan.to_push == []
    assert plan.to_prune == []


def test_plan_sync_changed_hash_case_variant_pre_removes_instead_of_pruning() -> None:
    dst = "/sdcard/root/03-Mathematics-Lessons/Lesson_02_Taxes_Depreciation_and_SSNIT.pdf"
    old_case = "/sdcard/root/03-Mathematics-Lessons/Lesson_02_Taxes_Depreciation_And_SSNIT.pdf"
    manifest = {dst: pathlib.Path("local.pdf")}
    local_hashes = {dst: "hash_new"}
    phone_hashes = {old_case: "hash_old"}

    plan = plan_sync(manifest, local_hashes, phone_hashes, set(), no_prune=False)

    assert plan.to_case_rename == []
    assert plan.to_pre_remove == [old_case]
    assert plan.to_push == [(pathlib.Path("local.pdf"), dst, "hash_new")]
    assert plan.to_prune == []


def test_plan_sync_relocate_with_case_twin_destination_and_stale_prune() -> None:
    dst = "/sdcard/root/05-CAD-Lessons/Lesson_29.pdf"
    old_dst_case = "/sdcard/root/05-CAD-Lessons/lesson_29.pdf"
    old_loc = "/sdcard/root/05-CAD-Lessons/Old_Location.pdf"
    stale = "/sdcard/root/05-CAD-Lessons/Deleted_Lesson.pdf"
    manifest = {dst: pathlib.Path("l29.pdf")}
    local_hashes = {dst: "hash_l29"}
    phone_hashes = {
        old_dst_case: "hash_stale_version",
        old_loc: "hash_l29",
        stale: "hash_deleted",
    }

    plan = plan_sync(manifest, local_hashes, phone_hashes, set(), no_prune=False)

    assert plan.to_relocate == [(old_loc, dst, "hash_l29")]
    assert plan.to_pre_remove == [old_dst_case]
    assert plan.to_push == []
    assert plan.to_prune == [stale, old_loc]


def test_plan_sync_preserves_case_variant_of_preserved_mock() -> None:
    preserved = {"/sdcard/root/06-BECE-and-Mock-Exams/Staralex-Sample-Mock/CAD_Mock2.pdf"}
    phone_hashes = {
        "/sdcard/root/06-BECE-and-Mock-Exams/Staralex-Sample-Mock/cad_mock2.pdf": "hash_mock",
        "/sdcard/root/06-BECE-and-Mock-Exams/Staralex-Sample-Mock/Obsolete.pdf": "hash_old",
    }

    plan = plan_sync({}, {}, phone_hashes, preserved, no_prune=False)

    assert plan.to_prune == ["/sdcard/root/06-BECE-and-Mock-Exams/Staralex-Sample-Mock/Obsolete.pdf"]


def test_plan_sync_no_prune_flag_suppresses_stale_deletions() -> None:
    phone_hashes = {"/sdcard/root/05-CAD-Lessons/Old.pdf": "h1"}

    plan = plan_sync({}, {}, phone_hashes, set(), no_prune=True)

    assert plan.to_prune == []


def test_plan_sync_shared_source_for_case_rename_and_relocate() -> None:
    old_src = "/sdcard/root/a/Shared_File.pdf"
    dst_case = "/sdcard/root/a/shared_file.pdf"
    dst_copy = "/sdcard/root/b/Copy.pdf"
    manifest = {
        dst_case: pathlib.Path("one.pdf"),
        dst_copy: pathlib.Path("two.pdf"),
    }
    local_hashes = {dst_case: "h_shared", dst_copy: "h_shared"}
    phone_hashes = {old_src: "h_shared"}

    plan = plan_sync(manifest, local_hashes, phone_hashes, set(), no_prune=False)

    assert plan.to_case_rename == [(old_src, dst_case, "h_shared")]
    assert plan.to_relocate == [(old_src, dst_copy, "h_shared")]
    assert plan.to_pre_remove == []
    assert plan.to_prune == []


def test_build_manifest_detects_case_insensitive_destination_collision(tmp_path: pathlib.Path) -> None:
    # Two distinct repo folders mapping to the same case-insensitive CAD destination
    dir_a = tmp_path / "CAD" / "Music" / "Grade9" / "Lesson-A"
    dir_b = tmp_path / "CAD" / "Music" / "Grade9" / "Lesson-B"
    dir_a.mkdir(parents=True)
    dir_b.mkdir(parents=True)
    (dir_a / "Lesson_22_Concert.pdf").write_bytes(b"%PDF-1.4 A")
    (dir_b / "lesson_22_concert.pdf").write_bytes(b"%PDF-1.4 B")

    with pytest.raises(ValueError, match="Case-insensitive destination path collision"):
        build_manifest(tmp_path, "/sdcard/StaralexSchoolStudies")
