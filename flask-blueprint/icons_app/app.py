from flask import Flask

from icons.icons import icons_bp

app = Flask(__name__)
app.register_blueprint(icons_bp)
