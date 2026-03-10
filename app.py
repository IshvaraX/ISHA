from vmManagers.vm_manager import AzureVMManager
from dotenv import load_dotenv

load_dotenv()

vm_manager = AzureVMManager()

print("Virtual Machines in Azure Subscription:\n")
print(vm_manager.list_virtual_machines())

vm_manager.start_vm("myResourceGroup", "myVM")
print(vm_manager.get_vm_status("myResourceGroup", "myVM"))
