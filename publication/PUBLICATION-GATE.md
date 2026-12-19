# Publication gate / Porte de publication

1. Review the gallery work originally proposed in #6 as part of #8 against main. Verify CI on the current commit and obtain independent review.
2. Owner confirms rights and license for every redistributed file. Suggested code MIT or Apache-2.0; documentation CC BY 4.0, but no grant made here. cosmic-repo retains its existing MIT license. SIGMA and SIGMA-FRACTAL have separate MIT grants for their original code; those grants do not extend to this mixed gallery. ROOT remains private.
3. Merge the approved preview into main. The administrator can then submit [the deployment workflow template](publish-site.workflow.yml) for a separate release review before installing it at `.github/workflows/publish-site.yml`. Once approved, enable Settings > Pages > GitHub Actions, run Publish research site on main, and verify the resulting URL and HTTP response.
4. Zenodo metadata is a draft only. Select license and exact release, verify authorship; no invented DOI or affiliation.
5. Private NXU4/NATIVE14 code and benchmarks excluded. Educational browser models do not implement the private engines.
6. Visibility snapshot is not traffic analytics. Update using repository metadata; views/clones require authorized access.
