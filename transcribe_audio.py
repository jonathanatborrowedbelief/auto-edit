"""
transcribe_audio.py - Transcribe audio using OpenAI Whisper API.

Supports OpenAI Whisper and Groq's whisper-large-v3 (via GROQ_API_KEY).
"""

import os
import re
import json
import openai
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

CONFIG_PATH = Path(__file__).parent / "config.json"


def _load_config() -> dict:
    """Load config.json from the repo root."""
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH) as f:
            return json.load(f)
    return {}


def _get_transcription_client():
    """Lazy-load the transcription client to avoid module-level httpx deadlocks on macOS."""
    _groq_key = os.getenv("GROQ_API_KEY")
    if _groq_key:
        client = openai.OpenAI(
            api_key=_groq_key,
            base_url="https://api.groq.com/openai/v1"
        )
        return client, "whisper-large-v3"
    else:
        client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        return client, "whisper-1"


def _fix_known_misheard_phrases(transcript: str) -> str:
    """Apply post-transcription corrections from config.json."""
    config = _load_config()
    corrections = config.get("misheard_corrections", [])
    corrected = transcript
    for wrong, right in corrections:
        corrected = corrected.replace(wrong, right)
    return corrected


def _extract_whisper_vocabulary(script_text: str) -> str:
    """Extract key vocabulary from a script for Whisper's prompt parameter.

    Whisper's prompt acts as "previous transcript context" — it expects natural
    prose, not formatted scripts. Passing full scripts with [AD-LIB] markers,
    brackets, and heavy formatting confuses alignment and can cause Whisper to
    skip portions of audio.

    This extracts unique proper nouns, technical terms, and multi-word phrases
    that Whisper would otherwise mangle.
    """
    cleaned = re.sub(r'\[.*?\]', '', script_text)
    cleaned = re.sub(r'[*_#`]', '', cleaned)

    words = cleaned.split()
    seen = set()
    unique_words = []
    for w in words:
        w_lower = w.lower().strip('.,!?;:')
        if w_lower not in seen and len(w_lower) > 2:
            seen.add(w_lower)
            unique_words.append(w.strip())

    proper_nouns = [w for w in unique_words if w[0].isupper() and not w.isupper()]
    technical = [w for w in unique_words if len(w) > 6]

    priority = list(dict.fromkeys(proper_nouns + technical))
    if priority:
        return " ".join(priority)
    return " ".join(unique_words[:40])


def transcribe_file(file_path: str, context_prompt: str | None = None) -> str:
    """Transcribe an audio file to text.

    Args:
        file_path: Path to the audio file (e.g., .mp3, .m4a)
        context_prompt: Optional Whisper context hint for vocabulary/proper nouns.

    Returns:
        Transcribed text string.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    print(f"Transcribing {file_path}...")

    try:
        client, whisper_model = _get_transcription_client()

        # Use provided context or fall back to config
        prompt = context_prompt
        if not prompt:
            config = _load_config()
            prompt = config.get("whisper_context_prompt", "")

        with open(file_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model=whisper_model,
                file=audio_file,
                response_format="text",
                language="en",
                prompt=prompt if prompt else None
            )

        transcript = _fix_known_misheard_phrases(transcript)
        print("Transcription complete.")
        return transcript

    except Exception as e:
        print(f"Error extracting transcript: {e}")
        return ""


def transcribe_file_verbose(file_path: str, reference_script: str | None = None,
                            context_prompt: str | None = None) -> dict:
    """Transcribe an audio file with word-level timestamps and segments.

    Returns Whisper's verbose JSON output for speech pacing analysis:
    - segments: timestamped chunks with start/end times
    - words: individual word timestamps (when available)

    Args:
        file_path: Path to the audio file
        reference_script: Optional script text to bias Whisper toward expected
            vocabulary. Key terms are extracted and appended to the context prompt.
        context_prompt: Optional Whisper context hint (overrides config default).

    Returns:
        Dict with 'text', 'segments', 'words', and metadata. Empty dict on failure.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    print(f"Transcribing (verbose) {file_path}...")

    try:
        client, whisper_model = _get_transcription_client()

        # Use provided context or fall back to config
        prompt = context_prompt
        if not prompt:
            config = _load_config()
            prompt = config.get("whisper_context_prompt", "")

        # Append key vocabulary from reference script
        if reference_script:
            script_hint = _extract_whisper_vocabulary(reference_script)
            if script_hint:
                brand_len = len(prompt) if prompt else 0
                remaining = 890 - brand_len - 2
                if remaining > 20:
                    script_hint = script_hint[:remaining]
                    prompt = f"{prompt}. {script_hint}" if prompt else script_hint

        with open(file_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model=whisper_model,
                file=audio_file,
                response_format="verbose_json",
                timestamp_granularities=["word", "segment"],
                language="en",
                prompt=prompt if prompt else None
            )

        result = {
            "text": _fix_known_misheard_phrases(transcript.text),
            "segments": [],
            "words": [],
            "duration": getattr(transcript, "duration", None),
            "language": getattr(transcript, "language", None),
        }

        if hasattr(transcript, "segments") and transcript.segments:
            for seg in transcript.segments:
                result["segments"].append({
                    "start": seg.start if hasattr(seg, "start") else seg.get("start"),
                    "end": seg.end if hasattr(seg, "end") else seg.get("end"),
                    "text": seg.text if hasattr(seg, "text") else seg.get("text", ""),
                })

        if hasattr(transcript, "words") and transcript.words:
            for w in transcript.words:
                result["words"].append({
                    "word": w.word if hasattr(w, "word") else w.get("word", ""),
                    "start": w.start if hasattr(w, "start") else w.get("start"),
                    "end": w.end if hasattr(w, "end") else w.get("end"),
                })

        print(f"Verbose transcription complete. {len(result['segments'])} segments, {len(result['words'])} words.")
        return result

    except Exception as e:
        print(f"Error in verbose transcription: {e}")
        return {}


if __name__ == "__main__":
    print("This module provides transcribe_file and transcribe_file_verbose functions.")
