import argparse
from pathlib import Path

from yt_dlp import YoutubeDL


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Lightweight wrapper around yt-dlp so the local plugin is automatically "
            "on sys.path. Pass one or more https://51cg1.com/archives/... URLs."
        )
    )
    parser.add_argument("urls", nargs="+", help="Archive URLs to download")
    parser.add_argument(
        "-o",
        "--output",
        default="downloads",
        help="Base directory for all output files (default: %(default)s)",
    )
    parser.add_argument(
        "--write-description",
        action="store_true",
        help="Write a .description file next to the media",
    )
    parser.add_argument(
        "--write-thumbnail",
        action="store_true",
        help="Download preview images exposed by the plugin as thumbnails",
    )
    parser.add_argument(
        "--write-all-thumbnails",
        action="store_true",
        help="Save every thumbnail instead of just the highest-priority one",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "paths": {"home": str(output_dir)},
        "outtmpl": "%(title)s/%(id)s.%(ext)s",
        "writedescription": args.write_description,
        "writethumbnail": args.write_thumbnail,
        "write_all_thumbnails": args.write_all_thumbnails,
        "merge_output_format": "mp4",
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download(args.urls)


if __name__ == "__main__":
    main()
