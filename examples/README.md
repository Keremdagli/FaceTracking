# Face Tracking Examples

This directory contains simple examples demonstrating different tracking algorithms.

## Running Examples

Each example is self-contained and ready to run:

```bash
# Option 1: From the project root directory (recommended)
cd ..
python examples/kcf_example.py
python examples/csrt_example.py
python examples/mosse_example.py

# Option 2: Directly from the examples directory
cd examples
python kcf_example.py    # Recommended - balanced performance
python csrt_example.py   # Most accurate
python mosse_example.py  # Fastest
```

## Example Structure

All examples use the same simple pattern:

```python
from face_tracker import run_tracker

run_tracker(tracker_type='TRACKER_NAME', window_title='Window Title')
```

Press **'q'** to quit any example.

## Which Example to Use?

- **kcf_example.py** - Start here! Best balance of speed and accuracy
- **mosse_example.py** - Use for fast movements or low-end hardware
- **csrt_example.py** - Use when you need maximum accuracy
