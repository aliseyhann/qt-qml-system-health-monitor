import sys
from pathlib import Path
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from backend import SystemBackend

app = QGuiApplication(sys.argv)

engine = QQmlApplicationEngine()

backend = SystemBackend()
engine.rootContext().setContextProperty("backend", backend)

qml_file = Path(__file__).parent / "qml" / "Main.qml"
engine.load(qml_file)

if not engine.rootObjects():
    sys.exit(-1)

sys.exit(app.exec())