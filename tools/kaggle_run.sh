#!/bin/sh
# Run the evaluation on Kaggle's free T4 x 2 session from the commit named in
# kaggle/run_on_kaggle.py, and bring the results back into results/.
#   KAGGLE=/path/to/kaggle tools/kaggle_run.sh
set -e
cd "$(dirname "$0")/.."
KAGGLE=${KAGGLE:-kaggle}
$KAGGLE kernels push -p kaggle --accelerator NvidiaTeslaT4
sleep 30
while :; do
  s=$($KAGGLE kernels status godswillidolor/sunao-eval 2>&1 | tail -1)
  echo "$(date +%H:%M) $s"
  case "$s" in *COMPLETE*|*ERROR*|*CANCEL*) break;; esac
  sleep 60
done
OUT=$(mktemp -d)
$KAGGLE kernels output godswillidolor/sunao-eval -p "$OUT" >/dev/null
if [ -f "$OUT/results.zip" ]; then unzip -o -q "$OUT/results.zip" -d results -x "*-real*"; fi   # the real notices have their own run
cp "$OUT"/*.log results/kaggle-last-run.log 2>/dev/null || true
echo "results are in results/"
