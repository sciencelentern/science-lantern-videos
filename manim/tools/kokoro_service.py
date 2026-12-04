"""Free, offline, good-quality narration for manim-voiceover using Kokoro TTS
(Apache-2.0; fine for monetised videos).

One-time setup (~350 MB):
    pip install kokoro-onnx soundfile
    mkdir -p ~/.kokoro && cd ~/.kokoro
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
(or set KOKORO_DIR to wherever you put the two files)

Usage in a scene:
    import sys; sys.path.insert(0, "../tools")
    from kokoro_service import KokoroService
    self.set_speech_service(KokoroService(voice="af_heart", speed=1.0))

Good English voices: af_heart, af_bella (US female), am_michael, am_fenrir
(US male), bf_emma (UK female), bm_george (UK male). Kokoro also speaks
French (ff_siwis), Spanish, Italian, Portuguese, Hindi, Japanese and Chinese,
but not Arabic.
"""
import os
import subprocess
from pathlib import Path

from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService, initialize_speech_service, path_to_string

_MODEL = None


def _model():
    global _MODEL
    if _MODEL is None:
        from kokoro_onnx import Kokoro
        candidates = [os.environ.get("KOKORO_DIR"), str(Path.home() / ".kokoro"), "/opt/kokoro"]
        for d in filter(None, candidates):
            if (Path(d) / "kokoro-v1.0.onnx").exists():
                _MODEL = Kokoro(str(Path(d) / "kokoro-v1.0.onnx"), str(Path(d) / "voices-v1.0.bin"))
                break
        else:
            raise FileNotFoundError("Kokoro model files not found; see setup in kokoro_service.py")
    return _MODEL


class KokoroService(SpeechService):
    def __init__(self, voice="af_heart", speed=1.0, lang="en-us", **kwargs):
        initialize_speech_service(self, kwargs)
        self.voice, self.speed, self.lang = voice, speed, lang

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        cache_dir = cache_dir or self.cache_dir
        input_text = remove_bookmarks(text)
        input_data = {"input_text": input_text, "service": "kokoro",
                      "voice": self.voice, "speed": self.speed, "lang": self.lang}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        audio_path = path_to_string(path) if path else self.get_audio_basename(input_data) + ".mp3"
        import soundfile as sf
        samples, sr = _model().create(input_text, voice=self.voice, speed=self.speed, lang=self.lang)
        wav = Path(cache_dir) / (Path(audio_path).stem + ".wav")
        sf.write(wav, samples, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-b:a", "192k",
                        str(Path(cache_dir) / audio_path)], check=True)
        wav.unlink()
        return {"input_text": text, "input_data": input_data, "original_audio": audio_path}
