### Отчет задание 14 (использование perf и flamegraph)

Задание выполнялось в дух параллельно запущенных терминалах, проводилось профилирование всего сервера (всех бэкендов) от родительского PID. Далее приведены логи:

#### Терминал 1:

Запуск 

```bash
maximlinux@maximlinux-aspirea51557g:~/Desktop$ pg-rel18-debug start
waiting for server to start.... done
server started
maximlinux@maximlinux-aspirea51557g:~/Desktop$ cat /proc/sys/kernel/perf_event_paranoid
4
maximlinux@maximlinux-aspirea51557g:~/Desktop$ sudo sysctl kernel.perf_event_paranoid=-1
[sudo: authenticate] Password:
kernel.perf_event_paranoid = -1
maximlinux@maximlinux-aspirea51557g:~/Desktop$ pg-rel18-debug status
pg_ctl: server is running (PID: 15100)
/home/maximlinux/postgres/install/rel_18_4/debug/bin/postgres "-D" "/home/maximlinux/postgres/data/rel_18_4/debug"
maximlinux@maximlinux-aspirea51557g:~/Desktop$ /home/maximlinux/postgres/install/rel_18_4/debug/bin/psql -U postgres
psql (18.6)
Type "help" for help.

postgres=# CREATE DATABASE perf_test;
CREATE DATABASE
postgres=# exit
maximlinux@maximlinux-aspirea51557g:~/Desktop$ /home/maximlinux/postgres/install/rel_18_4/debug/bin/pgbench -i -U postgres -d perf_test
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
maximlinux@maximlinux-aspirea51557g:~/Desktop$ sudo perf record -F 99 -p 15100 -g -- sleep 30
[ perf record: Woken up 1 times to write data ]
[ perf record: Captured and wrote 1,511 MB perf.data (6482 samples) ]
```

#### Терминал 1:

Сразу же после вызова команды perf во втором терминале, вызов pgbench на 25 секунд:

```bash
maximlinux@maximlinux-aspirea51557g:~/Desktop$ /home/maximlinux/postgres/install/rel_18_4/debug/bin/pgbench -c 10 -j 2 -T 25 -U postgres -d perf_test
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
maximlinux@maximlinux-aspirea51557g:~/Desktop$ sudo perf script > out.perf
[sudo: authenticate] Password:             
maximlinux@maximlinux-aspirea51557g:~/Desktop$ ~/postgres/FlameGraph/stackcollapse-perf.pl out.perf > out.folded
Filtering for events of type: cpu_core/cycles/P
maximlinux@maximlinux-aspirea51557g:~/Desktop$ ~/postgres/FlameGraph/flamegraph.pl out.folded > perf_flamegraph.svg
```
