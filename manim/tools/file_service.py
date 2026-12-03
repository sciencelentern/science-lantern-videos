"""Use your own recorded voice with manim-voiceover: each narration text maps to an audio file.

    from file_service import FileService
    self.set_speech_service(FileService({"text of beat 1": "audio/01.wav", ...}))

The scene then waits for each recording exactly as it would for a TTS voice, and the
text is still used for the captions (.srt).
"""
import subprocess
from pathlib import Path

from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService, initialize_speech_service


class FileService(SpeechService):
    def __init__(self, files, **kwargs):
        initialize_speech_service(self, kwargs)
        self.files = {remove_bookmarks(k).strip(): str(Path(v).resolve()) for k, v in files.items()}

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        cache_dir = cache_dir or self.cache_dir
        key = remove_bookmarks(text).strip()
        src = Path(self.files[key])
        input_data = {"input_text": key, "service": "file", "src": str(src), "mtime": src.stat().st_mtime}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached
        audio_path = self.get_audio_basename(input_data) + ".mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-b:a", "192k", str(Path(cache_dir) / audio_path)], check=True)
        return {"input_text": text, "input_data": input_data, "original_audio": audio_path}
