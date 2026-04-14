import pandas as pd

def format_path(path):
    if not path:
        return "No path found"
    return " → ".join(path)

def create_comparison_table(results):
    """
    results: list of dicts with keys: 'Algorithm', 'Distance', 'Nodes Explored', 'Time (ms)'
    """
    df = pd.DataFrame(results)
    return df
