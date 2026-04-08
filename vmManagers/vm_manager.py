from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
from azure.core.exceptions import ClientAuthenticationError
import os
from dotenv import load_dotenv

load_dotenv()

class AzureVMManager:
    def __init__(self, use_mock=None):
        # If use_mock is not specified, check environment variable
        if use_mock is None:
            use_mock = os.environ.get("USE_MOCK_AUTH", "false").lower() == "true"
        
        self.use_mock = use_mock
        
        if use_mock:
            print("Using MOCK authentication mode for testing")
            self.authenticated = True
            self.compute_client = None
            self.credential = None
            self.subscription_id = "mock-subscription-id"
            # Mock VMs for testing
            self.mock_vms = {
                "myResourceGroup/myVM": {
                    "name": "myVM",
                    "location": "eastus",
                    "resource_group": "myResourceGroup",
                    "state": "running"
                },
                "myResourceGroup/testVM": {
                    "name": "testVM",
                    "location": "westus",
                    "resource_group": "myResourceGroup",
                    "state": "stopped"
                }
            }
            return
        
        try:
            self.subscription_id = os.environ.get("AZURE_SUBSCRIPTION_ID")
            if not self.subscription_id:
                raise ValueError("AZURE_SUBSCRIPTION_ID environment variable not set")
            
            self.credential = DefaultAzureCredential()
            self.compute_client = ComputeManagementClient(
                self.credential,
                self.subscription_id
            )
            self.authenticated = True
        except (ClientAuthenticationError, ValueError) as e:
            print(f"Warning: Azure authentication failed")
            print("Tip: Set USE_MOCK_AUTH=true in .env to use mock mode for testing")
            self.authenticated = False
            self.compute_client = None
            self.credential = None
            self.subscription_id = None

    def list_virtual_machines(self):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            vm_list = self.compute_client.virtual_machines.list_all()
            vm_info = {
                "vm_names":[],
                "vm_locations":[],
                "vm_resource_grp":[]
            }
            for vm in vm_list:
                vm_info["vm_names"].append(vm.name)
                vm_info["vm_locations"].append(vm.location)
                vm_info["vm_resource_grp"].append(vm.id.split("/")[4])

            return vm_info
        except ClientAuthenticationError as e:
            return {"error": f"Authentication failed when listing VMs: {str(e)}"}

    def get_vm_details(self, resource_group_name, vm_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            vm_details = self.compute_client.virtual_machines.get(resource_group_name, vm_name)
            return vm_details
        except ClientAuthenticationError as e:
            return {"error": f"Authentication failed when getting VM details: {str(e)}"}
    
    def start_vm(self, resource_group_name, vm_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            self.compute_client.virtual_machines.begin_start(resource_group_name, vm_name)
            return {"status": f"VM {vm_name} start command sent"}
        except Exception as e:
            return {"error": f"Failed to start VM: {str(e)}"}

    def stop_vm(self, resource_group_name, vm_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            self.compute_client.virtual_machines.begin_power_off(resource_group_name, vm_name)
            return {"status": f"VM {vm_name} stop command sent"}
        except Exception as e:
            return {"error": f"Failed to stop VM: {str(e)}"}

    def restart_vm(self, resource_group_name, vm_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            self.compute_client.virtual_machines.begin_restart(resource_group_name, vm_name)
            return {"status": f"VM {vm_name} restart command sent"}
        except Exception as e:
            return {"error": f"Failed to restart VM: {str(e)}"}

    def get_vm_status(self, resource_group_name, vm_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            # Get instance view to check power state
            instance_view = self.compute_client.virtual_machines.instance_view(resource_group_name, vm_name)
            statuses = instance_view.statuses or []
            return {"statuses": [{"code": s.code, "display_status": s.display_status} for s in statuses]}
        except Exception as e:
            return {"error": f"Failed to get VM status: {str(e)}"}

    def delete_vm(self, resource_group_name, vm_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            self.compute_client.virtual_machines.begin_delete(resource_group_name, vm_name)
            return {"status": f"VM {vm_name} deletion started"}
        except Exception as e:
            return {"error": f"Failed to delete VM: {str(e)}"}

    def list_vm_sizes(self, location):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            vm_sizes = self.compute_client.virtual_machine_sizes.list(location)
            return vm_sizes
        except Exception as e:
            return {"error": f"Failed to list VM sizes: {str(e)}"}
    
    def list_images(self, location):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            images = self.compute_client.virtual_machine_images.list(location)
            return images
        except Exception as e:
            return {"error": f"Failed to list images: {str(e)}"}
    
    def list_resource_groups(self):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            resource_groups = self.compute_client.resource_groups.list()
            return resource_groups
        except Exception as e:
            return {"error": f"Failed to list resource groups: {str(e)}"}
    
    def list_disks(self, resource_group_name):
        if not self.authenticated:
            return {"error": "Not authenticated with Azure. Please configure Azure credentials."}
        
        try:
            disks = self.compute_client.disks.list_by_resource_group(resource_group_name)
            return disks
        except Exception as e:
            return {"error": f"Failed to list disks: {str(e)}"}