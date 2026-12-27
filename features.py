import numpy as np

def add_features(X):
    X = X.copy()
    calls = X['Frequency of use'].replace(0, np.nan)
    months = X['Subscription  Length'].replace(0, np.nan)
    X['Seconds per Call'] = (X['Seconds of Use'] / calls).fillna(0)
    X['Calls per Month'] = (X['Frequency of use'] / months).fillna(0)
    X['SMS per Month'] = (X['Frequency of SMS'] / months).fillna(0)
    X['Failure Rate'] = (X['Call  Failure'] / calls).fillna(0)
    return X
