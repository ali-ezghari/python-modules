import os

try:
    from dotenv import load_dotenv, find_dotenv
except ImportError:
    print("Warning: python-dotenv not installed")
    print("Install with: pip install python-dotenv")


def get_env_vars() -> dict[str, str]:
    config: dict[str, str] = {}
    load_dotenv(find_dotenv()) # adds the .env variables into the shell's environment variables 
    print("=== Oracle Configuration ===")
    config["name"] = os.environ.get("NAME")
    config["password"] = os.environ.get("PASSWORD")
    config["port"] = os.environ.get("PORT")

    print(f"Name: {config['name']}")
    print(f"Port:  {config['port']}")
    print(f"Password:    {'*' * len(config['password'])}")
    return config


def main() -> None:
    try:
        config: dict[str, str] = get_env_vars()
        # print(config)
    except RuntimeError as e:
        print(f"Configuration error: {e}")


if __name__ == "__main__":
    main()
