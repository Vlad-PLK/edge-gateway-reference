#!/bin/bash
# Quick deployment script for multi-website VPS setup

set -e

echo "==================================="
echo "Multi-Website VPS Deployment Script"
echo "==================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
echo "Checking prerequisites..."
if ! command_exists docker; then
    echo -e "${RED}Error: Docker is not installed${NC}"
    exit 1
fi

if ! command_exists docker-compose; then
    echo -e "${RED}Error: Docker Compose is not installed${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Docker and Docker Compose are installed${NC}"
echo ""

# Step 1: Deploy main proxy
echo "Step 1: Deploying main reverse proxy..."
cd "$(dirname "$0")"

if [ ! -d "./conf.d" ]; then
    echo -e "${RED}Error: conf.d directory not found${NC}"
    exit 1
fi

# Create logs directory
mkdir -p ./logs

echo "Starting nginx-main-proxy..."
docker-compose up -d

# Wait for container to be healthy
echo "Waiting for proxy to be ready..."
sleep 5

if docker ps | grep -q nginx-main-proxy; then
    echo -e "${GREEN}✓ Main proxy is running${NC}"
else
    echo -e "${RED}✗ Main proxy failed to start${NC}"
    docker logs nginx-main-proxy
    exit 1
fi

# Test nginx config
if docker exec nginx-main-proxy nginx -t >/dev/null 2>&1; then
    echo -e "${GREEN}✓ Nginx configuration is valid${NC}"
else
    echo -e "${RED}✗ Nginx configuration has errors${NC}"
    docker exec nginx-main-proxy nginx -t
    exit 1
fi

echo ""
echo "==================================="
echo "Main proxy deployed successfully!"
echo "==================================="
echo ""
echo "The proxy is now listening on:"
echo "  - Port 80 (HTTP)"
echo "  - Port 443 (HTTPS)"
echo ""
echo "Network created: nginx-proxy-network"
echo ""
echo "Next steps:"
echo "1. Deploy your applications (Portfolio, Transcendence, etc.)"
echo "2. Make sure they connect to 'nginx-proxy-network'"
echo "3. Don't expose ports 80 or 443 from applications"
echo ""
echo "To view logs:"
echo "  docker logs -f nginx-main-proxy"
echo ""
echo "To reload nginx after config changes:"
echo "  docker exec nginx-main-proxy nginx -s reload"
echo ""
