"""Unit tests for src.year_extractor regression fixes."""

from src.year_extractor import extract_content_year


def test_ignores_wordpub_copyright_year():
    heading = (
        "WordPub\nBECE\nMathematics\nPast Questions & Answers\n2014\n"
        "© 2018 Word Publishers. All rights reserved\n"
        "JUNE 2014\n"
    )
    res = extract_content_year(b"", ".docx", text_context="Mathematics_2022_Maths-2014.docx", heading_text=heading)
    assert res.year == 2014
    assert res.source == "heading_explicit"


def test_ignores_blog_publish_date_stamp():
    heading = (
        "Posted on April 2, 2024\n"
        "2012 BECE ICT Pasco Questions with Answers\n"
    )
    res = extract_content_year(b"", ".txt", text_context="Computing_ICT_2012.txt", heading_text=heading)
    assert res.year == 2012
    assert res.source == "heading_explicit"


def test_matches_glued_month_and_year():
    heading = "Solve BECE Computing Questions & Answers - Palm & Cedar Feb2026\n"
    res = extract_content_year(b"", ".txt", text_context="Computing_ICT_GhLearner.txt", heading_text=heading)
    assert res.year == 2026
    assert res.source == "heading_explicit"


def test_matches_short_month_abbrev():
    heading = "Suberb Mock Dec 2025 Computing Paper 1"
    res = extract_content_year(b"", ".txt", text_context="mock.txt", heading_text=heading)
    assert res.year == 2025
    assert res.source == "heading_explicit"


def test_strips_leading_upload_year_in_filename_fallback():
    res = extract_content_year(
        b"",
        ".pdf",
        text_context="Mathematics_2026_2025-BECE-Core-Mathematics_65292860.pdf",
        heading_text="",
    )
    assert res.year == 2025
    assert res.source == "filename_fallback"


def test_strips_wp_upload_path_in_filename_fallback():
    res = extract_content_year(
        b"",
        ".pdf",
        text_context="https://colemanpublications.com/wp-content/uploads/2026/01/2025-BECE-Computing.pdf",
        heading_text="",
    )
    assert res.year == 2025
    assert res.source == "filename_fallback"


def test_range_max_still_works():
    heading = "WordPub BECE Mathematics Past Questions 1990 - 2012\n© 2016 Word Publishers."
    res = extract_content_year(b"", ".pdf", text_context="Mathematics_2022_1990-2013.pdf", heading_text=heading)
    assert res.year == 2012
    assert res.source == "heading_range_max"


def test_ocr_mangled_year_still_works():
    heading = "BECE MOCK SCHEME\n2O2T\n"
    res = extract_content_year(b"", ".pdf", text_context="uc_f7c5c685.pdf", heading_text=heading)
    assert res.year == 2021
    assert res.source == "heading_generic"


def test_wordpub_generic_only_ignores_copyright():
    heading = "WordPub\nPast Questions\n2017\n© 2018 Word Publishers. All rights reserved\n"
    res = extract_content_year(b"", ".docx", text_context="Maths-2017.docx", heading_text=heading)
    assert res.year == 2017
    assert res.source == "heading_generic"
