# Generador de horario
 Small script to generate a table for following medicine stock for a patient.

## How to Run

1. Make sure you have Python installed on your system
2. Install required dependencies:
   ```bash
   pip install reportlab
   ```
3. Prepare your medication data in a CSV file named `medicamentos_dosis.csv` with the following columns:
   - medicamento: Name of the medicine
   - dosis: Dosage amount
   - frecuencia_dias: Frequency (either "diariamente" for daily or days like "L,M,X,J,V")
   - hora_toma: Time to take the medicine
   - info_adicional: Additional information (optional)

4. Run the script:
   ```bash
   uv run generador_horario.py
   ```

The script will generate a PDF table showing the medication schedule with:
- Dates and weekdays in Spanish
- Medicine names and dosages
- Remaining stock tracking columns
- Weekend days highlighted in light red
- Crossed out cells for days when medicine is not needed