"""Narrated scene: animations wait for the voice automatically (manim-voiceover).

    # Free, offline, robotic (testing only):
    manim voiceover_demo.py Narrated
    # Real voice -- ElevenLabs (supports Arabic with eleven_multilingual_v2):
    pip install "manim-voiceover[elevenlabs]" ; export ELEVEN_API_KEY=...
    VOICE=elevenlabs manim voiceover_demo.py Narrated

Each `with self.voiceover(text=...) as tracker:` block lasts as long as the
spoken sentence, and `tracker.duration` lets you fit animations to it.
Audio is cached, so re-rendering doesn't re-spend TTS credits.
"""
import os
from manim import *
from manim_voiceover import VoiceoverScene

Text.set_default(font="Inter")


def _offline_tts_class():
    """pyttsx3 writes WAV data into a '.mp3' file; convert it so Manim can read it."""
    import subprocess
    from pathlib import Path
    from manim_voiceover.services.pyttsx3 import PyTTSX3Service

    class OfflineTTS(PyTTSX3Service):
        def generate_from_text(self, text, cache_dir=None, path=None, **kw):
            out = super().generate_from_text(text, cache_dir=cache_dir, path=path, **kw)
            f = Path(cache_dir or self.cache_dir) / out["original_audio"]
            if f.read_bytes()[:4] == b"RIFF":
                tmp = f.with_suffix(".tmp.mp3")
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), str(tmp)], check=True)
                tmp.replace(f)
            return out

    return OfflineTTS


def make_service():
    if os.environ.get("VOICE") == "elevenlabs":
        from manim_voiceover.services.elevenlabs import ElevenLabsService
        return ElevenLabsService(voice_name="Adam", model="eleven_multilingual_v2")
    if os.environ.get("VOICE") == "gtts":
        from manim_voiceover.services.gtts import GTTSService
        return GTTSService(lang="en")
    return _offline_tts_class()()


class Narrated(VoiceoverScene):
    def construct(self):
        self.set_speech_service(make_service())

        circle = Circle(radius=2, color=BLUE)
        with self.voiceover(text="Draw a circle with a radius of one.") as t:
            self.play(Create(circle), run_time=t.duration)

        diam = Line(circle.get_left(), circle.get_right(), color=YELLOW)
        with self.voiceover(text="Its circumference is about three point one four times its width.") as t:
            self.play(Create(diam), run_time=t.duration / 2)
            pi = MathTex(r"\pi \approx 3.14159", font_size=96).next_to(circle, DOWN, buff=1)
            self.play(Write(pi), run_time=t.duration / 2)

        with self.voiceover(text="That number is pi."):
            self.play(Indicate(pi, color=YELLOW))
