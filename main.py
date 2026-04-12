from utils.get_config import get_config
from download import download

import argparse


def main(url):

    download(url)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="YouTube Audio Downloader")
    parser.add_argument('--url', '-u', help="Download audio from YouTube")

    args = parser.parse_args()

    if args.url:
        print(f"Using download url from command line: '{args.url}'")
        main(args.url)