import pytest

from oem import vocab


@pytest.mark.parametrize(
    ("kind", "record_id", "page"),
    [
        ("instruments", "sense_of_belonging", "instruments/sense-of-belonging/"),
        ("frameworks", "self_determination_theory", "frameworks/self-determination-theory/"),
        ("constructs", "belonging", "constructs/belonging/"),
    ],
)
def test_library_page_url(kind, record_id, page):
    assert vocab.library_page_url(kind, record_id) == vocab.LIBRARY_SITE_URL + page


def test_project_file_formats_do_not_overlap():
    assert vocab.PROJECT_FILE_FORMAT not in vocab.LEGACY_PROJECT_FILE_FORMATS
    assert len(set(vocab.LEGACY_PROJECT_FILE_FORMATS)) == len(
        vocab.LEGACY_PROJECT_FILE_FORMATS
    )
