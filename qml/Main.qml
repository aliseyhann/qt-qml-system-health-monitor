import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    width: 420
    height: 560
    visible: true
    title: "system-health-monitor"

    color: "#1e1e1e"

    ColumnLayout {
        anchors.centerIn: parent
        spacing: 16

        Label {
            text: "system-health-monitor"
            color: "white"
            font.pixelSize: 28
            font.bold: true
            Layout.alignment: Qt.AlignHCenter
        }

        UsageCard {
            title: "CPU Usage"
            value: backend.cpuUsage
        }

        UsageCard {
            title: "RAM Usage"
            value: backend.ramUsage
        }

        UsageCard {
            title: "Disk Usage"
            value: backend.diskUsage
        }

        Button {
            text: backend.isMonitoring ? "Pause Monitoring" : "Resume Monitoring"
            Layout.fillWidth: true

            onClicked: {
                backend.toggle_monitoring()
            }
        }

        Label {
            text: "Update Interval: " + backend.interval + " ms"
            color: "white"
            font.pixelSize: 16
            Layout.alignment: Qt.AlignHCenter
        }

        RowLayout {
            Layout.alignment: Qt.AlignHCenter
            spacing: 10

            Button {
                text: "500 ms"
                onClicked: backend.set_interval(500)
            }

            Button {
                text: "1000 ms"
                onClicked: backend.set_interval(1000)
            }

            Button {
                text: "2000 ms"
                onClicked: backend.set_interval(2000)
            }
        }
    }
}