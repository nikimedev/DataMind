import json
from pathlib import Path
from src import solo_catalyst


def test_seed_data_has_full_sections(tmp_path, monkeypatch):
    data_path = Path("data/seed_areas.json")
    assert data_path.exists(), "seed data is required for this test"
    data = solo_catalyst.load_seed_data(data_path)
    for key in ("domains", "mediums", "mechanics", "constraints", "tone"):
        assert key in data and isinstance(data[key], list) and data[key], f"missing or empty {key}"


def test_generate_seed_sets_all_fields():
    data = solo_catalyst.load_seed_data()
    seed = solo_catalyst.generate_seed(data, tone="curious")
    assert seed["tone"] == "curious"
    assert all(seed[field] for field in ("domain", "medium", "mechanic", "constraint"))


def test_format_seed_includes_index():
    fake_seed = {"tone": "calm", "domain": "test", "medium": "dp", "mechanic": "mech", "constraint": "none"}
    formatted = solo_catalyst.format_seed(fake_seed, index=2)
    assert formatted.startswith("Idea 2:"), "should label with index"
    assert "Deliverable:" in formatted and "Notes:" in formatted
