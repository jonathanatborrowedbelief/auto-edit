#!/usr/bin/env python3
"""
auto_edit.py - Single-command talking head video editor.

Takes raw talking head footage and outputs a tight cut ready for captions.

Pipeline stages:
  1. VAD Silence Removal  — Silero VAD detects speech, ffmpeg trim+concat cuts silence
  2. Retake Detection      — Whisper + keyword scanning identifies retakes vs. keeper takes
  3. Breath Removal       — Silero VAD (fine-grained) detects breath gaps, ffmpeg cuts them
  4. Audio Post-Processing — High-pass 80Hz, compressor, limiter, -14 LUFS normalization

Usage:
  python auto_edit.py --input raw_talking_head.mp4 --output clean_cut.mp4
  python auto_edit.py --input raw.mp4 --output clean.mp4 --skip-breaths
  python auto_edit.py --input raw.mp4 --output clean.mp4 --skip-normalize
  python auto_edit.py --input raw.mp4 --output clean.mp4 --script-file script.txt
  python auto_edit.py --input raw.mp4 --output clean.mp4 --config my_config.json
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path


# ---------------------------------------------------------------------------
# Config loading
# ---------------------------------------------------------------------------

DEFAULT_CONFIG_PATH = Path(__file__).parent / "config.json"


def _load_config(config_path: str | None = None) -> dict:
    """Load configuration from JSON file.

    Config controls:
      - retake_markers: phrases that signal a retake
      - profanity_words: words used in proximity-based retake detection
      - protected_phrases: time windows around anchor words that must not be cut
      - misheard_corrections: Whisper post-transcription fixes
      - whisper_context_prompt: vocabulary hint for Whisper
    """
    path = Path(config_path) if config_path else DEFAULT_CONFIG_PATH
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return {}


# Module-level config — loaded once, overridable via --config flag
_CONFIG: dict = {}


def _get_config() -> dict:
    global _CONFIG
    if not _CONFIG:
        _CONFIG = _load_config()
    return _CONFIG


def _get_retake_markers() -> list[str]:
    return _get_config().get("retake_markers", [])


def _get_profanity_words() -> set[str]:
    return set(_get_config().get("profanity_words", []))


def _get_protected_phrases() -> list[dict]:
    return _get_config().get("protected_phrases", [])


# ---------------------------------------------------------------------------
# Video encoding settings (1080x1920, 30fps, H.264)
# ---------------------------------------------------------------------------
TARGET_FPS = 30
H264_CRF = "18"

_hw_encoder_available = None


def _check_hw_encoder() -> bool:
    """Check if h264_videotoolbox is available."""
    global _hw_encoder_available
    if _hw_encoder_available is None:
        try:
            r = subprocess.run(
                ["ffmpeg", "-hide_banner", "-encoders"],
                capture_output=True, text=True, timeout=5,
            )
            _hw_encoder_available = "h264_videotoolbox" in r.stdout
        except Exception:
            _hw_encoder_available = False
    return _hw_encoder_available


def _encoder_args() -> list[str]:
    """Get ffmpeg encoder args with hardware acceleration when available."""
    if _check_hw_encoder():
        return ["-c:v", "h264_videotoolbox", "-b:v", "12M", "-r", str(TARGET_FPS)]
    return ["-c:v", "libx264", "-preset", "fast", "-crf", H264_CRF, "-r", str(TARGET_FPS)]


# ---------------------------------------------------------------------------
# Stage 1: VAD Silence Removal
# ---------------------------------------------------------------------------

def _extract_audio_wav(input_path: str, output_path: str, sample_rate: int = 16000):
    """Extract mono WAV audio for Silero VAD."""
    subprocess.run(
        ["ffmpeg", "-y", "-i", input_path,
         "-vn", "-ar", str(sample_rate), "-ac", "1", "-acodec", "pcm_s16le",
         "-loglevel", "error", output_path],
        capture_output=True, check=True,
    )


def _get_duration(path: str) -> float:
    """Get media duration in seconds via ffprobe."""
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


def _detect_speech_segments(audio_path: str, min_speech: float = 0.25,
                            min_silence: float = 0.5) -> list[tuple[float, float]]:
    """Run Silero VAD and return speech segment timestamps."""
    import torch

    model, utils = torch.hub.load(
        repo_or_dir="snakers4/silero-vad",
        model="silero_vad",
        force_reload=False,
        trust_repo=True,
    )
    get_speech_timestamps, _, read_audio, _, _ = utils

    SAMPLE_RATE = 16000
    wav = read_audio(audio_path, sampling_rate=SAMPLE_RATE)

    stamps = get_speech_timestamps(
        wav, model,
        sampling_rate=SAMPLE_RATE,
        threshold=0.5,
        min_speech_duration_ms=int(min_speech * 1000),
        min_silence_duration_ms=int(min_silence * 1000),
        speech_pad_ms=100,
    )

    return [(ts["start"] / SAMPLE_RATE, ts["end"] / SAMPLE_RATE) for ts in stamps]


def _merge_close_segments(segments: list, max_gap: float) -> list:
    """Merge segments closer than max_gap."""
    if not segments:
        return []
    merged = [segments[0]]
    for start, end in segments[1:]:
        if start - merged[-1][1] <= max_gap:
            merged[-1] = (merged[-1][0], end)
        else:
            merged.append((start, end))
    return merged


def _add_padding(segments: list, padding_s: float, duration: float) -> list:
    """Add padding around segments and merge overlaps."""
    if not segments:
        return []
    padded = [(max(0, s - padding_s), min(duration, e + padding_s)) for s, e in segments]
    merged = [padded[0]]
    for s, e in padded[1:]:
        if s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


def _build_trim_concat_filter(segments: list) -> str:
    """Build ffmpeg trim+concat filter_complex for speech segments."""
    n = len(segments)
    parts = []
    for i, (s, e) in enumerate(segments):
        parts.append(f"[0:v]trim=start={s:.6f}:end={e:.6f},setpts=PTS-STARTPTS[v{i}]")
    for i, (s, e) in enumerate(segments):
        parts.append(f"[0:a]atrim=start={s:.6f}:end={e:.6f},asetpts=PTS-STARTPTS[a{i}]")
    concat_in = "".join(f"[v{i}][a{i}]" for i in range(n))
    parts.append(f"{concat_in}concat=n={n}:v=1:a=1[outv][outa]")
    return ";".join(parts)


def stage_silence_removal(input_path: str, output_path: str,
                          min_silence: float = 0.5, min_speech: float = 0.25,
                          padding_ms: int = 100, merge_gap: float = 0.3,
                          protected_windows: list | None = None) -> str:
    """Stage 1: Remove silences using Silero VAD + ffmpeg trim+concat.

    protected_windows: list of (start, end) time ranges that must not be cut.
    Any gap between VAD segments that overlaps a protected window will be merged
    back in (i.e. the two segments bridged across the gap).

    Returns path to silence-removed video.
    """
    print("\n=== Stage 1: VAD Silence Removal ===")
    t0 = time.time()

    duration = _get_duration(input_path)
    print(f"  Input duration: {duration:.1f}s ({duration/60:.1f} min)")

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name

    try:
        print("  Extracting audio for VAD...")
        _extract_audio_wav(input_path, wav_path)

        print("  Running Silero VAD...")
        segments = _detect_speech_segments(wav_path, min_speech, min_silence)
        print(f"  Found {len(segments)} speech segments")
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

    if not segments:
        print("  WARNING: No speech detected! Copying input unchanged.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path

    segments = _merge_close_segments(segments, merge_gap)
    segments = _add_padding(segments, padding_ms / 1000, duration)

    # Re-merge any gap that overlaps a protected window
    if protected_windows:
        merged_count = 0
        i = 0
        while i < len(segments) - 1:
            gap_start = segments[i][1]
            gap_end = segments[i + 1][0]
            overlaps = any(
                not (gap_end <= ws or gap_start >= we)
                for ws, we in protected_windows
            )
            if overlaps:
                segments[i] = (segments[i][0], segments[i + 1][1])
                segments.pop(i + 1)
                merged_count += 1
            else:
                i += 1
        if merged_count:
            print(f"  Protected {merged_count} gap(s) overlapping protected phrase (kept in)")

    # Always start from 0:00
    if segments[0][0] > 0:
        segments[0] = (0.0, segments[0][1])

    total_speech = sum(e - s for s, e in segments)
    print(f"  Keeping {total_speech:.1f}s of {duration:.1f}s ({100*total_speech/duration:.0f}%)")

    filter_complex = _build_trim_concat_filter(segments)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(filter_complex)
        filter_script = f.name

    try:
        cmd = [
            "ffmpeg", "-y", "-i", input_path,
            "-filter_complex_script", filter_script,
            "-map", "[outv]", "-map", "[outa]",
            *_encoder_args(),
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            "-loglevel", "error",
            output_path,
        ]
        print("  Running ffmpeg trim+concat...")
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"  ERROR: ffmpeg failed: {r.stderr[:500]}")
            sys.exit(1)
    finally:
        os.remove(filter_script)

    new_dur = _get_duration(output_path)
    removed = duration - new_dur
    print(f"  Result: {new_dur:.1f}s (removed {removed:.1f}s / {100*removed/duration:.0f}%)")
    print(f"  Stage 1 done in {time.time()-t0:.1f}s")
    return output_path


# ---------------------------------------------------------------------------
# Stage 3: Breath Removal (Silero VAD fine-grained)
# ---------------------------------------------------------------------------

def stage_breath_removal(input_path: str, output_path: str,
                         words: list | None = None) -> str:
    """Stage 3: Cut breath gaps using Silero VAD at fine granularity.

    Uses Silero VAD but at a much smaller silence threshold to detect breaths
    between words. Gaps are CUT (trimmed out), not silenced — tighter pacing.

    Gaps detected:
      - < 0.10s: natural speech flow, ignore
      - 0.10-0.60s: breath -> cut via ffmpeg trim+concat
      - > 0.60s: strategic pause -> preserved (intentional dramatic beat)

    The `words` param is used for protected phrase detection.
    """
    print("\n=== Stage 3: Breath Removal ===")
    t0 = time.time()

    BREATH_MIN = 0.05
    BREATH_MAX = 0.60

    import torch

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name

    try:
        _extract_audio_wav(input_path, wav_path)

        model, utils = torch.hub.load(
            repo_or_dir="snakers4/silero-vad",
            model="silero_vad",
            force_reload=False,
            trust_repo=True,
        )
        get_speech_timestamps, _, read_audio, _, _ = utils

        SAMPLE_RATE = 16000
        wav = read_audio(wav_path, sampling_rate=SAMPLE_RATE)

        stamps = get_speech_timestamps(
            wav, model,
            sampling_rate=SAMPLE_RATE,
            threshold=0.3,
            min_speech_duration_ms=50,
            min_silence_duration_ms=50,
            speech_pad_ms=30,
        )

    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

    if not stamps:
        print("  WARNING: Silero found no speech segments. Skipping breath removal.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path

    breath_gaps = []
    pauses = []
    for i in range(len(stamps) - 1):
        gap_start = stamps[i]["end"] / SAMPLE_RATE
        gap_end = stamps[i + 1]["start"] / SAMPLE_RATE
        gap_dur = gap_end - gap_start

        if gap_dur < BREATH_MIN:
            continue
        elif gap_dur <= BREATH_MAX:
            breath_gaps.append((round(gap_start, 4), round(gap_end, 4), round(gap_dur, 4)))
        else:
            pauses.append((round(gap_start, 4), round(gap_end, 4), round(gap_dur, 4)))

    if not breath_gaps:
        print("  No breath gaps found. Skipping.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path

    # Filter out gaps inside protected phrase windows
    protected_windows = _find_protected_windows(words or [])
    if protected_windows:
        filtered = []
        shielded = []
        for gap in breath_gaps:
            gs, ge, gd = gap
            in_protected = any(ws <= gs and ge <= we for ws, we in protected_windows)
            if in_protected:
                shielded.append(gap)
            else:
                filtered.append(gap)
        if shielded:
            print(f"  Protected {len(shielded)} gaps inside protected phrase windows")
        breath_gaps = filtered

    if not breath_gaps:
        print("  No breath gaps found outside protected windows. Skipping.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path

    total_breath = sum(d for _, _, d in breath_gaps)
    print(f"  Found {len(breath_gaps)} breaths ({total_breath:.2f}s), "
          f"{len(pauses)} strategic pauses (preserved)")

    duration = _get_duration(input_path)
    keep_segments = []
    cursor = 0.0
    for gap_start, gap_end, _ in breath_gaps:
        if gap_start > cursor:
            keep_segments.append((cursor, gap_start))
        cursor = gap_end
    if cursor < duration:
        keep_segments.append((cursor, duration))

    if not keep_segments:
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path

    filter_complex = _build_trim_concat_filter(keep_segments)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(filter_complex)
        filter_script = f.name

    try:
        cmd = [
            "ffmpeg", "-y", "-i", input_path,
            "-filter_complex_script", filter_script,
            "-map", "[outv]", "-map", "[outa]",
            *_encoder_args(),
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            "-loglevel", "error",
            output_path,
        ]
        r = subprocess.run(cmd, capture_output=True, text=True)

        if r.returncode != 0:
            print(f"  WARNING: Breath removal failed: {r.stderr[:300]}")
            print("  Falling back to input without breath removal.")
            subprocess.run(["cp", input_path, output_path], check=True)
            return output_path
    finally:
        os.remove(filter_script)

    new_dur = _get_duration(output_path)
    print(f"  Cut {total_breath:.2f}s of breaths across {len(breath_gaps)} gaps")
    print(f"  Result: {new_dur:.1f}s (was {duration:.1f}s)")
    print(f"  Stage 3 done in {time.time()-t0:.1f}s")
    return output_path


# ---------------------------------------------------------------------------
# Stage 4: Audio Post-Processing (-14 LUFS, high-pass, compressor, limiter)
# ---------------------------------------------------------------------------

def stage_audio_normalize(input_path: str, output_path: str,
                          target_lufs: float = -14.0) -> str:
    """Stage 4: Audio post-processing chain via ffmpeg.

    Chain:
      1. High-pass at 80Hz (kills room rumble / AC hum)
      2. Compressor (evens out volume dynamics — close vs far from mic)
      3. Limiter at -1dB (prevents clipping)
      4. Loudness normalization to target LUFS (Instagram standard: -14 LUFS)
    """
    print("\n=== Stage 4: Audio Normalization ===")
    t0 = time.time()

    print("  Pass 1: Measuring loudness...")
    measure_cmd = [
        "ffmpeg", "-i", input_path, "-af",
        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
        "-f", "null", "-",
    ]
    r = subprocess.run(measure_cmd, capture_output=True, text=True)

    measured = _parse_loudnorm_output(r.stderr)

    if measured:
        print(f"  Measured: I={measured.get('input_i', '?')} LUFS, "
              f"TP={measured.get('input_tp', '?')} dBTP, "
              f"LRA={measured.get('input_lra', '?')}")

        af_chain = (
            f"highpass=f=80,"
            f"acompressor=threshold=-20dB:ratio=3:attack=5:release=50:makeup=2dB,"
            f"loudnorm=I={target_lufs}:TP=-1:LRA=11:"
            f"measured_I={measured['input_i']}:"
            f"measured_LRA={measured['input_lra']}:"
            f"measured_TP={measured['input_tp']}:"
            f"measured_thresh={measured['input_thresh']}:"
            f"linear=true,"
            f"alimiter=limit=0.95:level=false"
        )
    else:
        print("  WARNING: Could not parse loudness measurement. Using single-pass fallback.")
        af_chain = (
            f"highpass=f=80,"
            f"acompressor=threshold=-20dB:ratio=3:attack=5:release=50:makeup=2dB,"
            f"loudnorm=I={target_lufs}:TP=-1:LRA=11,"
            f"alimiter=limit=0.95:level=false"
        )

    print("  Pass 2: Applying audio chain (highpass -> compressor -> loudnorm -> limiter)...")
    cmd = [
        "ffmpeg", "-y", "-i", input_path,
        "-af", af_chain,
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-loglevel", "error",
        output_path,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)

    if r.returncode != 0:
        print(f"  WARNING: Audio normalization failed: {r.stderr[:300]}")
        print("  Falling back to input without normalization.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path

    verify = subprocess.run(
        ["ffmpeg", "-i", output_path, "-af",
         "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
         "-f", "null", "-"],
        capture_output=True, text=True,
    )
    final = _parse_loudnorm_output(verify.stderr)
    if final:
        print(f"  Output: I={final.get('input_i', '?')} LUFS, "
              f"TP={final.get('input_tp', '?')} dBTP")

    print(f"  Stage 4 done in {time.time()-t0:.1f}s")
    return output_path


def _parse_loudnorm_output(stderr: str) -> dict | None:
    """Parse loudnorm JSON stats from ffmpeg stderr."""
    try:
        start = stderr.rfind("{")
        end = stderr.rfind("}") + 1
        if start == -1 or end == 0:
            return None
        raw = stderr[start:end]
        data = json.loads(raw)
        if "input_i" in data:
            return data
        return None
    except (json.JSONDecodeError, ValueError):
        return None


# ---------------------------------------------------------------------------
# Protected phrases — config-driven
# ---------------------------------------------------------------------------

def _find_protected_windows(words: list) -> list[tuple[float, float]]:
    """Return list of (start, end) time windows that must not be cut.

    For each protected phrase in config, scans Whisper word list for any anchor
    keyword. When found, marks [word_start - window_before, word_end + window_after]
    as protected. Windows are merged if overlapping.
    """
    if not words:
        return []

    phrases = _get_protected_phrases()
    if not phrases:
        return []

    protected = []
    word_text_lower = [(w.get("start", 0), w.get("end", 0), w.get("word", "").strip().lower())
                       for w in words]

    for phrase in phrases:
        anchors = phrase["anchors"]
        wb = phrase.get("window_before", 2.0)
        wa = phrase.get("window_after", 10.0)

        for i, (wstart, wend, wtext) in enumerate(word_text_lower):
            for anchor in anchors:
                anchor_words = anchor.split()
                if len(anchor_words) == 1:
                    if anchor in wtext:
                        protected.append((max(0.0, wstart - wb), wend + wa))
                        break
                else:
                    if i + len(anchor_words) <= len(word_text_lower):
                        chunk = " ".join(t for _, _, t in word_text_lower[i:i + len(anchor_words)])
                        if anchor in chunk:
                            span_start = word_text_lower[i][0]
                            span_end = word_text_lower[i + len(anchor_words) - 1][1]
                            protected.append((max(0.0, span_start - wb), span_end + wa))
                            break

    if not protected:
        return []
    protected.sort()
    merged = [protected[0]]
    for start, end in protected[1:]:
        if start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


# ---------------------------------------------------------------------------
# Stage 2: Retake Detection (verbal markers)
# ---------------------------------------------------------------------------

def _transcribe_video(input_path: str, reference_script: str | None = None) -> list:
    """Extract audio from video and run Whisper with word-level timestamps."""
    from transcribe_audio import transcribe_file_verbose

    with tempfile.NamedTemporaryFile(suffix=".m4a", delete=False) as tmp:
        audio_path = tmp.name

    try:
        subprocess.run(
            ["ffmpeg", "-y", "-i", input_path, "-vn",
             "-acodec", "aac", "-b:a", "192k",
             "-loglevel", "error", audio_path],
            capture_output=True, check=True,
        )
        result = transcribe_file_verbose(audio_path, reference_script=reference_script)
        return result.get("words", [])
    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)


def _snap_to_word_boundaries(segments: list, words: list, duration: float) -> list:
    """Snap segment (start, end) pairs to Whisper word boundaries.

    Prevents mid-word cuts when timestamps land inside a word.
    """
    if not words:
        return segments

    snapped = []
    for llm_start, llm_end in segments:
        best_start = llm_start
        for w in words:
            w_start = w.get("start", 0)
            if w_start <= llm_start + 0.05:
                best_start = w_start
            else:
                break

        best_start = max(0.0, best_start)
        best_end = min(llm_end, duration)
        snapped.append((best_start, best_end))

    return snapped


def stage_retake_detection(input_path: str, output_path: str,
                           words: list | None = None,
                           diagnostic: bool = False,
                           reference_script: str | None = None) -> tuple[str, list, dict | None]:
    """Stage 2: Detect and remove retake segments using verbal markers.

    The speaker signals retakes by saying phrases like "let me do that again"
    or "okay redo." Everything from the last keeper boundary up through the
    marker phrase is cut. No LLM needed — just keyword scanning on Whisper
    word timestamps.
    """
    print("\n=== Stage 2: Retake Detection (verbal markers) ===")
    t0 = time.time()
    diag = {} if diagnostic else None

    if words is None:
        print("  Running Whisper (word-level timestamps)...")
        words = _transcribe_video(input_path)

    if not words:
        print("  WARNING: No word timestamps. Skipping retake detection.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path, [], diag

    duration = _get_duration(input_path)

    transcript_text = " ".join(w.get("word", "").strip() for w in words if w.get("word", "").strip())

    if diagnostic:
        diag["whisper_transcript"] = transcript_text
        diag["whisper_word_count"] = len(words)
        diag["input_duration"] = round(duration, 2)
        if reference_script:
            diag["reference_script"] = reference_script

    print(f"  Transcript: {len(words)} words, {duration:.1f}s")
    print(f"  Scanning for verbal retake markers...")

    retakes = _detect_retakes_by_markers(words)

    if diagnostic:
        diag["retake_markers_found"] = retakes

    if not retakes:
        print("  No retake markers found — clean recording!")
        subprocess.run(["cp", input_path, output_path], check=True)
        if diagnostic:
            diag["retakes_found"] = 0
        return output_path, words, diag

    print(f"  Found {len(retakes)} retake marker(s):")
    for r in retakes:
        print(f"    {r['marker_start']:.1f}s: \"{r['marker']}\"")

    cut_regions = _build_retake_cut_regions(retakes, words)

    if not cut_regions:
        print("  No cut regions generated. Skipping.")
        subprocess.run(["cp", input_path, output_path], check=True)
        return output_path, words, diag

    keep_segments = []
    cursor = 0.0
    for cut_start, cut_end in cut_regions:
        if cut_start > cursor:
            keep_segments.append((cursor, cut_start))
        cursor = cut_end
    if cursor < duration:
        keep_segments.append((cursor, duration))

    keep_segments = _snap_to_word_boundaries(keep_segments, words, duration)

    retake_duration = sum(e - s for s, e in cut_regions)
    print(f"  Cutting {len(cut_regions)} region(s) ({retake_duration:.1f}s):")
    for s, e in cut_regions:
        print(f"    {s:.1f}-{e:.1f}s ({e-s:.1f}s)")

    if diagnostic:
        diag["retakes_found"] = len(cut_regions)
        diag["retake_duration"] = round(retake_duration, 2)
        diag["cut_regions"] = [[round(s, 3), round(e, 3)] for s, e in cut_regions]
        diag["keep_segments"] = [[round(s, 3), round(e, 3)] for s, e in keep_segments]

    filter_complex = _build_trim_concat_filter(keep_segments)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(filter_complex)
        filter_script = f.name

    try:
        cmd = [
            "ffmpeg", "-y", "-i", input_path,
            "-filter_complex_script", filter_script,
            "-map", "[outv]", "-map", "[outa]",
            *_encoder_args(),
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            "-loglevel", "error",
            output_path,
        ]
        print("  Cutting retakes (ffmpeg trim+concat)...")
        r = subprocess.run(cmd, capture_output=True, text=True)

        if r.returncode != 0:
            print(f"  WARNING: ffmpeg cut failed: {r.stderr[:300]}")
            print("  Falling back to input without retake removal.")
            subprocess.run(["cp", input_path, output_path], check=True)
            return output_path, words, diag
    finally:
        os.remove(filter_script)

    new_dur = _get_duration(output_path)
    print(f"  Result: {new_dur:.1f}s (cut {duration - new_dur:.1f}s)")
    print(f"  Stage 2 done in {time.time()-t0:.1f}s")
    return output_path, words, diag


def _detect_retakes_by_markers(words: list) -> list[dict]:
    """Scan Whisper word timestamps for verbal retake markers.

    Returns list of retake dicts: {start, end, marker, text_preview}
    """
    if not words:
        return []

    retake_markers = _get_retake_markers()
    profanity_words = _get_profanity_words()

    transcript_words = []
    for i, w in enumerate(words):
        word = w.get("word", "").strip()
        if word:
            transcript_words.append({
                "word": word,
                "lower": word.lower().strip(".,!?;:'\""),
                "start": w.get("start", 0),
                "end": w.get("end", 0),
                "idx": i,
            })

    retakes = []

    for marker in retake_markers:
        marker_words = marker.lower().split()
        marker_len = len(marker_words)

        for i in range(len(transcript_words) - marker_len + 1):
            window = [transcript_words[i + j]["lower"] for j in range(marker_len)]
            if window == marker_words:
                marker_start = transcript_words[i]["start"]
                marker_end = transcript_words[i + marker_len - 1]["end"]
                preview_words = [transcript_words[i + j]["word"] for j in range(marker_len)]
                retakes.append({
                    "marker_start": marker_start,
                    "marker_end": marker_end,
                    "marker": marker,
                    "text_preview": " ".join(preview_words),
                })

    # Proximity-based detection: "again" within 3 words of profanity
    for i, tw in enumerate(transcript_words):
        if tw["lower"] == "again":
            window_start = max(0, i - 3)
            window_end = min(len(transcript_words), i + 4)
            window = transcript_words[window_start:window_end]
            if any(w["lower"] in profanity_words for w in window):
                region_start = min(w["start"] for w in window)
                region_end = max(w["end"] for w in window)
                preview = " ".join(w["word"] for w in window)
                retakes.append({
                    "marker_start": region_start,
                    "marker_end": region_end,
                    "marker": "[proximity: again+profanity]",
                    "text_preview": preview,
                })

    if retakes:
        retakes.sort(key=lambda r: r["marker_start"])
        deduped = [retakes[0]]
        for r in retakes[1:]:
            if r["marker_start"] >= deduped[-1]["marker_end"]:
                deduped.append(r)
        retakes = deduped

    return retakes


def _find_bad_take_start(marker_start: float, words: list,
                         gap_threshold: float = 0.4,
                         max_lookback: float = 15.0,
                         fallback_lookback: float = 3.0) -> float:
    """Find where a bad take started by scanning backward for a pause."""
    if marker_start <= 2.0:
        return 0.0

    words_before = []
    for w in words:
        w_end = w.get("end", 0)
        w_start = w.get("start", 0)
        if w_start >= marker_start:
            break
        if w_end >= marker_start - max_lookback:
            words_before.append(w)

    for i in range(len(words_before) - 1, 0, -1):
        prev_end = words_before[i - 1].get("end", 0)
        curr_start = words_before[i].get("start", 0)
        gap = curr_start - prev_end
        if gap >= gap_threshold:
            return prev_end

    return max(0.0, marker_start - fallback_lookback)


def _merge_cut_regions(regions: list[tuple[float, float]],
                       merge_gap: float = 0.3) -> list[tuple[float, float]]:
    """Merge overlapping or nearly-adjacent cut regions."""
    if not regions:
        return []

    sorted_regions = sorted(regions, key=lambda r: r[0])
    merged = [list(sorted_regions[0])]

    for start, end in sorted_regions[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end + merge_gap:
            merged[-1][1] = max(prev_end, end)
        else:
            merged.append([start, end])

    return [(s, e) for s, e in merged]


def _build_retake_cut_regions(retakes: list[dict], words: list,
                              lookback: float = 15.0) -> list[tuple[float, float]]:
    """Convert retake markers into cut regions."""
    if not retakes:
        return []

    raw_regions = []
    for retake in retakes:
        cut_start = _find_bad_take_start(
            retake["marker_start"], words,
            gap_threshold=0.4, max_lookback=lookback, fallback_lookback=3.0,
        )
        cut_end = retake["marker_end"]
        if cut_end > cut_start:
            raw_regions.append((round(cut_start, 3), round(cut_end, 3)))

    return _merge_cut_regions(raw_regions)


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def auto_edit(input_path: str, output_path: str,
              min_silence: float = 0.5, min_speech: float = 0.25,
              padding_ms: int = 100, merge_gap: float = 0.3,
              skip_breaths: bool = False, skip_normalize: bool = False,
              skip_retakes: bool = False, diagnostic: bool = False,
              reference_script: str | None = None) -> str:
    """Run the full auto-edit pipeline.

    Args:
        input_path: Raw talking head video
        output_path: Final cleaned output
        min_silence: Minimum silence to cut (seconds)
        min_speech: Minimum speech to keep (seconds)
        padding_ms: Padding around speech segments (ms)
        merge_gap: Merge segments closer than this (seconds)
        skip_breaths: Skip breath removal stage
        skip_normalize: Skip audio normalization stage
        skip_retakes: Skip retake detection
        diagnostic: Write diagnostic JSON alongside output for debugging
        reference_script: Script text for script-aware retake detection

    Returns:
        Path to final output video.
    """
    print(f"{'='*60}")
    print(f"AUTO-EDIT PIPELINE")
    print(f"{'='*60}")
    print(f"Input:  {input_path}")
    print(f"Output: {output_path}")
    overall_t0 = time.time()

    tmp_dir = tempfile.mkdtemp(prefix="auto_edit_")
    stage_files = []

    try:
        # Pre-transcribe to find protected phrase windows
        print("\n  Pre-scanning for protected phrases...")
        pre_words = _transcribe_video(input_path, reference_script=reference_script)
        protected_windows = _find_protected_windows(pre_words)
        if protected_windows:
            print(f"  Found {len(protected_windows)} protected window(s): "
                  + ", ".join(f"{s:.1f}s-{e:.1f}s" for s, e in protected_windows))

        # Stage 1: Silence removal
        s1_out = os.path.join(tmp_dir, "s1_silence_removed.mp4")
        stage_silence_removal(input_path, s1_out, min_silence, min_speech, padding_ms, merge_gap,
                              protected_windows=protected_windows)
        stage_files.append(s1_out)
        current = s1_out

        # Shared Whisper transcription
        whisper_words = None
        retakes_were_cut = False

        if not skip_retakes or not skip_breaths:
            print("\n  Running shared Whisper transcription...")
            whisper_words = _transcribe_video(current, reference_script=reference_script)

        # Stage 2: Retake detection
        if not skip_retakes:
            s2_out = os.path.join(tmp_dir, "s2_retakes_removed.mp4")
            result_path, _, retake_diag = stage_retake_detection(
                current, s2_out, words=whisper_words, diagnostic=diagnostic,
                reference_script=reference_script,
            )
            stage_files.append(s2_out)
            retakes_were_cut = (result_path == s2_out and os.path.exists(s2_out)
                                and _get_duration(s2_out) < _get_duration(current) - 0.5)
            current = s2_out
            if retakes_were_cut:
                whisper_words = None

            if diagnostic and retake_diag:
                diag_path = os.path.splitext(output_path)[0] + "_diagnostic.json"
                with open(diag_path, "w") as f:
                    json.dump(retake_diag, f, indent=2)
                print(f"\n  Diagnostic written to: {diag_path}")
        else:
            print("\n=== Stage 2: Retake Detection [SKIPPED] ===")

        # Stage 3: Breath removal
        if not skip_breaths:
            s3_out = os.path.join(tmp_dir, "s3_breaths_removed.mp4")
            words_for_breath = whisper_words
            if retakes_were_cut or words_for_breath is None:
                words_for_breath = _transcribe_video(current, reference_script=reference_script)
            stage_breath_removal(current, s3_out, words=words_for_breath)
            stage_files.append(s3_out)
            current = s3_out
        else:
            print("\n=== Stage 3: Breath Removal [SKIPPED] ===")

        # Stage 4: Audio normalization
        if not skip_normalize:
            s4_out = os.path.join(tmp_dir, "s4_normalized.mp4")
            stage_audio_normalize(current, s4_out)
            stage_files.append(s4_out)
            current = s4_out
        else:
            print("\n=== Stage 4: Audio Normalization [SKIPPED] ===")

        subprocess.run(["cp", current, output_path], check=True)

        orig_dur = _get_duration(input_path)
        final_dur = _get_duration(output_path)
        total_removed = orig_dur - final_dur
        total_time = time.time() - overall_t0

        print(f"\n{'='*60}")
        print(f"DONE")
        print(f"{'='*60}")
        print(f"  Original:   {orig_dur:.1f}s ({orig_dur/60:.1f} min)")
        print(f"  Final:      {final_dur:.1f}s ({final_dur/60:.1f} min)")
        print(f"  Removed:    {total_removed:.1f}s ({100*total_removed/orig_dur:.0f}%)")
        print(f"  Processing: {total_time:.1f}s")
        print(f"  Output:     {output_path}")

        return output_path

    finally:
        for f in stage_files:
            if os.path.exists(f):
                os.remove(f)
        if os.path.exists(tmp_dir):
            os.rmdir(tmp_dir)


def main():
    parser = argparse.ArgumentParser(
        description="Auto-edit talking head video: silence removal + retake detection + breath removal + audio normalization",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python auto_edit.py --input raw.mp4 --output clean.mp4
  python auto_edit.py -i raw.mp4 -o clean.mp4 --script-file script.txt
  python auto_edit.py -i raw.mp4 -o clean.mp4 --skip-breaths
  python auto_edit.py -i raw.mp4 -o clean.mp4 --config my_config.json
        """,
    )
    parser.add_argument("--input", "-i", required=True, help="Input video file (raw talking head)")
    parser.add_argument("--output", "-o", required=True, help="Output video file")
    parser.add_argument("--min-silence", type=float, default=0.5,
                        help="Minimum silence to cut in seconds (default: 0.5)")
    parser.add_argument("--min-speech", type=float, default=0.25,
                        help="Minimum speech to keep in seconds (default: 0.25)")
    parser.add_argument("--padding", type=int, default=100,
                        help="Padding around speech in ms (default: 100)")
    parser.add_argument("--merge-gap", type=float, default=0.3,
                        help="Merge segments closer than this in seconds (default: 0.3)")
    parser.add_argument("--skip-breaths", action="store_true",
                        help="Skip breath removal stage")
    parser.add_argument("--skip-normalize", action="store_true",
                        help="Skip audio normalization stage")
    parser.add_argument("--skip-retakes", action="store_true",
                        help="Skip retake detection stage")
    parser.add_argument("--diagnostic", action="store_true",
                        help="Write diagnostic JSON alongside output")
    parser.add_argument("--script-file", default=None,
                        help="Path to a .txt file with the script (biases Whisper vocabulary)")
    parser.add_argument("--config", default=None,
                        help="Path to config.json (default: ./config.json)")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"ERROR: Input file not found: {args.input}")
        sys.exit(1)

    # Load config
    global _CONFIG
    _CONFIG = _load_config(args.config)

    # Resolve reference script
    reference_script = None
    if args.script_file:
        if not os.path.exists(args.script_file):
            print(f"ERROR: Script file not found: {args.script_file}")
            sys.exit(1)
        with open(args.script_file, "r") as f:
            reference_script = f.read().strip()
        if not reference_script:
            print("WARNING: Script file is empty.")
        else:
            print(f"  Reference script: {len(reference_script)} chars")

    auto_edit(
        input_path=args.input,
        output_path=args.output,
        min_silence=args.min_silence,
        min_speech=args.min_speech,
        padding_ms=args.padding,
        merge_gap=args.merge_gap,
        skip_breaths=args.skip_breaths,
        skip_normalize=args.skip_normalize,
        skip_retakes=args.skip_retakes,
        diagnostic=args.diagnostic,
        reference_script=reference_script,
    )


if __name__ == "__main__":
    main()
