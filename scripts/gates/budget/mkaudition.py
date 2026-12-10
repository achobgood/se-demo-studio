# Test input helper (scripts/test-gates.sh): a 4 s audition WAV for the ten-word audio/audition/sample.txt, so the
# voice measures 2.5 words a second.
import wave
w = wave.open('audio/audition/A1.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
w.writeframes(b'\x00\x00' * 24000 * 4); w.close()
