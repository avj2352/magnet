# PyMagnet

A cross-platform window manager script that works on both macOS and Windows:

## Pre-requisites

For installation on Mac, add these libraries

```bash
# using pip - macOs
pip install pyobjc-framework-Cocoa pyobjc-framework-Quartz keyboard

# using uv - macOs
uv add pyobjc-framework-Cocoa pyobjc-framework-Quartz keyboard

# using pip - windows
pip install pywin32 keyboard

# using uv - windows
uv add pywin32 keyboard
```

## Important Notes:

- MacOS Permissions: You'll need to grant Accessibility permissions
- In your Terminal or Python in System Preferences → Security & Privacy → Privacy → Accessibility
- Run with sudo on macOS: The keyboard library may require elevated permissions:

```bash
sudo uv run main.py
```
