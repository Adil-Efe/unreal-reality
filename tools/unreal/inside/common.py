# Öteki iç betiklerden önce gelir: ortak adlar ve çalışma sınırı.
import math
import os
import time
import unreal
AKTOR = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
SEVIYE = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
VARLIK = unreal.EditorAssetLibrary
ML, MP = unreal.MaterialEditingLibrary, unreal.MaterialProperty
ARAC = unreal.AssetToolsHelpers.get_asset_tools()
KIT = ARG.get("kit", "/Game/UR_Kit")


def dunya():
    return unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()


def seviye_yolu():
    return dunya().get_path_name().split(".")[0]


def sinir():
    """Yazan her betik önce bunu çağırır: açık seviye karttaki çalışma seviyesi değilse durur."""
    acik = seviye_yolu()
    assert acik == ARG["seviye"], "açık seviye %s, beklenen %s" % (acik, ARG["seviye"])


def etiketli(ad):
    b = [x for x in AKTOR.get_all_level_actors() if x.get_actor_label() == ad]
    return b[0] if b else None


def renk(v):
    return unreal.LinearColor(*(list(v) + [1.])[:4])


def konsol(s):
    unreal.SystemLibrary.execute_console_command(None, s)
