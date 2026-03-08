
# from azure.identity import DefaultAzureCredential
# from azure.mgmt.connectedvmware import ConnectedVMwareMgmtClient
# import os
# from dotenv import load_dotenv

# # Load environment variables from the .env file
# load_dotenv()

# sub_id = os.getenv("AZURE_SUBSCRIPTION_ID")
# client = ConnectedVMwareMgmtClient(credential=DefaultAzureCredential(), subscription_id=sub_id)
# resource_groups = client.resource_pools.list()
# print("Resource Groups in Connected VMware:")
# for rg in resource_groups:
#     print(rg)

# from azure.identity import DefaultAzureCredential
# from azure.mgmt.compute import ComputeManagementClient
# import os
# from dotenv import load_dotenv

# # Load environment variables from the .env file
# load_dotenv()

# subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

# credential = DefaultAzureCredential()

# compute_client = ComputeManagementClient(
#     credential,
#     subscription_id
# )

# print("Virtual Machines in Azure Subscription:")
# print(compute_client.virtual_machines.list_all())

# # for vm in compute_client.virtual_machines.list_all():
# #     print(vm)

from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
import os
from dotenv import load_dotenv

load_dotenv()

subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

credential = DefaultAzureCredential()

compute_client = ComputeManagementClient(
    credential,
    subscription_id
)

print("Virtual Machines in Azure Subscription:\n")

for vm in compute_client.virtual_machines.list_all():
    print("VM Name:", vm.name)
    print("Location:", vm.location)
    print("Resource Group:", vm.id.split("/")[4])
    print("----------------------")