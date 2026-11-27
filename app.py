import psutil
import platform
import csv
import os
import time
from datetime import datetime


def get_system_info():
    return {
        "Operating System": platform.system(),
        "OS Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor() or "Unknown",
        "Hostname": platform.node(),
        "Python Version": platform.python_version()
    }


def get_uptime():
    boot_time = psutil.boot_time()
    uptime_seconds = int(time.time() - boot_time)

    days, remainder = divmod(uptime_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)

    return f"{days} days, {hours} hours, {minutes} minutes, {seconds} seconds"


def get_battery_info():
    battery = psutil.sensors_battery()

    if battery is None:
        return "Not available"

    status = "Charging" if battery.power_plugged else "Not Charging"

    return {
        "Percentage": battery.percent,
        "Status": status
    }


def get_health_status(cpu, ram, disk):
    highest_usage = max(cpu, ram, disk)

    if highest_usage >= 90:
        return "CRITICAL"
    elif highest_usage >= 75:
        return "WARNING"
    else:
        return "HEALTHY"


def collect_health_data():
    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(os.path.abspath(os.sep))

    battery = get_battery_info()

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": cpu,
        "ram": memory.percent,
        "ram_used": memory.used / (1024 ** 3),
        "ram_total": memory.total / (1024 ** 3),
        "disk": disk.percent,
        "disk_used": disk.used / (1024 ** 3),
        "disk_total": disk.total / (1024 ** 3),
        "uptime": get_uptime(),
        "battery": battery,
        "health": get_health_status(cpu, memory.percent, disk.percent)
    }


def display_system_info():
    info = get_system_info()

    print("\nSYSTEM INFORMATION")
    print("-" * 55)

    for key, value in info.items():
        print(f"{key:<20}: {value}")


def display_health_report(data):
    print("\nSYSTEM HEALTH REPORT")
    print("=" * 55)

    print(f"Last Checked       : {data['timestamp']}")

    print("\nCPU INFORMATION")
    print("-" * 55)
    print(f"CPU Usage          : {data['cpu']}%")

    print("\nRAM INFORMATION")
    print("-" * 55)
    print(f"RAM Usage          : {data['ram']}%")
    print(f"RAM Used           : {data['ram_used']:.2f} GB")
    print(f"RAM Total          : {data['ram_total']:.2f} GB")

    print("\nDISK INFORMATION")
    print("-" * 55)
    print(f"Disk Usage         : {data['disk']}%")
    print(f"Disk Used          : {data['disk_used']:.2f} GB")
    print(f"Disk Total         : {data['disk_total']:.2f} GB")

    print("\nBATTERY INFORMATION")
    print("-" * 55)

    if isinstance(data["battery"], dict):
        print(f"Battery Percentage : {data['battery']['Percentage']}%")
        print(f"Battery Status     : {data['battery']['Status']}")
    else:
        print(f"Battery Status     : {data['battery']}")

    print("\nSYSTEM UPTIME")
    print("-" * 55)
    print(f"Uptime             : {data['uptime']}")

    print("\nOVERALL HEALTH")
    print("-" * 55)
    print(f"System Status      : {data['health']}")

    print("=" * 55)


def export_report(data):
    filename = "health_report.csv"

    file_exists = os.path.exists(filename)

    try:
        with open(filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Timestamp",
                    "CPU Usage",
                    "RAM Usage",
                    "Disk Usage",
                    "System Uptime",
                    "Health Status"
                ])

            writer.writerow([
                data["timestamp"],
                data["cpu"],
                data["ram"],
                data["disk"],
                data["uptime"],
                data["health"]
            ])

        print(f"\nReport exported successfully: {filename}")

    except OSError as error:
        print(f"\nExport failed: {error}")


def main():
    while True:
        print("\n" + "=" * 55)
        print("             PYTHON SYSTEM HEALTH CHECKER")
        print("=" * 55)

        print("1. View System Information")
        print("2. Check System Health")
        print("3. Refresh System Information")
        print("4. Export Health Report")
        print("5. Exit")

        print("=" * 55)

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            display_system_info()

        elif choice == "2":
            print("\nChecking system health...")
            data = collect_health_data()
            display_health_report(data)

        elif choice == "3":
            print("\nRefreshing system information...")
            data = collect_health_data()
            display_health_report(data)

        elif choice == "4":
            print("\nCollecting health data...")
            data = collect_health_data()
            export_report(data)

        elif choice == "5":
            print("\nThank you for using System Health Checker!")
            break

        else:
            print("\nInvalid option! Please choose 1-5.")


if __name__ == "__main__":
    main()