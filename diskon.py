def hitung_diskon(total):
  if total >= 50000:
    return int(total * 10 / 100)
  elif total >= 30000:
    return int(total * 5 / 100)
  else:
    return 0

def total_bayar(total, diskon):
    return total - diskon
