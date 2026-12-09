"""Bilateral L/R grid-row kit — shared by every Objective tab with a
reflex/myotome/dermatome-style table (Neurological now; Sensory, Muscle,
and the ROM tables later). Centralizing this here means those later tabs
reuse the same row shape instead of re-deriving column widths by feel —
the same principle as widgets.field_left_slot()/make_subsection_header()
for the assessment sections.
"""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Pango  # noqa: E402

from ..widgets import side_tag  # noqa: E402

# Label column width for a compact grid row (e.g. "Biceps   C5/6").
# Every grid row in every section uses this same constant so label columns
# line up down the whole tab. Narrowed 170 -> 80 on 2026-12-09 so the
# Neurological tab (two full 6-chip myotome gangs per row) fits beside the
# Ctrl+K/F10 side panel (~845px content width at 1440px): labels now wrap
# onto two lines ("C6  Thumb &" / "index") instead. 80 is just over the
# widest single word in any Neurological label ("Brachiorad", 76px), so a
# label never has to break mid-word. Fixed (min == natural), not adaptive,
# so the gangs stay aligned row to row.
GRID_LABEL_COL_PX = 80

# Gap between a grid row's parts (label | L cell | R cell).
GRID_ROW_SPACING = 4


def grid_label(text: str) -> Gtk.Label:
    lbl = Gtk.Label(label=text)
    lbl.set_halign(Gtk.Align.START)
    lbl.set_xalign(0.0)
    lbl.set_wrap(True)
    lbl.set_wrap_mode(Pango.WrapMode.WORD)
    # max_width_chars=1 stops the label's NATURAL width being its whole
    # one-line text, so min == natural == GRID_LABEL_COL_PX on every row.
    lbl.set_max_width_chars(1)
    lbl.set_size_request(GRID_LABEL_COL_PX, -1)
    lbl.set_hexpand(False)
    return lbl


def bilateral_header_row() -> Gtk.Box:
    """Blank label-width spacer + centered "Left" / "Right" column headers."""
    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=GRID_ROW_SPACING)
    spacer = Gtk.Box()
    spacer.set_size_request(GRID_LABEL_COL_PX, -1)
    row.append(spacer)
    for side in ("Left", "Right"):
        lbl = Gtk.Label(label=side)
        lbl.add_css_class("grid-col-header")
        lbl.set_hexpand(True)
        lbl.set_halign(Gtk.Align.CENTER)
        row.append(lbl)
    return row


def bilateral_radio_row(label_text: str, left: Gtk.Widget, right: Gtk.Widget) -> Gtk.Box:
    """label | left gang | right gang — the reflex/myotome/dermatome row shape."""
    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=GRID_ROW_SPACING)
    row.add_css_class("grid-row")
    row.append(grid_label(label_text))
    for side, gang in (("L", left), ("R", right)):
        # Tag + gang centred together in this side's half of the row.
        cell = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        cell.set_hexpand(True)
        cell.set_halign(Gtk.Align.CENTER)
        cell.append(side_tag(side))
        cell.append(gang)
        row.append(cell)
    return row


def bilateral_field_row(label_text: str, left_widgets: list[Gtk.Widget], right_widgets: list[Gtk.Widget]) -> Gtk.Box:
    """label | [left widgets...] | [right widgets...] — for neurodynamics rows
    (an optional degree Entry followed by a response Entry, per side)."""
    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=GRID_ROW_SPACING)
    row.add_css_class("grid-row")
    row.append(grid_label(label_text))
    for side, widgets in (("L", left_widgets), ("R", right_widgets)):
        side_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        side_box.set_hexpand(True)
        side_box.append(side_tag(side))
        for w in widgets:
            side_box.append(w)
        row.append(side_box)
    return row
