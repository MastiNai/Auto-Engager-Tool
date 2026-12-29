# Auto Engager Tool

A Python desktop prototype for exploring engagement workflows and authenticated account operations on X (formerly Twitter). The lightweight Tkinter interface connects to the TwitterAPI library.

## Features

- Retrieve authenticated account information.
- Search for posts by keyword.
- Configure reply text for matching posts.
- Includes reply, repost, like and follow-back operation handlers.
- Access options through a desktop graphical interface.

## Technology Stack

| Technology | Role |
| --- | --- |
| Python | Application logic |
| Tkinter | Desktop interface |
| TwitterAPI | X API integration |

## Getting Started

```bash
git clone https://github.com/MastiNai/Auto-Engager-Tool.git
cd Auto-Engager-Tool
python -m pip install TwitterAPI
```

Review the credential placeholders in `Xbot.py`. Only use authorized accounts and API access. Adapt the credential handling to environment variables or a local configuration before supplying secrets; never commit real API credentials.

To launch the interface:

```bash
python Xbot.py
```

## Project Structure

```text
Auto-Engager-Tool/
├── Xbot.py       # GUI and API handlers
└── README.md
```

## Project Status

An experimental project for exploring GUI development and API integration. The current source uses legacy Twitter API endpoints; compatibility with current X API access has not been verified. Review operations before enabling writes; respect platform policies and limits and avoid unsolicited or repetitive engagement.

## Credits

The initial Python source was written by Aditya Kumar Sah. This independent private repository contains a reference copy with newly written documentation. No redistribution license is asserted.
