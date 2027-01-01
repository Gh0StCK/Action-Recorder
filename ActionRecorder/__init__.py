bl_info = {
    "name": "ActionRecorder",
    "author": "InamuraJIN, RivinHD",
    "version": (4, 1, 3),
    "blender": (3, 3, 12),
    "location": "View 3D",
    "warning": "",
    "docs_url": 'https://github.com/Gh0StCK/Action-Recorder#readme',  # Documentation
    "tracker_url": 'https://github.com/Gh0StCK/Action-Recorder/issues',  # Report Bug
    "link": 'https://twitter.com/Inamura_JIN',
    "category": "System"
}


from . import actrec


def register():
    actrec.register()


def unregister():
    actrec.unregister()
