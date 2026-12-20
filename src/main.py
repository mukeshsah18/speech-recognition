# WAV audio file read garna scipy ko wavfile import garne 
from scipy.io import wavfile

#RMS calculate garna numpy import garne 
import numpy as np

def main():
    # Audio file read garne
    sample_rate, audio_data = wavfile.read(
        "recordings/my_first_recording.wav"
    )
    
    # Audio samples lai float format ma convert garne
    audio_data = audio_data.astype(np.float64)
    
    #RMS calculate garne
    rms = np.sqrt(np.mean(audio_data ** 2))
    
    # Result display garne
    print("Sample Rate:", sample_rate)
    print("RMS Value:", rms)
    
# File directly run garda main function execute garne
if __name__ == "__main__":
    main()