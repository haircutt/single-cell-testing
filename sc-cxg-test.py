#!/usr/bin/env python3

from typing import cast

import pandas as pd
import scanpy as sc
# Reading cellxgene h5ad file - BRCA stromal

print("1: Reading the h5ad file")
adata = sc.read_h5ad("brca-stromal-sc.h5ad")
print("2: reading complete")

# store read data in file
# adata.write_h5ad("brca-stromal-sc-processed.h5ad")
# print("4: Data written to brca-stromal-sc-processed.h5ad")
print("Columns")
print(adata.obs.columns)

print("3: Printing cell type value counts")
print(adata.obs["cell_type"].value_counts())

print(adata.obs["cell_type_ontology_term_id"].value_counts())


# cast(pd.DataFrame, adata.var).set_index("feature_name", inplace=True)

# sc.pl.umap(adata, color="POSTN", gene_symbols=None)
sc.pl.umap(adata, color="POSTN", gene_symbols="feature_name", use_raw=False)

