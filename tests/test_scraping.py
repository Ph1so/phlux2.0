"""Tests for phlux/scraping.py."""
import copy
import os
from datetime import datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
import pytz

from phlux.models import Company, ScrapeResult
from phlux.scraping import (
    MAX_PAGES,
    PRESETS,
    Actions,
    _paginate,
    board_of,
    expand_presets,
    get_board_jobs,
    load_company_data,
    process_jobs,
    scrape_company,
)
from phlux.boards import Posting


@pytest.fixture(autouse=True)
def no_lane_pause():
    with patch("phlux.scraping.ONE_AT_A_TIME_PAUSE_SECONDS", 0):
        yield


# ── Actions ───────────────────────────────────────────────────────────────────

class FakeButton:
    def __init__(self, attrs=None):
        self.attrs = attrs or {}

    def get_attribute(self, name):
        return self.attrs.get(name)


class FakePager:
    """A driver whose "next" button walks through *pages* of titles."""

    def __init__(self, pages, last_button=None):
        self.pages = pages
        self.index = 0
        self.last_button = last_button
        self.clicks = 0

    def find_elements(self, by, selector):
        if self.index < len(self.pages) - 1:
            return [FakeButton()]
        return [self.last_button] if self.last_button else []

    def execute_script(self, script, element):
        self.clicks += 1
        self.index = min(self.index + 1, len(self.pages) - 1)

    def collect(self):
        return self.pages[self.index]


@pytest.fixture(autouse=False)
def no_sleep():
    clock = iter(range(0, 10**6))
    with patch("phlux.scraping.time.sleep"), \
         patch("phlux.scraping.time.monotonic", side_effect=lambda: next(clock)):
        yield


@pytest.mark.usefixtures("no_sleep")
class TestPaginate:
    def test_collects_every_page_after_the_first(self):
        driver = FakePager([["a"], ["b"], ["c"]])
        assert _paginate(driver, "#next", driver.collect) == ["b", "c"]

    def test_single_page_has_nothing_to_add(self):
        driver = FakePager([["a"]])
        assert _paginate(driver, "#next", driver.collect) == []
        assert driver.clicks == 0

    def test_stops_at_disabled_button(self):
        driver = FakePager([["a"], ["b"]], last_button=FakeButton({"aria-disabled": "true"}))
        assert _paginate(driver, "#next", driver.collect) == ["b"]
        assert driver.clicks == 1

    def test_stops_when_click_leaves_page_unchanged(self):
        driver = FakePager([["a"], ["b"]], last_button=FakeButton())
        assert _paginate(driver, "#next", driver.collect) == ["b"]

    def test_waits_for_half_rendered_page_to_settle(self):
        driver = FakePager([["a"], ["b", "c"]])
        reads = iter([["a"], ["a", "b"], ["b", "c"], ["b", "c"]])
        assert _paginate(driver, "#next", lambda: next(reads)) == ["b", "c"]

    def test_respects_page_cap(self):
        driver = FakePager([[str(i)] for i in range(MAX_PAGES + 5)])
        assert len(_paginate(driver, "#next", driver.collect)) == MAX_PAGES - 1

    def test_workday_preset_paginates(self):
        assert "PAGINATE:" in PRESETS["workday"]


class TestActions:
    def test_get_type_css(self):
        assert Actions([]).get_type("CSS:.job-title") == "CSS"

    def test_get_type_click(self):
        assert Actions([]).get_type("CLICK:#load-more") == "CLICK"

    def test_get_type_filter(self):
        assert Actions([]).get_type("FILTER:intern") == "FILTER"

    def test_get_selector_basic(self):
        assert Actions([]).get_selector("CSS:.job-title") == ".job-title"

    def test_get_selector_filter_keyword(self):
        assert Actions([]).get_selector("FILTER:intern") == "intern"

    def test_get_selector_strips_pointer_flag(self):
        assert Actions([]).get_selector("CLICK:#btn:pointer") == "#btn"

    def test_has_flag_true(self):
        assert Actions([]).has_flag("CLICK:#btn:pointer", "pointer") is True

    def test_has_flag_false(self):
        assert Actions([]).has_flag("CLICK:#btn", "pointer") is False

    def test_is_iterable(self):
        actions = Actions(["CSS:.x", "CLICK:#y", "FILTER:intern"])
        assert list(actions) == ["CSS:.x", "CLICK:#y", "FILTER:intern"]

    def test_empty_actions_iterable(self):
        assert list(Actions([])) == []


# ── expand_presets ────────────────────────────────────────────────────────────

class TestExpandPresets:
    def test_expands_preset(self):
        assert expand_presets("@greenhouse") == PRESETS["greenhouse"]

    def test_chains_with_other_actions(self):
        assert expand_presets("@ashby->FILTER:intern") == PRESETS["ashby"] + "->FILTER:intern"

    def test_is_case_insensitive(self):
        assert expand_presets("@Lever") == PRESETS["lever"]

    def test_leaves_plain_actions_untouched(self):
        assert expand_presets("CLICK:#more->CSS:h3") == "CLICK:#more->CSS:h3"

    def test_unknown_preset_raises(self):
        with pytest.raises(ValueError, match="@nope"):
            expand_presets("@nope")

    def test_every_preset_in_companies_csv_exists(self):
        # A leading @name is either a board/adapter read without a browser, or a
        # page-scraping preset that expand_presets knows.
        repo_root = Path(__file__).resolve().parent.parent
        for company in load_company_data(repo_root / "companies.csv"):
            if not board_of(company.selector):
                expand_presets(company.selector)


# ── load_company_data ─────────────────────────────────────────────────────────

class TestLoadCompanyData:
    def test_parses_csv_correctly(self, tmp_path):
        csv_file = tmp_path / "companies.csv"
        csv_file.write_text(
            "Name,Link,ClassName\nAcme,https://acme.com,CSS:.job\n",
            encoding="utf-8",
        )
        companies = load_company_data(csv_file)
        assert len(companies) == 1
        assert companies[0].name == "Acme"
        assert companies[0].link == "https://acme.com"
        assert companies[0].selector == "CSS:.job"

    def test_strips_whitespace_and_quotes(self, tmp_path):
        csv_file = tmp_path / "companies.csv"
        csv_file.write_text(
            "Name,Link,ClassName\n Acme , 'https://acme.com' , CSS:.job \n",
            encoding="utf-8",
        )
        companies = load_company_data(csv_file)
        assert companies[0].name == "Acme"
        assert companies[0].link == "https://acme.com"
        assert companies[0].selector == "CSS:.job"

    def test_returns_empty_list_for_header_only_csv(self, tmp_path):
        csv_file = tmp_path / "companies.csv"
        csv_file.write_text("Name,Link,ClassName\n", encoding="utf-8")
        assert load_company_data(csv_file) == []

    def test_multiple_rows(self, tmp_path):
        csv_file = tmp_path / "companies.csv"
        csv_file.write_text(
            "Name,Link,ClassName\nAcme,https://acme.com,CSS:.a\nBeta,https://beta.com,CSS:.b\n",
            encoding="utf-8",
        )
        companies = load_company_data(csv_file)
        assert len(companies) == 2
        assert companies[1].name == "Beta"

    def test_raises_for_missing_file(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_company_data(tmp_path / "nonexistent.csv")


# ── process_jobs ──────────────────────────────────────────────────────────────

class TestProcessJobs:
    def _run(self, data, jobs, name="Acme", link="https://acme.com"):
        new_jobs = {}
        process_jobs(data, ScrapeResult(name, jobs, link), new_jobs)
        return new_jobs

    def test_adds_new_job_to_data(self):
        data = {"companies": {}}
        self._run(data, ["Software Engineer"])
        assert len(data["companies"]["Acme"]) == 1
        assert data["companies"]["Acme"][0]["title"] == "Software Engineer"

    def test_job_entry_has_date(self):
        data = {"companies": {}}
        self._run(data, ["Engineer"])
        date = data["companies"]["Acme"][0]["date"]
        # Date should be ISO YYYY-MM-DD so the year survives
        assert datetime.strptime(date, "%Y-%m-%d")

    def test_deduplicates_existing_dict_job(self):
        data = {"companies": {"Acme": [{"title": "Engineer", "date": "1/1"}]}}
        new_jobs = self._run(data, ["Engineer"])
        assert len(data["companies"]["Acme"]) == 1  # no duplicate
        assert "Acme" not in new_jobs.get("companies", {})

    def test_only_new_titles_added(self):
        data = {"companies": {"Acme": [{"title": "Old Job", "date": "1/1"}]}}
        self._run(data, ["Old Job", "New Job"])
        assert len(data["companies"]["Acme"]) == 2
        titles = [j["title"] for j in data["companies"]["Acme"]]
        assert "New Job" in titles

    def test_records_new_jobs_in_accumulator(self):
        data = {"companies": {}}
        new_jobs = self._run(data, ["Engineer"])
        assert "Acme" in new_jobs["companies"]
        assert new_jobs["companies"]["Acme"]["link"] == "https://acme.com"
        assert new_jobs["companies"]["Acme"]["jobs"][0]["title"] == "Engineer"

    def test_normalizes_newline_in_title(self):
        data = {"companies": {}}
        self._run(data, ["Engineer\nLevel 3"])
        assert data["companies"]["Acme"][0]["title"] == "Engineer - Level 3"

    def test_handles_legacy_string_job_format(self):
        data = {"companies": {"Acme": ["Old Job"]}}
        new_jobs = self._run(data, ["Old Job", "New Job"])
        titles = [
            (j["title"] if isinstance(j, dict) else j)
            for j in data["companies"]["Acme"]
        ]
        assert "Old Job" in titles
        assert "New Job" in titles
        assert titles.count("Old Job") == 1  # not duplicated

    def test_date_uses_iso_format(self):
        fixed_dt = datetime(2026, 5, 31, 12, 0)

        data = {"companies": {}}
        with patch("phlux.scraping.datetime") as mock_dt:
            mock_dt.now.return_value = fixed_dt
            self._run(data, ["Engineer"])

        assert data["companies"]["Acme"][0]["date"] == "2026-05-31"

    def test_seed_marks_na_and_sends_no_alert(self):
        data = {"companies": {}}
        new_jobs = {}
        process_jobs(data, ScrapeResult("Acme", ["Engineer"], "https://acme.com"), new_jobs, seed=True)
        assert data["companies"]["Acme"] == [{"title": "Engineer", "date": "N/A"}]
        assert "Acme" not in new_jobs.get("companies", {})

    def test_empty_job_list_adds_nothing(self):
        data = {"companies": {}}
        new_jobs = self._run(data, [])
        assert data["companies"].get("Acme", []) == []
        assert "Acme" not in new_jobs.get("companies", {})


class TestProcessJobsWithIds:
    def _run(self, data, jobs, ids, name="Acme"):
        new_jobs = {}
        process_jobs(data, ScrapeResult(name, jobs, "https://acme.com", ids), new_jobs)
        return new_jobs

    def test_new_posting_stores_its_id(self):
        data = {"companies": {"Acme": [{"title": "Old", "date": "2026-10-01", "id": "lever:0"}]}}
        new_jobs = self._run(data, ["Old", "Robotics Engineer"], ["lever:0", "lever:1"])
        assert data["companies"]["Acme"][1]["id"] == "lever:1"
        assert [j["title"] for j in new_jobs["companies"]["Acme"]["jobs"]] == ["Robotics Engineer"]

    def test_renamed_posting_is_not_new(self):
        data = {"companies": {"Acme": [{"title": "Robotics Eng", "date": "2026-10-01", "id": "lever:1"}]}}
        new_jobs = self._run(data, ["Robotics Engineer"], ["lever:1"])
        assert len(data["companies"]["Acme"]) == 1
        assert "Acme" not in new_jobs.get("companies", {})

    def test_stored_title_gets_its_id_recorded(self):
        data = {"companies": {"Acme": [
            {"title": "Planner", "date": "2026-10-01", "id": "lever:9"},
            {"title": "Perception", "date": "2026-10-02"},
        ]}}
        self._run(data, ["Perception"], ["lever:2"])
        assert data["companies"]["Acme"][1] == {"title": "Perception", "date": "2026-10-02", "id": "lever:2"}

    def test_first_board_scrape_is_silent(self):
        # Titles stored by page scrapes, none with an id yet: the API's extra
        # titles are old postings past the first page, so no alert and N/A.
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01"}]}}
        new_jobs = self._run(data, ["Planner", "⭐️ Robotics Intern"], ["ashby:1", "ashby:2"])
        assert data["companies"]["Acme"] == [
            {"title": "Planner", "date": "2026-10-01", "id": "ashby:1"},
            {"title": "⭐️ Robotics Intern", "date": "N/A", "id": "ashby:2"},
        ]
        assert "Acme" not in new_jobs.get("companies", {})

    def test_later_board_scrapes_alert(self):
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        new_jobs = self._run(data, ["Planner", "⭐️ Robotics Intern"], ["ashby:1", "ashby:2"])
        assert [j["title"] for j in new_jobs["companies"]["Acme"]["jobs"]] == ["⭐️ Robotics Intern"]

    def test_new_company_on_a_board_still_alerts(self):
        data = {"companies": {}}
        new_jobs = self._run(data, ["⭐️ Robotics Intern"], ["ashby:2"])
        assert data["companies"]["Acme"][0]["date"] != "N/A"
        assert "Acme" in new_jobs["companies"]

    def test_location_goes_to_the_alert_and_storage(self):
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        new_jobs = {}
        result = ScrapeResult("Acme", ["Planner", "⭐️ Robotics Intern", "Welder"], "https://acme.com",
                              ["ashby:1", "ashby:2", "ashby:3"], ["Austin", "Munich +1", ""])
        process_jobs(data, result, new_jobs)
        assert [j.get("location") for j in new_jobs["companies"]["Acme"]["jobs"]] == ["Munich +1", None]
        assert [j.get("location") for j in data["companies"]["Acme"]] == ["Austin", "Munich +1", None]

    def test_stored_location_is_never_replaced(self):
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1",
                                        "location": "Austin"}]}}
        process_jobs(data, ScrapeResult("Acme", ["Planner"], "https://acme.com", ["ashby:1"], ["Austin +2"]), {})
        assert data["companies"]["Acme"][0]["location"] == "Austin"

    def test_new_grad_line_is_stored_and_filled_in_without_an_alert(self):
        line = "Recent graduates are encouraged to apply."
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        new_jobs = {}
        result = ScrapeResult("Acme", ["Planner", "Welder"], "https://acme.com", ["ashby:1", "ashby:2"],
                              early=[line, ""])
        process_jobs(data, result, new_jobs)
        assert data["companies"]["Acme"][0]["early"] == line  # filled in on the stored posting
        assert "early" not in data["companies"]["Acme"][1]
        assert [j["title"] for j in new_jobs["companies"]["Acme"]["jobs"]] == ["Welder"]


class TestProcessJobsWithUrls:
    def _run(self, data, jobs, ids, urls):
        new_jobs = {}
        process_jobs(data, ScrapeResult("Acme", jobs, "https://acme.com", ids, [], urls), new_jobs)
        return new_jobs

    def test_new_posting_stores_its_link_and_alerts_with_it(self):
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        new_jobs = self._run(data, ["Planner", "⭐️ Robotics Intern"], ["ashby:1", "ashby:2"],
                             ["", "https://jobs.ashbyhq.com/acme/2"])
        assert data["companies"]["Acme"][1]["url"] == "https://jobs.ashbyhq.com/acme/2"
        assert new_jobs["companies"]["Acme"]["jobs"][0]["url"] == "https://jobs.ashbyhq.com/acme/2"

    def test_stored_posting_found_by_id_gets_its_link(self):
        data = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        new_jobs = self._run(data, ["Planner II"], ["ashby:1"], ["https://jobs.ashbyhq.com/acme/1"])
        assert data["companies"]["Acme"] == [
            {"title": "Planner", "date": "2026-10-01", "id": "ashby:1", "url": "https://jobs.ashbyhq.com/acme/1"}]
        assert "Acme" not in new_jobs.get("companies", {})

    def test_stored_posting_found_by_title_gets_its_id_and_link(self):
        data = {"companies": {"Acme": [
            {"title": "Planner", "date": "2026-10-01", "id": "ashby:9"},
            {"title": "Perception", "date": "2026-10-02"},
        ]}}
        self._run(data, ["Perception"], ["ashby:2"], ["https://jobs.ashbyhq.com/acme/2"])
        assert data["companies"]["Acme"][1] == {
            "title": "Perception", "date": "2026-10-02", "id": "ashby:2", "url": "https://jobs.ashbyhq.com/acme/2"}

    def test_stored_link_is_never_replaced(self):
        # Some sites add per-visit tracking to links; rewriting them every run
        # would make every bot run commit storage.json.
        stored = {"title": "Planner", "date": "2026-10-01", "id": "x:1", "url": "https://x.com/1?ref=a"}
        data = {"companies": {"Acme": [dict(stored)]}}
        self._run(data, ["Planner"], ["x:1"], ["https://x.com/1?ref=b"])
        assert data["companies"]["Acme"] == [stored]


class TestBoardRouting:
    @pytest.mark.parametrize("instructions, board", [
        ("@greenhouse", "greenhouse"),
        ("@Lever->FILTER:intern", "lever"),
        ('"@ashby"', "ashby"),
        ("@notaboard", None),
        ("CSS:h3", None),
        ("UNDETECTED->API:tesla:Tesla SI", None),
    ])
    def test_board_of(self, instructions, board):
        assert board_of(instructions) == board

    def test_get_board_jobs_filters_stars_and_tidies(self):
        postings = [
            Posting("lever:1", "Robotics  Software Intern", "Pittsburgh, PA", "https://jobs.lever.co/acme/1"),
            Posting("lever:2", "Senior  Recruiter", "Remote"),
            Posting("lever:3", "Perception Intern, Whats New"),
        ]
        with patch("phlux.scraping.board_postings", return_value=postings) as fetch:
            titles, ids, locations, urls, early = get_board_jobs(
                "Acme", "https://jobs.lever.co/acme", "@lever->FILTER:intern")
        fetch.assert_called_once_with("lever", "https://jobs.lever.co/acme", "")
        assert titles == ["⭐️ Robotics Software Intern", "⭐️ Perception Intern, Whats New"]
        assert ids == ["lever:1", "lever:3"]
        assert locations == ["Pittsburgh, PA", ""]
        assert urls == ["https://jobs.lever.co/acme/1", ""]
        assert early == ["", ""]

    def test_get_board_jobs_finds_new_grad_lines_but_not_for_internships(self):
        welcome = "Recent graduates are encouraged to apply."
        postings = [
            Posting("ashby:1", "Controls Engineer", description="Tune loops. " + welcome),
            Posting("ashby:2", "Controls Intern", description="Summer role. " + welcome),
            Posting("ashby:3", "Perception Engineer", description="5+ years of experience in C++."),
        ]
        with patch("phlux.scraping.board_postings", return_value=postings):
            titles, ids, _, _, early = get_board_jobs("Acme", "https://jobs.ashbyhq.com/acme", "@ashby")
        assert dict(zip(ids, early)) == {"ashby:1": welcome, "ashby:2": "", "ashby:3": ""}

    def test_filter_keeps_titles_matching_any_alternative(self):
        postings = [
            Posting("workday:1", "Software Engineering Intern"),
            Posting("workday:2", "Data Engineer, Early Career"),
            Posting("workday:3", "Senior Staff Engineer"),
            Posting("workday:4", "Winter Co-op, Controls"),
        ]
        with patch("phlux.scraping.board_postings", return_value=postings):
            _, ids, _, _, _ = get_board_jobs("Acme", "https://x.wd5.myworkdayjobs.com/Acme",
                                    "@workday->FILTER:intern|co-op|early career")
        assert ids == ["workday:1", "workday:2", "workday:4"]

    def test_scrape_company_uses_api_for_boards(self):
        posting = Posting("ashby:1", "Planner", "Austin", "https://jobs.ashbyhq.com/acme/1")
        with patch("phlux.scraping.board_postings", return_value=[posting]), \
             patch("phlux.scraping.get_jobs_headless") as headless:
            result = scrape_company(Company("Acme", "https://jobs.ashbyhq.com/acme", "@ashby"))
        headless.assert_not_called()
        assert (result.jobs, result.ids, result.locations, result.urls) == (
            ["Planner"], ["ashby:1"], ["Austin"], ["https://jobs.ashbyhq.com/acme/1"])

    def test_scrape_company_uses_browser_otherwise(self):
        with patch("phlux.scraping.get_jobs_headless", return_value=["Planner"]) as headless:
            result = scrape_company(Company("Acme", "https://acme.com/jobs", "CSS:h3"))
        headless.assert_called_once_with("Acme", "https://acme.com/jobs", "CSS:h3")
        assert (result.jobs, result.ids) == (["Planner"], [])


# ── ScrapeManager seeding ─────────────────────────────────────────────────────

class TestScrapeCompaniesSeeding:
    def _scrape(self, tmp_path, storage, **kwargs):
        import json
        from concurrent.futures import ThreadPoolExecutor

        from phlux.scraping import ScrapeManager

        path = tmp_path / "storage.json"
        path.write_text(json.dumps(storage), encoding="utf-8")
        companies = [Company("Acme", "https://acme.com", "sel"), Company("Beta", "https://beta.com", "sel")]
        with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
             patch("phlux.scraping.get_jobs_headless", return_value=["Old Role", "New Role"]), \
             patch("phlux.config.load_config", return_value={}):
            return ScrapeManager().scrape_companies(companies, storage_path=str(path), max_workers=2, **kwargs)

    def test_quiet_company_records_silently_until_checked(self, tmp_path):
        # Beta was dropped from the list long ago: its old entry doesn't make "New Role" news.
        storage = {"companies": {"Beta": [{"title": "Old Role", "date": "2026-05-01"}]}}
        result = self._scrape(tmp_path, storage, unlisted={"Beta"})
        assert list(result["new_jobs"]["companies"]) == ["Acme"]
        assert result["data"]["companies"]["Beta"][-1] == {"title": "New Role", "date": "N/A"}
        assert "Beta" in result["data"]["checked"]

    def test_unlisted_company_tracks_no_closures(self, tmp_path):
        # A page showing a different slice each run mustn't close and reopen postings every run.
        storage = {"companies": {"Acme": [{"title": "Gone Role", "date": "2026-11-01"}],
                                 "Beta": [{"title": "Gone Role", "date": "2026-11-01"}]},
                   "checked": {"Acme": "2026-11-10", "Beta": "2026-11-10"},
                   "pending_closures": {"Beta": {"since": "2026-11-10T09:00-05:00", "keys": ["title:Gone Role"]}}}
        data = self._scrape(tmp_path, storage, unlisted={"Beta"})["data"]
        assert "closed" in data["companies"]["Acme"][0]
        assert "closed" not in data["companies"]["Beta"][0]
        assert "Beta" not in data["pending_closures"]
        assert data["checked"]["Beta"] != "2026-11-10"
        assert list(data["closures_untracked"]) == ["Beta"]

    def test_untracked_note_is_written_once(self, tmp_path):
        # A quiet run must write nothing new, or every bot run would commit.
        storage = {"companies": {"Beta": [{"title": "Old Role", "date": "2026-11-01"}]},
                   "checked": {"Beta": "2026-11-10"}, "closures_untracked": {"Beta": "2026-11-01"}}
        data = self._scrape(tmp_path, storage, unlisted={"Beta"})["data"]
        assert data["closures_untracked"] == {"Beta": "2026-11-01"}

    def test_quiet_company_alerts_once_checked(self, tmp_path):
        storage = {"companies": {}, "checked": {"Beta": "2026-11-10"}}
        result = self._scrape(tmp_path, storage, unlisted={"Beta"})
        assert set(result["new_jobs"]["companies"]) == {"Acme", "Beta"}

    def test_flag_seeds_only_companies_with_nothing_stored(self, tmp_path):
        storage = {
            "seed_new_companies": True,
            "companies": {"Acme": [{"title": "Old Role", "date": "2026-09-27"}]},
        }
        result = self._scrape(tmp_path, storage)
        assert [j["date"] for j in result["data"]["companies"]["Beta"]] == ["N/A", "N/A"]
        assert list(result["new_jobs"]["companies"]) == ["Acme"]
        assert result["data"]["seed_new_companies"] is True

    def test_without_flag_every_new_title_alerts(self, tmp_path):
        result = self._scrape(tmp_path, {"companies": {}})
        assert set(result["new_jobs"]["companies"]) == {"Acme", "Beta"}


class TestBoardErrors:
    def test_board_failure_is_a_picklable_message(self):
        import pickle

        import requests

        with patch("phlux.scraping.board_postings", side_effect=requests.HTTPError("404 Not Found")), \
             patch("phlux.scraping.get_board_jobs.retry.sleep"):
            with pytest.raises(RuntimeError, match="HTTPError: 404 Not Found") as exc:
                scrape_company(Company("Gone", "https://job-boards.greenhouse.io/gone", "@greenhouse"))
        pickle.dumps(exc.value)

    def test_browser_failure_is_a_picklable_message(self):
        import pickle

        from selenium.common.exceptions import WebDriverException

        with patch("phlux.scraping.get_driver", side_effect=WebDriverException("chrome crashed")), \
             patch("phlux.scraping.get_jobs_headless.retry.sleep"):
            with pytest.raises(RuntimeError, match="WebDriverException: Message: chrome crashed") as exc:
                scrape_company(Company("Acme", "https://acme.com/jobs", "CSS:h3"))
        pickle.dumps(exc.value)


# ── track_closures ────────────────────────────────────────────────────────────

class TestTrackClosures:
    @staticmethod
    def at(hour, minute=0, day=1):
        return pytz.timezone("US/Eastern").localize(datetime(2026, 11, day, hour, minute))

    @staticmethod
    def stored(n, closed=()):
        return [
            {"title": f"Role {i}", "date": "2026-10-01", "id": f"x:{i}", **({"closed": "2026-10-20"} if i in closed else {})}
            for i in range(n)
        ]

    @staticmethod
    def scrape(indices, name="Acme"):
        return ScrapeResult(name, [f"Role {i}" for i in indices], "https://acme.com", [f"x:{i}" for i in indices])

    def _track(self, data, result, when, trust_empty=False):
        from phlux.scraping import track_closures
        track_closures(data, result, trust_empty=trust_empty, now=when)

    def test_missing_posting_closes_and_company_is_checked(self):
        data = {"companies": {"Acme": self.stored(3)}, "checked": {"Acme": "2026-10-31"}}
        self._track(data, self.scrape([0, 2]), self.at(12))
        assert [j.get("closed") for j in data["companies"]["Acme"]] == [None, "2026-11-01", None]
        assert data["checked"] == {"Acme": "2026-11-01"}

    def test_first_look_closes_the_backlog_undated(self):
        # Before tracking began nobody saw these close, so there is no date to give.
        data = {"companies": {"Acme": self.stored(3)}}
        self._track(data, self.scrape([0, 2]), self.at(12))
        assert [j.get("closed") for j in data["companies"]["Acme"]] == [None, "N/A", None]
        assert data["checked"] == {"Acme": "2026-11-01"}

    def test_first_look_after_untracked_spell_closes_undated(self):
        data = {"companies": {"Acme": self.stored(3)}, "checked": {"Acme": "2026-10-31"},
                "closures_untracked": {"Acme": "2026-10-01"}}
        self._track(data, self.scrape([0, 2]), self.at(12))
        assert [j.get("closed") for j in data["companies"]["Acme"]] == [None, "N/A", None]
        assert data["closures_untracked"] == {}
        # Tracked from here on: the next closure gets its date.
        self._track(data, self.scrape([0]), self.at(12, day=2))
        assert data["companies"]["Acme"][2]["closed"] == "2026-11-02"

    def test_big_drop_after_untracked_spell_is_confirmed_undated(self):
        data = {"companies": {"Acme": self.stored(10)}, "checked": {"Acme": "2026-10-31"},
                "closures_untracked": {"Acme": "2026-10-01"}}
        self._track(data, self.scrape([0]), self.at(12))
        self._track(data, self.scrape([0]), self.at(13, 30))
        assert {j.get("closed") for j in data["companies"]["Acme"][1:]} == {"N/A"}

    def test_first_look_big_drop_is_confirmed_undated(self):
        data = {"companies": {"Acme": self.stored(10)}}
        self._track(data, self.scrape([0]), self.at(12))
        self._track(data, self.scrape([0]), self.at(13, 30))
        assert {j.get("closed") for j in data["companies"]["Acme"][1:]} == {"N/A"}

    def test_reappearing_posting_reopens(self):
        data = {"companies": {"Acme": self.stored(2, closed={1})}}
        self._track(data, self.scrape([0, 1]), self.at(12))
        assert all("closed" not in j for j in data["companies"]["Acme"])

    def test_matches_a_renamed_posting_by_id_and_a_legacy_one_by_title(self):
        data = {"companies": {"Acme": [
            {"title": "Planner", "date": "2026-10-01", "id": "x:1"},
            {"title": "Welder", "date": "2026-10-01"},
            "Legacy string role",
        ]}}
        result = ScrapeResult("Acme", ["Senior Planner", "Welder"], "https://acme.com", ["x:1", None])
        self._track(data, result, self.at(12))
        assert data["companies"]["Acme"][:2] == [
            {"title": "Planner", "date": "2026-10-01", "id": "x:1"},
            {"title": "Welder", "date": "2026-10-01"},
        ]

    def test_untrusted_empty_result_changes_nothing(self):
        # A page scrape that timed out returns nothing too.
        data = {"companies": {"Acme": self.stored(3)}}
        before = copy.deepcopy(data)
        self._track(data, self.scrape([]), self.at(12))
        assert data["companies"] == before["companies"]
        assert "Acme" not in data.get("checked", {})

    def test_trusted_empty_board_closes_only_after_a_second_look(self):
        data = {"companies": {"Acme": self.stored(2)}, "checked": {"Acme": "2026-10-31"}}
        self._track(data, self.scrape([]), self.at(12), trust_empty=True)
        assert all("closed" not in j for j in data["companies"]["Acme"])
        assert data["pending_closures"]["Acme"]["keys"] == ["x:0", "x:1"]
        self._track(data, self.scrape([]), self.at(13, 30), trust_empty=True)
        assert [j["closed"] for j in data["companies"]["Acme"]] == ["2026-11-01", "2026-11-01"]
        assert "Acme" not in data["pending_closures"]

    def test_big_drop_waits_an_hour_and_closes_what_is_still_missing(self):
        data = {"companies": {"Acme": self.stored(10)}, "checked": {"Acme": "2026-10-31"}}
        self._track(data, self.scrape([0, 1, 2]), self.at(12))  # 7 of 10 gone
        assert all("closed" not in j for j in data["companies"]["Acme"])
        self._track(data, self.scrape([0, 1, 2]), self.at(12, 30))  # too soon
        assert all("closed" not in j for j in data["companies"]["Acme"])
        self._track(data, self.scrape([0, 1, 2, 3, 4]), self.at(13, 15))  # 3 and 4 came back
        closed = [j["id"] for j in data["companies"]["Acme"] if "closed" in j]
        assert closed == ["x:5", "x:6", "x:7", "x:8", "x:9"]
        assert "Acme" not in data["pending_closures"]

    def test_a_hold_is_never_rewritten_while_it_waits(self):
        # A scraper returning a different partial list each run must not make
        # every run write storage (each bot commit starts another run).
        data = {"companies": {"Acme": self.stored(10)}}
        self._track(data, self.scrape([0, 1]), self.at(12))
        held = copy.deepcopy(data["pending_closures"])
        self._track(data, self.scrape([2, 3]), self.at(12, 20))
        assert data["pending_closures"] == held

    def test_small_drop_closes_at_once_and_clears_a_hold(self):
        data = {"companies": {"Acme": self.stored(10)}, "checked": {"Acme": "2026-10-31"},
                "pending_closures": {"Acme": {"since": "2026-11-01T09:00-04:00", "keys": ["x:1"]}}}
        self._track(data, self.scrape(range(1, 10)), self.at(12))
        assert [j["id"] for j in data["companies"]["Acme"] if "closed" in j] == ["x:0"]
        assert data["pending_closures"] == {}

    def test_quiet_run_leaves_storage_untouched(self):
        data = {"companies": {"Acme": self.stored(4, closed={3})}, "checked": {"Acme": "2026-11-01"},
                "pending_closures": {}}
        before = copy.deepcopy(data)
        self._track(data, self.scrape([0, 1, 2]), self.at(18))
        assert data == before


class TestScrapeCompaniesClosures:
    def _scrape(self, tmp_path, storage, companies, unlisted=(), **patches):
        import json
        from concurrent.futures import ThreadPoolExecutor

        from phlux.scraping import ScrapeManager

        path = tmp_path / "storage.json"
        path.write_text(json.dumps(storage), encoding="utf-8")
        with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
             patch("phlux.config.load_config", return_value={}), \
             patch("phlux.scraping.scrape_company", **patches):
            return ScrapeManager().scrape_companies(companies, storage_path=str(path), max_workers=2,
                                                    unlisted=unlisted)["data"]

    def test_unlisted_board_company_tracks_closures(self, tmp_path):
        # A board API reads the whole board every run, so it's trusted outside the list too.
        storage = {"companies": {"Beta": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"},
                                          {"title": "Welder", "date": "2026-10-01", "id": "ashby:2"}]},
                   "checked": {"Beta": "2026-11-10"}}
        data = self._scrape(tmp_path, storage, [Company("Beta", "https://jobs.ashbyhq.com/beta", "@ashby")],
                            unlisted={"Beta"},
                            return_value=ScrapeResult("Beta", ["Planner"], "https://jobs.ashbyhq.com/beta",
                                                      ["ashby:1"]))
        assert [j.get("closed") for j in data["companies"]["Beta"]] == [None, data["checked"]["Beta"]]

    def test_unlisted_board_company_closes_its_backlog_undated(self, tmp_path):
        # While its page was scraped, nobody saw "Welder" close.
        storage = {"companies": {"Beta": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"},
                                          {"title": "Welder", "date": "2026-10-01", "id": "ashby:2"}]},
                   "checked": {"Beta": "2026-11-10"}, "closures_untracked": {"Beta": "2026-11-01"}}
        data = self._scrape(tmp_path, storage, [Company("Beta", "https://jobs.ashbyhq.com/beta", "@ashby")],
                            unlisted={"Beta"},
                            return_value=ScrapeResult("Beta", ["Planner"], "https://jobs.ashbyhq.com/beta",
                                                      ["ashby:1"]))
        assert [j.get("closed") for j in data["companies"]["Beta"]] == [None, "N/A"]
        assert data["closures_untracked"] == {}

    def test_failed_scrape_closes_nothing(self, tmp_path):
        storage = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        data = self._scrape(tmp_path, storage, [Company("Acme", "https://jobs.ashbyhq.com/acme", "@ashby")],
                            side_effect=RuntimeError("HTTPError: 500"))
        assert "closed" not in data["companies"]["Acme"][0]
        assert "Acme" not in data.get("checked", {})

    def test_board_scrapes_trust_an_empty_board(self, tmp_path):
        storage = {"companies": {"Acme": [{"title": "Planner", "date": "2026-10-01", "id": "ashby:1"}]}}
        data = self._scrape(tmp_path, storage, [Company("Acme", "https://jobs.ashbyhq.com/acme", "@ashby")],
                            return_value=ScrapeResult("Acme", [], "https://jobs.ashbyhq.com/acme"))
        assert "Acme" in data["pending_closures"]
        assert "Acme" in data["checked"]


# ── track_failures ────────────────────────────────────────────────────────────

class TestTrackFailures:
    WHEN = pytz.timezone("US/Eastern").localize(datetime(2026, 11, 2, 9, 0))

    def test_same_error_again_changes_nothing(self):
        from phlux.scraping import track_failures
        data = {}
        track_failures(data, "Uber", "HTTPError: 403 Client Error:\n Forbidden", now=self.WHEN)
        first = copy.deepcopy(data)
        track_failures(data, "Uber", "HTTPError: 403 Client Error: Forbidden", now=self.WHEN.replace(day=3))
        assert data == first == {"failing": {"Uber": {"since": "2026-11-02", "error": "HTTPError: 403 Client Error: Forbidden"}}}

    def test_new_error_replaces_the_old_one_but_keeps_the_date(self):
        from phlux.scraping import track_failures
        data = {}
        track_failures(data, "Uber", "HTTPError: 404 Client Error", now=self.WHEN)
        track_failures(data, "Uber", "HTTPError: 403 Client Error", now=self.WHEN.replace(day=3))
        assert data == {"failing": {"Uber": {"since": "2026-11-02", "error": "HTTPError: 403 Client Error"}}}

    def test_success_clears_it(self):
        from phlux.scraping import track_failures
        data = {"failing": {"Uber": {"since": "2026-11-02", "error": "403"}}}
        track_failures(data, "Uber", now=self.WHEN)
        track_failures(data, "Acme", now=self.WHEN)
        assert data == {"failing": {}}

    def test_scrape_manager_tracks_both(self, tmp_path):
        import json
        from concurrent.futures import ThreadPoolExecutor

        from phlux.scraping import ScrapeManager

        path = tmp_path / "storage.json"
        path.write_text(json.dumps({"companies": {}, "failing": {"Beta": {"since": "2026-10-30", "error": "x"}}}))

        def scrape(company):
            if company.name == "Acme":
                raise RuntimeError("HTTPError: 403 Forbidden")
            return ScrapeResult(company.name, ["Planner"], company.link, ["ashby:1"])

        with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
             patch("phlux.config.load_config", return_value={}), \
             patch("phlux.scraping.scrape_company", side_effect=scrape):
            data = ScrapeManager().scrape_companies(
                [Company("Acme", "https://a", "@ashby"), Company("Beta", "https://b", "@ashby")],
                storage_path=str(path), max_workers=2)["data"]
        assert list(data["failing"]) == ["Acme"]
        assert data["failing"]["Acme"]["error"] == "HTTPError: 403 Forbidden"

    def test_rate_limited_scrape_is_retried_at_the_end(self, tmp_path):
        import json
        from concurrent.futures import ThreadPoolExecutor

        from phlux.scraping import ScrapeManager

        path = tmp_path / "storage.json"
        path.write_text(json.dumps({"companies": {}}))
        calls = []
        too_many = "HTTPError: 429 Client Error: Too Many Requests for url: https://abb.wd3.myworkdayjobs.com/x"

        def scrape(company):
            calls.append(company.name)
            if company.name == "Acme" and calls.count("Acme") == 1:
                raise RuntimeError(too_many)
            if company.name == "Gamma":
                raise RuntimeError(too_many)
            return ScrapeResult(company.name, ["Planner"], company.link, [f"workday:{company.name}"])

        with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
             patch("phlux.config.load_config", return_value={}), \
             patch("phlux.scraping.time.sleep") as sleep, \
             patch("phlux.scraping.scrape_company", side_effect=scrape):
            result = ScrapeManager().scrape_companies(
                [Company(n, f"https://{n}", "@workday") for n in ("Acme", "Beta", "Gamma")],
                storage_path=str(path), max_workers=2)
        data = result["data"]
        assert calls.count("Acme") == 2 and calls.count("Beta") == 1 and calls.count("Gamma") == 2
        from phlux.scraping import RATE_LIMIT_PAUSE_SECONDS
        assert [c.args for c in sleep.call_args_list].count((RATE_LIMIT_PAUSE_SECONDS,)) == 1
        # Acme's retry worked: stored, alerted, checked, not failing. Gamma's didn't.
        assert [j["title"] for j in data["companies"]["Acme"]] == ["Planner"]
        assert set(result["new_jobs"]["companies"]) == {"Acme", "Beta"}
        assert "Acme" in data["checked"] and "Gamma" not in data["checked"]
        assert list(data["failing"]) == ["Gamma"]
        assert data["failing"]["Gamma"]["error"] == too_many

    def test_other_errors_are_not_retried(self, tmp_path):
        import json
        from concurrent.futures import ThreadPoolExecutor

        from phlux.scraping import ScrapeManager

        path = tmp_path / "storage.json"
        path.write_text(json.dumps({"companies": {}}))
        with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
             patch("phlux.config.load_config", return_value={}), \
             patch("phlux.scraping.time.sleep") as sleep, \
             patch("phlux.scraping.scrape_company", side_effect=RuntimeError("HTTPError: 404 Client Error")) as scrape:
            data = ScrapeManager().scrape_companies([Company("Acme", "https://a", "@greenhouse")],
                                                    storage_path=str(path), max_workers=1)["data"]
        assert scrape.call_count == 1
        sleep.assert_not_called()
        assert list(data["failing"]) == ["Acme"]

    def test_retries_stop_once_the_site_keeps_refusing(self, tmp_path):
        import json
        from concurrent.futures import ThreadPoolExecutor

        from phlux.scraping import ScrapeManager

        path = tmp_path / "storage.json"
        path.write_text(json.dumps({"companies": {}}))
        names = ["A", "B", "C", "D"]
        calls = []

        def scrape(company):
            calls.append(company.name)
            raise RuntimeError(f"HTTPError: 429 Client Error: Too Many Requests for url: https://{company.name}")

        with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
             patch("phlux.config.load_config", return_value={}), \
             patch("phlux.scraping.time.sleep"), \
             patch("phlux.scraping.scrape_company", side_effect=scrape):
            data = ScrapeManager().scrape_companies([Company(n, f"https://{n}", "@workday") for n in names],
                                                    storage_path=str(path), max_workers=1)["data"]
        # Two tried one at a time before the rest are skipped, then two retries before giving up.
        assert calls == ["A", "B", "A", "B"]
        assert sorted(data["failing"]) == names
        assert all("429" in data["failing"][n]["error"] for n in names)
        assert data["failing"]["C"]["error"].startswith("Not tried")


def test_workday_boards_never_run_at_the_same_time(tmp_path):
    import json
    import threading
    import time as real_time
    from concurrent.futures import ThreadPoolExecutor

    from phlux.scraping import ScrapeManager

    path = tmp_path / "storage.json"
    path.write_text(json.dumps({"companies": {}}))
    lock = threading.Lock()
    running = {"workday": 0, "other": 0}
    most = {"workday": 0, "other": 0}

    def scrape(company):
        kind = "workday" if company.selector == "@workday" else "other"
        with lock:
            running[kind] += 1
            most[kind] = max(most[kind], running[kind])
        real_time.sleep(0.02)
        with lock:
            running[kind] -= 1
        return ScrapeResult(company.name, ["Planner"], company.link, [f"x:{company.name}"])

    companies = ([Company(f"W{i}", f"https://w{i}", "@workday") for i in range(6)]
                 + [Company(f"G{i}", f"https://g{i}", "@greenhouse") for i in range(6)])
    with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
         patch("phlux.config.load_config", return_value={}), \
         patch("phlux.scraping.scrape_company", side_effect=scrape):
        data = ScrapeManager().scrape_companies(companies, storage_path=str(path), max_workers=4)["data"]
    assert most["workday"] == 1
    assert most["other"] > 1
    assert sorted(data["companies"]) == sorted(c.name for c in companies)


def test_one_at_a_time_lane_resets_after_a_success():
    from concurrent.futures import ThreadPoolExecutor

    from phlux.scraping import scrape_one_at_a_time

    too_many = "HTTPError: 429 Client Error: Too Many Requests for url: https://x"
    refuse = {"A", "C", "D"}
    calls = []

    def scrape(company):
        calls.append(company.name)
        if company.name in refuse:
            raise RuntimeError(too_many)
        return ScrapeResult(company.name, ["Planner"], company.link, [f"x:{company.name}"])

    companies = [Company(n, f"https://{n}", "@workday") for n in "ABCDEF"]
    with patch("phlux.scraping.scrape_company", side_effect=scrape), ThreadPoolExecutor(1) as pool:
        outcomes = scrape_one_at_a_time(pool, companies, pause=0)
    # A refused, B worked (count resets), C and D refused: E and F are skipped.
    assert calls == ["A", "B", "C", "D"]
    assert [c.name for c, _, _ in outcomes] == list("ABCDEF")
    assert outcomes[1][1] is not None and outcomes[1][2] is None
    assert all("429" in str(e) for _, _, e in outcomes[4:])


def test_least_recently_read_workday_boards_go_first_and_are_stamped(tmp_path):
    import json
    from concurrent.futures import ThreadPoolExecutor

    from phlux.scraping import LAST_READ_KEY, ScrapeManager

    path = tmp_path / "storage.json"
    path.write_text(json.dumps({"companies": {}, LAST_READ_KEY: {
        "A": "2026-12-21T10:00-05:00", "B": "2026-12-21T09:00-05:00"}}))
    order = []

    def scrape(company):
        order.append(company.name)
        if company.name == "A":
            raise RuntimeError("HTTPError: 429 Client Error: Too Many Requests for url: https://a")
        return ScrapeResult(company.name, ["Planner"], company.link, [f"x:{company.name}"])

    with patch("phlux.scraping.ProcessPoolExecutor", ThreadPoolExecutor), \
         patch("phlux.config.load_config", return_value={}), \
         patch("phlux.scraping.time.sleep"), \
         patch("phlux.scraping.scrape_company", side_effect=scrape):
        data = ScrapeManager().scrape_companies(
            [Company(n, f"https://{n}", "@workday") for n in "ABC"], storage_path=str(path), max_workers=1)["data"]
    # C was never read, B before A; A's end-of-run retry comes last.
    assert order == ["C", "B", "A", "A"]
    assert data[LAST_READ_KEY]["A"] == "2026-12-21T10:00-05:00"
    assert data[LAST_READ_KEY]["B"] > "2026-12-21T09:00-05:00" and "C" in data[LAST_READ_KEY]
