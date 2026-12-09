"""Microsoft Edge neural voices for manim-voiceover (free, online, 300+ voices).
Best free option for Arabic: ar-SA-ZariyahNeural / ar-SA-HamedNeural (MSA),
plus dialects (ar-EG-*, ar-MA-*, ar-DZ-*, ar-LB-*, ...). List them with:
    edge-tts --list-voices | grep ^ar-

    from edge_service import EdgeTTSService
    self.set_speech_service(EdgeTTSService(voice="ar-SA-ZariyahNeural"))
    # cartoon voice: EdgeTTSService(voice="ar-EG-ShakirNeural", rate="+8%", pitch="+25Hz")

Needs network access to speech.platform.bing.com. It uses Microsoft's
read-aloud endpoint (not an official API), so check Microsoft's terms
before relying on it commercially; ElevenLabs or Azure Speech are the
fully licensed alternatives.
"""
import asyncio
import os
import subprocess
from pathlib import Path

import edge_tts
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService, initialize_speech_service, path_to_string


class EdgeTTSService(SpeechService):
    def __init__(self, voice="en-US-AndrewNeural", rate="+0%", pitch="+0Hz", **kwargs):
        initialize_speech_service(self, kwargs)
        self.voice, self.rate, self.pitch = voice, rate, pitch

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        cache_dir = cache_dir or self.cache_dir
        input_text = remove_bookmarks(text)
        input_data = {"input_text": input_text, "service": "edge-tts",
                      "voice": self.voice, "rate": self.rate, "pitch": self.pitch}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached
        audio_path = path_to_string(path) if path else self.get_audio_basename(input_data) + ".mp3"
        # Behind an HTTPS proxy (e.g. cloud sandboxes) the websocket must be told explicitly.
        proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
        comm = edge_tts.Communicate(input_text, self.voice, rate=self.rate, pitch=self.pitch, proxy=proxy)
        out = Path(cache_dir) / audio_path
        raw = out.with_suffix(".raw.mp3")
        for attempt in range(4):           # the free endpoint sometimes drops a voice for a moment
            try:
                asyncio.run(comm.save(str(raw)))
                break
            except Exception:
                if attempt == 3:
                    raise
                import time
                time.sleep(4 * (attempt + 1))
                comm = edge_tts.Communicate(input_text, self.voice, rate=self.rate, pitch=self.pitch, proxy=proxy)
        # Edge pads clips with silence; trim both ends so scenes stay tight.
        trim = "silenceremove=start_periods=1:start_threshold=-50dB"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af",
                        f"{trim},areverse,{trim},areverse,apad=pad_dur=0.12", "-b:a", "192k", str(out)], check=True)
        raw.unlink()
        return {"input_text": text, "input_data": input_data, "original_audio": audio_path}
