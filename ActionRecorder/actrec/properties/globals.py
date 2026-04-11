# region Imports
# blender modules
import bpy
from bpy.types import PropertyGroup
from bpy.props import BoolProperty, StringProperty, CollectionProperty, EnumProperty

# relative Imports
from . import shared
from .. import functions
from ..functions.shared import get_preferences
# endregion

# region PropertyGroups


class AR_global_actions(shared.AR_action, PropertyGroup):

    def get_selected(self) -> bool:
        """
        default Blender property getter

        Returns:
            bool: selected state of action
        """
        return self.get("selected", False)

    def set_selected(self, value: bool) -> None:
        """
        установить выбор действия; по умолчанию одиночный выбор
        (устранение зависимости от события Ctrl для стабильной работы)

        Args:
            value (bool): state of selection
        """
        ActRec_pref = get_preferences(bpy.context)
        if value:
            for action in ActRec_pref.global_actions:
                if action.id != self.id and getattr(action, 'selected', False):
                    action.selected = False
            self['selected'] = True
            return

        # снять выделение текущего
        self['selected'] = False

    selected: BoolProperty(
        default=False,
        set=set_selected,
        get=get_selected,
        description="Select this Action Button\nuse ctrl to select multiple",
        name='Select'
    )


class AR_global_import_action(PropertyGroup):
    def get_use(self) -> bool:
        """
        get state whether the action will be used to import
        with extra check if the category of this action is also selected for import

        Returns:
            bool: action import state
        """
        return self.get('use', True) and self.get('category.use', True)

    def set_use(self, value: bool) -> None:
        """
        set state whether the action will be used to import

        Args:
            value (bool): action import state
        """
        if self.get('category.use', True):
            self['use'] = value

    label: StringProperty()
    identifier: StringProperty()
    use: BoolProperty(
        default=True,
        name="Import Action",
        description="Decide whether to import the action",
        get=get_use,
        set=set_use
    )
    shortcut: StringProperty()


class AR_global_import_category(PropertyGroup):
    def get_use(self) -> bool:
        """
        get state whether the category will be used to import

        Returns:
            bool: category import state
        """
        return self.get("use", True)

    def set_use(self, value: bool) -> None:
        """
        set state whether the category will be used to import

        Args:
            value (bool): category import state
        """
        self['use'] = value
        # needed for the action to check if there category is imported
        for action in self.actions:
            action['category.use'] = value

    label: StringProperty()
    identifier: StringProperty()
    actions: CollectionProperty(type=AR_global_import_action)
    show: BoolProperty(default=True)
    use: BoolProperty(
        default=True,
        name="Import Category",
        description="Decide whether to import the category",
        get=get_use,
        set=set_use
    )


class AR_global_export_action(shared.Id_based, PropertyGroup):
    def get_use(self) -> bool:
        """
        get state whether the action will be used to export
        with extra check if the category of this action is also selected for export or export_all is active

        Returns:
            bool: action export state
        """
        return self.get("use", True) and self.get('category.use', True) or self.get('export_all', False)

    def set_use(self, value: bool) -> None:
        """
        set state whether the action will be used to export

        Args:
            value (bool): action export state
        """
        if self.get('category.use', True) and not self.get('export_all', False):
            self['use'] = value

    label: StringProperty()
    use: BoolProperty(
        default=True,
        name="Export Action",
        description="Decide whether to export the action",
        get=get_use,
        set=set_use
    )
    shortcut: StringProperty()


class AR_global_export_categories(shared.Id_based, PropertyGroup):
    def get_use(self) -> bool:
        """
        get state whether the category will be used to export or export_all is active

        Returns:
            bool: category export state
        """
        return self.get("use", True) or self.get("export_all", False)

    def set_use(self, value: bool) -> None:
        """
        set state whether the category will be used to export

        Args:
            value (bool): category export state
        """
        if self.get("export_all", False):
            return
        self['use'] = value
        for action in self.actions:
            action['category.use'] = value

    label: StringProperty()
    actions: CollectionProperty(type=AR_global_export_action)
    show: BoolProperty(default=True)
    use: BoolProperty(
        default=True,
        name="Export Category",
        description="Decide whether to export the category",
        get=get_use,
        set=set_use
    )
# endregion


classes = [
    AR_global_actions,
    AR_global_import_action,
    AR_global_import_category,
    AR_global_export_action,
    AR_global_export_categories
]

# region Registration


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)
# endregion
