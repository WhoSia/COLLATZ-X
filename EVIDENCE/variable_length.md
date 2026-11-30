# E36/E37 computation receipt

Executed both Python scripts through depth 18; independent direct inverse-tree verification through depth 7. Every direct count agreed with its symbolic counterpart. At depth 7 the direct check visits all 279936 starts in [6^7,2*6^7), testing coefficient survivors. The depth-18 modulus is a compressed count of residue classes, not a brute force traversal of 101559956668416 integers.

Reproduce:
```text
python PYTHON/cross_count.py --depth 18 --direct 7
python PYTHON/variable_length.py --depth 18 --direct 7
```

Local SHA-256:
- cross_count.py: 8ed9df9d546b09e2c54517fa5bd324b860fba5cf7521ad7e104ec65eb8b1b4f7
- variable_length.py: 7557d322623d6e69987ffdb7574a57f6a1040dd4c1bf4e6150e242f1f28a60c9
- cross_count.csv: f82e7ba071e382aa38fbd713964471d2b8bef874a1b42ade68e062c4fc1d7112
- variable_length.csv: 0fa2f2456a17580bebec1920fca2e1c3b670757750795df1282a05d55ec7bda1

Python execution only. Rust and Lean compilers unavailable in this environment. No proof of Collatz or infinite exhaustion.
