import pandas as pd
import csv

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
    except Exception:
        df = None

    def try_sniff_and_read(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            sample = "".join([next(f) for _ in range(10)]) if not f.closed else ""
        try:
            dialect = csv.Sniffer().sniff(sample)
            sep = dialect.delimiter
            return pd.read_csv(path, sep=sep)
        except Exception:
            return None

    if df is None or df.shape[1] == 1:
        try:
            df_comment = pd.read_csv(file_path, comment="#")
            if df_comment.shape[1] > 1:
                return df_comment
        except Exception:
            pass

        df_sniff = try_sniff_and_read(file_path)
        if df_sniff is not None and df_sniff.shape[1] > 1:
            return df_sniff

        for sep in [",", ";", "\t", "|"]:
            try:
                df_try = pd.read_csv(file_path, sep=sep)
                if df_try.shape[1] > 1:
                    return df_try
            except Exception:
                continue

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            preview = "".join([next(f) for _ in range(10)])
        raise ValueError(f"Could not parse CSV into multiple columns. Preview:\n{preview}")

    return df
