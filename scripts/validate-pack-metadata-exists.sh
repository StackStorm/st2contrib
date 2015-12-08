#!/usr/bin/env bash

PACKS=$1

for pack in $PACKS; do
    pack=$(basename "${pack}")

    if [ ${pack} == "linux" ]; then
        continue
    fi

    if [ ! -e "${pack}/pack.yaml" ]; then
        echo "Pack "${pack}" is missing pack.yaml file"
        exit 1;
    fi
done

exit 0
