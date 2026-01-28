from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .dom import Node


class Tabs(Node):
    @dataclass
    class Tab:
        id: Optional[str] = None

    @dataclass
    class TabDisabled:
        tab: "Tabs.Tab"

    @dataclass
    class TabEnabled:
        tab: "Tabs.Tab"

    def __init__(self) -> None:
        super().__init__(id=None)
        self.hidden: set[str] = set()
        self.disabled: set[str] = set()

    def hide(self, tab_id: str) -> None:
        self.hidden.add(tab_id)

    def show(self, tab_id: str) -> None:
        self.hidden.discard(tab_id)

    def disable(self, tab_id: str) -> None:
        self.disabled.add(tab_id)

    def enable(self, tab_id: str) -> None:
        self.disabled.discard(tab_id)


class ContentTabs(Tabs):
    pass


@dataclass
class TabPane(Node):
    title: str = ""
    disabled: bool = False


class ContentSwitcher(Node):
    pass


@dataclass
class TabbedContent(Node):
    panes: list[TabPane] = field(default_factory=list)

    def __post_init__(self) -> None:
        tabs = ContentTabs()
        switcher = ContentSwitcher()
        self.add_child(tabs)
        self.add_child(switcher)

    def add_pane(self, pane: TabPane) -> None:
        self.panes.append(pane)
        self.get_child_by_type(ContentSwitcher).add_child(pane)

    def _on_tabs_tab_disabled(self, event: Tabs.TabDisabled) -> None:
        """Handle a tab being disabled.

        This must only affect the TabPane owned by this TabbedContent, i.e. a
        direct child of this TabbedContent's ContentSwitcher.
        """

        tab_id = event.tab.id or ""
        switcher = self.get_child_by_type(ContentSwitcher)
        switcher.get_child_by_id(tab_id, expect_type=TabPane).disabled = True

    def _on_tabs_tab_enabled(self, event: Tabs.TabEnabled) -> None:
        """Handle a tab being enabled.

        This must only affect the TabPane owned by this TabbedContent, i.e. a
        direct child of this TabbedContent's ContentSwitcher.
        """

        tab_id = event.tab.id or ""
        switcher = self.get_child_by_type(ContentSwitcher)
        switcher.get_child_by_id(tab_id, expect_type=TabPane).disabled = False

    def disable_tab(self, tab_id: str) -> None:
        """Disable a tab in this TabbedContent.

        This operates on this TabbedContent's *local* ContentTabs child, not on
        any nested TabbedContent instances.
        """

        self.get_child_by_type(ContentTabs).disable(tab_id)

    def enable_tab(self, tab_id: str) -> None:
        """Enable a tab in this TabbedContent.

        This operates on this TabbedContent's *local* ContentTabs child, not on
        any nested TabbedContent instances.
        """

        self.get_child_by_type(ContentTabs).enable(tab_id)

    def hide_tab(self, tab_id: str) -> None:
        """Hide a tab in this TabbedContent.

        This operates on this TabbedContent's *local* ContentTabs child, not on
        any nested TabbedContent instances.
        """

        self.get_child_by_type(ContentTabs).hide(tab_id)

    def show_tab(self, tab_id: str) -> None:
        """Show a tab in this TabbedContent.

        This operates on this TabbedContent's *local* ContentTabs child, not on
        any nested TabbedContent instances.
        """

        self.get_child_by_type(ContentTabs).show(tab_id)

    def tabs_state(self) -> tuple[set[str], set[str]]:
        tabs = self.get_child_by_type(ContentTabs)
        return set(tabs.hidden), set(tabs.disabled)
