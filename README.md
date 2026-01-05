# Formula 1 Race & Championship Simulator

An interactive Formula 1 race simulation and analytics dashboard built with Python and Streamlit.  
This project simulates full race weekends, driver and constructor championships, pit strategies, tire effects, and lap-time performance across an entire Formula 1 season.

The simulator combines data analysis, probabilistic modeling, and visualization to provide an explorable F1 season through a web-based interface.

---

## Features

### Race Simulation
- Lap-by-lap race simulation based on:
  - Driver ratings
  - Circuit characteristics
  - Baseline lap times
  - Tire compounds and degradation
  - Pit stop strategies
- Calculates:
  - Total race time
  - Fastest lap and tire used
  - Pit stop counts
- Outputs a full race classification per round

### Championship Tracking
- Implements the official Formula 1 points system
- Tracks:
  - Driver championship standings
  - Constructor championship standings
  - Podium counts (1st, 2nd, 3rd)
- Computes cumulative points progression across all rounds

### Interactive Streamlit Dashboard
- App-style navigation with multiple pages:
  - Race Results
  - Drivers Championship
  - Constructors Championship
- Interactive tables for standings and results
- Metrics for fastest laps and performance highlights
- Designed for clarity and exploration rather than static output

### Data Visualization
- Championship progression plots (round-by-round points)
- Lap time and performance analysis using Matplotlib
- Clean, readable charts suitable for analysis
