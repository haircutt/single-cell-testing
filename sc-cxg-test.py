#!/usr/bin/env python3

import scanpy as sc
# Reading cellxgene h5ad file - BRCA stromal dataset

print("1: Reading the h5ad file")
adata = sc.read_h5ad("sc-cxg-test.h5ad")
print("2: reading complete")
# print(adata)
print("3: Printing cell type value counts")
print(adata.obs["cell_type"].value_counts())
sc.pl.umap(adata, color="cell_type") # UMAP plot coloured by cell type
sc.pl.umap(adata, color="ENSG00000010610", gene_symbols=None)  # coloured CD4 by Ensembl ID