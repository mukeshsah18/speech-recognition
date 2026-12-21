# My First Audio Recording Using Python

After setting up my Python environment, I wanted to do something practical.

I did not want to jump directly into complicated speech recognition models. First, I wanted to understand how a computer captures audio.

So, I started with a simple task: recording my voice using Python.

## Understanding Audio Recording

When we speak into a microphone, sound is converted into an electrical signal. A computer records this signal as digital audio data.

Python provides libraries that make this process easier.

For my experiment, I used the `sounddevice` library.

## Checking Available Audio Devices

Before recording, I checked which audio devices were available on my MacBook Air.

My system displayed:

- MacBook Air Microphone
- MacBook Air Speakers

This confirmed that Python could detect my microphone and speakers.

## Recording My Voice

I used the following code to record audio:

```python
# Audio recording ko lagi sounddevice import garne
import sounddevice as sd

# Recording save garna SciPy import garne
from scipy.io import wavfile

# Recording ko sample rate set garne
sample_rate = 44100

# Recording ko duration set garne
duration = 5

# Microphone bata audio record garne
audio_data = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1
)

# Recording complete huna wait garne
sd.wait()

# Recording WAV file ma save garne
wavfile.write(
    "recordings/my_first_recording.wav",
    sample_rate,
    audio_data
)

# Recording complete bhayeko message display garne
print("Recording saved successfully!")
```

I recorded a five-second audio clip and saved it as a WAV file.

## What Happened?

My first recording was saved successfully.

The interesting part was that I was no longer just listening to my voice. I had captured it as digital data that Python could process.

This was an important first step because speech recognition systems need audio data before they can analyse speech.

## What I Learned

From this experiment, I learned:

- How to access a microphone using Python.
- How to record audio for a specified duration.
- Why sample rate is important.
- How to save recorded audio in WAV format.
- How Python libraries can interact with hardware devices.

My next goal was to understand what was actually inside the WAV file I had created.

**Recording audio was my first practical step towards understanding speech recognition.**