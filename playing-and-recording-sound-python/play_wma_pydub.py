from pydub import AudioSegment
from pydub.playback import play

sound = AudioSegment.from_file("myfile.wma", "asf")
play(sound)
