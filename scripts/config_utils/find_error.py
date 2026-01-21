
import os
import sys

def search_config():
    config_dir = os.path.expanduser("~/.config/opencode")
    target = "anthropic"
    print(f"Searching for '{target}' in {config_dir}...")
    
    found = False
    for root, dirs, files in os.walk(config_dir):
        for file in files:
            if file.endswith(".json") or file.endswith(".yaml") or file.endswith(".yml"):
                path = os.path.join(root, file)
                try:
                    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        if target in content:
                            print(f"FOUND in: {path}")
                            found = True
                            # Print confirmation of what was found
                            lines = content.splitlines()
                            for i, line in enumerate(lines):
                                if target in line:
                                    print(f"  Line {i+1}: {line.strip()}")
                except Exception as e:
                    print(f"Could not read {path}: {e}")
    
    if not found:
        print("Not found in any config file.")

if __name__ == "__main__":
    search_config()
