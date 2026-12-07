# Complete verification results

The [full output](full-499-output.txt) records **499/499 certificates** passing with zero residual, covering **438 formats and 17,033,363,120 scalar equations**.

The run independently checked the 840-product formula using Python Fraction and reproduced the 517-entry catalog improvement through constructive closure. It completed with exit code **0** in **151.442 seconds** with two workers. Timing depends on the host.

```bash
python3 reproduce_world_records.py --all --jobs 2
```

The [run data](full-499-run.json) records source and input hashes, command, elapsed time, UTC completion time and output hash. The [manifest](../all_438_certified_manifest.json) binds each result to its coefficient file.

[Instructions](../docs/VERIFY.md) · [Identity](../docs/PROOF.md) · [All formats](../docs/RESULTS.md)
