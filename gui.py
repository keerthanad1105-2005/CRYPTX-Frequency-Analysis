import tkinter as tk
from tkinter import messagebox, scrolledtext
from collections import Counter
import string

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from cipher import encrypt, decrypt
from english_frequency import ENGLISH_FREQUENCY
from cryptanalysis import generate_suggestions, attack_ciphertext


# ============================================================
# COLORS — FUTURISTIC CYBER THEME
# ============================================================

BG = "#070b14"
SIDEBAR = "#0b1120"
PANEL = "#101827"
PANEL_2 = "#0d1524"

CYAN = "#00e5ff"
BLUE = "#2979ff"
PURPLE = "#9c27ff"
GREEN = "#00e676"
RED = "#ff3d71"
ORANGE = "#ffab00"

WHITE = "#f5f7ff"
TEXT = "#c7d0e0"
MUTED = "#718096"
BORDER = "#1d2a40"


# ============================================================
# FREQUENCY ANALYSIS
# ============================================================

def get_frequency(text):

    return Counter(
        char
        for char in text.upper()
        if char in string.ascii_uppercase
    )


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("CRYPTX // Substitution Cipher Intelligence")
root.geometry("1280x800")
root.minsize(1100, 700)
root.configure(bg=BG)


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(
    root,
    bg=BG,
    height=75
)

header.pack(
    side="top",
    fill="x"
)

header.pack_propagate(False)


logo = tk.Label(
    header,
    text="◈ CRYPTX",
    font=("Consolas", 22, "bold"),
    bg=BG,
    fg=CYAN
)

logo.pack(
    side="left",
    padx=28
)


system_text = tk.Label(
    header,
    text="SUBSTITUTION CIPHER INTELLIGENCE CONSOLE",
    font=("Consolas", 10),
    bg=BG,
    fg=MUTED
)

system_text.pack(
    side="left",
    padx=10
)


status = tk.Label(
    header,
    text="● SYSTEM ONLINE",
    font=("Consolas", 10, "bold"),
    bg=BG,
    fg=GREEN
)

status.pack(
    side="right",
    padx=28
)


# ============================================================
# MAIN CONTAINER
# ============================================================

main_container = tk.Frame(
    root,
    bg=BG
)

main_container.pack(
    fill="both",
    expand=True
)


# ============================================================
# SIDEBAR
# ============================================================

sidebar = tk.Frame(
    main_container,
    bg=SIDEBAR,
    width=220
)

sidebar.pack(
    side="left",
    fill="y"
)

sidebar.pack_propagate(False)


side_title = tk.Label(
    sidebar,
    text="OPERATIONS",
    font=("Consolas", 9, "bold"),
    bg=SIDEBAR,
    fg=MUTED
)

side_title.pack(
    anchor="w",
    padx=25,
    pady=(25, 15)
)


def sidebar_button(text):

    button = tk.Button(
        sidebar,
        text=text,
        font=("Consolas", 10, "bold"),
        bg=SIDEBAR,
        fg=TEXT,
        activebackground=PANEL,
        activeforeground=CYAN,
        relief="flat",
        bd=0,
        anchor="w",
        padx=25,
        pady=12,
        cursor="hand2"
    )

    button.pack(
        fill="x"
    )

    return button


dashboard_btn = sidebar_button("◈  DASHBOARD")
cipher_btn = sidebar_button("▣  CIPHER OPERATIONS")
analysis_btn = sidebar_button("▥  FREQUENCY ANALYSIS")
crypto_btn = sidebar_button("◇  CRYPTANALYSIS")
attack_btn = sidebar_button("⚔  ATTACK SIMULATION")


separator = tk.Frame(
    sidebar,
    bg=BORDER,
    height=1
)

separator.pack(
    fill="x",
    padx=20,
    pady=20
)


info_label = tk.Label(
    sidebar,
    text="INFORMATION &\nNETWORK SECURITY",
    font=("Consolas", 8, "bold"),
    justify="left",
    bg=SIDEBAR,
    fg=MUTED
)

info_label.pack(
    anchor="w",
    padx=25
)


version_label = tk.Label(
    sidebar,
    text="CRYPTX v1.0",
    font=("Consolas", 8),
    bg=SIDEBAR,
    fg=MUTED
)

version_label.pack(
    side="bottom",
    anchor="w",
    padx=25,
    pady=20
)


# ============================================================
# CONTENT AREA
# ============================================================

content = tk.Frame(
    main_container,
    bg=BG
)

content.pack(
    side="left",
    fill="both",
    expand=True
)


# ============================================================
# TITLE
# ============================================================

title_frame = tk.Frame(
    content,
    bg=BG
)

title_frame.pack(
    fill="x",
    padx=30,
    pady=(25, 15)
)


title = tk.Label(
    title_frame,
    text="CIPHER INTELLIGENCE",
    font=("Consolas", 20, "bold"),
    bg=BG,
    fg=WHITE
)

title.pack(
    anchor="w"
)


subtitle = tk.Label(
    title_frame,
    text="Frequency-based cryptanalysis of monoalphabetic substitution ciphers",
    font=("Consolas", 9),
    bg=BG,
    fg=MUTED
)

subtitle.pack(
    anchor="w",
    pady=(5, 0)
)


# ============================================================
# STATISTICS CARDS
# ============================================================

stats_frame = tk.Frame(
    content,
    bg=BG
)

stats_frame.pack(
    fill="x",
    padx=30,
    pady=10
)


def create_stat_card(parent, title_text, value_text, accent):

    card = tk.Frame(
        parent,
        bg=PANEL,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    title_label = tk.Label(
        card,
        text=title_text,
        font=("Consolas", 8, "bold"),
        bg=PANEL,
        fg=MUTED
    )

    title_label.pack(
        anchor="w",
        padx=18,
        pady=(15, 5)
    )

    value_label = tk.Label(
        card,
        text=value_text,
        font=("Consolas", 20, "bold"),
        bg=PANEL,
        fg=accent
    )

    value_label.pack(
        anchor="w",
        padx=18,
        pady=(0, 15)
    )

    return value_label


total_value = create_stat_card(
    stats_frame,
    "TOTAL CHARACTERS",
    "000",
    CYAN
)

unique_value = create_stat_card(
    stats_frame,
    "UNIQUE LETTERS",
    "00",
    BLUE
)

most_value = create_stat_card(
    stats_frame,
    "MOST FREQUENT",
    "---",
    PURPLE
)

security_value = create_stat_card(
    stats_frame,
    "SECURITY STATUS",
    "READY",
    GREEN
)


# ============================================================
# INPUT / OUTPUT AREA
# ============================================================

workspace = tk.Frame(
    content,
    bg=BG
)

workspace.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=10
)


# ============================================================
# LEFT PANEL
# ============================================================

left_panel = tk.Frame(
    workspace,
    bg=PANEL,
    highlightbackground=BORDER,
    highlightthickness=1
)

left_panel.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8)
)


input_title = tk.Label(
    left_panel,
    text="▰ CIPHERTEXT STREAM",
    font=("Consolas", 10, "bold"),
    bg=PANEL,
    fg=CYAN
)

input_title.pack(
    anchor="w",
    padx=18,
    pady=(18, 8)
)


input_box = scrolledtext.ScrolledText(
    left_panel,
    height=9,
    bg="#080e19",
    fg=WHITE,
    insertbackground=CYAN,
    selectbackground=BLUE,
    font=("Consolas", 10),
    relief="flat",
    bd=0,
    wrap=tk.WORD
)

input_box.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=(0, 15)
)


# ============================================================
# BUTTON AREA
# ============================================================

button_frame = tk.Frame(
    left_panel,
    bg=PANEL
)

button_frame.pack(
    fill="x",
    padx=18,
    pady=(0, 18)
)


def cyber_button(text, command, color):

    button = tk.Button(
        button_frame,
        text=text,
        command=command,
        font=("Consolas", 8, "bold"),
        bg=color,
        fg=BG,
        activebackground=WHITE,
        activeforeground=BG,
        relief="flat",
        bd=0,
        padx=10,
        pady=8,
        cursor="hand2"
    )

    return button


# ============================================================
# OUTPUT PANEL
# ============================================================

output_title = tk.Label(
    left_panel,
    text="▰ OPERATION OUTPUT",
    font=("Consolas", 10, "bold"),
    bg=PANEL,
    fg=PURPLE
)

output_title.pack(
    anchor="w",
    padx=18,
    pady=(5, 8)
)


output_box = scrolledtext.ScrolledText(
    left_panel,
    height=7,
    bg="#080e19",
    fg=TEXT,
    font=("Consolas", 9),
    relief="flat",
    bd=0,
    wrap=tk.WORD
)

output_box.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=(0, 18)
)

# ============================================================
# FREQUENCY SPECTRUM PANEL
# ============================================================

spectrum_panel = tk.Frame(
    workspace,
    bg=PANEL,
    highlightbackground=BORDER,
    highlightthickness=1
)

spectrum_panel.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(8, 8)
)


spectrum_title = tk.Label(
    spectrum_panel,
    text="▥ LIVE FREQUENCY SPECTRUM",
    font=("Consolas", 10, "bold"),
    bg=PANEL,
    fg=CYAN
)

spectrum_title.pack(
    anchor="w",
    padx=18,
    pady=(18, 5)
)


spectrum_subtitle = tk.Label(
    spectrum_panel,
    text="REAL-TIME LETTER DISTRIBUTION",
    font=("Consolas", 7),
    bg=PANEL,
    fg=MUTED
)

spectrum_subtitle.pack(
    anchor="w",
    padx=18,
    pady=(0, 5)
)


# ============================================================
# MATPLOTLIB FIGURE
# ============================================================

figure = Figure(
    figsize=(5, 4),
    dpi=90,
    facecolor=PANEL
)

ax = figure.add_subplot(111)

ax.set_facecolor("#080e19")

ax.tick_params(
    colors=TEXT,
    labelsize=7
)

for spine in ax.spines.values():

    spine.set_color(BORDER)


ax.set_title(
    "LETTER FREQUENCY",
    color=CYAN,
    fontsize=9,
    fontfamily="monospace"
)

ax.set_xlabel(
    "CHARACTER",
    color=MUTED,
    fontsize=7
)

ax.set_ylabel(
    "COUNT",
    color=MUTED,
    fontsize=7
)


letters = list(
    string.ascii_uppercase
)

initial_values = [
    0
    for _ in letters
]


bars = ax.bar(
    letters,
    initial_values
)

ax.set_ylim(
    0,
    10
)


figure.tight_layout()


canvas = FigureCanvasTkAgg(
    figure,
    master=spectrum_panel
)

canvas.draw()

canvas.get_tk_widget().pack(
    fill="both",
    expand=True,
    padx=15,
    pady=(0, 15)
)

# ============================================================
# RIGHT PANEL
# ============================================================

right_panel = tk.Frame(
    workspace,
    bg=PANEL,
    width=370,
    highlightbackground=BORDER,
    highlightthickness=1
)

right_panel.pack(
    side="right",
    fill="both",
    padx=(8, 0)
)

right_panel.pack_propagate(False)


result_title = tk.Label(
    right_panel,
    text="◈ ANALYSIS TERMINAL",
    font=("Consolas", 10, "bold"),
    bg=PANEL,
    fg=CYAN
)

result_title.pack(
    anchor="w",
    padx=18,
    pady=(18, 8)
)


result_box = scrolledtext.ScrolledText(
    right_panel,
    bg="#080e19",
    fg=TEXT,
    insertbackground=CYAN,
    font=("Consolas", 9),
    relief="flat",
    bd=0,
    wrap=tk.NONE
)

result_box.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=(0, 18)
)


# ============================================================
# OPERATION FUNCTIONS
# ============================================================

def encrypt_text():

    text = input_box.get(
        "1.0",
        tk.END
    ).strip()

    if not text:

        messagebox.showwarning(
            "INPUT REQUIRED",
            "Enter plaintext first."
        )

        return

    result = encrypt(text)

    output_box.delete(
        "1.0",
        tk.END
    )

    output_box.insert(
        tk.END,
        result
    )

    security_value.config(
        text="ENCRYPTED",
        fg=CYAN
    )


def decrypt_text():

    text = input_box.get(
        "1.0",
        tk.END
    ).strip()

    if not text:

        messagebox.showwarning(
            "INPUT REQUIRED",
            "Enter ciphertext first."
        )

        return

    result = decrypt(text)

    output_box.delete(
        "1.0",
        tk.END
    )

    output_box.insert(
        tk.END,
        result
    )

    security_value.config(
        text="DECRYPTED",
        fg=GREEN
    )


def frequency_analysis():

    text = input_box.get(
        "1.0",
        tk.END
    ).strip()

    if not text:

        messagebox.showwarning(
            "INPUT REQUIRED",
            "Enter ciphertext first."
        )

        return

    frequency = get_frequency(text)

                # ========================================================
    # LIVE FREQUENCY SPECTRUM
    # ========================================================

    values = [
        frequency[letter]
        for letter in letters
    ]

    ax.clear()

    ax.set_facecolor("#080e19")

    maximum = max(values) if values else 1

    # Find highest-frequency letter
    highest_letter = max(
        frequency,
        key=frequency.get
    ) if frequency else None

    # Create bar chart
    bars = ax.bar(
        letters,
        values,
        color=CYAN,
        edgecolor=BLUE,
        linewidth=0.7
    )

    # Highlight most frequent character
    if highest_letter:

        highest_index = letters.index(
            highest_letter
        )

        bars[highest_index].set_color(
            PURPLE
        )

        bars[highest_index].set_edgecolor(
            WHITE
        )

    # Chart title
    ax.set_title(
        "LIVE LETTER FREQUENCY",
        color=CYAN,
        fontsize=10,
        fontweight="bold",
        fontfamily="monospace",
        pad=10
    )

    # Axis labels
    ax.set_xlabel(
        "ALPHABET",
        color=MUTED,
        fontsize=7,
        fontfamily="monospace"
    )

    ax.set_ylabel(
        "OCCURRENCES",
        color=MUTED,
        fontsize=7,
        fontfamily="monospace"
    )

    # Axis appearance
    ax.tick_params(
        colors=TEXT,
        labelsize=7
    )

    # Border
    for spine in ax.spines.values():

        spine.set_color(
            BORDER
        )

    # Dynamic Y-axis
    ax.set_ylim(
        0,
        maximum + 2
    )

    # Grid
    ax.grid(
        axis="y",
        alpha=0.15,
        linestyle="--"
    )

    # Frequency values above bars
    for bar, value in zip(
        bars,
        values
    ):

        if value > 0:

            ax.text(
                bar.get_x()
                + bar.get_width() / 2,

                value + 0.15,

                str(value),

                ha="center",
                va="bottom",

                color=WHITE,

                fontsize=7,

                fontfamily="monospace"
            )

    # Mark highest-frequency character
    if highest_letter:

        highest_count = frequency[
            highest_letter
        ]

        ax.text(
            highest_index,
            highest_count + 0.8,

            f"MAX: {highest_letter}",

            ha="center",
            color=PURPLE,

            fontsize=7,
            fontweight="bold",

            fontfamily="monospace"
        )

    figure.tight_layout()

    canvas.draw_idle()
    total = sum(
        frequency.values()
    )

    unique = len(frequency)

    total_value.config(
        text=str(total).zfill(3)
    )

    unique_value.config(
        text=str(unique).zfill(2)
    )

    if frequency:

        most = max(
            frequency,
            key=frequency.get
        )

        most_value.config(
            text=f"{most} ({frequency[most]})"
        )

    result_box.delete(
        "1.0",
        tk.END
    )

    result_box.insert(
        tk.END,
        "FREQUENCY DISTRIBUTION\n"
    )

    result_box.insert(
        tk.END,
        "=" * 40 + "\n\n"
    )

    result_box.insert(
        tk.END,
        f"{'LETTER':<10}"
        f"{'COUNT':<10}"
        f"{'PERCENT':<10}\n"
    )

    result_box.insert(
        tk.END,
        "-" * 35 + "\n"
    )

    for letter in string.ascii_uppercase:

        count = frequency[letter]

        percentage = (
            (count / total) * 100
            if total
            else 0
        )

        result_box.insert(
            tk.END,
            f"{letter:<10}"
            f"{count:<10}"
            f"{percentage:>6.2f}%\n"
        )

    security_value.config(
        text="ANALYZED",
        fg=CYAN
    )


def cryptanalysis():

    text = input_box.get(
        "1.0",
        tk.END
    ).strip()

    if not text:

        messagebox.showwarning(
            "INPUT REQUIRED",
            "Enter ciphertext first."
        )

        return

    frequency = get_frequency(text)

    suggestions = generate_suggestions(
        frequency
    )

    result_box.delete(
        "1.0",
        tk.END
    )

    result_box.insert(
        tk.END,
        "CRYPTANALYSIS MAPPING\n"
    )

    result_box.insert(
        tk.END,
        "=" * 48 + "\n\n"
    )

    result_box.insert(
        tk.END,
        f"{'CIPHER':<10}"
        f"{'COUNT':<10}"
        f"{'PLAINTEXT'}\n"
    )

    result_box.insert(
        tk.END,
        "-" * 35 + "\n"
    )

    for item in suggestions:

        if item["frequency"] > 0:

            result_box.insert(
                tk.END,
                f"{item['cipher']:<10}"
                f"{item['frequency']:<10}"
                f"{item['possible_plaintext']}\n"
            )

    result_box.insert(
        tk.END,
        "\n" + "-" * 35 + "\n"
    )

    result_box.insert(
        tk.END,
        "STATISTICAL ANALYSIS\n\n"
    )

    result_box.insert(
        tk.END,
        "Mappings are probability-based.\n"
    )

    result_box.insert(
        tk.END,
        "They are not guaranteed plaintext mappings.\n"
    )

    security_value.config(
        text="MAPPING",
        fg=PURPLE
    )


def attack():

    text = input_box.get(
        "1.0",
        tk.END
    ).strip()

    if not text:

        messagebox.showwarning(
            "INPUT REQUIRED",
            "Enter ciphertext first."
        )

        return

    frequency = get_frequency(text)

    attempted = attack_ciphertext(
        text,
        frequency
    )

    result_box.delete(
        "1.0",
        tk.END
    )

    result_box.insert(
        tk.END,
        "⚔ AUTOMATED FREQUENCY ATTACK\n"
    )

    result_box.insert(
        tk.END,
        "=" * 48 + "\n\n"
    )

    result_box.insert(
        tk.END,
        "ATTEMPTED PLAINTEXT\n"
    )

    result_box.insert(
        tk.END,
        "-" * 35 + "\n\n"
    )

    result_box.insert(
        tk.END,
        attempted
    )

    result_box.insert(
        tk.END,
        "\n\n" + "=" * 48 + "\n"
    )

    result_box.insert(
        tk.END,
        "⚠ VULNERABILITY DETECTED\n\n"
    )

    result_box.insert(
        tk.END,
        "The substitution cipher exposes\n"
    )

    result_box.insert(
        tk.END,
        "statistical information through\n"
    )

    result_box.insert(
        tk.END,
        "letter-frequency patterns.\n"
    )

    security_value.config(
        text="VULNERABLE",
        fg=RED
    )


def clear_all():

    input_box.delete(
        "1.0",
        tk.END
    )

    output_box.delete(
        "1.0",
        tk.END
    )

    result_box.delete(
        "1.0",
        tk.END
    )

    total_value.config(
        text="000"
    )

    unique_value.config(
        text="00"
    )

    most_value.config(
        text="---"
    )

    security_value.config(
        text="READY",
        fg=GREEN
    )


# ============================================================
# BUTTONS
# ============================================================

encrypt_btn = cyber_button(
    "ENCRYPT",
    encrypt_text,
    CYAN
)

encrypt_btn.pack(
    side="left",
    padx=(0, 6)
)


decrypt_btn = cyber_button(
    "DECRYPT",
    decrypt_text,
    BLUE
)

decrypt_btn.pack(
    side="left",
    padx=6
)


analyze_btn = cyber_button(
    "ANALYZE",
    frequency_analysis,
    GREEN
)

analyze_btn.pack(
    side="left",
    padx=6
)


crypto_btn2 = cyber_button(
    "CRYPTANALYZE",
    cryptanalysis,
    PURPLE
)

crypto_btn2.pack(
    side="left",
    padx=6
)


attack_btn2 = cyber_button(
    "ATTACK",
    attack,
    RED
)

attack_btn2.pack(
    side="left",
    padx=6
)


clear_btn = cyber_button(
    "CLEAR",
    clear_all,
    ORANGE
)

clear_btn.pack(
    side="left",
    padx=6
)


# ============================================================
# SIDEBAR BUTTON CONNECTIONS
# ============================================================

dashboard_btn.config(
    command=lambda: input_box.focus()
)

cipher_btn.config(
    command=lambda: input_box.focus()
)

analysis_btn.config(
    command=frequency_analysis
)

crypto_btn.config(
    command=cryptanalysis
)

attack_btn.config(
    command=attack
)


# ============================================================
# START
# ============================================================

input_box.focus()

root.mainloop()