import argparse
from yt_dlp import YoutubeDL


def main(url, quality):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [
            {'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': quality},
            {'key': 'FFmpegMetadata'},
        ],
        'outtmpl': 'mp3/%(title)s.%(ext)s',  # タイトル.拡張子
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Download YouTube videos as MP3 files.')
    parser.add_argument('-u', '--url', type=str, default=None, help='The URL of the YouTube video to download')
    parser.add_argument('-q', '--quality', type=str, default='192', help='The quality of the audio to download')
    args = parser.parse_args()

    if args.url is None:
        print("Please provide a YouTube video URL using the -u or --url option.")
    else:
        main(args.url, args.quality)
