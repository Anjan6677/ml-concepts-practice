baseline_mean = 50.0
recent = [52, 55, 70, 72, 68]
recent_mean = sum(recent) / len(recent)
drift = abs(recent_mean - baseline_mean) / baseline_mean
print("recent mean:", round(recent_mean, 1), "drift:", round(drift, 2))
print("ALERT: drift detected" if drift > 0.1 else "ok")
