#!/usr/bin/env python3
"""Tone Generator - synthesise WAV tones and chords with pure stdlib.

Sine, square, sawtooth and triangle waves, single notes or full chords,
with fade in/out to avoid clicks. No external downloads.
"""
import argparse
import math
import struct
import wave

WAVEFORMS = ["sine", "square", "sawtooth", "triangle"]
NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
CHORD_INTERVALS = {"major": [0, 4, 7], "minor": [0, 3, 7], "dim": [0, 3, 6], "aug": [0, 4, 8]}


def note_to_freq(note):
    name = note.strip().upper()
    note_part, octave = name[:-1], int(name[-1])
    midi = (octave + 1) * 12 + NOTE_NAMES.index(note_part)
    return 440.0 * (2 ** ((midi - 69) / 12))


def wave_value(waveform, phase):
    if waveform == "sine":
        return math.sin(phase)
    if waveform == "square":
        return 1.0 if math.sin(phase) > 0 else -1.0
    if waveform == "sawtooth":
        return 2 * (phase / (2 * math.pi) % 1.0) - 1.0
    # triangle
    return 2 * abs(2 * (phase / (2 * math.pi) % 1.0) - 1.0) - 1.0


def synthesise(path, freqs, duration, waveform, sample_rate=44100, volume=0.6):
    frames = int(duration * sample_rate)
    fade = int(sample_rate * 0.02)
    data = bytearray()
    for i in range(frames):
        value = sum(wave_value(waveform, 2 * math.pi * f * i / sample_rate) for f in freqs) / len(freqs)
        env = min(1.0, i / fade, (frames - i) / fade)
        data += struct.pack("<h", int(volume * 32767 * env * value))
    with wave.open(path, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(bytes(data))
    return path


def main():
    p = argparse.ArgumentParser(description="Tone Generator - synthesise WAV tones and chords.")
    p.add_argument("--freq", type=float, help="Frequency in Hz (e.g. 440)")
    p.add_argument("--note", help="Note name instead of frequency, e.g. A4")
    p.add_argument("--chord", help="Chord to play, e.g. C:major or A:minor")
    p.add_argument("--wave", default="sine", choices=WAVEFORMS, help="Waveform (default: sine)")
    p.add_argument("--duration", type=float, default=1.0, help="Length in seconds (default: 1)")
    p.add_argument("--output", default="tone.wav", help="Output WAV file (default: tone.wav)")
    args = p.parse_args()

    freqs, label = [], ""
    if args.chord:
        root, _, ctype = args.chord.partition(":")
        ctype = ctype or "major"
        if ctype not in CHORD_INTERVALS:
            raise SystemExit(f"Unknown chord type: {ctype}. Choose from: {', '.join(CHORD_INTERVALS)}")
        base = note_to_freq(root.strip().upper() + "4")
        freqs = [base * (2 ** (i / 12)) for i in CHORD_INTERVALS[ctype]]
        label = f"chord {args.chord}"
    elif args.note:
        freqs = [note_to_freq(args.note)]
        label = f"note {args.note.upper()} ({freqs[0]:.2f} Hz)"
    elif args.freq:
        freqs = [args.freq]
        label = f"{args.freq:g} Hz"
    else:
        p.error("give --freq, --note or --chord")

    synthesise(args.output, freqs, args.duration, args.wave)
    print(f"Generated {label} as {args.wave} wave, {args.duration:g}s -> {args.output}")


if __name__ == "__main__":
    main()
