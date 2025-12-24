from pydub import AudioSegment

# List of audio file paths to combine
# C:/Users/Admin/Documents/Lis/test5/drive-download-20241201T051958Z-001/P1 (2)
tentuoi = "1" 
Name = "C:/Users/Admin/Documents/Lis/vol5/Test " + tentuoi + "/"
audio_files = [Name + "P1.mp3", Name + "P2.mp3", 
               Name + "P3.mp3", Name + "P4.mp3"]

# Initialize an empty AudioSegment object
combined_audio = AudioSegment.empty()

# Load and concatenate audio files
for file in audio_files:
    audio = AudioSegment.from_file(file)
    combined_audio += audio  # Append the audio

#faster_audio = combined_audio.speedup(playback_speed=1.25)

# Export the combined audio to a new file
output_path = "C:/Users/Admin/Documents/Lis/vol5/Compiled Test " + tentuoi + " Vol5.mp3"
combined_audio.export(output_path, format="mp3")

print(f"Combined audio saved as {output_path}")
