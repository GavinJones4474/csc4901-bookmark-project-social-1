#!/bin/bash
set -e

IMAGE="localhost:5001/social-service"
TAG=$(git rev-parse --short HEAD)

echo "Building image..."
docker build -t $IMAGE:$TAG .
docker tag $IMAGE:$TAG $IMAGE:latest

echo "Pushing image to local registry..."
docker push $IMAGE:$TAG
docker push $IMAGE:latest

echo "Getting current blue revision..."
BLUE=$(kn revision list -s social-service | grep "100%" | awk '{print $1}')
echo "Current blue revision: $BLUE"

echo "Deploying green revision at 0% traffic..."
kn service update social-service \
  --image $IMAGE:$TAG \
  --tag @latest=green \
  --traffic $BLUE=100,green=0

echo "Waiting for green to be ready..."
GREEN=$(kn revision list -s social-service | grep green | awk '{print $1}')
kubectl wait --for=condition=Ready revision/$GREEN --timeout=120s

echo "Green is healthy! Shifting 100% traffic to green..."
kn service update social-service --traffic green=100

echo "Deployment complete!"
kn revision list -s social-service