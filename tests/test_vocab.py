# Copyright (C) 2026 Julie C. Libarkin
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Addresses and file-format names in oem/vocab.py."""

import pytest

from oem import vocab


@pytest.mark.parametrize(
    ("kind", "record_id", "slug"),
    [
        ("instruments", "gci", "gci"),
        ("frameworks", "tpb", "tpb"),
        ("constructs", "sense_of_belonging", "sense-of-belonging"),
        ("instruments", "math_sense_of_belonging", "math-sense-of-belonging"),
    ],
)
def test_library_page_url(kind, record_id, slug):
    assert vocab.library_page_url(kind, record_id) == (
        f"https://stemedplus.github.io/humeta-library/{kind}/{slug}/"
    )


def test_project_file_format_does_not_overlap_legacy_formats():
    assert vocab.PROJECT_FILE_FORMAT not in vocab.LEGACY_PROJECT_FILE_FORMATS
    assert len(set(vocab.LEGACY_PROJECT_FILE_FORMATS)) == len(vocab.LEGACY_PROJECT_FILE_FORMATS)
