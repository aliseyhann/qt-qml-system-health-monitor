import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    property string title: "Title"
    property real value: 0

    width: 320
    height: 90
    radius: 12
    color: "#2b2b2b"

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 8

        RowLayout {
            Layout.fillWidth: true

            Label {
                text: title
                color: "white"
                font.pixelSize: 18
                font.bold: true
            }

            Item {
                Layout.fillWidth: true
            }

            Label {
                text: value.toFixed(1) + "%"
                color: "white"
                font.pixelSize: 18
            }
        }

        ProgressBar {
            from: 0
            to: 100
            value: parent.parent.value

            Layout.fillWidth: true
        }
    }
}