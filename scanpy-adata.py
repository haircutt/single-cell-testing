#!/usr/bin/env python3

from __future__ import annotations
import scanpy as sc
from matplotlib.pyplot import rc_context


# using data saved from sc-cxg-test.py
adata = sc.read_h5ad("brca-stromal-sc-processed.h5ad")
print("Data loaded from brca-stromal-sc-processed.h5ad")
print("Cell type value counts:")
print(adata.obs["cell_type"].value_counts())

sc.pl.umap(adata, color="cell_type") # UMAP plot coloured by cell type
sc.pl.umap(adata, color="ENSG00000010610", gene_symbols=None)  # coloured CD4 by Ensembl ID

