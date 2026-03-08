from vm_manager import AzureVMManager

vm_manager = AzureVMManager()

print("Virtual Machines in Azure Subscription:\n")
print(vm_manager.list_virtual_machines())
for vm in vm_manager.list_virtual_machines():
    print("VM Name:", vm.name)
    print("Location:", vm.location)
    print("Resource Group:", vm.id.split("/")[4])
    print("----------------------")