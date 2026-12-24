#!/bin/sh
# Send the current code and notices to Kaggle as a private dataset, run the evaluation there on
# the free T4 x 2 session, and bring the results back into results/.
#   tools/kaggle_run.sh            (settings are at the top of kaggle/run_on_kaggle.py)
set -e
cd "$(dirname "$0")/.."
KAGGLE=${KAGGLE:-kaggle}
STAGE=$(mktemp -d)
tar -cf "$STAGE/sunao_src.tar" sunao eval data pyproject.toml
cat > "$STAGE/dataset-metadata.json" <<META
{"title": "sunao-src", "id": "godswillidolor/sunao-src", "licenses": [{"name": "apache-2.0"}]}
META
if $KAGGLE datasets status godswillidolor/sunao-src >/dev/null 2>&1; then
  $KAGGLE datasets version -p "$STAGE" -m "update" -q
else
  $KAGGLE datasets create -p "$STAGE" -q
fi
echo "waiting for Kaggle to process the dataset"
sleep 20
until $KAGGLE datasets status godswillidolor/sunao-src 2>/dev/null | grep -q ready; do sleep 10; done
sleep 30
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
if [ -f "$OUT/results.zip" ]; then unzip -o -q "$OUT/results.zip" -d results; fi
cp "$OUT"/*.log results/kaggle-last-run.log 2>/dev/null || true
echo "results are in results/"
