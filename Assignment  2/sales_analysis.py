import numpy as np
def read_valid_sales(path):
    valid_sales = []

    try:
        with open(path , "r" , encoding='utf-8')as file:
            for line in file:
                try:
                    value =float(line.strip())
                    if value > 0:
                        valid_sales.append(value)
                    else:
                        print(f"Invalid value skipped: {line.strip()}")
                except ValueError:
                    print(f"Invalid line skipped: {line.strip()}")
    except FileNotFoundError:
        print(f"File not found: {path}")
        return np.array([], dtype=float)
    return np.array(valid_sales, dtype=float)
def calculate_statistics(values):
     Statistics = {}
     if len(values) == 0 :
            return {
            "count": 0,
            "total": 0.0,
            "mean": None,
            "minimum": None,
            "maximum": None
        }
     else:
        Statistics["count"] = len(values)
        Statistics["total"] = np.sum(values)
        Statistics["mean"] = np.mean(values)
        Statistics["minimum"] = np.min(values)
        Statistics["maximum"] = np.max(values)
     return Statistics
def save_report(path, statistics):
    try:
        with open(path,"w",encoding="utf-8") as file :
            for key , value in statistics.items():
                file.write(f"{key}:{value}\n" )
    except OSError:
        print("Error saving report")
        return False
    return True
        






    