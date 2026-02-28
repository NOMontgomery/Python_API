import tkinter as tk
from tkinter import scrolledtext, messagebox
# import difflib
import json
import pandas as pd
from jsondiff import diff
import re
# from deepdiff import DeepDiff
# import unittest


def flatten_json(data, parent_key="", sep="."):
    items = {}
    if isinstance(data, dict):
        for k , v in data.items():
            new_key = f'{parent_key}{sep}{k}' if parent_key else k
            items.update(flatten_json(v, new_key, sep))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            new_key = f'{parent_key}[{i}]'
            items.update(flatten_json(v,new_key,sep))
    else:
        items[parent_key] = data

    return items


def compare_json():
    expected_json_string = expected_text.get("1.0", tk.END).strip()
    actual_json_string = actual_text.get("1.0", tk.END).strip()

    result_text.config(state=tk.NORMAL)
    result_text.delete("1.0", tk.END)
    try:

        expected_data = json.loads(expected_json_string)
        actual_data = json.loads(actual_json_string)
    except json.JSONDecodeError as e:
        result_text.insert(tk.END, f'Invalid JSON:\n{e}')

    flat_expected = flatten_json(expected_data)
    flat_actual = flatten_json(actual_data)


    all_keys = set(flat_expected.keys()).union(flat_actual.keys())


    results = []
    for key in sorted(all_keys):
        val_a = flat_expected.get(key)
        val_b = flat_actual.get(key)

        # match_staus = "Match" if val_a == val_b else "Mismatch"
        if val_a == val_b:
            match_staus= "Match"
        elif isinstance(val_a, bool) and isinstance(val_b, bool):
            match_staus = "Need Review"
        elif val_a is None or val_b is None:
            match_staus = "Missing Key"
        else:
            match_staus = "Mismatch"

        results.append((key, val_a, val_b, match_staus))
        result_text.tag_configure("Match", foreground="green")
        result_text.tag_configure("Need Review", foreground="orange")
        result_text.tag_configure("Mismatch", foreground="red")
        result_text.tag_configure("Missing key", foreground="red")

        header = f'{"key":40} | {"Expected":20} | {"Actual":20} | Status\n'
        result_text.insert(tk.END, header)
        result_text.insert(tk.END, "_" * 50 + "\n")

        for key, val_a, val_b, match_staus in results:
            line = f"{key:40} | {str(val_a):20} | {str(val_b):20} | {match_staus}\n"
            result_text.insert(tk.END, line, match_staus)
            result_text.config(state=tk.DISABLED)



    # df = pd.DataFrame(results)
    #
    # result_text.insert(tk.END, df.to_string())
    #
    #
    # except json.JSONDecodeError as e:
    #     messagebox.showerror("JSON Error", f"Invalid JSON input: {e}")
    # except Exception as e:
    #     messagebox.showerror("Error", f"An error occurred: {e}")
    # finally:
    #     result_text.config(state=tk.DISABLED)





#--- GUI Setup ---
root = tk.Tk()
root.title("Json Comparison Tool(Python/Tkinter)")
root.geometry("800x600")

# Frames for layout
frame_inputs = tk.Frame(root)
frame_inputs.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)

frame_results = tk.Frame(root)
frame_results.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)

# Input Labels
tk.Label(frame_inputs, text="Expected JSON:").pack(anchor=tk.W)
expected_text = scrolledtext.ScrolledText(frame_inputs, wrap=tk.WORD, height=15, width=40)
expected_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

# Actual JSON input
tk.Label(frame_inputs, text="Actual JSON:").pack(anchor=tk.W)
actual_text = scrolledtext.ScrolledText(frame_inputs, wrap=tk.WORD, height=15, width=40)
actual_text.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)

# Configure frames to expand correctly
frame_inputs.columnconfigure(0, weight=1)
frame_inputs.columnconfigure(1, weight=1)
frame_inputs.rowconfigure(1, weight=1)

# Compare Button
compare_button = tk.Button(root, text="Compare", command=compare_json)
compare_button.pack(pady=10)

# Results display
tk.Label(frame_results, text="Comparison Results:").pack(anchor=tk.W)
result_text = scrolledtext.ScrolledText(frame_results, wrap=tk.WORD, height=12, state=tk.DISABLED)
result_text.pack(fill=tk.BOTH, expand=True)

root.mainloop()
