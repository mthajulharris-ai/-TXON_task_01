# TXON Internship - Week 02
## Personal Expense Tracker with CSV/JSON Storage

A Python console application that helps users record daily expenses, organize spending by category, view summaries, and save records locally.

### Features

- Add expenses with amount, category, date, and short description.
- Automatically load saved records when the program starts.
- Automatically save new records in a local `expenses.json` file.
- View all recorded expenses.
- Calculate total spending and category-wise totals.
- Search/filter expenses by category.
- Export records to `expenses_export.csv`.
- Validate amounts and dates and handle invalid menu choices.

### Tech Stack

- Python 3
- Lists and dictionaries
- JSON file handling (`json`)
- CSV file handling (`csv`)
- Date validation (`datetime`)
- Decimal arithmetic (`decimal`)

### Project Structure

```text
TXON_Week02_Personal_Expense_Tracker/
│
├── main.py
├── README.md
├── .gitignore
├── expenses.json             # Created automatically after saving an expense
└── expenses_export.csv       # Created when CSV export is selected
```

### Requirements

- Python 3.8 or newer
- No third-party packages required

### How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows installations, use:

   ```bash
   py main.py
   ```

### How to Use

1. Select **1** to add an expense.
2. Enter the amount, category, date, and description.
3. Press Enter at the date prompt to use today's date.
4. Select **2** to view all expenses.
5. Select **3** to see total spending and category-wise breakdown.
6. Select **4** to search for a category.
7. Select **5** to export expenses to CSV.
8. Select **6** to exit.

Your records are stored in `expenses.json` in the same folder as `main.py`. The program loads this file automatically the next time it starts.

### Example

```text
--- SPENDING SUMMARY ---
Total expenses: 450.00
Number of records: 3

Category-wise breakdown:
Food                      250.00
Travel                    200.00
```

### Notes

- Use a positive amount.
- Enter dates in `YYYY-MM-DD` format.
- Keep `expenses.json` if you want to preserve your saved records.
- `expenses_export.csv` can be opened using spreadsheet applications such as Microsoft Excel.

### Internship

**Organization:** TXON  
**Week:** 02  
**Task:** Personal Expense Tracker with CSV/JSON Storage  
**Language:** Python
