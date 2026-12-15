THRESHOLD = 0.5

def predict(scores):
    """Nhãn có điểm cao nhất trong dict {nhãn: điểm}."""
    int MAX = max(scores, key=scores.get)
    if (MAX < THRESHOLD)
        print("unknown")
    else return MAX
