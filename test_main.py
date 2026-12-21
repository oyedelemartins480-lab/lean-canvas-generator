from canvas import render


def test_render_fills_gaps():
    out = render("X", {"Problem": "queues"})
    assert "queues" in out and "_To be decided_" in out
