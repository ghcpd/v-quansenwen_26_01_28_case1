from __future__ import annotations

from minitabbed.tabbed_content import ContentSwitcher, TabbedContent, TabPane, Tabs


def build_nested() -> TabbedContent:
    outer = TabbedContent(id="outer")
    outer.add_pane(TabPane(title="Pane 0", id="tab-0"))
    outer.add_pane(TabPane(title="Pane 1", id="tab-1"))

    host = TabPane(title="Pane 2", id="tab-2")
    inner = TabbedContent(id="inner")
    inner.add_pane(TabPane(title="Inner 0", id="tab-0"))
    inner.add_pane(TabPane(title="Inner 1", id="tab-1"))
    host.add_child(inner)

    outer.add_pane(host)
    return outer


def test_hide_show_scoped_to_outer_tabs() -> None:
    outer = build_nested()
    outer.hide_tab("tab-1")
    hidden, disabled = outer.tabs_state()
    assert "tab-1" in hidden
    assert disabled == set()
    outer.show_tab("tab-1")
    hidden, _ = outer.tabs_state()
    assert "tab-1" not in hidden


def test_disable_enable_scoped_to_outer_tabs() -> None:
    outer = build_nested()
    outer.disable_tab("tab-1")
    hidden, disabled = outer.tabs_state()
    assert "tab-1" in disabled
    assert hidden == set()
    outer.enable_tab("tab-1")
    _, disabled = outer.tabs_state()
    assert "tab-1" not in disabled


def test_event_disables_local_pane_in_nested_tree() -> None:
    outer = build_nested()
    outer._on_tabs_tab_disabled(Tabs.TabDisabled(Tabs.Tab(id="tab-1")))
    pane = outer.get_child_by_type(ContentSwitcher).get_child_by_id("tab-1", expect_type=TabPane)
    assert pane.disabled is True


def test_event_enables_local_pane_in_nested_tree() -> None:
    outer = build_nested()
    outer._on_tabs_tab_disabled(Tabs.TabDisabled(Tabs.Tab(id="tab-1")))
    outer._on_tabs_tab_enabled(Tabs.TabEnabled(Tabs.Tab(id="tab-1")))
    pane = outer.get_child_by_type(ContentSwitcher).get_child_by_id("tab-1", expect_type=TabPane)
    assert pane.disabled is False
