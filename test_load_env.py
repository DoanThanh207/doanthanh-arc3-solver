from arc_agi.models import EnvironmentInfo
from pathlib import Path

def test_load():
    metadata_file = Path("environment_files/simple_game-v1/metadata.json")
    if not metadata_file.exists():
        print(f"File {metadata_file} does not exist!")
        return
        
    try:
        json_data = metadata_file.read_text(encoding="utf-8")
        print(f"JSON data: {json_data}")
        env_info = EnvironmentInfo.model_validate_json(json_data)
        print(f"Successfully loaded: {env_info}")
    except Exception as e:
        print(f"Failed to load: {e}")

if __name__ == "__main__":
    test_load()
