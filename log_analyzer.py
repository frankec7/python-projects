# This code reads a log file and counts failed logins per IP address and flags any IP with 3 or more failures as a possible brute force attempt
# uses made up data from sample_logs.txt

failed_by_ip = {}

with open("sample_logs.txt") as log_file:
    for line in log_file:
        if "LOGIN FAILED" in line:
            parts = line.split()
            ip = parts[-1].replace("ip=", "")
            if ip in failed_by_ip:
                failed_by_ip[ip] += 1
            else:
                failed_by_ip[ip] = 1

print("Failed logins by IP:")
for ip, count in failed_by_ip.items():
    print(ip, "-", count)

print()
for ip, count in failed_by_ip.items():
    if count >= 3:
        print("Warning:", ip, "had", count, "failed logins. Possible brute force.")
        
