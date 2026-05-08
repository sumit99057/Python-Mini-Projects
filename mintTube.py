from pytubefix import YouTube
from pytubefix.cli import on_progress
import os

def mint_tube_v2():
    print("\n" + "="*40)
    print("      🚀 MINTTUBE DOWNLOADER v2.0 🚀")
    print("="*40)

    url = input("\nYouTube Video Link Paste Karein: ")

    try:
        yt = YouTube(url, on_progress_callback = on_progress)
        print(f"\nVideo Title: {yt.title}")
        print(f"Duration: {yt.length // 60} minutes")

        print("\nKaise download karna chahte hain?")
        print("1. High Quality Video (Best)")
        print("2. Low Quality Video (Data saver)")
        print("3. Only Audio (MP3)")
        print("4. List all Resolutions (720p, 1080p, etc.)")

        choice = input("\nApna option chunein (1-4): ")

        path = os.path.expanduser("~/Desktop/MintDownloads")

        if choice == '1':
            stream = yt.streams.get_lowest_resolution()
            print("Downloading High Quality video...")

        elif choice == '2':
            stream = yt.stream.get_lowest_resolution()
            print("Downloading Low Quality Video...")

        elif choice == '3':
            stream = yt.streams.get_audio_only()
            print("Downloading Audio...")

        elif choice == '4':
            print("\nAvailable Resolutions:")
            video_streams = yt.streams.filter(progressive = True, file_extension = 'mp4').order_y('resolution')
            for i, s in enumerate(video_streams):
                print(f"{i+1}. Resolution: {s.resolution} | Format: {s.mime_type}")

            res_choice = int(input("\nKaunsa number download karein? ")) - 1
            stream = video_streams[res_choice]
        else:
            print("Invalid Choice!")
            return

        stream.download(output_path = path)
        print(f"\n✅ Done! File save hui hai: {path}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    mint_tube_v2()