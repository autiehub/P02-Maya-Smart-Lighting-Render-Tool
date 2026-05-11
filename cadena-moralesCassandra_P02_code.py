import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore


WINDOW_NAME = "SmartLightingRenderTool"


def create_studio_light():
    cmds.directionalLight(name="Key_Light")
    cmds.setAttr("Key_Light.rotateX", -45)
    cmds.setAttr("Key_Light.rotateY", 45)
    cmds.directionalLight(name="Fill_Light")
    cmds.setAttr("Fill_Light.rotateX", -30)
    cmds.setAttr("Fill_Light.rotateY", -60)
    cmds.setAttr("Fill_Light.intensity", 0.5)
    cmds.directionalLight(name="Back_Light")
    cmds.setAttr("Back_Light.rotateX", 45)
    cmds.setAttr("Back_Light.rotateY", 180)
    print("Studio lighting created.")


def create_sunset_light():
    light = cmds.directionalLight(name="Sunset_Light")
    cmds.setAttr(light + ".color", 1, 0.5, 0.3, type="double3")
    cmds.setAttr(light + ".rotateX", -10)
    cmds.setAttr(light + ".rotateY", 25)
    print("Sunset lighting created.")


def set_arnold_render():
    cmds.setAttr("defaultRenderGlobals.currentRenderer",
                 "arnold", type="string")
    cmds.setAttr("defaultResolution.width", 1920)
    cmds.setAttr("defaultResolution.height", 1080)
    print("Arnold render settings applied.")


def set_playblast():
    cmds.playblast(format="qt",
                   filename="preview_playblast",
                   percent=100,
                   widthHeight=(1280, 720))
    print("Playblast created.")


def launch():
    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)
    cmds.window(WINDOW_NAME, title="Smart Lighting & Render Tool")
    cmds.columnLayout(adjustableColumn=True)
    cmds.text(label="Lighting Presets")
    cmds.button(label="Studio Lighting",
                command=lambda x: create_studio_light())
    cmds.button(label="Sunset Lighting",
                command=lambda x: create_sunset_light())
    cmds.separator(height=15)
    cmds.text(label="Render Setup")
    cmds.button(label="Arnold Render Setup",
                command=lambda x: set_arnold_render())
    cmds.button(label="Quick Playblast",
                command=lambda x: set_playblast())
    cmds.showWindow(WINDOW_NAME)
    