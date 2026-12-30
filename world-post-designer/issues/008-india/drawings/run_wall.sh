#!/bin/bash
# run_wall.sh: render the pages 8-9 spread map (wall_map.py) with its inputs from wall_places.json. Extra env (FOLD=1) passes through.
set -e
cd "$(dirname "$0")"
J=wall_places.json
export SPOTS="$(python3 -I -c 'import json,sys;print(json.dumps(json.load(open(sys.argv[1]))["SPOTS"]))' $J)"
export HOOKS="$(python3 -I -c 'import json,sys;print(json.dumps(json.load(open(sys.argv[1]))["HOOKS"]))' $J)"
export PANELS="$(python3 -I -c 'import json,sys;print(json.dumps(json.load(open(sys.argv[1]))["PANELS"]))' $J)"
export SKIP="$(python3 -I -c 'import json,sys;print(json.dumps(json.load(open(sys.argv[1]))["SKIP"]))' $J)"
export MONSOON="$(python3 -I -c 'import json,sys;print(json.dumps(json.load(open(sys.argv[1]))["MONSOON"]))' $J)"
export KEYBOX="$(python3 -I -c 'import json,sys;print(json.load(open(sys.argv[1]))["KEYBOX"])' $J)"
bash /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/draw.sh wall_map.py ${OUTNAME:-wall_map} 624 426
