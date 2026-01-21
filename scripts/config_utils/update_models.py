
import json
import os

def update_configs():
    # 1. Update oh-my-opencode.json for Sisyphus
    oh_my_path = os.path.expanduser("~/.config/opencode/oh-my-opencode.json")
    if os.path.exists(oh_my_path):
        try:
            with open(oh_my_path, 'r', encoding='utf-8') as f:
                oh_my_config = json.load(f)
            
            # Add Sisyphus agent
            if "agents" not in oh_my_config:
                oh_my_config["agents"] = {}
            
            print("Adding Sisyphus agent to oh-my-opencode.json...")
            oh_my_config["agents"]["Sisyphus"] = {
                "model": "google/antigravity-claude-opus-4-5-thinking"
            }
            
            with open(oh_my_path, 'w', encoding='utf-8') as f:
                json.dump(oh_my_config, f, indent=2)
            print("Updated oh-my-opencode.json")
        except Exception as e:
            print(f"Error updating oh-my-opencode.json: {e}")
    else:
        print("oh-my-opencode.json not found.")

    # 2. Update opencode.json for models
    opencode_path = os.path.expanduser("~/.config/opencode/opencode.json")
    if os.path.exists(opencode_path):
        try:
            with open(opencode_path, 'r', encoding='utf-8') as f:
                config = json.load(f)

            # Ensure Google provider structure
            if "provider" not in config: config["provider"] = {}
            if "google" not in config["provider"]: config["provider"]["google"] = {}
            if "models" not in config["provider"]["google"]: config["provider"]["google"]["models"] = {}

            # Add Gemini 2.5 Pro Preview TTS (from image)
            print("Adding Gemini 2.5 Pro Preview TTS...")
            config["provider"]["google"]["models"]["gemini-2.5-pro-preview-tts"] = {
                "name": "Gemini 2.5 Pro Preview TTS",
                "limit": { "context": 1048576, "output": 8192 },
                "modalities": { "input": ["text", "image", "pdf"], "output": ["text", "audio"] }
            }

            # Add GPT-OSS 120B (User Request) to OpenAI provider (assuming that's where it lived)
            if "openai" not in config["provider"]: config["provider"]["openai"] = { "models": {} }
            if "models" not in config["provider"]["openai"]: config["provider"]["openai"]["models"] = {}
            
            print("Adding GPT-OSS 120B...")
            config["provider"]["openai"]["models"]["gpt-oss-120b"] = {
                "name": "GPT-OSS 120B",
                "limit": { "context": 128000, "output": 4096 },
                "modalities": { "input": ["text"], "output": ["text"] }
            }

            with open(opencode_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2)
            print("Updated opencode.json")
            
        except Exception as e:
            print(f"Error updating opencode.json: {e}")
    else:
        print("opencode.json not found.")

if __name__ == "__main__":
    update_configs()
