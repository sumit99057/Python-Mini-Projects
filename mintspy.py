import psutil
import platform
from datetime import datetime

def get_size(bytes, suffix="B"):
    """
    Scales bytes to a human-readable format (e.g., 1024B to 1KB)
    """
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor

def show_system_info():
    print("="*20, "System Information", "="*20)
    uname = platform.uname() 
    print(f"System: {uname.system}")
    print(f"Node Name: {uname.node}")
    print(f"Release: {uname.release}")
    print(f"Machine: {uname.machine}")

    print("\n" + "="*20, "CPU Info", "="*20)
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    print(f"Total CPU Usage: {psutil.cpu_percent()}%")

    print("\n" + "="*20, "Memory Info", "="*20)
    svmem = psutil.virtual_memory()
    print(f"Total: {get_size(svmem.total)}")
    print(f"Available: {get_size(svmem.available)}")
    print(f"Used: {get_size(svmem.used)}")
    print(f"Percentage: {svmem.percent}%")

    print("\n" + "="*10, "Report Generated at:", datetime.now().strftime("%H:%M:%S"), "="*10)

if __name__ == "__main__":
    show_system_info()