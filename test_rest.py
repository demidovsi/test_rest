"""Flask REST API Testing Application.

Main entry point for the application.
"""
from app import create_app
from config import get_config

app = create_app()

if __name__ == '__main__':
    config = get_config()
    app.run(
        host=config.HOST,
        port=config.PORT,
        debug=config.DEBUG,
        use_reloader=False  # Disable reloader for debugger compatibility
    )
