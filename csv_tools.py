def column_stats(rows, column):
  values = [float(r[column]) for r in rows if r.get(collumn) not in (None, '')]
  if not values:
    return {"count": 0}
  return {
    "count": len(values),
    "sum": round(sum(values), 2),
    "mean': round(sum(values) / len(values), 2)
    "min": min(values),
    "max": max(values),

  }
  
