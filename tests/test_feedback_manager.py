from config import Config
from feedback_manager import FeedbackManager


def make_manager(tmp_path, monkeypatch):
    monkeypatch.setattr(Config, "FEEDBACK_FILE", str(tmp_path / "feedback.json"))
    return FeedbackManager()


def test_exact_match_returns_the_instruction(tmp_path, monkeypatch):
    fm = make_manager(tmp_path, monkeypatch)
    fm.store_feedback("List the new schemes", "...", "bad", "Answer as a numbered list")
    assert fm.get_instruction_for_query("list the new schemes") == "Answer as a numbered list"


def test_rephrased_question_still_matches(tmp_path, monkeypatch):
    fm = make_manager(tmp_path, monkeypatch)
    fm.store_feedback("list authors", "...", "bad", "Give full names")
    assert fm.get_instruction_for_query("Please list the authors") == "Give full names"


def test_shared_filler_words_do_not_match(tmp_path, monkeypatch):
    fm = make_manager(tmp_path, monkeypatch)
    fm.store_feedback("What is the GDP growth", "...", "bad", "Quote the exact figure")
    assert fm.get_instruction_for_query("What is the tax on dividends") is None


def test_feedback_is_saved_and_reloaded(tmp_path, monkeypatch):
    fm = make_manager(tmp_path, monkeypatch)
    fm.store_feedback("fiscal deficit target", "...", "bad", "Cite the page")
    again = FeedbackManager()
    assert again.get_instruction_for_query("fiscal deficit target") == "Cite the page"
    assert again.get_stats() == {"total": 1, "instructions_learned": 1}


def test_newer_feedback_replaces_older(tmp_path, monkeypatch):
    fm = make_manager(tmp_path, monkeypatch)
    fm.store_feedback("capex for 2026", "...", "bad", "old")
    fm.store_feedback("capex for 2026", "...", "bad", "new")
    assert fm.get_instruction_for_query("capex for 2026") == "new"
    assert fm.get_stats()["total"] == 1
