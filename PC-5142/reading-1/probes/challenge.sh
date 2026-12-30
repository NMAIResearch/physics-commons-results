export TMPDIR="$PWD/tmp"
challenge() {
 echo "$@"
 python3 -I -B checker/check_pair.py "$@" --procs 8
 echo "exit $?"
}
challenge tmp/F2.json tmp/F2.bin
challenge tmp/F3.json tmp/F3.bin
challenge tmp/one.json roots/g.bin
challenge tmp/off.json roots/g.bin
challenge checker/cases/g.json tmp/near.bin
challenge checker/cases/g2.json roots/g.bin
challenge checker/cases/g.json roots/g.bin --drop 1
