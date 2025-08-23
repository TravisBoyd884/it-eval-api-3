import os

from dotenv import load_dotenv
from flask import Flask, render_template


def create_app(test_config=None):
    load_dotenv()

    app = Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY=os.getenv("SECRET_KEY"),
        DATABASE=os.path.join(app.instance_path, "weatherboyd.sqlite"),
        OPEN_WEATHERMAP_KEY=os.getenv("OPEN_WEATHERMAP_KEY"),
        UNSPLASH_ACCESS_KEY=os.getenv("UNSPLASH_ACCESS_KEY"),
        UNSPLASH_SECRET_KEY=os.getenv("UNSPLASH_SECRET_KEY"),
    )

    if test_config is None:
        app.config.from_pyfile("config.py", silent=True)
    else:
        app.config.from_mapping(test_config)

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    from . import db

    db.init_app(app)

    from . import auth

    app.register_blueprint(auth.bp)

    from . import weather

    app.register_blueprint(weather.bp)

    return app
