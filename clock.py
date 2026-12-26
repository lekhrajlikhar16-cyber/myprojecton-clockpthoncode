"""A small desktop clock built with Python's standard-library Tkinter."""

from datetime import datetime
import math
import tkinter as tk


class ClockApp:
    """Display the current local time as an analog and digital clock."""

    BACKGROUND = "#101820"
    FACE = "#172630"
    TEXT = "#f2f5f7"
    ACCENT = "#49c5b6"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Clock")
        self.root.configure(bg=self.BACKGROUND)
        self.root.minsize(320, 420)

        self.canvas = tk.Canvas(
            root,
            width=360,
            height=360,
            bg=self.BACKGROUND,
            highlightthickness=0,
        )
        self.canvas.pack(fill="both", expand=True, padx=16, pady=(16, 4))

        self.time_label = tk.Label(
            root,
            font=("Segoe UI", 30, "bold"),
            fg=self.TEXT,
            bg=self.BACKGROUND,
        )
        self.time_label.pack(pady=(0, 2))

        self.date_label = tk.Label(
            root,
            font=("Segoe UI", 12),
            fg="#a9bac4",
            bg=self.BACKGROUND,
        )
        self.date_label.pack(pady=(0, 16))

        self.root.bind("<Escape>", lambda _event: self.root.destroy())
        self.root.bind("<Configure>", self._on_resize)
        self._draw_clock()

    def _on_resize(self, event: tk.Event) -> None:
        if event.widget is self.root:
            self._draw_clock()

    def _draw_clock(self) -> None:
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if width <= 1 or height <= 1:
            return

        self.canvas.delete("all")
        center_x, center_y = width / 2, height / 2
        radius = max(20, min(width, height) / 2 - 18)

        self.canvas.create_oval(
            center_x - radius,
            center_y - radius,
            center_x + radius,
            center_y + radius,
            fill=self.FACE,
            outline="#324752",
            width=2,
        )

        for hour in range(60):
            angle = math.radians(hour * 6 - 90)
            is_hour_mark = hour % 5 == 0
            outer = radius - 12
            inner = radius - (30 if is_hour_mark else 20)
            self.canvas.create_line(
                center_x + inner * math.cos(angle),
                center_y + inner * math.sin(angle),
                center_x + outer * math.cos(angle),
                center_y + outer * math.sin(angle),
                fill=self.TEXT if is_hour_mark else "#627782",
                width=3 if is_hour_mark else 1,
                capstyle=tk.ROUND,
            )

        now = datetime.now()
        self._draw_hand(now.hour % 12 + now.minute / 60, 12, radius * 0.48, 5)
        self._draw_hand(now.minute + now.second / 60, 60, radius * 0.68, 3)
        self._draw_hand(now.second, 60, radius * 0.78, 1, self.ACCENT)
        self.canvas.create_oval(
            center_x - 5,
            center_y - 5,
            center_x + 5,
            center_y + 5,
            fill=self.ACCENT,
            outline="",
        )

        self.time_label.config(text=now.strftime("%I:%M:%S %p"))
        self.date_label.config(text=now.strftime("%A, %B %d, %Y"))
        self.root.after(250, self._draw_clock)

    def _draw_hand(
        self,
        value: float,
        divisions: int,
        length: float,
        width: int,
        color: str = TEXT,
    ) -> None:
        angle = math.radians(value * 360 / divisions - 90)
        center_x = self.canvas.winfo_width() / 2
        center_y = self.canvas.winfo_height() / 2
        self.canvas.create_line(
            center_x,
            center_y,
            center_x + length * math.cos(angle),
            center_y + length * math.sin(angle),
            fill=color,
            width=width,
            capstyle=tk.ROUND,
        )


def main() -> None:
    root = tk.Tk()
    ClockApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()