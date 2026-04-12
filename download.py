import yt_dlp
from utils.get_config import get_config


def main():

    config = get_config()
    path = config.get('path') 


    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{path}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }]
    }


    url = input("Enter the YouTube video URL: ")
    print(f"Downloading audio from URL: '{url}'")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([url])
            print("Download completed successfully.")
        except Exception as e:
            print(f"An error occurred: {e}")

    # separar = input("Do you want to separate the downloaded audio into stems? (y/n): ").strip().lower()
    # if separar == 'y':
    #     from separate_stems import main as separate_main
    #     separate_main()


if __name__ == "__main__":
    main()