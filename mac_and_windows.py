"""
Window Manager - Arrange windows using keyboard shortcuts
- Ctrl+Alt+Left: Snap window to left half
- Ctrl+Alt+Right: Snap window to right half
- Ctrl+Alt+Up: Maximize window
- Ctrl+Alt+Down: Minimize window

Requirements:
macOS: pip install pyobjc-framework-Cocoa pyobjc-framework-Quartz keyboard
Windows: pip install pywin32 keyboard
"""

import sys
import platform
from keyboard import add_hotkey, wait

OS = platform.system()

if OS == "Darwin":  # macOS
    from Cocoa import NSWorkspace, NSScreen
    from Quartz import (
        CGWindowListCopyWindowInfo,
        kCGWindowListOptionOnScreenOnly,
        kCGNullWindowID,
        CGWindowListCreateDescriptionFromArray,
    )
    import Quartz.CoreGraphics as CG

    def get_active_window():
        """Get the currently active window on macOS"""
        workspace = NSWorkspace.sharedWorkspace()
        active_app = workspace.activeApplication()
        return active_app

    def snap_left():
        """Snap active window to left half"""
        import subprocess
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
        import subprocess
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
        import subprocess
        subprocess.run(['osascript', '-e', script])

    def minimize():
        """Minimize active window"""
        import subprocess
        script = '''
        tell application "System Events"
            set frontApp to first application process whose frontmost is true
            set appName to name of frontApp
        end tell
        
        tell application appName
            set miniaturized of window 1 to true
        end tell
        '''
        try:
            subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            print(f"Error minimizing: {e.stderr.decode()}")

elif OS == "Windows":  # Windows
    import win32gui
    import win32con
    from win32api import GetSystemMetrics

    def get_active_window():
        """Get the currently active window on Windows"""
        return win32gui.GetForegroundWindow()

    def snap_left():
        """Snap active window to left half"""
        hwnd = get_active_window()
        screen_width = GetSystemMetrics(0)
        screen_height = GetSystemMetrics(1)
        
        # Restore if maximized
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
        
        # Set position and size
        win32gui.SetWindowPos(
            hwnd, None,
            0, 0,
            screen_width // 2, screen_height,
            win32con.SWP_SHOWWINDOW
        )

    def snap_right():
        """Snap active window to right half"""
        hwnd = get_active_window()
        screen_width = GetSystemMetrics(0)
        screen_height = GetSystemMetrics(1)
        
        # Restore if maximized
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
        
        # Set position and size
        win32gui.SetWindowPos(
            hwnd, None,
            screen_width // 2, 0,
            screen_width // 2, screen_height,
            win32con.SWP_SHOWWINDOW
        )

    def maximize():
        """Maximize active window"""
        hwnd = get_active_window()
        win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)

    def minimize():
        """Minimize active window"""
        hwnd = get_active_window()
        win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)

else:
    print(f"Unsupported OS: {OS}")
    sys.exit(1)


def main():
    """Register hotkeys and start listening"""
    print("Window Manager Started!")
    print(f"OS: {OS}")
    print("\nKeyboard Shortcuts:")
    print("  Ctrl+Alt+Left  - Snap window to left half")
    print("  Ctrl+Alt+Right - Snap window to right half")
    print("  Ctrl+Alt+Up    - Maximize window")
    print("  Ctrl+Alt+Down  - Minimize window")
    print("\nPress Ctrl+C to exit\n")

    # Register hotkeys
    add_hotkey('ctrl+alt+left', snap_left)
    add_hotkey('ctrl+alt+right', snap_right)
    add_hotkey('ctrl+alt+up', maximize)
    add_hotkey('ctrl+alt+down', minimize)

    print("Listening for hotkeys...")
    
    try:
        wait()  # Block forever
    except KeyboardInterrupt:
        print("\nExiting...")


if __name__ == "__main__":
    main()
