from dotenv import load_dotenv
import os


def get_config():
    
    load_dotenv()

    path  = os.getenv("DOWNLOAD_PATH")
    print(f"Path from .env: '{path}'")

    return {
        'path': path
    }



if __name__ == "__main__":
    get_config()