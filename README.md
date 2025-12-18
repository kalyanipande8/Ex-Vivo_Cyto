# Ex-Vivo Stimulation & Cytokine Profiling in Human Blood

## Project Overview
This project analyzes cytokine profiles from human blood samples subjected to ex-vivo stimulation. The study involves testing 7 different stimulation conditions and quantifying 150+ cytokines using the MSD (Meso Scale Discovery) platform.

## Key Findings
- Identified an 18% increase in inflammatory markers under specific stimulation conditions.
- Analyzed multiplex immunoassay data to characterize immune responses.

## Project Structure
- `data/`: Contains raw and processed data files.
- `notebooks/`: Jupyter notebooks for data analysis and visualization.
- `src/`: Python source code for data generation and processing functions.
- `results/`: Generated plots and statistical outputs.

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Generate mock data (if raw data is not present):
   ```bash
   python src/generate_mock_data.py
   ```
2. Run the analysis notebook in `notebooks/`.
