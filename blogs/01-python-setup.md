# Setting Up Python for My Speech Recognition Project

Starting a new project is exciting, but before writing actual code, I wanted to make sure my development environment was properly configured.

I am working on a Speech Recognition component for my major project. My first goal was to set up Python and the necessary tools so that I could experiment with audio processing.

## Choosing Python

I decided to use Python 3.13 for this project.

Python is widely used in AI, machine learning and audio processing. It also has many libraries that make working with audio data easier.

I first checked my Python installation:

```bash
# Python ko version check garne
python3.13 --version
```

This confirmed that Python 3.13 was installed.

## Creating a Project Environment

Instead of installing every package globally, I created a virtual environment inside my project.

```bash
# Project folder ma jane
cd "Major Project/speech-recognition"

# Virtual environment create garne
python3.13 -m venv .venv

# Virtual environment activate garne
source .venv/bin/activate
```

A virtual environment helps keep project dependencies separate from other Python projects.

## Installing the Required Libraries

I installed the libraries needed for my initial experiments:

```bash
# Audio recording ko lagi sounddevice install garne
pip install sounddevice

# Numerical calculations ko lagi NumPy install garne
pip install numpy

# Audio processing ko lagi SciPy install garne
pip install scipy

# Graph banauna Matplotlib install garne
pip install matplotlib

# Notebook environment ko lagi JupyterLab install garne
pip install jupyterlab ipykernel
```

I also configured the Python kernel so that I could use my project environment in Jupyter notebooks.

## Organising the Project

I organised my project into separate folders:

- `src/` – Python source code.
- `recordings/` – Audio recordings.
- `notebooks/` – Experiments and analysis.
- `tests/` – Future tests.

I also created a Git repository and pushed my initial project to GitHub.

## What I Learned

This setup taught me that a good development environment is an important part of software development.

I also learned why virtual environments are useful and how Python libraries can be installed and managed for a particular project.

This is just the beginning of my Speech Recognition learning journey. My next step is to record audio using Python and understand how audio data is stored.

**One lesson at a time. One experiment at a time.**