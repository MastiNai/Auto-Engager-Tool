# Auto Engager Tool

A Python desktop application for exploring and managing engagement workflows on X (formerly Twitter) through its API. The project combines a simple graphical interface with API-based account operations and configurable search options.

## Features

- **Account overview:** Retrieve the authenticated account's name and username.
- **Keyword search:** Search for posts related to a topic.
- **Reply management:** Configure a response for matching posts.
- **Engagement options:** Includes reply, repost, like and follow-back operations.
- **Desktop interface:** Control the available operations through a lightweight Tkinter GUI.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Tkinter | Graphical user interface |
| TwitterAPI | Communication with the X API |

## Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/MastiNai/Auto-Engager-Tool.git
   cd Auto-Engager-Tool
   ```

2. Install the Python dependency:

   ```bash
   python -m pip install TwitterAPI
   ```

3. Review the API credential placeholders in `Xbot.py`. An authorized X developer account and appropriate API permissions are required for authenticated operations. Never commit real API credentials to GitHub; use a local configuration or environment variables when adapting the source.

4. Launch the application:

   ```bash
   python Xbot.py
   ```

## Project Structure

```text
Auto-Engager-Tool/
├── Xbot.py       # Desktop GUI and API operation handlers
└── README.md     # Project documentation
```

## Project Status

This is an experimental desktop application and a starting point for learning API integration and GUI development. The current implementation uses legacy Twitter API endpoints. Compatibility with current X API access has not been verified and may require updates.

## Responsible Use

Use the tool only with accounts you are authorized to manage, respect API limits and platform policies, and avoid unsolicited or repetitive engagement. Review the behavior before enabling write operations.

## Credits

The initial Python source was written by Aditya Kumar Sah. This independent private repository contains a reference copy with newly written documentation; no redistribution license is asserted.
