#!/bin/sh

set -eu

DB_PATH=$(mktemp -d /tmp/capstone-mongo.XXXXXX)

echo "Starting MongoDB..."

mongod \
    --dbpath "$DB_PATH" \
    --bind_ip 127.0.0.1 \
    --port 27017 \
    --wiredTigerCacheSizeGB 0.25 \
    --fork \
    --logpath /tmp/mongodb.log

echo "Starting Node.js API..."

exec node app.js
