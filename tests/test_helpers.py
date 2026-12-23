"""Offline tests for views.helpers (Streamlit is stubbed)."""

import sys
import types
from unittest.mock import MagicMock

import pytest


@pytest.fixture()
def helpers(monkeypatch):
    fake_streamlit = types.ModuleType("streamlit")
    fake_streamlit.markdown = MagicMock()
    monkeypatch.setitem(sys.modules, "streamlit", fake_streamlit)
    monkeypatch.delitem(sys.modules, "views.helpers", raising=False)
    import views.helpers as module

    return module


def _rendered_html(helpers):
    helpers.st.markdown.assert_called_once()
    args, kwargs = helpers.st.markdown.call_args
    assert kwargs == {"unsafe_allow_html": True}
    return args[0]


def test_render_metric_card_shows_label_and_value(helpers):
    helpers.render_metric_card("Sharpe Ratio", "1.42")
    html = _rendered_html(helpers)
    assert 'class="metric-card "' in html
    assert '<div class="metric-label">Sharpe Ratio</div>' in html
    assert '<div class="metric-value">1.42</div>' in html


def test_render_metric_card_includes_css_class(helpers):
    helpers.render_metric_card("Volatility", "12.3%", css_class="highlight")
    html = _rendered_html(helpers)
    assert 'class="metric-card highlight"' in html


def test_render_metric_card_handles_empty_strings(helpers):
    helpers.render_metric_card("", "")
    html = _rendered_html(helpers)
    assert '<div class="metric-label"></div>' in html
    assert '<div class="metric-value"></div>' in html


@pytest.mark.parametrize(
    "label,value,css_class,expected",
    [
        ("<script>alert(1)</script>", "1", "", "&lt;script&gt;"),
        ("Label", "<img src=x onerror=alert(1)>", "", "&lt;img"),
        ("Label", "1", '"><script>', "&quot;&gt;&lt;script&gt;"),
        ("A & B", "1 < 2", "", "A &amp; B"),
    ],
)
def test_render_metric_card_escapes_html(helpers, label, value, css_class, expected):
    helpers.render_metric_card(label, value, css_class=css_class)
    html = _rendered_html(helpers)
    assert expected in html
    assert "<script>" not in html
    assert "<img" not in html
