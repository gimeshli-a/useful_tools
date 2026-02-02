import psutil
import time
import sys

def monitor_resources(duration=10, interval=1):
    """
    Monitors CPU and Memory usage for a specified duration.
    
    Args:
        duration (int): Total monitoring time in seconds.
        interval (int): Time between checks in seconds.
    """
    print(f"[*] Starting resource monitoring for {duration} seconds...")
    print(f"{'Timestamp':<20} | {'CPU %':<10} | {'Memory %':<10} | {'Available Mem (MB)':<20}")
    print("-" * 70)
    
    start_time = time.time()
    try:
        while time.time() - start_time < duration:
            timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
            cpu_percent = psutil.cpu_percent(interval=None)
            memory = psutil.virtual_memory()
            
            print(f"{timestamp:<20} | {cpu_percent:<10.2f} | {memory.percent:<10.1f} | {memory.available / (1024*1024):<20.2f}")
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n[!] Monitoring stopped by user.")
    
    print("-" * 70)
    print("[+] Monitoring completed.")

if __name__ == "__main__":
    mon_duration = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    mon_interval = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    monitor_resources(mon_duration, mon_interval)
