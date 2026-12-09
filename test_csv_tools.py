from csv_tools import column_stats

def test_sum():
  rows = [{"amount": "10"}, {"amount": "20"}, {"amount": "30}]
  assert column_stats(rows, "amount")["sum"] == 60

def test_mean():
  rows = [{"amount": "10"}, {"amount": "20"}]
  assert column_stats(rows, "amount")["mean"] == 15

def test_ignores_empty():
  rows = [{"amount": "10"}, {"amount": ""}]
  assert column_stats(rows, "amount")["count"] == 1

def test_empty_rows():
  assert column_stats([], "amount")["count"] == 0
