# What Grows Where · GBIF sources

GBIF.org (28 October 2026). GBIF occurrence density maps, accessed through the Maps API. The 88 genus grids use counts from multiple publishers. The author’s licence covers original analytical work only.

CC BY 4.0 covers Tristan Hotham’s original contributions where he holds the rights. Source material keeps its own terms. Original code is under MIT. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Suggested source citation

GBIF.org (28 October 2026). GBIF occurrence density maps. [GBIF Maps API](https://techdocs.gbif.org/en/openapi/v2/maps). Genus keys and archived grid paths appear in GBIF-KEYS.csv. Cite the study DOI below for the transformation and the archived snapshot.

## How the maps were made

The inputs named in code/03_gbif.py are gbif_trees.json.gz and gbif_baseline.json.gz. The decoder reads EPSG:4326 vector tiles at zoom 2 with squareSize 8. The fine bins are 45/512 degrees. The world grid groups four bins on each axis. The baseline names in the code are Tracheophyta, Pinopsida and Magnoliopsida. Cedrus and Washingtonia matched the broader plant group and were excluded. All 88 retained keys have a corresponding per-genus JSON file. Counts sum to the totals in genera.csv.

The decoder documents tile geometry. The original fetching script, exact request URLs, baseline keys and contributing dataset list are unavailable in the deposit. The species links identify the keys in the study. They resolve to current records and may change over time.

## Scope

The GBIF summaries include data/gbif/, world_cells.csv and genera.csv. The separate Forestry Commission, Ordnance Survey, ONS, GeoNames and Natural Earth terms in LICENSE continue to apply.

## Attribution limits

GBIF.org provides access to datasets published by many institutions under CC0, CC BY or CC BY-NC. This study distributes summaries. No individual occurrence records are included. The author grants no separate licence over publishers’ records.

The files contain no GBIF occurrence download DOI or complete list of contributing publishers. Taxon keys identify taxa, not datasets. [GBIF citation guidance](https://www.gbif.org/citation-guidelines) recommends a derived dataset citation for search API data. Registration requires the underlying dataset identifiers. On a refresh, retain dataset citations and create a citable source snapshot where applicable. A later download cannot certify the historical inputs.

## Study

Tristan Hotham (2026). What Grows Where. [Study record](https://doi.org/10.5281/zenodo.23739844). [Interactive version](https://maps.tristanhotham.com/tree-map/). Source review dated 16 December 2026.
