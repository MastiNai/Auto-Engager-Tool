# Auto Engager Tool

Python desktop workspace for reviewing post search results and preparing reply drafts. It defaults to a fictional offline demo; live search is read-only, with individual manual review rather than bulk automated account actions.

## Run

```bash
python -m pip install -r requirements.txt
python Xbot.py
```

Tkinter and a graphical desktop are needed for the GUI. For a headless preview and tests:

```bash
python Xbot.py --demo --query Python --count 5
python -m unittest -v test_xbot.py
```

For optional read-only X search, set the local environment variables `X_API_KEY`, `X_API_SECRET`, `X_ACCESS_TOKEN`, and `X_ACCESS_TOKEN_SECRET`. Do not commit real credentials. This uses an older Twitter search endpoint and requires compatible API access; live operation has not been verified.

## Features

- Offline demo with searchable fictional posts.
- Validated search query and result count.
- Reply draft preview and copy.
- Open one selected live post for manual review.
- No automatic posts, likes, reposts or follows.

## Credits

Original Python source by Aditya Kumar Sah; this independent project adapts it into a review workspace. No redistribution license is asserted.
