import re
from urllib.parse import urlparse

def extract_features(url):
    features = []
    features.append(len(url))                      # URL length
    features.append(1 if url.startswith("https") else 0)
    features.append(1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0)
    features.append(url.count('.'))                # dots
    features.append(url.count('-'))                # hyphen
    features.append(1 if '@' in url else 0)        # @ symbol
    suspicious = ['login', 'verify', 'bank', 'secure', 'account']
    features.append(sum(word in url.lower() for word in suspicious))
    return features
