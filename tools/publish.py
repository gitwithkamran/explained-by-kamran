"""Publish a video folder to YouTube @ExplainedByKamran with the official YouTube Data API.

    python publish.py videos/10_what_is_an_api            # upload (or update the existing draft) and publish
    python publish.py videos/10_what_is_an_api --private  # same, but keep it private

Reads <folder>/upload.json. If it has "video_id", that video is updated instead of uploading again.
Credentials stay in .secrets/ (git-ignored). The first run opens Google's "Allow" page in the browser.
"""
import json, os, sys
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

HERE = os.path.dirname(os.path.abspath(__file__))
SECRET, TOKEN = os.path.join(HERE, ".secrets", "client_secret.json"), os.path.join(HERE, ".secrets", "token.json")
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl", "https://www.googleapis.com/auth/youtube.upload"]

PLAYLISTS = {
    "AI Explained": "AI explained simply: ChatGPT, Claude and Gemini, prompts, and building apps with AI. One concept, one video, with free code on GitHub.",
    "Excel Explained": "Excel explained simply: pivot tables, XLOOKUP, IF formulas and dashboards, step by step on a real screen. Free practice files on GitHub.",
    "Coding Explained": "Coding for beginners explained simply: APIs, Python, Git and GitHub, HTML. Real live examples, free code for every video on GitHub.",
    "Money Explained": "Money concepts explained simply with spreadsheets: compound interest, budgeting. Education only, not financial advice.",
    "Selling Online Explained": "Selling online explained from real experience: Amazon PPC, Shopify, SEO. One concept, one video.",
    "Career Explained": "Career skills explained: ATS-friendly CVs, LinkedIn profiles that get found, the STAR interview method.",
}

def yt():
    creds = Credentials.from_authorized_user_file(TOKEN, SCOPES) if os.path.exists(TOKEN) else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try: creds.refresh(Request())
            except Exception: creds = None
        if not creds or not creds.valid:
            creds = InstalledAppFlow.from_client_secrets_file(SECRET, SCOPES).run_local_server(port=0, prompt="consent")
        open(TOKEN, "w").write(creds.to_json())
    return build("youtube", "v3", credentials=creds)

def playlist_id(y, title):
    req = y.playlists().list(part="snippet", mine=True, maxResults=50)
    while req:
        r = req.execute()
        for p in r["items"]:
            if p["snippet"]["title"] == title: return p["id"]
        req = y.playlists().list_next(req, r)
    p = y.playlists().insert(part="snippet,status", body={
        "snippet": {"title": title, "description": PLAYLISTS.get(title, ""), "defaultLanguage": "en"},
        "status": {"privacyStatus": "public"}}).execute()
    print("created playlist", title); return p["id"]

def main():
    folder = os.path.abspath(sys.argv[1]); private = "--private" in sys.argv
    meta_path = os.path.join(folder, "upload.json"); u = json.load(open(meta_path, encoding="utf-8"))
    y = yt()
    snippet = {"title": u["title"], "description": u["description"], "tags": u["tags"], "categoryId": "27",
               "defaultLanguage": "en", "defaultAudioLanguage": "en"}
    status = {"privacyStatus": "private" if private else "public", "selfDeclaredMadeForKids": False, "embeddable": True}
    vid = u.get("video_id")
    if vid:
        y.videos().update(part="snippet,status", body={"id": vid, "snippet": snippet, "status": status}).execute()
        print("updated video", vid)
    else:
        media = MediaFileUpload(os.path.join(folder, u["file"]), chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
        req = y.videos().insert(part="snippet,status", body={"snippet": snippet, "status": status}, media_body=media)
        resp = None
        while resp is None:
            st, resp = req.next_chunk()
            if st: print(f"  uploading {int(st.progress() * 100)}%")
        vid = resp["id"]; print("uploaded video", vid)
        u["video_id"] = vid
    # thumbnail (needs a phone-verified channel)
    try:
        y.thumbnails().set(videoId=vid, media_body=MediaFileUpload(os.path.join(folder, u["thumbnail"]), mimetype="image/png")).execute()
        print("thumbnail set")
    except HttpError as e:
        print("thumbnail NOT set (verify the channel at youtube.com/verify):", e.reason if hasattr(e, "reason") else e)
    # subtitles
    have = {c["snippet"]["language"] for c in y.captions().list(part="snippet", videoId=vid).execute().get("items", [])}
    for lang, f in u.get("subtitles", {}).items():
        if lang in have: print("subtitles", lang, "already there"); continue
        name = "English" if lang == "en" else "Español"
        y.captions().insert(part="snippet", body={"snippet": {"videoId": vid, "language": lang, "name": name}},
                            media_body=MediaFileUpload(os.path.join(folder, f), mimetype="application/octet-stream")).execute()
        print("subtitles", lang, "added")
    # playlist
    pl = playlist_id(y, u["playlist"])
    try:
        items = y.playlistItems().list(part="snippet", playlistId=pl, maxResults=50).execute().get("items", [])
    except HttpError:
        items = []   # a playlist created seconds ago is not listable yet
    if not any(i["snippet"]["resourceId"]["videoId"] == vid for i in items):
        y.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": pl, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
        print("added to playlist", u["playlist"])
    u["url"] = f"https://youtu.be/{vid}"; u["visibility"] = status["privacyStatus"]
    json.dump(u, open(meta_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("DONE ->", u["url"], "|", status["privacyStatus"])

if __name__ == "__main__":
    main()
