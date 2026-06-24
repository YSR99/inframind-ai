import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)

from backend.retrieval.similarity import cosine_similarity
import numpy as np
a = np.array([1, 2, 3])
b = np.array([1, 2, 3])
print(cosine_similarity(a, b))