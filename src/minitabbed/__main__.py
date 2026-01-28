from __future__ import annotations

from .tabbed_content import TabbedContent, TabPane


def build_tree() -> TabbedContent:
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


def main() -> None:
    outer = build_tree()
    outer.hide_tab("tab-1")
    hidden, disabled = outer.tabs_state()
    print("hidden:", sorted(hidden))
    print("disabled:", sorted(disabled))


if __name__ == "__main__":
    main()
