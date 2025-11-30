import sys
import traceback

try:
    import matplotlib
    print("Matplotlib imported")
    import matplotlib.pyplot as plt
    print("Pyplot imported")
except Exception:
    with open("import_error.txt", "w") as f:
        traceback.print_exc(file=f)
    print("Failed")
