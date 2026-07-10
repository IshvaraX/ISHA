#!/bin/bash

set -e

echo "Checking Azure login..."
az account show >/dev/null 2>&1 || {
    echo "Please run 'az login' first."
    exit 1
}

SUBSCRIPTION_ID=$(az account show --query id -o tsv)
TENANT_ID=$(az account show --query tenantId -o tsv)

echo ""
echo "Available Azure App Registrations:"
echo "----------------------------------"

az ad app list \
    --query "[].{Name:displayName,ClientId:appId}" \
    -o table

echo ""
read -p "Enter the Client ID (Application ID) of the app: " CLIENT_ID

echo ""
echo "Generating a new client secret..."

CLIENT_SECRET=$(az ad app credential reset \
    --id "$CLIENT_ID" \
    --append \
    --query password \
    -o tsv)

cat > .env <<EOF
# Azure Credentials
AZURE_SUBSCRIPTION_ID=$SUBSCRIPTION_ID
AZURE_TENANT_ID=$TENANT_ID
AZURE_CLIENT_ID=$CLIENT_ID
AZURE_CLIENT_SECRET=$CLIENT_SECRET

# Optional: For local development/testing
USE_MOCK_AUTH=false
EOF

echo ""
echo ".env created successfully."