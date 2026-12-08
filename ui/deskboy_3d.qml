
import QtQuick
import QtQuick3D
import QtQuick3D.AssetUtils

View3D {
    id: scene

    required property var deskboyAnimator

    anchors.fill: parent

    // Background
    environment: SceneEnvironment {
        clearColor: "#998787"
        backgroundMode: SceneEnvironment.Color
    }

    // Camera
    PerspectiveCamera {
        id: deskboyCamera

        position: Qt.vector3d(0, 0, 10)
        eulerRotation: Qt.vector3d(0, 0, 0)

        fieldOfView: 45
        clipNear: 0.1
        clipFar: 1000
    }

    camera: deskboyCamera

    // Lighting
    DirectionalLight {
        eulerRotation: Qt.vector3d(-25, -30, 0)
        brightness: 1.5
    }

    // DeskBoy 3D Model
    RuntimeLoader {
        id: deskboyModel

        source: "file:///D:/DeskBoy/3d_model/deskboy_static.glb"
        scale: Qt.vector3d(1, 1, 1)
    }

    // Python-controlled walking animation
    Connections {
        target: scene.deskboyAnimator

        function onWalkChanged(
            leftLegAngle,
            rightLegAngle,
            leftArmAngle,
            rightArmAngle,
        ) {
            const leftLeg = deskboyModel.query("left_leg")
            const rightLeg = deskboyModel.query("right_leg")

            const leftArm = deskboyModel.query("left_arm")
            const rightArm = deskboyModel.query("right_arm")

            if (leftLeg !== null) {
                (leftLeg as Node).eulerRotation =
                    Qt.vector3d(leftLegAngle, 0, 0)
            }

            if (rightLeg !== null) {
                (rightLeg as Node).eulerRotation =
                    Qt.vector3d(rightLegAngle, 0, 0)
            }

            if (leftArm !== null) {
                (leftArm as Node).eulerRotation =
                    Qt.vector3d(leftArmAngle, 0, 0)
            }

            if (rightArm !== null) {
                (rightArm as Node).eulerRotation =
                    Qt.vector3d(rightArmAngle, 0, 0)
            }
        }
    }
}
