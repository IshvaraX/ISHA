from vmManagers.vm_manager import AzureVMManager
from dotenv import load_dotenv
import json

load_dotenv()

def print_menu():
    """Display the main menu options"""
    print("\n" + "="*60)
    print("🤖 Azure VM Manager ChatBot")
    print("="*60)
    print("What would you like to do?\n")
    print("1. 📋 List all Virtual Machines")
    print("2. ▶️  Start a VM")
    print("3. ⏹️  Stop a VM")
    print("4. 🔄 Restart a VM")
    print("5. 📊 Get VM Status")
    print("6. ❌ Exit")
    print("="*60)

def list_vms(vm_manager):
    """List all VMs"""
    print("\n📋 Fetching Virtual Machines...\n")
    result = vm_manager.list_virtual_machines()
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return
    
    if not result.get("vm_names"):
        print("No VMs found in your subscription.")
        return
    
    print("Found VMs:\n")
    for i, (name, location, rg) in enumerate(zip(result["vm_names"], result["vm_locations"], result["vm_resource_grp"]), 1):
        print(f"  {i}. VM: {name}")
        print(f"     Location: {location}")
        print(f"     Resource Group: {rg}\n")

def start_vm(vm_manager):
    """Start a VM"""
    rg = input("Enter Resource Group name: ").strip()
    vm_name = input("Enter VM name: ").strip()
    
    if not rg or not vm_name:
        print("❌ Resource group and VM name are required!")
        return
    
    print(f"\n⏳ Starting VM '{vm_name}' in '{rg}'...\n")
    response = vm_manager.start_vm(rg, vm_name)
    
    if "error" in response:
        print(f"❌ Error: {response['error']}")
    else:
        print(f"✅ {response['status']}")

def stop_vm(vm_manager):
    """Stop a VM"""
    rg = input("Enter Resource Group name: ").strip()
    vm_name = input("Enter VM name: ").strip()
    
    if not rg or not vm_name:
        print("❌ Resource group and VM name are required!")
        return
    
    print(f"\n⏳ Stopping VM '{vm_name}' in '{rg}'...\n")
    response = vm_manager.stop_vm(rg, vm_name)
    
    if "error" in response:
        print(f"❌ Error: {response['error']}")
    else:
        print(f"✅ {response['status']}")

def restart_vm(vm_manager):
    """Restart a VM"""
    rg = input("Enter Resource Group name: ").strip()
    vm_name = input("Enter VM name: ").strip()
    
    if not rg or not vm_name:
        print("❌ Resource group and VM name are required!")
        return
    
    print(f"\n⏳ Restarting VM '{vm_name}' in '{rg}'...\n")
    response = vm_manager.restart_vm(rg, vm_name)
    
    if "error" in response:
        print(f"❌ Error: {response['error']}")
    else:
        print(f"✅ {response['status']}")

def get_vm_status(vm_manager):
    """Get VM status"""
    rg = input("Enter Resource Group name: ").strip()
    vm_name = input("Enter VM name: ").strip()
    
    if not rg or not vm_name:
        print("❌ Resource group and VM name are required!")
        return
    
    print(f"\n⏳ Fetching status for VM '{vm_name}' in '{rg}'...\n")
    status = vm_manager.get_vm_status(rg, vm_name)
    
    if "error" in status:
        print(f"❌ Error: {status['error']}")
    else:
        print("📊 VM Status:")
        for item in status.get("statuses", []):
            print(f"  • {item['display_status']} ({item['code']})")

def main():
    """Main chatbot loop"""
    print("\n🚀 Welcome to Azure VM Manager!")
    print("Creating connection to Azure...\n")
    
    vm_manager = AzureVMManager()
    
    if not vm_manager.authenticated:
        print("❌ Failed to authenticate with Azure. Please check your .env file.")
        return
    
    print("✅ Successfully connected to Azure!\n")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            list_vms(vm_manager)
        elif choice == "2":
            start_vm(vm_manager)
        elif choice == "3":
            stop_vm(vm_manager)
        elif choice == "4":
            restart_vm(vm_manager)
        elif choice == "5":
            get_vm_status(vm_manager)
        elif choice == "6":
            print("\n👋 Goodbye! See you next time!\n")
            break
        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()


