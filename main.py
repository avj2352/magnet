"""
Mac OS window Manager - Arrange windows using keyboard shortcuts
- Cmd+Left: Snap window to left half
- Cmd+Right: Snap window to right half
- Cmd+Up: Maximize window
- Cmd+h: Minimize window

Requirements:
macOS: pip install pyobjc-framework-Cocoa pyobjc-framework-Quartz keyboard
"""

import sys
import platform
import subprocess
from keyboard import add_hotkey, wait
# ..mac os libs
from AppKit import NSWorkspace, NSScreen
import Quartz.CoreGraphics as CG

# identify operating system
OS = platform.system()

# guard clauses
if OS != "Darwin":  # macOS
    print(f"Unsupported OS: {OS}")
    sys.exit(1)

def get_active_window():
    """Get the currently active window on macOS"""
    workspace = NSWorkspace.sharedWorkspace()
    active_app = workspace.activeApplication()
    return active_app

def snap_left():
    """Snap active window to left half"""
    screen = NSScreen.mainScreen()
    frame = screen.visibleFrame()
    full_frame = screen.frame()
    # macOS uses top-left origin for window positioning in AppleScript
    # Convert from bottom-left (Cocoa) to top-left (AppleScript)
    menu_bar_height = full_frame.size.height - frame.size.height - frame.origin.y
    x = int(frame.origin.x)
    y = int(menu_bar_height)
    width = int(frame.size.width / 2)
    height = int(frame.size.height)
    script = f'''
    tell application "System Events"
        set frontApp to first application process whose frontmost is true
        tell frontApp
            tell window 1
                set position to {{{x}, {y}}}
                set size to {{{width}, {height}}}
            end tell
        end tell
    end tell
    '''
    try:
        subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"Error snapping left: {e.stderr.decode()}")

def snap_right():
    """Snap active window to right half"""
    screen = NSScreen.mainScreen()
    frame = screen.visibleFrame()
    full_frame = screen.frame()
    # macOS uses top-left origin for window positioning in AppleScript
    menu_bar_height = full_frame.size.height - frame.size.height - frame.origin.y
    x = int(frame.origin.x + frame.size.width / 2)
    y = int(menu_bar_height)
    width = int(frame.size.width / 2)
    height = int(frame.size.height)
    script = f'''
    tell application "System Events"
        set frontApp to first application process whose frontmost is true
        tell frontApp
            tell window 1
                set position to {{{x}, {y}}}
                set size to {{{width}, {height}}}
            end tell
        end tell
    end tell
    '''
    try:
        subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"Error snapping right: {e.stderr.decode()}")

def maximize():
    """Maximize active window"""
    screen = NSScreen.mainScreen()
    frame = screen.visibleFrame()
    script = f'''
    tell application "System Events"
        set frontApp to first application process whose frontmost is true
        tell frontApp
            tell window 1
                set position to {{{int(frame.origin.x)}, {int(frame.origin.y)}}}
                set size to {{{int(frame.size.width)}, {int(frame.size.height)}}}
            end tell
        end tell
    end tell
    '''
    subprocess.run(['osascript', '-e', script])


# main function
def main():
    """Register hotkeys and start listening"""
    print("Window Manager Started!")
    print(f"OS: {OS}")
    print("\nKeyboard Shortcuts:")
    print("  Cmd+Left  - Snap window to left half")
    print("  Cmd+Right - Snap window to right half")
    print("  Cmd+Up    - Maximize window")
    print("  Cmd+h  - Minimize window")
    print("\nPress Ctrl+C to exit\n")

    # Register hotkeys
    add_hotkey('cmd+left', snap_left)
    add_hotkey('cmd+right', snap_right)
    add_hotkey('cmd+up', maximize)
    print("Listening for hotkeys...")

    # ⚡️ infinite loop...
    try:
        wait()  # Block forever
    except KeyboardInterrupt:
        print("\nExiting...")

if __name__ == "__main__":
    main()
