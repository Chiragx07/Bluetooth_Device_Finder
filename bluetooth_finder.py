
# ==========================================
# PROJECT: BLUETOOTH DEVICE FINDER
# ==========================================

# Import asyncio to handle asynchronous operations
import asyncio

# Import BleakScanner to discover nearby Bluetooth devices
from bleak import BleakScanner


# Creating an asynchronous function to find Bluetooth devices
async def find_bluetooth_devices():

    # Display the project heading
    print("=" * 45)
    print("       BLUETOOTH DEVICE FINDER")
    print("=" * 45)

    # Display a scanning message
    print("\nScanning for nearby Bluetooth devices...")
    print("Please wait for 10 seconds.\n")

    # Discover nearby Bluetooth Low Energy devices
    # timeout=10 means the scanner will scan for 10 seconds
    # await waits until the scanning operation is completed
    devices = await BleakScanner.discover(timeout=10)

    # Check whether any Bluetooth devices were discovered
    if len(devices) == 0:

        # Display this message if no devices are found
        print("No Bluetooth devices found.")

    else:

        # Loop through all discovered devices
        # enumerate() gives each device a number starting from 1
        for index, device in enumerate(devices, start=1):

            # Get the device name
            # If the name is None or empty, display "Unknown Device"
            device_name = device.name if device.name else "Unknown Device"

            # Display the device number
            print(f"Device {index}")

            # Display the Bluetooth device name
            print("Device Name:", device_name)

            # Display the Bluetooth device address (MAC address)
            print("MAC Address:", device.address)

            # Print a separator between devices
            print("-" * 35)

    # Display the final scanning summary
    print("\n========== SCAN SUMMARY ==========")

    # Display the total number of discovered devices
    print("Total Devices Found:", len(devices))

    # Display scanning completion message
    print("Scanning Completed!")

    print("=" * 45)


# Run the asynchronous function
# asyncio.run() starts and executes our Bluetooth scanning function
asyncio.run(find_bluetooth_devices())

