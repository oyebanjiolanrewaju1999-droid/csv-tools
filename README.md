# csv-tools

from csv_tools import column_stats

rows = [{"amount": "10"}, {'amount": "20"}]
print(column_stats(rows, "amount"))
