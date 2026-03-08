from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
import os
from dotenv import load_dotenv

load_dotenv()

class AzureVMManager:
    def __init__(self):
        self.subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]
        self.credential = DefaultAzureCredential()
        self.compute_client = ComputeManagementClient(
            self.credential,
            self.subscription_id
        )

    def list_virtual_machines(self):
        vm_list = self.compute_client.virtual_machines.list_all()
        return vm_list
 