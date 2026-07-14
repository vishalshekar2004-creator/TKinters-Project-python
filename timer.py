import tkinter as tk


class TimerApp:
    """A modern Tkinter-based timer application with start, stop, and reset controls."""

    def __init__(self, root):
        # Store the main window and initialize the timer state.
        self.root = root
        self.root.title("Timer Application")
        self.root.geometry("520x430")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f7fb")

        self.elapsed_seconds = 0
        self.running = False
        self.after_id = None

        # Create all user interface elements.
        self.create_widgets()

        # Bind keyboard shortcuts for a better user experience.
        self.root.bind("<space>", self.toggle_timer)
        self.root.bind("<KeyPress-r>", self.reset_timer_from_keyboard)

    def create_widgets(self):
        """Create the title, timer display, status labels, and buttons."""
        # Title label at the top of the window.
        self.title_label = tk.Label(
            self.root,
            text="Timer Application",
            font=("Segoe UI", 22, "bold"),
            bg="#f4f7fb",
            fg="#1f2937",
            pady=15,
        )
        self.title_label.pack()

        # Main timer display using a digital-looking font.
        self.timer_label = tk.Label(
            self.root,
            text="00:00:00",
            font=("Consolas", 48, "bold"),
            bg="#ffffff",
            fg="#111827",
            relief="ridge",
            bd=2,
            padx=20,
            pady=20,
        )
        self.timer_label.pack(pady=18)

        # Status label showing whether the timer is running or paused.
        self.status_label = tk.Label(
            self.root,
            text="Stopped",
            font=("Segoe UI", 14, "bold"),
            bg="#f4f7fb",
            fg="#dc2626",
        )
        self.status_label.pack(pady=(0, 8))

        # Label showing total elapsed seconds.
        self.elapsed_label = tk.Label(
            self.root,
            text="Elapsed seconds: 0",
            font=("Segoe UI", 12),
            bg="#f4f7fb",
            fg="#374151",
        )
        self.elapsed_label.pack(pady=4)

        # Message label used for reset feedback.
        self.message_label = tk.Label(
            self.root,
            text="Ready to start the timer.",
            font=("Segoe UI", 11),
            bg="#f4f7fb",
            fg="#4b5563",
        )
        self.message_label.pack(pady=8)

        # A short instruction so the controls are obvious to the user.
        self.help_label = tk.Label(
            self.root,
            text="Use Start/Stop buttons or press Space to toggle.",
            font=("Segoe UI", 10),
            bg="#f4f7fb",
            fg="#6b7280",
        )
        self.help_label.pack(pady=(0, 10))

        # Frame containing the control buttons.
        button_frame = tk.Frame(self.root, bg="#f4f7fb")
        button_frame.pack(pady=10)

        self.start_button = tk.Button(
            button_frame,
            text="Start",
            width=12,
            bg="#22c55e",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            command=self.start_timer,
            relief="flat",
        )
        self.start_button.grid(row=0, column=0, padx=10)

        self.stop_button = tk.Button(
            button_frame,
            text="Stop",
            width=12,
            bg="#ef4444",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            command=self.stop_timer,
            relief="flat",
            state=tk.DISABLED,
        )
        self.stop_button.grid(row=0, column=1, padx=10)

        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            width=12,
            bg="#3b82f6",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            command=self.reset_timer,
            relief="flat",
        )
        self.reset_button.grid(row=0, column=2, padx=10)

        self.update_button_states()

    def update_timer(self):
        """Increase the elapsed time by one second and refresh the labels."""
        try:
            if self.running:
                self.elapsed_seconds += 1
                self.timer_label.config(text=self.format_time())
                self.elapsed_label.config(text=f"Elapsed seconds: {self.elapsed_seconds}")
                self.after_id = self.root.after(1000, self.update_timer)
        except tk.TclError:
            # Avoid errors if the window is closed while the timer is running.
            pass

    def start_timer(self):
        """Begin timing if the timer is not currently running."""
        try:
            if not self.running:
                self.running = True
                self.status_label.config(text="Running", fg="#16a34a")
                self.message_label.config(text="Timer started.")
                self.update_button_states()
                self.update_timer()
        except tk.TclError:
            pass

    def stop_timer(self):
        """Pause the timer and stop future updates."""
        try:
            if self.running:
                self.running = False
                self.status_label.config(text="Stopped", fg="#dc2626")
                self.message_label.config(text="Timer paused.")
                self.update_button_states()
                if self.after_id is not None:
                    self.root.after_cancel(self.after_id)
                    self.after_id = None
        except tk.TclError:
            pass

    def reset_timer(self):
        """Stop the timer and reset it to zero."""
        try:
            self.running = False
            if self.after_id is not None:
                self.root.after_cancel(self.after_id)
                self.after_id = None

            self.elapsed_seconds = 0
            self.timer_label.config(text="00:00:00")
            self.elapsed_label.config(text="Elapsed seconds: 0")
            self.status_label.config(text="Reset", fg="#2563eb")
            self.message_label.config(text="Timer reset to 00:00:00.")
            self.update_button_states()
        except tk.TclError:
            pass

    def update_button_states(self):
        """Enable or disable buttons based on the timer state."""
        if self.running:
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
        else:
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)

    def toggle_timer(self, event=None):
        """Toggle between start and stop using the space bar."""
        if self.running:
            self.stop_timer()
        else:
            self.start_timer()

    def reset_timer_from_keyboard(self, event=None):
        """Reset the timer when the R key is pressed."""
        self.reset_timer()

    def format_time(self):
        """Convert elapsed seconds to HH:MM:SS format."""
        hours = self.elapsed_seconds // 3600
        minutes = (self.elapsed_seconds % 3600) // 60
        seconds = self.elapsed_seconds % 60
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = TimerApp(root)
        root.mainloop()
    except Exception as exc:
        print(f"An error occurred: {exc}")
