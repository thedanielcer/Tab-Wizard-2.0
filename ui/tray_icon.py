import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
import threading
import os
import sys
import subprocess
from logger import Logger

logger = Logger("TRAY ICON")

personal_connected = False
work_connected = False
plugin_connected = False

tray_icon = None

def generate_icon():
    """Generate the tray icon dynamically based on connection states"""

    img = Image.new("RGB", (64, 64), color="white")
    draw = ImageDraw.Draw(img)

    base_icon = Image.open(os.path.join(os.path.dirname(__file__), "Tab_Wizard_Icon.png")).resize((64, 64))
    img.paste(base_icon, (0, 0))

    if personal_connected:
        draw.ellipse((48, 8, 56, 16), fill="green")
    else:
        draw.ellipse((48, 8, 56, 16), fill="red")

    if work_connected:
        draw.ellipse((48, 24, 56, 32), fill="green")
    else:
        draw.ellipse((48, 24, 56, 32), fill="red")

    if plugin_connected:
        draw.ellipse((48, 40, 56, 48), fill="green")
    else:
        draw.ellipse((48, 40, 56, 48), fill="red")

    return img

def update_tray_icon():
    """Refresh the tray icon and menu."""
    if tray_icon:
        tray_icon.icon = generate_icon()  # regenerate the image
        tray_icon.menu = pystray.Menu(*create_menu())  # regenerate the menu
        tray_icon.update_menu()  # actually refresh it


def stop_and_restart():
    """Proper hard restart without execl issues."""
    logger.debug(f"Python executable running this: {sys.executable}")
    
    project_root = r"E:\Python Scripts\Tab Wizard"
    os.chdir(project_root)
    python_executable = sys.executable
    logger.debug(f"Using executable: {python_executable}")

    subprocess.Popen([python_executable, "-m", "server.wizard_server"], cwd=project_root)
    os._exit(0)


def create_menu():
    return (
        item(
            f"Personal Edge: {'✅' if personal_connected else '❌'}",
            lambda:None,
            enabled=True
        ),
        item(
            f"Work Edge: {'✅' if work_connected else '❌'}",
            lambda:None,
            enabled=True
        ),
        item(
            f"Plugin: {'✅' if plugin_connected else '❌'}",
            lambda:None,
            enabled=True
        ),
        pystray.Menu.SEPARATOR,
        item('Restart Server 🔄', lambda: stop_and_restart()),
        item('Exit ❌', lambda icon, item: os._exit(0))
    )

def create_tray_icon():
    """Create the tray icon"""
    global tray_icon
    tray_icon = pystray.Icon("Tab Wizard")
    tray_icon.icon = generate_icon()
    tray_icon.menu = pystray.Menu(*create_menu())
    tray_icon.run()
    
def start_tray_icon():
    """Start the tray icon in a background thread"""
    logger.debug(f"Python executable running this: {sys.executable}")
    threading.Thread(target=create_tray_icon, daemon=True).start()

def set_personal_connected(connected: bool):
    """Update the personal connection state"""
    global personal_connected
    personal_connected = connected
    update_tray_icon()

def set_work_connected(connected: bool):
    """Update the work connection state"""
    global work_connected
    work_connected = connected
    update_tray_icon()

def set_plugin_connected(connected: bool):
    """Update the plugin connection state"""
    global plugin_connected
    plugin_connected = connected
    update_tray_icon()
    
