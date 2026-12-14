#!/usr/bin/env python3

import scanpy as sc
# Reading cellxgene h5ad file - BRCA stromal

print("1: Reading the h5ad file")
adata = sc.read_h5ad("brca-stromal-sc.h5ad")
print("2: reading complete")

# store read data in file
adata.write_h5ad("brca-stromal-sc-processed.h5ad")
print("4: Data written to brca-stromal-sc-processed.h5ad")

print("3: Printing cell type value counts")
print(adata.obs["cell_type"].value_counts())

