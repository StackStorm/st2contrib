#!/usr/bin/env bash

PACK_DIR=$1
PACK_NAME=$(basename $PACK_DIR)

if [ ${PACK_NAME} == "linux" ]; then
    exit 0;
fi

if [ ! -e "${PACK_DIR}/pack.yaml" ]; then
    echo "Pack "${pack}" is missing pack.yaml file"
    exit 1;
fi
