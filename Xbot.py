"""Desktop engagement review tool; preview locally or retrieve authorized read-only results."""
import argparse
import os
import webbrowser
from dataclasses import dataclass

@dataclass(frozen=True)
class Post:
    id: str
    author: str
    text: str

DEMO_POSTS = [
    Post("101", "demo-user", "Python project: improving a desktop interface."),
    Post("102", "demo-dev", "Exploring Python API integration and GUI testing."),
    Post("103", "demo-team", "Java and Python are useful for learning software engineering."),
]

def validate_search(query, count):
    query = query.strip()
    if not query:
        raise ValueError("Enter a search term.")
    try:
        count = int(count)
    except (ValueError, TypeError):
        raise ValueError("Enter a whole number for result count.") from None
    if not 1 <= count <= 25:
        raise ValueError("Choose between 1 and 25 results.")
    return query, count

def demo_search(query, count):
    query, count = validate_search(query, count)
    return [p for p in DEMO_POSTS if query.casefold() in p.text.casefold()][:count]

def live_search(query, count):
    query, count = validate_search(query, count)
    names = ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_TOKEN_SECRET")
    credentials = [os.environ.get(name) for name in names]
    if not all(credentials):
        raise ValueError("Set the four X API environment variables before using live search.")
    from TwitterAPI import TwitterAPI
    api = TwitterAPI(*credentials)
    response = api.request("search/tweets", {"q": query, "count": count})
    if response.status_code != 200:
        raise RuntimeError(f"Search unavailable (HTTP {response.status_code}). Check API permissions and endpoint availability.")
    return [Post(str(p["id"]), p["user"]["screen_name"], p["text"]) for p in response.json().get("statuses", [])][:count]

def draft_reply(post, phrase):
    phrase = phrase.strip()
    if not phrase:
        raise ValueError("Enter a reply draft.")
    return f"@{post.author} {phrase}"

def main_gui():
    import tkinter as tk
    from tkinter import ttk
    root = tk.Tk()
    root.title("Auto Engager Tool — Review Workspace")
    root.geometry("760x580")
    frame = ttk.Frame(root, padding=16); frame.pack(fill="both", expand=True)
    query = tk.StringVar(value="Python"); count = tk.StringVar(value="5")
    phrase = tk.StringVar(); demo = tk.BooleanVar(value=True)
    status = tk.StringVar(value="Demo mode — no network requests or account actions.")
    for label, var in [("Search query", query), ("Result count", count), ("Reply draft", phrase)]:
        ttk.Label(frame, text=label).pack(anchor="w")
        ttk.Entry(frame, textvariable=var).pack(fill="x", pady=(0,6))
    ttk.Checkbutton(frame, text="Use offline demo data", variable=demo).pack(anchor="w")
    results = tk.Listbox(frame, height=10, exportselection=False)
    posts = []
    def search():
        try:
            new_posts = (demo_search if demo.get() else live_search)(query.get(), count.get())
            posts[:] = new_posts
            results.delete(0, tk.END)
            for post in posts: results.insert(tk.END, f"@{post.author}: {post.text}")
            status.set(f"{len(posts)} result(s). Select one to review.")
        except Exception as exc:
            status.set(str(exc) if isinstance(exc, (ValueError, RuntimeError)) else "Search failed. Check connectivity and API access.")
    ttk.Button(frame, text="Search / preview", command=search).pack(anchor="w", pady=8)
    results.pack(fill="both", expand=True)
    def selected():
        indices = results.curselection()
        if not indices: raise ValueError("Select one result first.")
        return posts[indices[0]]
    def copy_draft():
        try:
            text = draft_reply(selected(), phrase.get())
            root.clipboard_clear(); root.clipboard_append(text)
            status.set("Draft copied. Review it before posting manually.")
        except ValueError as exc: status.set(str(exc))
    def open_post():
        try:
            post = selected()
            if demo.get(): raise ValueError("Demo posts are fictional; no live link is available.")
            if not post.id.isdigit(): raise ValueError("Invalid post ID.")
            webbrowser.open(f"https://x.com/i/web/status/{post.id}")
            status.set("Opened the selected post for manual review.")
        except ValueError as exc: status.set(str(exc))
    buttons = ttk.Frame(frame); buttons.pack(fill="x", pady=8)
    ttk.Button(buttons, text="Copy reply draft", command=copy_draft).pack(side="left", padx=4)
    ttk.Button(buttons, text="Open selected post", command=open_post).pack(side="left", padx=4)
    ttk.Label(frame, textvariable=status, wraplength=680).pack(anchor="w")
    root.mainloop()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Run a headless offline preview.")
    parser.add_argument("--query", default="Python")
    parser.add_argument("--count", default="5")
    args = parser.parse_args()
    if args.demo:
        try:
            for post in demo_search(args.query, args.count):
                print(f"@{post.author}: {post.text}")
        except ValueError as exc: parser.error(str(exc))
        return
    try: main_gui()
    except Exception as exc:
        if exc.__class__.__name__ == "TclError":
            parser.exit(1, "A desktop display is required. Use --demo for offline command-line testing.\n")
        raise

if __name__ == "__main__":
    main()
