import json
import tkinter as tk

with open("network_devices.json", "r") as file:
    devices = json.load(file)

window = tk.Tk()
window.title("Network Device Viewer")
window.geometry("400x300")

def show_device():
    device = devices[0]

    output = f"""
Name: {device['Name']}
IP: {device['IP']}
MAC: {device['MAC']}
RAM: {device['RAM']}
SSD: {device['SSD_Size']}
Free Space: {device['Free_Space']}
"""

    label.config(text=output)

button = tk.Button(window, text="Show Device", command=show_device)
button.pack()

label = tk.Label(window, text="")
label.pack()

name_entry = tk.Entry(window)
name_entry.pack()
ip_entry = tk.Entry(window)
ip_entry.pack()
mac_entry = tk.Entry(window)
mac_entry.pack()
ram_entry = tk.Entry(window)
ram_entry.pack()
ssd_entry = tk.Entry(window)
ssd_entry.pack()
space_entry = tk.Entry(window)
space_entry.pack()

def add_device():
    new_device = {
        "Name": name_entry.get(),
        "IP": ip_entry.get(),
        "MAC": mac_entry.get(),
        "RAM": ram_entry.get(),
        "SSD_Size": ssd_entry.get(),
        "Free_Space": space_entry.get()
    }

    devices.append(new_device)

    save_data()

def save_data():
    with open("network_devices.json", "w") as file:
        json.dump(devices, file, indent=4)

add_button = tk.Button(window, text="Add Device", command=add_device)
add_button.pack()

def show_all_devices():
    output = ""

    for device in devices:
        output += f"{device['Name']} - {device['IP']}\n"

    label.config(text=output)

view_button = tk.Button(window, text="View All Devices", command=show_all_devices)
view_button.pack()

def update_device():
    target_name = name_entry.get()

    for device in devices:
        if device["Name"] == target_name:
            device["IP"] = ip_entry.get()
            device["MAC"] = mac_entry.get()
            device["RAM"] = ram_entry.get()
            device["SSD_Size"] = ssd_entry.get()
            device["Free_Space"] = space_entry.get()

    save_data()

update_button = tk.Button(window, text="Update Device", command=update_device)
update_button.pack()

def delete_device():
    target_name = name_entry.get()

    global devices
    devices = [d for d in devices if d["Name"] != target_name]

    save_data()

delete_button = tk.Button(window, text="Delete Device", command=delete_device)
delete_button.pack()


window.mainloop()

