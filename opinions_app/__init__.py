from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from settings import Config

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    migrate.init_app(app, db)

    from . import cli_commands, error_handlers, views
    app.add_url_rule('/', view_func=views.index_view)
    app.add_url_rule('/add', view_func=views.add_opinion_view, methods=['GET', 'POST'])
    app.add_url_rule('/opinion/<int:id>', view_func=views.opinion_view)
    app.register_error_handler(404, error_handlers.page_not_found)
    app.register_error_handler(500, error_handlers.internal_error)
    app.cli.add_command(cli_commands.load_opinions_command, 'load_opinions')
    return app


app = create_app()
