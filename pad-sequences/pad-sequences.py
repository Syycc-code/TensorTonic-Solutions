import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    # Your code here
    if not seqs:
        return np.array([],dtype=int).reshape(0,0)
    if max_len is None:
        max_len=max(len(s) for s in seqs)
    res=[]
    for s in seqs:
        if len(s)>max_len:
            res.append(s[:max_len])
        else:
            res.append(s+[pad_value]*(max_len-len(s)))
    return res
    pass