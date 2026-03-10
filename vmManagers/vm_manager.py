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

    
    def get_vm_details(self, resource_group_name, vm_name):
        vm_details = self.compute_client.virtual_machines.get(resource_group_name, vm_name)
        return vm_details
    
    def start_vm(self, resource_group_name, vm_name):
        self.compute_client.virtual_machines.begin_start(resource_group_name, vm_name)

    def stop_vm(self, resource_group_name, vm_name):
        self.compute_client.virtual_machines.begin_power_off(resource_group_name, vm_name)

    def restart_vm(self, resource_group_name, vm_name):
        self.compute_client.virtual_machines.begin_restart(resource_group_name, vm_name)

    def delete_vm(self, resource_group_name, vm_name):
        self.compute_client.virtual_machines.begin_delete(resource_group_name, vm_name)

    def list_vm_sizes(self, location):
        vm_sizes = self.compute_client.virtual_machine_sizes.list(location)
        return vm_sizes
    
    def list_images(self, location):
        images = self.compute_client.virtual_machine_images.list(location)
        return images
    
    def list_resource_groups(self):
        resource_groups = self.compute_client.resource_groups.list()
        return resource_groups
    def list_disks(self, resource_group_name):
        disks = self.compute_client.disks.list_by_resource_group(resource_group_name)
        return disks
    
    def get_vm_status(self, rg, vm):  #return the power state of the VM

        instance_view = self.compute_client.virtual_machines.instance_view(rg, vm)
        for status in instance_view.statuses:
            if "PowerState" in status.code:
                return status.display_status