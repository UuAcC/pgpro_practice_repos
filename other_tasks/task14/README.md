## Отчет задание 14 (использование perf и flamegraph)

Задание выполнялось в дух параллельно запущенных терминалах, далее приведены логи:

### Профилирование всего сервера (всех бэкендов) от родительского PID

#### Терминал 1:

Запуск сервера, получение нужного PID и инициализация БД для тестов: 

```bash
<USERNAME>:~/Desktop$ pg-rel18-debug start
waiting for server to start.... done
server started
<USERNAME>:~/Desktop$ cat /proc/sys/kernel/perf_event_paranoid
4
<USERNAME>:~/Desktop$ sudo sysctl kernel.perf_event_paranoid=-1
[sudo: authenticate] Password:
kernel.perf_event_paranoid = -1
<USERNAME>:~/Desktop$ pg-rel18-debug status
pg_ctl: server is running (PID: 15100)
/home/maximlinux/postgres/install/rel_18_4/debug/bin/postgres "-D" "/home/maximlinux/postgres/data/rel_18_4/debug"
<USERNAME>:~/Desktop$ psql -U postgres
psql (18.6)
Type "help" for help.

postgres=# CREATE DATABASE perf_test;
CREATE DATABASE
postgres=# exit
<USERNAME>:~/Desktop$ pgbench -i -U postgres -d perf_test
dropping old tables...
NOTICE:  table "pgbench_accounts" does not exist, skipping
NOTICE:  table "pgbench_branches" does not exist, skipping
NOTICE:  table "pgbench_history" does not exist, skipping
NOTICE:  table "pgbench_tellers" does not exist, skipping
creating tables...
generating data (client-side)...
vacuuming...                                                                              
creating primary keys...
done in 0.22 s (drop tables 0.02 s, create tables 0.02 s, client-side generate 0.10 s, vacuum 0.04 s, primary keys 0.04 s).
```

#### Терминал 2:

Запуск perf на 30 секунд (команда непосредственно из задания):

```bash
<USERNAME>:~/Desktop$ sudo perf record -F 99 -p 15100 -g -- sleep 30
[ perf record: Woken up 1 times to write data ]
[ perf record: Captured and wrote 1,511 MB perf.data (6482 samples) ]
```

#### Терминал 1:

Сразу же после вызова команды perf во втором терминале, вызов pgbench на 25 секунд:

```bash
<USERNAME>:~/Desktop$ pgbench -c 10 -j 2 -T 25 -U postgres -d perf_test
pgbench (18.6)
starting vacuum...end.
transaction type: <builtin: TPC-B (sort of)>
scaling factor: 1
query mode: simple
number of clients: 10
number of threads: 2
maximum number of tries: 1
duration: 25 s
number of transactions actually processed: 38402
number of failed transactions: 0 (0.000%)
latency average = 6.508 ms
initial connection time = 14.579 ms
tps = 1536.538257 (without initial connection time)
```

#### Терминал 2:

Создание графика (все файлы в одной директории с отчетом):

```bash
<USERNAME>:~/Desktop$ sudo perf script > out.perf
[sudo: authenticate] Password:             
<USERNAME>:~/Desktop$ ~/postgres/FlameGraph/stackcollapse-perf.pl out.perf > out.folded
Filtering for events of type: cpu_core/cycles/P
<USERNAME>:~/Desktop$ ~/postgres/FlameGraph/flamegraph.pl out.folded > perf_flamegraph.svg
```

### Профилирование расширения 

#### Терминал 1:

Тестирование выполнялось в той же БД:

```bash
<USERNAME>:~/Desktop$ cat /proc/sys/kernel/perf_event_paranoid
4
<USERNAME>:~/Desktop$ sudo sysctl kernel.perf_event_paranoid=-1
[sudo: authenticate] Password:             
kernel.perf_event_paranoid = -1
<USERNAME>:~/Desktop$ pg-rel18-debug status
pg_ctl: server is running (PID: 3872)
<USERNAME>:~/Desktop$ psql -U postgres -d perf_test
psql (18.6)
Type "help" for help.

perf_test=# CREATE EXTENSION pg_array_utils;
CREATE EXTENSION
perf_test=# exit
```

#### Терминал 2:

Частота perf увеличена, т.к. некоторые функции выполняются за малое время:

```bash
<USERNAME>:~/Desktop$ sudo perf record -F 199 -p 3872 -g -- sleep 30
[ perf record: Woken up 64 times to write data ]
[ perf record: Captured and wrote 17,447 MB perf.data (50562 samples) ]
```

#### Терминал 1:

Пример для array_flatten, остальные функции протестированы с помощью аналогичных скриптов.

```bash
<USERNAME>:~/Desktop$ pgbench -c 10 -j 2 -T 25 -U postgres -d perf_test -f ~/Desktop/pgpro_practice_repos/pg_array_utils/pgbench_stuff/perf_tests/perf_array_flatten.sql
pgbench (18.6)
starting vacuum...end.
transaction type: /home/maximlinux/Desktop/pgpro_practice_repos/pg_array_utils/pgbench_stuff/perf_tests/perf_array_flatten.sql
scaling factor: 1
query mode: simple
number of clients: 10
number of threads: 2
maximum number of tries: 1
duration: 25 s
number of transactions actually processed: 416
number of failed transactions: 0 (0.000%)
latency average = 613.693 ms
initial connection time = 13.287 ms
tps = 16.294800 (without initial connection time)
```

#### Терминал 2:

Здесь происходит фильтрация folded вывода:

```bash
<USERNAME>:~/Desktop$ sudo perf script > out.perf
<USERNAME>:~/Desktop$ ~/postgres/FlameGraph/stackcollapse-perf.pl out.perf > out.folded
Filtering for events of type: cpu_core/cycles/P
<USERNAME>:~/Desktop$ grep 'array_flatten' out.folded > out.filtered.folded
<USERNAME>:~/Desktop$ ~/postgres/FlameGraph/flamegraph.pl out.filtered.folded > array_flatten_flamegraph.svg
```
