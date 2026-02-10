#!/usr/bin/env bash
set -euo pipefail

STACK_NAME="app"

echo "Deploying stack '$STACK_NAME' ..."

docker stack deploy -c docker-compose.swarm.yml "$STACK_NAME"

echo ""
echo "→ Check services:   docker stack services $STACK_NAME"
echo "→ Check containers: docker stack ps $STACK_NAME"
echo ""
echo "Useful commands:"
echo "  docker service logs $STACK_NAME_api"
echo "  docker service scale $STACK_NAME_api=5"