import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment

# ------------ FILES ------------
INPUT_FILE = "50_fight_backtest_results.xlsx"
OUTPUT_FILE = "50_fight_backtest_clean.xlsx"

# ------------ LOAD DATA ------------
df = pd.read_excel(INPUT_FILE)

# ------------ SAVE TEMP FILE ------------
df.to_excel(OUTPUT_FILE, index=False)

# ------------ OPEN WITH OPENPYXL ------------
wb = load_workbook(OUTPUT_FILE)
ws = wb.active

# ------------ STYLES ------------
green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
total_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")

header_font = Font(bold=True, color="FFFFFF")
bold_font = Font(bold=True)
center_align = Alignment(horizontal="center", vertical="center", wrap_text=True)

# ------------ FORMAT HEADER ------------
for cell in ws[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = center_align

# ------------ FORMAT EACH ROW ------------
correct_col_index = list(df.columns).index("Correct") + 1

for row in ws.iter_rows(min_row=2, max_row=2 + len(df) - 1):
    correct_value = row[correct_col_index - 1].value

    if correct_value is True:
        fill = green_fill
    elif correct_value is False:
        fill = red_fill
    else:
        fill = None

    for cell in row:
        if fill:
            cell.fill = fill
        cell.alignment = center_align

# ------------ AUTO-FIT COLUMN WIDTHS ------------
for col in ws.columns:
    max_length = 0
    col_letter = col[0].column_letter

    for cell in col:
        try:
            value = str(cell.value)
            max_length = max(max_length, len(value))
        except:
            pass

    ws.column_dimensions[col_letter].width = max_length + 5

# =========================
# ✅ ✅ ADD TOTAL SUMMARY AT BOTTOM ✅ ✅
# =========================

last_data_row = ws.max_row + 2  # Leave one blank row

total_correct = int(df["Correct"].sum())
total_wrong = int(len(df) - total_correct)
accuracy = round((total_correct / len(df)) * 100, 2)

ws[f"B{last_data_row}"] = "SUMMARY"
ws[f"B{last_data_row}"].font = Font(bold=True)

ws[f"B{last_data_row + 1}"] = "Total Correct:"
ws[f"C{last_data_row + 1}"] = total_correct

ws[f"B{last_data_row + 2}"] = "Total Wrong:"
ws[f"C{last_data_row + 2}"] = total_wrong

ws[f"B{last_data_row + 3}"] = "Accuracy %:"
ws[f"C{last_data_row + 3}"] = f"{accuracy}%"

# Style summary
for row in ws.iter_rows(min_row=last_data_row, max_row=last_data_row + 3, min_col=2, max_col=3):
    for cell in row:
        cell.fill = total_fill
        cell.font = bold_font
        cell.alignment = center_align

# ------------ SAVE FORMATTED FILE ------------
wb.save(OUTPUT_FILE)

print("🎨 Excel formatting + totals complete!")
print(f"📁 Final file saved as: {OUTPUT_FILE}")
print(f"✅ Total Correct: {total_correct}")
print(f"❌ Total Wrong: {total_wrong}")
print(f"📊 Accuracy: {accuracy}%")
