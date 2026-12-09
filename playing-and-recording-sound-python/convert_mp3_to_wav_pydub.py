from pydub import AudioSegment

sound = AudioSegment.from_file("myfile.mp3", format="mp3")

sound.export("myfile.wav", format="wav")
