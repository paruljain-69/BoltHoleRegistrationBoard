import tkinter as tk

class BoltHoleRegistrationBoard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bolt-Hole Registration Board [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.offset_x = tk.IntVar(value=0)
        self.offset_y = tk.IntVar(value=0)
        self.target_x = 15
        self.target_y = 10

        self._build_ui()
        self._redraw_canvas()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Bolt-Hole Registration Board Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Nudge the top plate using X and Y controls until all bolt holes align perfectly.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Plate Nudge Controls", font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        slider_box = tk.Frame(right_panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=12, pady=12)
        slider_box.pack(fill=tk.X, padx=16, pady=(0, 16))

        tk.Label(slider_box, text="X Offset:", font=("Segoe UI", 9, "bold"), fg="#475569", bg="#F8FAFC").pack(anchor="w")
        tk.Scale(slider_box, from_=-30, to=30, orient=tk.HORIZONTAL, variable=self.offset_x, command=lambda _: self._redraw_canvas(), bg="#F8FAFC").pack(fill=tk.X, pady=(0, 8))

        tk.Label(slider_box, text="Y Offset:", font=("Segoe UI", 9, "bold"), fg="#475569", bg="#F8FAFC").pack(anchor="w")
        tk.Scale(slider_box, from_=-30, to=30, orient=tk.HORIZONTAL, variable=self.offset_y, command=lambda _: self._redraw_canvas(), bg="#F8FAFC").pack(fill=tk.X)

        self.status_lbl = tk.Label(right_panel, text="Status: Misaligned.", font=("Segoe UI", 9, "bold"), fg="#EF4444", bg="white", wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=10)

    def _redraw_canvas(self):
        c = self.canvas
        c.delete("all")

        ox = self.offset_x.get()
        oy = self.offset_y.get()

        # Base Plate (Fixed)
        c.create_rectangle(120, 100, 320, 260, fill="#E2E8F0", outline="#64748B", width=2)
        c.create_oval(150, 130, 170, 150, fill="#1E293B")
        c.create_oval(270, 130, 290, 150, fill="#1E293B")
        c.create_oval(150, 210, 170, 230, fill="#1E293B")
        c.create_oval(270, 210, 290, 230, fill="#1E293B")

        # Top Plate (Movable with offset)
        px, py = 120 + ox, 100 + oy
        c.create_rectangle(px, py, px + 200, py + 160, fill="", outline="#3B82F6", width=2, dash=(4, 4))
        c.create_oval(px + 30, py + 30, px + 50, py + 50, outline="#3B82F6", width=2)
        c.create_oval(px + 150, py + 30, px + 170, py + 50, outline="#3B82F6", width=2)
        c.create_oval(px + 30, py + 110, px + 50, py + 130, outline="#3B82F6", width=2)
        c.create_oval(px + 150, py + 110, px + 170, py + 130, outline="#3B82F6", width=2)

        if ox == self.target_x and oy == self.target_y:
            self.status_lbl.config(text="Perfect Registration! All 4 bolt holes aligned.", fg="#10B981")
        else:
            self.status_lbl.config(text=f"Current Offset: X={ox}, Y={oy}\nTarget: X={self.target_x}, Y={self.target_y}", fg="#EF4444")

if __name__ == "__main__":
    BoltHoleRegistrationBoard().mainloop()
