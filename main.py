import tkinter as tk
import threading 
import socket
from concurrent.futures import ThreadPoolExecutor
from tkinter import filedialog
from Modules.password_checker import check_password
from Modules.hash_generator import generate_hash
from Modules.port_scanner import scan_ports
from Modules.integrity_checker import (
    calculate_file_hash,
    save_baseline,
    verify_integrity
)


# MAIN WINDOW

root = tk.Tk()
root.title("Cyber Security Toolkit")
root.geometry("900x600")


# LEFT MENU

menu_frame = tk.Frame(root, bg="lightgray", width=200)
menu_frame.pack(side="left", fill="y")


# CONTENT AREA

content_frame = tk.Frame(root)
content_frame.pack(side="right", expand=True, fill="both")


# CLEAR CONTENT

def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()


# HOME SCREEN

def show_home():

    clear_content()

    tk.Label(
        content_frame,
        text="Cyber Security Toolkit",
        font=("Arial", 24, "bold")
    ).pack(pady=40)

    tk.Label(
        content_frame,
        text="Select a tool from the left menu.",
        font=("Arial", 14)
    ).pack()



# PASSWORD CHECKER

def show_password_checker():

    clear_content()

    tk.Label(
        content_frame,
        text="Password Strength Checker",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    tk.Label(
        content_frame,
        text="Enter Password:"
    ).pack()

    password_entry = tk.Entry(
        content_frame,
        width=40,
        show="*"
    )

    password_entry.pack(pady=10)
    show_var = tk.BooleanVar()

    def toggle_password():
        if show_var.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    tk.Checkbutton(
        content_frame,
        text="Show Password",
        variable=show_var,
        command=toggle_password
    ).pack()

    result_label = tk.Label(
        content_frame,
        text="",
        font=("Arial", 14)
    )

    result_label.pack(pady=10)

    def evaluate():

        password = password_entry.get()

        result = check_password(password)

        result_label.config(
            text=f"Strength: {result}"
        )

    tk.Button(
        content_frame,
        text="Check Password",
        command=evaluate
    ).pack(pady=10)



# HASH GENERATOR

from tkinter import ttk

def show_hash_generator():

    clear_content()

    tk.Label(
        content_frame,
        text="Hash Generator",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    tk.Label(
        content_frame,
        text="Enter Text:"
    ).pack()

    text_entry = tk.Entry(
        content_frame,
        width=50
    )
    text_entry.pack(pady=10)

    tk.Label(
        content_frame,
        text="Select Hash Algorithm:"
    ).pack()

    hash_var = tk.StringVar()
    hash_var.set("SHA256")

    hash_menu = ttk.Combobox(
        content_frame,
        textvariable=hash_var,
        values=[
            "MD5",
            "SHA1",
            "SHA224",
            "SHA256",
            "SHA384",
            "SHA512"
        ],
        state="readonly",
        width=20
    )

    hash_menu.pack(pady=5)

    result_label = tk.Label(
        content_frame,
        text="",
        wraplength=600,
        justify="left"
    )
    result_label.pack(pady=10)

    def create_hash():

        text = text_entry.get()

        if not text:
            result_label.config(
                text="Please enter some text."
            )
            return

        hash_type = hash_var.get()

        hash_value = generate_hash(
            text,
            hash_type
        )

        result_label.config(
            text=f"{hash_type} Hash:\n\n{hash_value}"
        )

    tk.Button(
        content_frame,
        text="Generate Hash",
        command=create_hash
    ).pack(pady=10)



# FILE INTEGRITY CHECKER

def show_file_integrity():

    clear_content()

    tk.Label(
        content_frame,
        text="File Integrity Checker",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    result_label = tk.Label(
        content_frame,
        text="Select a file",
        wraplength=700,
        justify="left"
    )

    result_label.pack(pady=20)

    selected_file = {"path": None}

    def choose_file():

        file_path = filedialog.askopenfilename()

        if file_path:
            selected_file["path"] = file_path

            result_label.config(
                text=f"Selected File:\n{file_path}"
            )

    def generate_baseline():

        if not selected_file["path"]:
            result_label.config(
                text="Please select a file first."
            )
            return

        file_hash = save_baseline(
            selected_file["path"]
        )

        result_label.config(
            text=f"Baseline Hash Saved\n\n{file_hash}"
        )

    def check_integrity():

        if not selected_file["path"]:
            result_label.config(
                text="Please select a file first."
            )
            return

        status, message = verify_integrity(
            selected_file["path"]
        )

        if status is True:
            result_label.config(
                text=(
                    "✓ Integrity Verified\n\n"
                    f"Hash:\n{message}"
                )
            )

        elif status is False:
            result_label.config(
                text=(
                    "⚠ File Modified!\n\n"
                    f"Current Hash:\n{message}"
                )
            )

        else:
            result_label.config(
                text=message
            )

    tk.Button(
        content_frame,
        text="Select File",
        command=choose_file
    ).pack(pady=5)

    tk.Button(
        content_frame,
        text="Generate Baseline",
        command=generate_baseline
    ).pack(pady=5)

    tk.Button(
        content_frame,
        text="Verify Integrity",
        command=check_integrity
    ).pack(pady=5)



# PORT SCANNER

def show_port_scanner():

    clear_content()

    tk.Label(
        content_frame,
        text="Port Scanner",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    tk.Label(
        content_frame,
        text="Enter IP Address or Hostname:"
    ).pack()

    ip_entry = tk.Entry(
        content_frame,
        width=30
    )
    ip_entry.pack(pady=5)

    tk.Label(
        content_frame,
        text="Start Port:"
    ).pack()

    start_port_entry = tk.Entry(
        content_frame,
        width=15
    )
    start_port_entry.insert(0, "1")
    start_port_entry.pack(pady=5)

    tk.Label(
        content_frame,
        text="End Port:"
    ).pack()

    end_port_entry = tk.Entry(
        content_frame,
        width=15
    )
    end_port_entry.insert(0, "1024")
    end_port_entry.pack(pady=5)

    output_box = tk.Text(
        content_frame,
        height=15,
        width=70
    )
    output_box.pack(pady=10)

    status_label = tk.Label(
        content_frame,
        text=""
    )
    status_label.pack()

    def scan():

        output_box.delete("1.0", tk.END)

        host = ip_entry.get().strip()

        if not host:
            output_box.insert(
                tk.END,
                "Please enter a hostname or IP address.\n"
            )
            return

        try:
            ip = socket.gethostbyname(host)

        except socket.gaierror:
            output_box.insert(
                tk.END,
                "Invalid Hostname/IP Address\n"
            )
            return

        try:
            start_port = int(start_port_entry.get())
            end_port = int(end_port_entry.get())

        except ValueError:
            output_box.insert(
                tk.END,
                "Ports must be numbers.\n"
            )
            return

        if start_port < 1 or end_port > 65535:
            output_box.insert(
                tk.END,
                "Ports must be between 1 and 65535.\n"
            )
            return

        if start_port > end_port:
            output_box.insert(
                tk.END,
                "Start Port must be less than End Port.\n"
            )
            return

        output_box.insert(
            tk.END,
            f"Scanning {host} ({ip})...\n\n"
        )

        status_label.config(text="Scanning...")

        open_ports = []

        for port in range(start_port, end_port + 1):

            try:
                sock = socket.socket(
                    socket.AF_INET,
                    socket.SOCK_STREAM
                )

                sock.settimeout(0.2)

                result = sock.connect_ex(
                    (ip, port)
                )

                if result == 0:
                    open_ports.append(port)

                sock.close()

            except:
                pass

        if not open_ports:

            output_box.insert(
                tk.END,
                "No open ports found.\n"
            )

        else:

            output_box.insert(
                tk.END,
                "Open Ports:\n\n"
            )

            for port in open_ports:

                output_box.insert(
                    tk.END,
                    f"Port {port} is OPEN\n"
                )

        output_box.insert(
            tk.END,
            "\n\nScan Complete."
        )

        status_label.config(text="Scan Complete")

    def start_scan():

        threading.Thread(
            target=scan,
            daemon=True
        ).start()

    tk.Button(
        content_frame,
        text="Start Scan",
        command=start_scan
    ).pack(pady=10)




# MENU TITLE

tk.Label(
    menu_frame,
    text="TOOLS",
    bg="lightgray",
    font=("Arial", 16, "bold")
).pack(pady=20)



# MENU BUTTONS

tk.Button(
    menu_frame,
    text="Home",
    width=20,
    command=show_home
).pack(pady=5)

tk.Button(
    menu_frame,
    text="Password Checker",
    width=20,
    command=show_password_checker
).pack(pady=5)

tk.Button(
    menu_frame,
    text="Hash Generator",
    width=20,
    command=show_hash_generator
).pack(pady=5)

tk.Button(
    menu_frame,
    text="File Integrity Checker",
    width=20,
    command=show_file_integrity
).pack(pady=5)

tk.Button(
    menu_frame,
    text="Port Scanner",
    width=20,
    command=show_port_scanner
).pack(pady=5)



# START HOME PAGE

show_home()

root.mainloop()