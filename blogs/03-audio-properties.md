# Understanding Audio Properties and WAV Files with Python

After recording my first audio file, I became curious about something.

I had a WAV file containing my voice, but what exactly was stored inside it?

Was it just a recording, or was there numerical data that Python could analyse?

To find the answer, I started exploring audio properties using Python.

## Reading a WAV File

I used the `wavfile` module from SciPy to read my recording.

```python
# WAV file read garna scipy ko wavfile import garne
from scipy.io import wavfile

# Audio file read garne
sample_rate, audio_data = wavfile.read(
    "recordings/my_first_recording.wav"
)

# Sample rate display garne
print("Sample Rate:", sample_rate)

# Audio data display garne
print("Audio Data:", audio_data)

# Audio shape display garne
print("Audio Shape:", audio_data.shape)

# Data type display garne
print("Data Type:", audio_data.dtype)
```

## Understanding Sample Rate

My recording had a sample rate of 44,100 Hz.

But what does that mean?

It means the computer takes 44,100 audio samples every second.

In simple terms, a higher sample rate means more samples are captured per second.

## Understanding Audio Shape

My recorded audio had the following shape:

`(220500,)`

This means my audio contained 220,500 samples.

Since the recording duration was five seconds:

44,100 × 5 = 220,500 samples.

The shape also indicated that my recording was mono audio, meaning it had one audio channel.

## Understanding Data Type

The audio data was stored using the `int16` data type.

This means each audio sample was represented using a 16-bit signed integer.

I learned that audio is not simply stored as words or sentences. It is represented as numerical values that can be processed using Python.

## What I Learned

This experiment helped me understand three important audio properties:

1. Sample rate – how many samples are captured per second.
2. Number of samples – how much digital audio data is available.
3. Data type – how individual audio samples are represented.

I also learned how to calculate recording duration from the number of samples and sample rate:

Duration = Number of Samples / Sample Rate

Understanding these properties made it easier for me to move towards actual audio analysis.

**Now I wanted to see what my recorded voice looked like as a graph.**