from odoo.tests import HttpCase, tagged

HOME_MENU_CHECK = """
    const homeMenu = document.querySelector(".o_home_menu");
    const apps = document.querySelectorAll(".o_home_menu .o_app");
    if (!homeMenu || !apps.length) {
        throw new Error("No se muestra el home menu con las aplicaciones");
    }
    console.log("test successful");
"""

LIST_VIEW_CHECK = """
    const waitFor = async (selector) => {
        for (let i = 0; i < 100; i++) {
            const el = document.querySelector(selector);
            if (el) {
                return el;
            }
            await new Promise((r) => setTimeout(r, 100));
        }
        throw new Error(`No se encontró ${selector}`);
    };
    (async () => {
        await waitFor(".o_list_view .o_data_row");
        if (document.querySelector(".o_home_menu")) {
            throw new Error("El home menu no debería mostrarse dentro de una acción");
        }
        await waitFor(".o_main_navbar .o_menu_toggle");
        console.log("test successful");
    })();
"""


@tagged("post_install", "-at_install")
class TestWebclient(HttpCase):
    def test_home_menu_light(self):
        self.browser_js("/odoo", HOME_MENU_CHECK, ready="odoo.isReady", login="admin")

    def test_home_menu_dark(self):
        self.browser_js(
            "/odoo",
            HOME_MENU_CHECK,
            ready="odoo.isReady",
            login="admin",
            cookies={"color_scheme": "dark"},
        )

    def test_list_view(self):
        action = self.env.ref("base.action_res_users")
        self.browser_js(
            f"/odoo/action-{action.id}",
            LIST_VIEW_CHECK,
            ready="odoo.isReady",
            login="admin",
        )
