"""Live check of the Threads reader, run by CI (informational: Threads may block CI servers)."""
import nakan_video_downloader as app

URLS = ["https://www.threads.com/share/Gox7P0MxM"]
for url in URLS:
    try:
        final, html = app.threads_fetch(url)
        code = app.threads_post_code(final) or app.threads_post_code(url)
        user, code, items = app.threads_media(html, code)
        print(f"{url}\n  -> {final}\n  page {len(html)} chars, json blobs {sum(1 for _ in app._json_blobs(html))}, "
              f"'video_versions' in page: {'video_versions' in html}, og:video: {'og:video' in html}")
        print(f"  user={user} code={code} items={[(u[:80], e) for u, e in items]}")
    except Exception as e:
        print(f"{url}: {type(e).__name__}: {e}")
