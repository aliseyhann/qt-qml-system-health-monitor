import psutil

from PySide6.QtCore import QObject, Signal, Property, QTimer, Slot


class SystemBackend(QObject):
    cpuChanged = Signal()
    ramChanged = Signal()
    diskChanged = Signal()
    monitoringChanged = Signal()
    intervalChanged = Signal()

    def __init__(self):
        super().__init__()

        self._cpu_usage = 0.0
        self._ram_usage = 0.0
        self._disk_usage = 0.0
        self._is_monitoring = True
        self._interval = 1000

        self.timer = QTimer()
        self.timer.setInterval(self._interval)
        self.timer.timeout.connect(self.update_usage)
        self.timer.start()

        self.update_usage()

    def update_usage(self):
        self._cpu_usage = psutil.cpu_percent(interval=None)
        self._ram_usage = psutil.virtual_memory().percent
        self._disk_usage = psutil.disk_usage("/").percent

        self.cpuChanged.emit()
        self.ramChanged.emit()
        self.diskChanged.emit()

    @Slot()
    def pause_monitoring(self):
        self.timer.stop()
        self._is_monitoring = False
        self.monitoringChanged.emit()

    @Slot()
    def resume_monitoring(self):
        self.timer.start()
        self._is_monitoring = True
        self.monitoringChanged.emit()

    @Slot()
    def toggle_monitoring(self):
        if self._is_monitoring:
            self.pause_monitoring()
        else:
            self.resume_monitoring()

    @Slot(int)
    def set_interval(self, interval):
        self._interval = interval
        self.timer.setInterval(interval)
        self.intervalChanged.emit()

    @Property(float, notify=cpuChanged)
    def cpuUsage(self):
        return self._cpu_usage

    @Property(float, notify=ramChanged)
    def ramUsage(self):
        return self._ram_usage

    @Property(float, notify=diskChanged)
    def diskUsage(self):
        return self._disk_usage

    @Property(bool, notify=monitoringChanged)
    def isMonitoring(self):
        return self._is_monitoring

    @Property(int, notify=intervalChanged)
    def interval(self):
        return self._interval