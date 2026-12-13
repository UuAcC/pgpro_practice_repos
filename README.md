## PGPRO Practice repos

##### This repository contains the PostgreSQL extension **pg_array_utils** developed during the practice and other files which have been / are being / will be used to solve the PGPRO Practice tasks.

Current repository contents:

- [pg_array_utils](pg_array_utils/) - the extension folder:
    - [sql/](pg_array_utils/sql/)      - regression tests;
    - [expected/](pg_array_utils/expected/) - expected results for regression tests;
    - [t/](pg_array_utils/t/) - TAP-tests (`001_parallel.pl`, `002_big_data.pl`);
    - [src/](pg_array_utils/src/)      - source C code (one `.c`/`.h` per function plus
      `pgau_support_funcs.c` with common helpers);
    - [pgbench_stuff/](pg_array_utils/pgbench_stuff/) - python & SQL scripts used to
      pgbench extension functions:
        - [baseline/](pg_array_utils/pgbench_stuff/baseline/)  - baseline SQL scripts
          (`bsln_*.sql`) for each extension function;
        - [perf_tests/](pg_array_utils/pgbench_stuff/perf_tests/) - performance test SQL
          scripts (`perf_*.sql`);
        - [debug/](pg_array_utils/pgbench_stuff/debug/) - benchmark results produced
          during debugging (CSV results, latency & TPS plots), split into
          `csv_results_master/`, `csv_results_rel_18_4/`, `lat_plots/`, `tps_plots/`;
        - [release/](pg_array_utils/pgbench_stuff/release/) - final release benchmark
          results (same CSV & plot layout as `debug/`);
        - [pgau_build_all_plots.py](pg_array_utils/pgbench_stuff/pgau_build_all_plots.py),
          [pgau_build_lat_plot.py](pg_array_utils/pgbench_stuff/pgau_build_lat_plot.py),
          [pgau_build_tps_plot.py](pg_array_utils/pgbench_stuff/pgau_build_tps_plot.py) -
          plotting helpers;
        - [pgbench_pg_array_utils.py](pg_array_utils/pgbench_stuff/pgbench_pg_array_utils.py) -
          wrapper used to drive pgbench runs;
    - [pg_array_utils--1.0.sql](pg_array_utils/pg_array_utils--1.0.sql)
    - [pg_array_utils.control](pg_array_utils/pg_array_utils.control)
    - [Makefile](pg_array_utils/Makefile)
    - [README.md](pg_array_utils/README.md)
    - [design_doc.md](pg_array_utils/design_doc.md) - design document which describes
      extension functions;

- [other_tasks/](other_tasks/) - folder with files for tasks completed before / during
  the development of the extension:
    - [task1/](other_tasks/task1/) - `logs.txt`;
    - [task3/](other_tasks/task3/) - `extension_files/` (a minimal sample extension:
      `Makefile`, `basic_extension--1.0.sql`, `basic_extension.c`,
      `basic_extension.control`) and `logs.txt`;
    - [task4/](other_tasks/task4/) - `REPORT.txt`;
    - [task5/](other_tasks/task5/) - `REPORT.txt`, `logs.txt`, benchmark result CSVs
      (`results_master_*.csv`, `results_rel_18_4_*.csv`) and plots
      (`tps_plot_*.png`, `lat_plot_*.png`);
    - [task10/](other_tasks/task10/) - `review__pg_array_agg.md`;
    - [task14/](other_tasks/task14/) - profiling artifacts
      (`out.folded`, `out.perf`, `perf_flamegraph.svg`) and `README.md`;
    - [tasks12+13/](other_tasks/tasks12+13/) - `build_logs_task12.md` and
      `review__patch_7692.txt`;
    - [python_benchmark_scripts/](other_tasks/python_benchmark_scripts/) - python
      scripts used for the task5 benchmarking:
        - `multirun_mgbench.py`,
        - `two_files_lat_graphic_pgbench.py`,
        - `two_files_tps_graphic_pgbench.py`.
