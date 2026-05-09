import numpy as np
import soundfile as sf
import librosa
import librosa.display
import matplotlib.pyplot as plt
import argparse
import warnings


def load_audio(file_path, target_sr=16000):
    """Load audio with optional resampling for high-freq detection."""
    try:
        y, sr = sf.read(file_path, dtype='int16')
        y = y.astype(np.float32) / 32768.0
    except:
        y, sr = librosa.load(file_path, sr=None)

    if sr < target_sr:
        warnings.warn(f"Sample rate {sr} Hz too low. Resampling to {
                      target_sr} Hz.")
        y = librosa.resample(y, orig_sr=sr, target_sr=target_sr)
        sr = target_sr

    return y, sr


def safe_band_energy(psd, mask):
    """Compute log energy using 90th percentile to capture prominent peaks."""
    if np.any(mask):
        # Use 90th percentile to avoid being skewed by silence
        return 10 * np.log10(np.percentile(psd[mask], 90) + 1e-10)
    return float('nan')


def is_speaker_playback(low_energy, high_energy, low_thresh=-25, high_thresh=-25):
    """Determine if audio may be from a speaker with adjusted thresholds."""
    if np.isnan(low_energy) or np.isnan(high_energy):
        return False
    return (low_energy < low_thresh) and (high_energy < high_thresh)


def analyze_frequency_bands(y, sr, n_fft=2048):
    """Compute band energies and return spectrum."""
    S = np.abs(librosa.stft(y, n_fft=n_fft))
    psd = np.mean(S**2, axis=1)
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)

    low_band = (freqs >= 50) & (freqs <= 200)
    mid_band = (freqs > 200) & (freqs <= 4000)
    high_band = (freqs > 4000) & (freqs <= 8000)

    return {
        "low_energy": safe_band_energy(psd, low_band),
        "mid_energy": safe_band_energy(psd, mid_band),
        "high_energy": safe_band_energy(psd, high_band),
        "freqs": freqs,
        "psd": psd
    }


# def is_speaker_playback(low_energy, high_energy, low_thresh=-35, high_thresh=-35):
#    """Determine if audio may be from a speaker."""
#    if np.isnan(low_energy) or np.isnan(high_energy):
#        return False
#    return (low_energy < low_thresh and high_energy < high_thresh)
#

def detect_speaker_segments(y, sr, top_db=20):
    """Split audio into segments and analyze each for speaker playback traits."""
    intervals = librosa.effects.split(y, top_db=top_db)
    speaker_like_segments = 0

    for start, end in intervals:
        segment = y[start:end]
        analysis = analyze_frequency_bands(segment, sr)
        if is_speaker_playback(analysis["low_energy"], analysis["high_energy"]):
            speaker_like_segments += 1

    return speaker_like_segments, len(intervals)


def plot_spectrum(freqs, psd):
    """Visualize power spectral density."""
    plt.figure(figsize=(10, 4))
    plt.semilogx(freqs, 10 * np.log10(psd + 1e-10))
    plt.axvline(200, color='r', linestyle='--', label='200 Hz')
    plt.axvline(4000, color='g', linestyle='--', label='4 kHz')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Power (dB)')
    plt.title('Spectral Analysis')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("algo")


# def analyze_audio(file_path):
#    y, sr = load_audio(file_path)
#    analysis = analyze_frequency_bands(y, sr)
#    is_speaker = is_speaker_playback(analysis["low_energy"], analysis["high_energy"])
#    speaker_segments, total_segments = detect_speaker_segments(y, sr)
#
#    print("===== Analysis Report =====")
#    print(f"Sample Rate: {sr} Hz")
#    print(f"1. Frequency Band Energies:")
#    print(f"   - Low  (50–200 Hz):   {analysis['low_energy']:.2f} dB")
#    print(f"   - Mid  (200–4k Hz):   {analysis['mid_energy']:.2f} dB")
#    print(f"   - High (4–8k Hz):     {analysis['high_energy']:.2f} dB")
#    print(f"2. Speaker-Like Spectrum (overall): {'Yes' if is_speaker else 'No'}")
#    print(f"3. Segment Analysis:")
#    print(f"   - Total segments:             {total_segments}")
#    print(f"   - Speaker-like segments:      {speaker_segments}")
#
#    if speaker_segments > 0 and total_segments > speaker_segments:
#        print("Conclusion: 🔁 Mixed (Speaker + Mic Recording)")
#    elif is_speaker:
#        print("Conclusion: 🔊 Likely Speaker Playback")
#    else:
#        print("Conclusion: 🎙️ Likely Direct Mic Speech")
#
#    plot_spectrum(analysis["freqs"], analysis["psd"])

def analyze_audio(file_path):
    y, sr = load_audio(file_path)
    analysis = analyze_frequency_bands(y, sr)
    is_speaker = is_speaker_playback(
        analysis["low_energy"], analysis["high_energy"])
    speaker_segments, total_segments = detect_speaker_segments(y, sr)

    print("===== Analysis Report =====")
    print(f"Sample Rate: {sr} Hz")
    print(f"1. Frequency Band Energies:")
    print(f"   - Low  (50–200 Hz):   {analysis['low_energy']:.2f} dB")
    print(f"   - Mid  (200–4k Hz):   {analysis['mid_energy']:.2f} dB")
    print(f"   - High (4–8k Hz):     {analysis['high_energy']:.2f} dB")
    print(
        f"2. Speaker-Like Spectrum (overall): {'Yes' if is_speaker else 'No'}")
    print(f"3. Segment Analysis:")
    print(f"   - Total segments:             {total_segments}")
    print(f"   - Speaker-like segments:      {speaker_segments}")

    # Adjusted conclusion logic to prioritize segment analysis
    if speaker_segments > total_segments * 0.5:  # Majority segments
        print("Conclusion: 🔊 Likely Speaker Playback")
    elif speaker_segments > 0:
        print("Conclusion: 🔁 Mixed (Speaker + Mic Recording)")
    else:
        print("Conclusion: 🎙️ Likely Direct Mic Speech")

    plot_spectrum(analysis["freqs"], analysis["psd"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description='Detect speaker playback in WAV file.')
    parser.add_argument('file_path', type=str, help='Path to .wav audio file')
    args = parser.parse_args()
    analyze_audio(args.file_path)
