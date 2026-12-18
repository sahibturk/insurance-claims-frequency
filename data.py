import hashlib
from pathlib import Path
from urllib.request import urlopen
import pandas as pd


def source():
    path = Path('input.csv')
    data = path.read_bytes() if path.exists() else urlopen(
        'https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/MASS/Insurance.csv',
        timeout=30).read()
    if hashlib.sha256(data).hexdigest() != 'e6fa7e05b82a3e521d57b0df4caab2157f43b8516590b520d5cfc2265329d602':
        raise ValueError('Source snapshot changed. Review the schema before refreshing.')
    path.write_bytes(data)
    return pd.read_csv(path)
