### Логи сборки сервера с патчем

Представлены в формате `.md`, а не `.txt` для большей читаемости.

```bash
maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ patch -p1 < v2-0001-Use-two-fractional-digits-for-row-filters.patch 
patching file contrib/postgres_fdw/expected/postgres_fdw.out
patching file doc/src/sgml/bloom.sgml
patching file doc/src/sgml/perform.sgml
patching file doc/src/sgml/planstats.sgml
patching file doc/src/sgml/rules.sgml
patching file src/backend/commands/explain.c
patching file src/test/regress/expected/explain.out
patching file src/test/regress/expected/gin.out
patching file src/test/regress/expected/memoize.out
patching file src/test/regress/expected/merge.out
patching file src/test/regress/expected/partition_prune.out
patching file src/test/regress/expected/select_parallel.out
patching file src/test/regress/sql/explain.sql
patching file src/test/regress/sql/partition_prune.sql
maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ ./configure   --enable-tap-tests   --with-openssl   --with-zstd   --with-zlib   --with-lz4   --with-llvm   --with-python   --with-libxml   CFLAGS="-O2 -g -fno-omit-frame-pointer"   CPPFLAGS="-DNDEBUG"   --prefix=$HOME/postgres/install/master_with_patch
# ...
# Вывод пропущен (успешен)
# ...
maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ make USE_PGXS=1 -j$(nproc)
# ...
# Вывод пропущен (успешен)
# ...
maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ make USE_PGXS=1 install
# ...
# Вывод пропущен (успешен)
# ...
maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ $HOME/postgres/install/master_with_patch/bin/initdb -D ~/postgres/data/master_with_patch
The files belonging to this database system will be owned by user "maximlinux".
This user must also own the server process.

The database cluster will be initialized with locale "ru_RU.UTF-8".
The default database encoding has accordingly been set to "UTF8".
The default text search configuration will be set to "russian".

Data page checksums are enabled.

fixing permissions on existing directory /home/maximlinux/postgres/data/master_with_patch ... ok
creating subdirectories ... ok
selecting dynamic shared memory implementation ... posix
selecting default "max_connections" ... 100
selecting default "shared_buffers" ... 128MB
selecting default time zone ... Europe/Moscow
creating configuration files ... ok
running bootstrap script ... ok
performing post-bootstrap initialization ... ok
syncing data to disk ... ok

initdb: warning: enabling "trust" authentication for local connections
initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.

Success. You can now start the database server using:

    /home/maximlinux/postgres/install/master_with_patch/bin/pg_ctl -D /home/maximlinux/postgres/data/master_with_patch -l logfile start

maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ /home/maximlinux/postgres/install/master_with_patch/bin/pg_ctl -D /home/maximlinux/postgres/data/master_with_patch -l /home/maximlinux/postgres/log/master_with_patch__debug__postgres.log start
waiting for server to start.... done
server started
maximlinux@maximlinux-aspirea51557g:~/postgres/source_for_patch$ $HOME/postgres/install/master_with_patch/bin/psql --version
psql (PostgreSQL) 20devel
```

#### Вывод: сервер успешно собран с патчем 7692.
