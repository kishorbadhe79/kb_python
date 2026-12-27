import psutil
import platform

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())
print("Physical Cores : ", psutil.cpu_count(logical=False))
print("Logical Cores : ", psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()

print("Total Ram", RAM)

print("Total Ram", RAM.total / (1024 ** 3), "GB")

HDD = psutil.disk_usage("/")

print("Total Disk Size", HDD.total / 1024 ** 3, "GB") 

print("Used Disk Size", HDD.used / 1024 ** 3, "GB") 

print("Free Disk Size", HDD.free / 1024 ** 3, "GB") 

print("Baterry charging", psutil.sensors_battery().power_plugged) 



# Threading 
# Serial Execution & Parallel Execution