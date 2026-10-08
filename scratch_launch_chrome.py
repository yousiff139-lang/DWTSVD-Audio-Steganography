import subprocess
import time
import os
import shutil

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
profile_dir = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\chrome_debug_profile"
default_profile_dir = r"C:\Users\global-pc\AppData\Local\Google\Chrome\User Data"

# Clean up custom profile directory to start fresh
if os.path.exists(profile_dir):
    try:
        shutil.rmtree(profile_dir)
        print("Cleaned up old custom profile directory.")
    except Exception as e:
        print(f"Warning: could not clean up old custom profile: {e}")

cmd = [
    chrome_path,
    "--remote-debugging-port=9222",
    f"--user-data-dir={profile_dir}",
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--disable-setuid-sandbox",
    "https://lib.jucs.org/"
]

print("Launching Chrome on port 9222 with custom profile:")
print(" ".join(cmd))

# Start the process
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

# Wait 8 seconds for initialization
time.sleep(8)

# Check if process is still running
poll = p.poll()
if poll is not None:
    print(f"Chrome exited with code: {poll}")
    stdout, stderr = p.communicate()
    print("STDOUT:")
    print(stdout)
    print("STDERR:")
    print(stderr)
else:
    print("Chrome is running in background!")
    print(f"PID: {p.pid}")
    
    # Check for DevToolsActivePort in custom profile
    source_file = os.path.join(profile_dir, "DevToolsActivePort")
    target_file = os.path.join(default_profile_dir, "DevToolsActivePort")
    
    if os.path.exists(source_file):
        print(f"Found DevToolsActivePort file at: {source_file}")
        with open(source_file, "r") as f:
            content = f.read()
        print("File content:")
        print(repr(content))
        
        try:
            os.makedirs(default_profile_dir, exist_ok=True)
            shutil.copy2(source_file, target_file)
            print(f"Successfully copied DevToolsActivePort file to: {target_file}")
        except Exception as e:
            print(f"Error copying file: {e}")
    else:
        print(f"DevToolsActivePort file NOT found at: {source_file}")
        print("Files in profile_dir:", os.listdir(profile_dir) if os.path.exists(profile_dir) else "Directory not found")
