# Understanding Audio Frames and Short-Time RMS Using Python

After learning about RMS, I wanted to go a little deeper.

Previously, I calculated RMS for an entire audio recording. But I realised that a five-second recording can contain silence, speech and different levels of sound.

Calculating only one RMS value for the whole recording does not show how the audio energy changes over time.

So, I started learning about audio frames and Short-Time RMS.

## What Are Audio Frames?

An audio recording contains many individual samples.

Instead of analysing all samples together, we can divide the recording into smaller sections called frames.

Each frame contains a fixed number of audio samples.

For my experiment, I selected a frame duration of 25 milliseconds.

My recording had a sample rate of 44,100 Hz.

I calculated the frame size using:

Frame Size = Sample Rate × Frame Duration

Therefore:

44,100 × 0.025 = 1,102.5 samples.

Since we need a whole number of samples, I used 1,102 samples per frame.

## Calculating the Number of Frames

My original recording contained 220,500 samples.

I calculated the number of complete frames:

```python
# Frame duration seconds ma set garne
frame_duration = 0.025

# Euta frame ma kati samples hunchha calculate garne
frame_size = int(sample_rate * frame_duration)

# Total samples calculate garne
total_samples = len(audio_data)

# Complete frames ko number calculate garne
num_frames = total_samples // frame_size

# Remaining samples calculate garne
remaining_samples = total_samples % frame_size

# Results display garne
print("Frame Size:", frame_size)
print("Total Frames:", num_frames)
print("Remaining Samples:", remaining_samples)
```

My results were:

- Frame size: 1,102 samples.
- Complete frames: 200.
- Remaining samples: 100.

This was an interesting discovery because I understood that dividing an audio recording into frames does not always result in an exact division.

## Calculating Short-Time RMS

Now I wanted to calculate RMS separately for each frame.

Instead of calculating one RMS value for the complete recording, I calculated 200 RMS values.

```python
# Sabai frames ko RMS values store garna empty list banaune
frame_rms_values = []

# Sabai complete frames ma loop chalaune
for i in range(num_frames):

    # Current frame ko starting position calculate garne
    start = i * frame_size

    # Current frame ko ending position calculate garne
    end = start + frame_size

    # Audio bata current frame extract garne
    frame = audio_data[start:end]

    # Frame lai float format ma convert garne
    frame_float = frame.astype(np.float64)

    # Current frame ko RMS calculate garne
    rms = np.sqrt(np.mean(frame_float ** 2))

    # RMS value list ma add garne
    frame_rms_values.append(rms)

# Total RMS values display garne
print("Total RMS Values:", len(frame_rms_values))

# First 5 RMS values display garne
print("First 5 RMS Values:", frame_rms_values[:5])
```

The output confirmed that I had calculated 200 RMS values.

## What Did I Observe?

When I inspected the first 20 RMS values, I noticed that the initial six frames had RMS values of zero.

After that, the RMS values started increasing.

I also checked the last ten RMS values and noticed that the audio energy generally decreased towards the end.

My maximum frame RMS was approximately 2657.07.

These observations helped me understand that audio energy changes from one frame to another.

## Visualising Short-Time RMS

I also plotted the RMS values against their corresponding time positions.

```python
# Sabai frames ko time positions calculate garne
frame_times = np.arange(num_frames) * frame_duration

# RMS values ko graph banaune
plt.figure(figsize=(12, 4))

# Time against RMS values plot garne
plt.plot(frame_times, frame_rms_values)

# Graph ko title ra axis labels set garne
plt.title("Short-Time RMS of Audio")
plt.xlabel("Time (seconds)")
plt.ylabel("RMS Energy")

# Graph display garne
plt.grid(True)
plt.show()
```

The graph helped me see how audio energy changed throughout the recording.

I could identify regions with very low energy and regions where the energy increased.

## What Is the Difference Between RMS and Short-Time RMS?

This was an important distinction for me.

**RMS:** Calculates one energy value for the selected audio signal.

**Short-Time RMS:** Divides the audio into smaller frames and calculates one RMS value for each frame.

This allows us to observe changes in audio energy over time.

## What I Learned

Through this experiment, I learned:

- What audio frames are.
- How to divide audio into smaller sections.
- How frame size depends on sample rate and frame duration.
- How Python loops can process audio frame by frame.
- How to calculate RMS for each frame.
- How to visualise Short-Time RMS using Matplotlib.

I also understood that Short-Time RMS can help identify possible speech and silence regions, although it is not a complete speech detection or recognition system by itself.

This lesson helped me connect several concepts I had learned earlier: audio samples, sample rate, waveform visualisation and RMS.

I am still at the beginning of my speech recognition journey, but every experiment is helping me understand the fundamentals better.

**Learning by doing is making the concepts much clearer than simply reading about them.**