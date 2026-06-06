import json
import config

class MarketTools:
    @staticmethod
    def load_raw_database() -> list:
        """Loads and returns the raw structured app list."""
        try:
            with open(config.DATA_FILE_PATH, "r") as f:
                return json.load(f)
        except Exception:
            return []

    @classmethod
    def get_all_app_names(cls) -> list:
        """Helper to safely fetch lists of onboarded software profiles."""
        apps = cls.load_raw_database()
        return [app["name"] for app in apps]

    @classmethod
    def get_app_by_name(cls, name: str) -> dict:
        """Helper to securely find an app dictionary profile by case-insensitive name."""
        apps = cls.load_raw_database()
        for app in apps:
            if app["name"].lower() == name.lower():
                return app
        return {}

    @classmethod
    def get_comparison_matrix(cls, app_names: list) -> list:
        """Compiles tabular structures containing exact specs of target software platforms."""
        apps = cls.load_raw_database()
        target_names = [name.lower() for name in app_names]
        matches = [app for app in apps if app["name"].lower() in target_names]
        return matches