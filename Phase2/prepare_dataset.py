"""Recreate the CSV from the official UCI HAR archive."""
from pathlib import Path
from io import BytesIO
from urllib.request import urlopen
import argparse
import zipfile
import pandas as pd

URL = 'https://archive.ics.uci.edu/static/public/240/human+activity+recognition+using+smartphones.zip'

def prepare(output='dataset.csv', archive=None):
    data = Path(archive).read_bytes() if archive else urlopen(URL, timeout=120).read()
    outer = zipfile.ZipFile(BytesIO(data))
    inner = zipfile.ZipFile(BytesIO(outer.read('UCI HAR Dataset.zip')))
    def read(name, **kw):
        return pd.read_csv(inner.open('UCI HAR Dataset/' + name), **kw)
    names = [f'f{i:03d}_{n}' for i, n in read('features.txt', sep=r'\s+', header=None).itertuples(index=False, name=None)]
    labels = dict(read('activity_labels.txt', sep=r'\s+', header=None).itertuples(index=False, name=None))
    parts = []
    for split in ('train', 'test'):
        x = read(f'{split}/X_{split}.txt', sep=r'\s+', header=None, names=names)
        x.insert(0, 'subject', read(f'{split}/subject_{split}.txt', header=None)[0])
        x.insert(0, 'split', split)
        x['activity'] = read(f'{split}/y_{split}.txt', header=None)[0].map(labels)
        parts.append(x)
    df = pd.concat(parts, ignore_index=True)
    df.to_csv(output, index=False, float_format='%.9g')
    print(f'Created {output}: {df.shape[0]} rows, 561 features.')
    return df

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='dataset.csv')
    parser.add_argument('--archive', help='Optional downloaded outer UCI ZIP')
    args = parser.parse_args()
    prepare(args.output, args.archive)
