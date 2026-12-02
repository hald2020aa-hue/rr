#!/usr/bin/env python3
"""Static verification for the Qari V6 multi-server and playlist-quality patch.

This is a source-structure check, not a live-site playback test or Gradle build.
"""
from pathlib import Path
import sys

SLUGS = (
    "nxxhentai", "hentaixplanet", "zebzob", "saudihentai",
    "hentaitime", "ristohentai", "arabshentai",
)
MARKER = "QARI_V6_MULTISERVER_PLAYLISTUTILS"


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for slug in SLUGS:
        path = (
            root / "extension-pack" / "src" / "ar" / slug / "src" / "eu" / "kanade" /
            "tachiyomi" / "animeextension" / "ar" / slug / "QariPlaybackExtractor.kt"
        )
        if not path.is_file():
            raise SystemExit(f"FAIL {slug}: helper not found: {path}")
        source = path.read_text(encoding="utf-8")
        checks = {
            "PlaylistUtils import": "import aniyomi.lib.playlistutils.PlaylistUtils" in source,
            "all declared DooPlay options": "if (dooplayOptions.isNotEmpty()) {" in source,
            "12-option safety cap": ".take(12) else emptyList()" in source,
            "no first-server break": "if (media.isNotEmpty()) break" not in source,
            "expanded embed scan": "checked < 16 && media.size < 32" in source,
            "HLS variant extraction": "extractFromHls(" in source,
            "DASH variant extraction": "extractFromDash(" in source,
            "HLS fallback": "HLS (Auto)" in source,
            "DASH fallback": "DASH (Auto)" in source,
            "duplicate stream removal": ".distinctBy { it.videoUrl }" in source,
            "patch marker": MARKER in source,
            "runtime WebView fallback": "QARI_WEBVIEW_RUNTIME_FALLBACK_V1" in source,
            "JavaScript media interception": "shouldInterceptRequest" in source,
            "WebView playback trigger": "mediaPlaybackRequiresUserGesture = false" in source,
        }
        failed = [name for name, ok in checks.items() if not ok]
        if failed:
            raise SystemExit(f"FAIL {slug}: missing {', '.join(failed)}")
        print(f"PASS {slug}: {len(checks)} checks")

    workflow = root / ".github" / "workflows" / "build-arabic-extensions.yml"
    if not workflow.is_file() or "extension-pack/tools/all7nav/verify_v6.py" not in workflow.read_text(encoding="utf-8"):
        raise SystemExit("FAIL workflow: V6 verifier is not wired into the Arabic extension build")
    print("PASS workflow: V6 verifier is wired into CI")
    print("NOTE: Static checks passed; live server availability and playback still require device testing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
