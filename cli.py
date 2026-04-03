import argparse
import json

from headless import download_one, fetch_info


def main():
    parser = argparse.ArgumentParser(description="ReClip headless downloader")
    sub = parser.add_subparsers(dest="command", required=True)

    info_parser = sub.add_parser("info", help="Fetch metadata for a URL")
    info_parser.add_argument("url")

    download_parser = sub.add_parser("download", help="Download a URL")
    download_parser.add_argument("url")
    download_parser.add_argument("--format", choices=["video", "audio"], default="video")
    download_parser.add_argument("--format-id")
    download_parser.add_argument("--title", default="")

    args = parser.parse_args()

    if args.command == "info":
        print(json.dumps(fetch_info(args.url), indent=2))
        return 0

    job = download_one(args.url, args.format, args.format_id, args.title)
    print(json.dumps({"file": job["file"], "filename": job["filename"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
