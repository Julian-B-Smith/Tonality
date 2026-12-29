import pytest

from mts.mcp.tools import drum_pattern_analysis


def test_drum_voice_selection():
    events = [[0, 0.5, 36, 100], [1, 0.5, 38, 100, "x"]]

    result = drum_pattern_analysis(events)
    assert {r["role"]: r["count"] for r in result["roles"]} == {"kick": 1, "snare": 1}
    assert set(result["voices_analyzed"]) == {"x", None}

    with pytest.raises(ValueError, match="Voice 't1c10' not present"):
        drum_pattern_analysis(events, voice="t1c10")
