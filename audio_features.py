import librosa
import numpy as np

def extract_audio_features(audio_path):
    y, sr = librosa.load(audio_path)

    duration = librosa.get_duration(y=y, sr=sr)

    rms = np.mean(librosa.feature.rms(y=y))

    zcr = np.mean(librosa.feature.zero_crossing_rate(y))

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_mean = np.mean(mfcc)

    return {
        "Duration": round(duration, 2),
        "Energy": round(float(rms), 4),
        "Zero Crossing Rate": round(float(zcr), 4),
        "MFCC Mean": round(float(mfcc_mean), 2)
    }