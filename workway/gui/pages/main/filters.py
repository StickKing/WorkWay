"""Module contain filters for main page."""
from __future__ import annotations

from typing import TYPE_CHECKING

from flet import Button, FloatingActionButton, ControlEvent, Column, ElevatedButton, FilledButton, MainAxisAlignment

if TYPE_CHECKING:
    from .page import MainPage


class HideFilter:
    """Hide selected work."""

    __slots__ = (
        "_page",
        "_control",
        "_previous_floating_action_button",
    )

    def __init__(self, page: MainPage) -> None:
        """Initialize."""
        self._page = page
        self._control = Button(
            "Скрыть",
            on_click=self._make_work_selected
        )
        self._previous_floating_action_button = None

    def get_control(self) -> Button:
        """Get filter control."""
        return self._control

    def _make_work_selected(self, event: ControlEvent) -> None:
        """Create hide check box and hide button."""
        self._page.work_column.controls = self._page.get_works(is_filter=True)
        self._previous_floating_action_button = (
            self._page.main_view.floating_action_button
        )
        self._page.main_view.floating_action_button = FloatingActionButton(
            content=Column(
                [
                    ElevatedButton(
                        "Выбрать все",
                        on_click=(
                            self._select_all_action
                        ),
                        data=True,
                    ),
                    FilledButton(
                        "Применить фильтр",
                        on_click=self._filter,
                    ),
                ],
                alignment=MainAxisAlignment.CENTER,
            ),
            bgcolor=None,
            width=200,
        )
        self._page.main_view.update()

        self._page.update()

    def _filter(self, event: ControlEvent) -> None:
        """Filter on click method for floating action button."""
        work_ids = {
            work_tile.work.id
            for work_tile in self._page.work_column.controls
            if not work_tile.filter_checkbox.value
        }
        self._page.work_column.controls = self._page.get_works(
            work_ids=work_ids,
        )
        # Return floating action button
        self._page.main_view.floating_action_button = (
            self._previous_floating_action_button
        )
        # Control reset
        self._control.text = "Вернуть скрытые данные"
        self._control.on_click = self._reset

        self._page.update()

    def _select_all_action(
        self,
        event: ControlEvent,
    ) -> None:
        """Select all work."""
        for work_tile in self._page.work_column.controls:
            work_tile.filter_checkbox.value = event.control.data
        self._page.update()

        if event.control.data:
            event.control.data = False
            event.control.text = "Снять выбор со всех"
        else:
            event.control.data = True
            event.control.text = "Выбрать все"

        event.control.update()

    def _reset(self, event: ControlEvent) -> None:
        """Reset filter."""
        self._page.work_column.controls = self._page.get_works()
        self._control.text = "Скрыть"
        self._control.on_click = self._make_work_selected

        self._page.update()
