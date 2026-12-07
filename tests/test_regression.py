import pytest

from jobfeed.feed import dedupe, fresher_feed, is_fresher, min_years, normalize_city


@pytest.mark.parametrize(("city", "expected"), [
    ("  BANGALORE ", "Bengaluru"),
    ("gUrGaOn", "Gurugram"),
    ("\tDELHI", "New Delhi"),
    ("nAvI MuMbAi ", "Mumbai"),
    ("  puNE ", "Pune"),
])
def test_normalize_city(city, expected):
    assert normalize_city(city) == expected


@pytest.mark.parametrize(("experience", "minimum", "eligible"), [
    ("0 to 1 year", 0, True),
    ("1-3 years", 1, True),
    ("2-10 years", 2, False),
    ("3 years preferred, 1-2 years accepted", 1, True),
    ("Freshers welcome", 0, True),
    ("INTERNSHIP", 0, True),
    ("Unspecified", None, False),
    ("", None, False),
])
def test_experience_and_eligibility(experience, minimum, eligible):
    assert min_years(experience) == minimum
    assert is_fresher({"experience": experience}) == eligible


@pytest.fixture
def job():
    return dict(company="Acme", title="Analyst", city="Pune", url="https://jobs.example/1")


def test_dedupe_retains_first_record_and_input_order(job):
    other = dict(job, title="Designer")
    copy = dict(job, company="ACME", title="analyst", city="pUnE", id="later")
    assert dedupe([job, other, copy]) == [job, other]
    assert dedupe([copy, other, job]) == [copy, other]


def test_tracking_parameters_do_not_split_duplicates(job):
    tracked = dict(job, url=job["url"] + "?utm_source=feed&utm_medium=email")
    assert dedupe([tracked, job]) == [tracked]


@pytest.mark.parametrize(("field", "value"), [
    ("company", "Beta"),
    ("title", "Designer"),
    ("city", "Mumbai"),
])
def test_distinct_jobs_can_share_a_url(job, field, value):
    other = {**job, field: value}
    assert dedupe([job, other]) == [job, other]


def test_feed_resolves_duplicates_before_eligibility(job):
    first = dict(job, experience="3-5 years")
    later = dict(job, experience="Fresher")
    assert fresher_feed([first, later]) == []
    assert fresher_feed([later, first]) == [later]
