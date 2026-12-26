import pytest

from mts.core.pitch import Pitch
from mts.limits import MAX_SPAN_BEATS
from mts.temporal import Event, Sequence, apply_groove, extract_groove


@pytest.mark.parametrize(
    ("settings", "expected"),
    [
        ({"quantize": -0.1}, "quantize"),
        ({"quantize": 1.1}, "quantize"),
        ({"random": -0.1}, "random"),
        ({"random": 1.1, "seed": 1}, "random"),
        ({"amount": -0.1}, "amount"),
        ({"amount": 1.1}, "amount"),
        ({}, "MAX_SPAN_BEATS"),
    ],
)
def test_apply_groove_rejects_invalid_settings_and_excess_span(settings, expected):
    pitch = Pitch.from_midi(60)
    straight = Sequence.from_events([Event(0.0, 0.125, pitch)])
    template = extract_groove(straight, base_unit_beats=1.0, loop_length_beats=1.0)
    sequence = straight
    if expected == "MAX_SPAN_BEATS":
        # Quantization moves the start to the limit, preserving the duration.
        sequence = Sequence.from_events([Event(MAX_SPAN_BEATS - 0.125, 0.125, pitch)])

    message = ""
    try:
        apply_groove(sequence, template, **settings)
    except ValueError as error:
        message = str(error)
    assert expected in message
