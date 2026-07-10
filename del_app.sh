#!/bin/bash

set -e

echo "=========================================="
echo " Azure Subscription Cleanup"
echo "=========================================="

SUBSCRIPTION_ID=$(az account show --query id -o tsv)
SUBSCRIPTION_NAME=$(az account show --query name -o tsv)

echo "Subscription: $SUBSCRIPTION_NAME"
echo "Subscription ID: $SUBSCRIPTION_ID"
echo

echo "Virtual Machines:"
az vm list -d -o table || true

echo
echo "Resource Groups:"
az group list -o table

echo
echo "App Registrations:"
az ad app list --all \
    --query "[].{Name:displayName,AppId:appId}" \
    -o table

echo
read -p "Type DELETE EVERYTHING to continue: " CONFIRM

if [ "$CONFIRM" != "DELETE EVERYTHING" ]; then
    echo "Cancelled."
    exit 0
fi

echo
echo "Deleting all Resource Groups..."

az group list --query "[].name" -o tsv | while read RG; do
    echo "Deleting Resource Group: $RG"
    az group delete \
        --name "$RG" \
        --yes \
        --no-wait || true
done

echo
echo "Attempting to delete App Registrations..."

az ad app list --all --query "[].id" -o tsv | while read APP; do
    echo "Deleting App: $APP"
    az ad app delete --id "$APP" || echo "Permission denied."
done

echo
echo "Cleanup initiated."
echo "Resource group deletion continues asynchronously."