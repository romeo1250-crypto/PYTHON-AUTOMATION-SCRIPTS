from monitorcontrol import get_monitors

with get_monitors()[0] as monitor:
    # Get current contrast
    current_contrast = monitor.get_contrast()
    print(f"Current contrast: {current_contrast}")

    # Set new contrast value (0–100)
    monitor.set_contrast(70)
    print("Contrast set to 70")

