export TMPDIR="$PWD/tmp"
checkinput() {
 echo "$@"
 python3 -I -B checker/check_pair.py "$@" --procs 4
 echo "exit $?"
}
checkinput tmp/mismatch_g.json ../roots/g.bin
checkinput tmp/mismatch_b3.json roots_new/b3.bin
checkinput tmp/off.json ../roots/g.bin
python3 -OO -I -B checker/check_pair.py checker/cases/g.json ../roots/g.bin
echo exit $?
checkinput tmp/noninteger.json roots_new/b3.bin
