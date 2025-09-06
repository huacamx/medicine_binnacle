
# GEMINI.md - Project: medicine-binnacle

## Project Overview

This project consists of a Python script (`generador_horario.py`) designed to create a printable PDF medication schedule. It reads medication data from a CSV file (`medicamentos_dosis.csv`) and generates a formatted, single-page PDF that serves as a daily tracking sheet.

The project is managed using `uv` for dependency and environment management, and it utilizes the `reportlab` library to generate the PDF documents.

The generated table is designed for manual tracking. Days on which a medication is not scheduled are marked with "X X X". The number of days included in the schedule is automatically adjusted based on the selected page orientation to ensure it fits on a single page.

## Building and Running

This project uses `uv` to manage its virtual environment and dependencies.

### 1. Setup

To set up the environment and install the necessary dependencies, run the following commands:

```bash
# Create the virtual environment
uv venv

# Install dependencies from pyproject.toml
uv pip install reportlab
```

### 2. Running the Script

To generate the PDF schedule, run the main script from the project root:

```bash
# The script uses the python from the virtual environment
.venv/bin/python generador_horario.py
```

The generated PDF will be saved in the `output_files/` directory with a name like `registro_medicamentos_YYYY-MM-DD_orientation.pdf`.

### 3. Configuration

The script can be configured by editing the `if __name__ == '__main__':` block in `generador_horario.py`:

-   **`PAGE_ORIENTATION`**: Change this variable to control the PDF's page orientation. 
    -   `'portrait'`: Vertical orientation (fits more days).
    -   `'landscape'`: Horizontal orientation (default, fits fewer days but has more width).
-   **`CSV_FILE`**: Defines the path to the input data file. The default is `medicamentos_dosis.csv`.

## Development Conventions

-   **Dependency Management**: Project dependencies are managed with `uv` and defined in the `pyproject.toml` file.
-   **Code Structure**: The main logic is contained in `generador_horario.py`. The script is structured with a primary `generar_pdf` function and a `build_medication_table` helper function.
-   **Input Data**: All medication information is sourced from a CSV file, allowing for easy updates without code changes.
-   **Configuration**: Key operational parameters like page orientation are set in a dedicated configuration section at the bottom of the script for easy access.
