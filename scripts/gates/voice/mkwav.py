# Test input helper (scripts/test-gates.sh): a 4 s, 48 kHz mono WAV standing in for voice take T1, so the stand-in
# ffmpeg can copy it as lib/build_voice.py asks.
import wave
w = wave.open('audio/takes/T1.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(b'\x10\x00' * 48000 * 4); w.close()
