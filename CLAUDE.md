# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an Art Deco motif generator project that creates decorative patterns in both 3D (Blender) and 2D (matplotlib) formats. The project uses Python with two main dependencies: `bpy` (Blender Python API) and `matplotlib`.

## Architecture

The codebase follows a class-based architecture where each Art Deco motif is implemented as a separate Python class:

- **motifs.py**: Generator script that creates the individual motif class files from a data structure
- **Individual motif classes**: Each class (ChevronPattern, SunburstMotif, FrozenFountain, FanPattern, SteppedForms) implements:
  - `__init__()`: Initialize with width, height, and segments parameters
  - `draw()`: Generate 3D geometry using Blender Python API (bpy)
  - `show()`: Create 2D visualization using matplotlib

All motif classes share the same interface but implement different geometric patterns characteristic of the Art Deco design movement.

## Development Commands

### Project Setup
```bash
# Install dependencies using uv
uv sync

# Run the main entry point
python main.py

# Generate motif classes (if needed)
python motifs.py
```

### Running Individual Motifs
Each motif can be imported and used individually:
```python
from chevronpattern import ChevronPattern
motif = ChevronPattern(width=10, height=10, segments=8)
motif.draw()  # Creates 3D in Blender
motif.show()  # Shows 2D in matplotlib
```

## Key Implementation Notes

- The project requires Blender to be available for 3D generation (uses `bpy` module)
- All motif classes currently have placeholder implementations (methods contain `pass`)
- The generator script `motifs.py` creates the class files programmatically from a data structure
- Each motif class includes detailed docstrings explaining the Art Deco design principles