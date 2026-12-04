# Test Cases

| No. | Test | Input / Action | Expected result |
|---:|---|---|---|
| 1 | Add a valid expense | Enter a valid date, category, description and amount | Expense is saved in `expenses.csv` |
| 2 | Default date | Press Enter at the date prompt | Today's date is used |
| 3 | Invalid date | Enter `04-10-2026` | Program asks for a date in YYYY-MM-DD format |
| 4 | Invalid amount | Enter `abc` | Program asks for a numeric amount |
| 5 | Negative amount | Enter `-50` | Program rejects the amount |
| 6 | View expenses | Select option 2 | All saved expense records are displayed |
| 7 | Filter by category | Select category filter and enter `Food` | Only Food expenses are displayed |
| 8 | Filter by month | Select month filter and enter `2026-10` | Only October 2026 expenses are displayed |
| 9 | Summary | Select option 4 | Category totals, grand total and biggest expense are displayed |
| 10 | Persistence | Add an expense, quit and run the program again | The new expense is still present |
| 11 | Missing CSV file | Rename or remove `expenses.csv`, then run the program | A new CSV file is created with the four headings |
| 12 | Invalid menu option | Enter `9` | Program displays a valid-choice message |
