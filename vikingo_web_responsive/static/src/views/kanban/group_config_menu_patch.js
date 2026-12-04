import { registry } from "@web/core/registry";
import { patch } from "@web/core/utils/patch";
import { GroupConfigMenu } from "@web/views/view_components/group_config_menu";
import { PromoteStudioAutomationDialog } from "@vikingo_web_responsive/webclient/promote_studio_dialog/promote_studio_dialog";
import { _t } from "@web/core/l10n/translation";
import { user } from "@web/core/user";

// En 19.0 el menú de configuración de las columnas kanban pasó de KanbanHeader
// (registro "kanban_header_config_items") a GroupConfigMenu ("group_config_items").
patch(GroupConfigMenu.prototype, {
    /**
     * @override
     */
    get permissions() {
        const permissions = super.permissions;
        Object.defineProperty(permissions, "canEditAutomations", {
            get: () => user.isAdmin,
            configurable: true,
        });
        return permissions;
    },

    async openAutomations() {
        if (typeof this._openAutomations === "function") {
            // this is the case if base_automation is installed
            return this._openAutomations();
        } else {
            this.dialog.add(PromoteStudioAutomationDialog, {
                title: _t("Odoo Studio - Customize workflows in minutes"),
            });
        }
    },
});

registry.category("group_config_items").add(
    "open_automations",
    {
        label: _t("Automations"),
        method: "openAutomations",
        isVisible: ({ permissions }) => permissions.canEditAutomations,
        class: "o_column_automations",
        icon: "fa-magic",
    },
    { sequence: 25, force: true }
);
