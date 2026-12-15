#!/usr/bin/env python3

from __future__ import annotations
import scanpy as sc
from matplotlib.pyplot import rc_context
import numpy as np
import pandas as pd


# using data saved from sc-cxg-test.py
adata = sc.read_h5ad("brca-stromal-sc-processed.h5ad")
print("Data loaded from brca-stromal-sc-processed.h5ad")

genes = adata.var_names[:500]
print("3: genes selected, shape:", adata.shape, "nnz:", adata.X.nnz if hasattr(adata.X, "nnz") else "dense")
cell_types = adata.obs["cell_type"].cat.categories
rows = []
for ct in cell_types:
    mask = (adata.obs["cell_type"] == ct).to_numpy()
    rows.append(np.asarray(adata.X[mask].mean(axis=0)).ravel())  # row-slice CSR, avoid sparse @ sparse blowup
    print(f"4: aggregated {ct}")
pseudobulked_df = pd.DataFrame(rows, index=cell_types, columns=adata.var_names)[genes]
print("Pseudobulk shape:", pseudobulked_df.shape)
print(pseudobulked_df.head())
# save to file
pseudobulked_df.to_csv("pseudobulked_brca_stromal.csv")
print("Pseudobulked data saved to pseudobulked_brca_stromal.csv")

