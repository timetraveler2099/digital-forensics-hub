# Contributing Guide

Thank you for contributing to **Digital Forensics Hub**!

## Adding a New Forensics Tool

Tools are declared in the `TOOLS` list inside `app.py` using the `Tool(...)` dataclass:

```python
Tool(
    id="tool_id",
    name="Display Name",
    binary="executable_name",
    category="Files & Metadata",
    description="Concise description of what this tool does.",
    examples=[
        ("Preset command label", "executable_name --flag target.bin"),
    ],
    gui=False,      # True for graphical applications
    sudo=False,     # True if elevated privileges are typically required
    package="",     # Specify apt package name if different from binary
)
```

## Security Principles

When opening a Pull Request, please ensure these core guarantees are preserved:

1. **Zero network ports:** The launcher runs strictly locally with no embedded web server or telemetry.
2. **Never run as root:** Commands needing `sudo` must execute inside an interactive user-visible terminal where the system prompts for the password.
3. **No unattended package installs (`apt-get install -y`):** Users must see and explicitly confirm package installations.
4. **Minimal footprint:** Keep dependencies limited to Python 3's standard library and `PyQt6`.

## Submitting Changes

1. Fork the repository and create a feature branch (`git checkout -b feat/add-tool`).
2. Test your changes locally (`python3 app.py`).
3. Open a Pull Request with a clear summary of your changes.
