#!/usr/bin/env python3
import psutil
import datetime

# Thresholds
CPU_THRESHOLD = 80      # in %
MEM_THRESHOLD = 80      # in %
DISK_THRESHOLD = 80     # in %

# Log file
LOG_FILE = "/var/log/system_health.log"

def log_message(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")
    print(message)

def check_system_health():
    cpu_usage = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    alerts = []

    if cpu_usage > CPU_THRESHOLD:
        alerts.append(f"⚠️ High CPU Usage: {cpu_usage}%")

    if mem.percent > MEM_THRESHOLD:
        alerts.append(f"⚠️ High Memory Usage: {mem.percent}%")

    if disk.percent > DISK_THRESHOLD:
        alerts.append(f"⚠️ Low Disk Space: {disk.percent}% used")

    if alerts:
        for alert in alerts:
            log_message(alert)
    else:
        log_message("✅ System running normally.")

if __name__ == "__main__":
    check_system_health()
