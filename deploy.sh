#!/bin/bash

echo "Pulling latest chahges..."
docker compose down 

echo "Stopping containers..."
docker compose down 

echo "Rebuilding..."
docker compose build 

echo "Starting containers..."
docker compose up -d

echo "Done!"

