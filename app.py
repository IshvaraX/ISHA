from vm_manager import AzureVMManager
from dotenv import load_dotenv


vm_manager = AzureVMManager()

print("Virtual Machines in Azure Subscription:\n")
print(vm_manager.list_virtual_machines())
for vm in vm_manager.list_virtual_machines():
    print("VM Name:", vm.name)
    print("Location:", vm.location)
    print("Resource Group:", vm.id.split("/")[4])
    print("----------------------")

vm_manager.start_vm("myResourceGroup", "myVM")
print(vm_manager.get_vm_status("myResourceGroup", "myVM"))
