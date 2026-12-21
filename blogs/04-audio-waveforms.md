# Visualizing Audio Waveforms Using Python and Matplotlib

After understanding the basic properties of my WAV recording, I wanted to see the audio instead of just looking at numerical values.

I had already learned that audio is stored as samples. But I wanted to understand how those samples change over time.

That is where audio waveform visualization came in.

## What Is an Audio Waveform?

An audio waveform is a visual representation of how an audio signal changes over time.

It generally shows:

- Time on the horizontal axis.
- Amplitude on the vertical axis.

Amplitude represents the strength of the audio signal.

When we speak, the microphone captures changes in sound pressure, which are represented digitally as changing sample values.

## Importing the Required Libraries

I used NumPy and Matplotlib for this experiment.

```python
# Numerical calculations ko lagi NumPy import garne
import numpy as np

# Audio waveform draw garna Matplotlib import garne
import matplotlib.pyplot as plt

# WAV file read garna scipy ko wavfile import garne
from scipy.io import wavfile
```

## Reading and Plotting Audio

I used the following code to visualise my recorded audio:

```python
# Audio file read garne
sample_rate, audio_data = wavfile.read(
    "recordings/my_first_recording.wav"
)

# Audio ko time calculate garne
time = np.arange(len(audio_data)) / sample_rate

# Waveform graph ko size set garne
plt.figure(figsize=(12, 4))

# Audio waveform plot garne
plt.plot(time, audio_data)

# Graph ko title ra axis labels set garne
plt.title("My First Audio Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

# Graph ma grid add garne
plt.grid(True)

# Graph display garne
plt.show()
```

## What Did I Observe?

After running the code, I could see my recorded audio as a waveform.

I noticed that the waveform was not a straight line. Its amplitude changed over time.

This helped me understand that different sounds create different patterns in the audio signal.

I also understood that quieter portions generally have smaller amplitude values, while louder sounds can produce larger amplitude values.

## Why Is Waveform Visualization Useful?

Waveform visualization is useful because it allows us to inspect audio signals visually.

It can help us identify:

- Quiet regions.
- Loud regions.
- Changes in signal amplitude.
- Possible silence before or after speech.

However, a waveform alone does not tell us exactly which words were spoken.

## What I Learned

This was one of the most interesting experiments so far because I could finally see my recorded voice represented as a graph.

It also helped me connect the numerical audio data with its visual representation.

My next step was to understand how we could measure the energy of an audio signal mathematically.

**From recording audio to visualising it, I was slowly building my understanding of digital audio processing.**