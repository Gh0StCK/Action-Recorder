import os
import bpy
from .. import bl_info

addon_id = __package__.rsplit(".", 1)[0]
is_extension = addon_id.startswith("bl_ext.")
data_dir = (bpy.utils.extension_path_user(addon_id, create=True)
            if is_extension else os.path.dirname(os.path.dirname(__file__)))

manual_url = bl_info["docs_url"]
hint_url = 'https://inamurajin.wixsite.com/website/post/hint-help'
bug_report_url = bl_info["tracker_url"]
check_source_url = 'https://raw.githubusercontent.com/Gh0StCK/Action-Recorder/main/download_file.json'
repo_source_url = 'https://raw.githubusercontent.com/Gh0StCK/Action-Recorder/main/%s'
release_notes_url = 'https://github.com/Gh0StCK/Action-Recorder/releases'
version = bl_info["version"]
log_amount = 5
