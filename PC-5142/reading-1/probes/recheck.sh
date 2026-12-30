export TMPDIR="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1
for c in f5 f6 f10 g g2 g3 g4 c1 c2 c3 c4 c5 c6 c7 d n; do
 python3 -I -B checker/check_pair.py checker/cases/$c.json roots/$c.bin --procs 8 > tmp/$c.log 2>&1
 echo "$c exit $?"
 cat tmp/$c.log
done
