import customtkinter as ctk
import pyperclip
import webbrowser
import threading
import requests

CURRENT_VERSION = "v1.0.0"
GITHUB_REPO = "vlados270308/fsb-toolkit"

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class FSBHelperApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("⚡ УФСБ РОССИИ | RMRP HELPER [" + CURRENT_VERSION + "]")
        self.geometry("980x680")
        self.minsize(850, 580)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.create_sidebar()
        self.create_main_frames()
        self.select_tab("rp")

        threading.Thread(target=self.check_for_updates, daemon=True).start()

    def check_for_updates(self):
        try:
            url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                latest_version = data.get("tag_name", "")
                download_url = data.get("html_url", "")

                if latest_version and latest_version != CURRENT_VERSION:
                    self.show_update_modal(latest_version, download_url)
        except Exception:
            pass

    def show_update_modal(self, new_ver, url):
        dialog = ctk.CTkToplevel(self)
        dialog.title("🚀 Обновление!")
        dialog.geometry("400x220")
        dialog.resizable(False, False)
        dialog.attributes("-topmost", True)

        lbl = ctk.CTkLabel(
            dialog, 
            text=f"Вышла новая версия: {new_ver}!\n(Текущая: {CURRENT_VERSION})",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        lbl.pack(pady=20)

        desc = ctk.CTkLabel(dialog, text="Рекомендуется обновиться для получения\nактуальной базы статей и биндов.", text_color="#A6ACAF")
        desc.pack(pady=5)

        btn = ctk.CTkButton(dialog, text="🌐 Скачать обновление", fg_color="#27AE60", hover_color="#1E8449", command=lambda: webbrowser.open(url))
        btn.pack(pady=15)

    def show_toast(self, text="Скопировано в буфер!"):
        self.status_label.configure(text=f"✔ {text}", text_color="#2ECC71")
        self.after(2500, lambda: self.status_label.configure(text="СИСТЕМА: ГОТОВА К РАБОТЕ", text_color="#7F8C8D"))

    def copy_to_clipboard(self, text):
        pyperclip.copy(text)
        self.show_toast()

    def create_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#11141a")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(6, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="🛡️ УФСБ RMRP", font=ctk.CTkFont(size=20, weight="bold"), text_color="#3498DB")
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 5))

        self.sub_logo = ctk.CTkLabel(self.sidebar_frame, text=f"TACTICAL HELPER {CURRENT_VERSION}", font=ctk.CTkFont(size=10, weight="bold"), text_color="#7F8C8D")
        self.sub_logo.grid(row=1, column=0, padx=20, pady=(0, 20))

        self.btn_rp = ctk.CTkButton(self.sidebar_frame, text="⚡ Быстрые отыгровки", command=lambda: self.select_tab("rp"), height=36)
        self.btn_rp.grid(row=2, column=0, padx=15, pady=6, sticky="ew")

        self.btn_calc = ctk.CTkButton(self.sidebar_frame, text="⚖️ Калькулятор ареста", command=lambda: self.select_tab("calc"), height=36)
        self.btn_calc.grid(row=3, column=0, padx=15, pady=6, sticky="ew")

        self.btn_dossier = ctk.CTkButton(self.sidebar_frame, text="📝 Протокол / Досье", command=lambda: self.select_tab("dossier"), height=36)
        self.btn_dossier.grid(row=4, column=0, padx=15, pady=6, sticky="ew")

        self.btn_codes = ctk.CTkButton(self.sidebar_frame, text="📻 Тен-коды и Рация", command=lambda: self.select_tab("codes"), height=36)
        self.btn_codes.grid(row=5, column=0, padx=15, pady=6, sticky="ew")

        self.status_label = ctk.CTkLabel(self.sidebar_frame, text="СИСТЕМА: ГОТОВА К РАБОТЕ", font=ctk.CTkFont(size=10), text_color="#7F8C8D")
        self.status_label.grid(row=7, column=0, padx=10, pady=10)

    def create_main_frames(self):
        self.frame_rp = ctk.CTkScrollableFrame(self, corner_radius=10, fg_color="#181c24")
        self.build_rp_tab()

        self.frame_calc = ctk.CTkFrame(self, corner_radius=10, fg_color="#181c24")
        self.build_calc_tab()

        self.frame_dossier = ctk.CTkFrame(self, corner_radius=10, fg_color="#181c24")
        self.build_dossier_tab()

        self.frame_codes = ctk.CTkScrollableFrame(self, corner_radius=10, fg_color="#181c24")
        self.build_codes_tab()

    def select_tab(self, tab_name):
        self.frame_rp.grid_forget()
        self.frame_calc.grid_forget()
        self.frame_dossier.grid_forget()
        self.frame_codes.grid_forget()

        for btn in [self.btn_rp, self.btn_calc, self.btn_dossier, self.btn_codes]:
            btn.configure(fg_color=["#3a7ebf", "#1f538d"])

        if tab_name == "rp":
            self.frame_rp.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
            self.btn_rp.configure(fg_color="#E74C3C")
        elif tab_name == "calc":
            self.frame_calc.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
            self.btn_calc.configure(fg_color="#E74C3C")
        elif tab_name == "dossier":
            self.frame_dossier.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
            self.btn_dossier.configure(fg_color="#E74C3C")
        elif tab_name == "codes":
            self.frame_codes.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
            self.btn_codes.configure(fg_color="#E74C3C")

    def build_rp_tab(self):
        title = ctk.CTkLabel(self.frame_rp, text="⚡ Быстрые RP Отыгровки", font=ctk.CTkFont(size=16, weight="bold"))
        title.pack(anchor="w", padx=10, pady=(10, 15))

        binds = [
            ("Удостоверение ФСБ", "/do Во внутреннем кармане пиджака служебное удостоверение.\n/me резким движением достал удостоверение, раскрыл и показал человеку напротив\n/do В удостоверении: Федеральная Служба Безопасности | Засекречено."),
            ("Правило Миранды", "Вы имеете право хранить молчание. Всё, что вы скажете, может быть использовано против вас. Вы имеете право на адвоката и один телефонный звонок. Вам ясны ваши права?"),
            ("Надеть наручники", "/me снял с пояса наручники БРС-3 и заломал руки нарушителю\n/me резким движением защелкнул наручники на запястьях подозреваемого\n/do Подозреваемый закован в наручники."),
            ("Посадка в авто", "/me открыл заднюю дверь патрульного автомобиля\n/me пригнув голову задержанного, усадил его на заднее сиденье\n/me захлопнул дверь служебного авто."),
            ("Обыск первичный", "/me надел резиновые перчатки и начал прохлопывать карманы и одежду задержанного\n/do Происходит поиск оружия, средств связи и запрещенных веществ.\n/me изъял найденные предметы и упаковал в zip-пакет."),
            ("Посадка в КПЗ", "/me достал ключ от камеры, вставил в замок и провернул\n/me открыл решетку и завел задержанного внутрь камеры\n/me захлопнул решетку на замок, передав протокол дежурному.")
        ]

        for name, rp_text in binds:
            card = ctk.CTkFrame(self.frame_rp, fg_color="#212631", corner_radius=8)
            card.pack(fill="x", padx=10, pady=5)

            lbl = ctk.CTkLabel(card, text=name, font=ctk.CTkFont(size=14, weight="bold"), text_color="#3498DB")
            lbl.pack(anchor="w", padx=10, pady=(6, 2))

            preview = ctk.CTkLabel(card, text=rp_text.replace("\n", " | ")[:85] + "...", text_color="#BDC3C7", font=ctk.CTkFont(size=11))
            preview.pack(anchor="w", padx=10, pady=(0, 6))

            btn = ctk.CTkButton(card, text="📋 Скопировать RP", width=140, height=28, command=lambda t=rp_text: self.copy_to_clipboard(t))
            btn.pack(anchor="e", padx=10, pady=(0, 6))

    def build_calc_tab(self):
        title = ctk.CTkLabel(self.frame_calc, text="⚖️ Калькулятор розыска и ареста", font=ctk.CTkFont(size=16, weight="bold"))
        title.pack(anchor="w", padx=15, pady=10)

        self.articles = {
            "1.1 УК РФ - Неподчинение требованию": (2, "1.1 УК (Неподчинение)"),
            "2.1 УК РФ - Нападение на гос. сотрудника": (5, "2.1 УК (Нападение)"),
            "3.1 УК РФ - Нелегальное оружие": (3, "3.1 УК (Нелегал оружие)"),
            "4.1 УК РФ - Наркотические вещества": (3, "4.1 УК (Наркотики)"),
            "5.1 УК РФ - Терроризм / Захват заложников": (6, "5.1 УК (Терроризм)"),
            "6.1 УК РФ - Дача взятки": (2, "6.1 УК (Взятка)")
        }

        self.selected_articles = {}
        scroll = ctk.CTkScrollableFrame(self.frame_calc, height=240, fg_color="#212631")
        scroll.pack(fill="x", padx=15, pady=5)

        for art, (stars, short) in self.articles.items():
            var = ctk.BooleanVar()
            chk = ctk.CTkCheckBox(scroll, text=f"[{stars}★] {art}", variable=var, command=self.update_calc)
            chk.pack(anchor="w", padx=10, pady=5)
            self.selected_articles[art] = (var, stars, short)

        self.res_frame = ctk.CTkFrame(self.frame_calc, fg_color="#11141a", corner_radius=8)
        self.res_frame.pack(fill="x", padx=15, pady=15)

        self.lbl_stars = ctk.CTkLabel(self.res_frame, text="Итоговый розыск: 0 звезд", font=ctk.CTkFont(size=14, weight="bold"), text_color="#E74C3C")
        self.lbl_stars.pack(anchor="w", padx=15, pady=(10, 2))

        self.lbl_reasons = ctk.CTkLabel(self.res_frame, text="Причина: Не выбрано", font=ctk.CTkFont(size=12), text_color="#BDC3C7")
        self.lbl_reasons.pack(anchor="w", padx=15, pady=(0, 10))

        self.btn_copy_su = ctk.CTkButton(self.res_frame, text="📋 Скопировать команду /su", command=self.copy_su_cmd)
        self.btn_copy_su.pack(anchor="w", padx=15, pady=(0, 10))

    def update_calc(self):
        total = 0
        reasons = []
        for art, (var, stars, short) in self.selected_articles.items():
            if var.get():
                total += stars
                reasons.append(short)

        total = min(total, 6)
        r_str = ", ".join(reasons) if reasons else "Не выбрано"
        self.lbl_stars.configure(text=f"Итоговый розыск: {total} звезд(ы)")
        self.lbl_reasons.configure(text=f"Причина: {r_str}")
        self.calc_data = (total, r_str)

    def copy_su_cmd(self):
        if hasattr(self, 'calc_data') and self.calc_data[0] > 0:
            self.copy_to_clipboard(f"/su [ID] {self.calc_data[0]} {self.calc_data[1]}")
        else:
            self.show_toast("Выберите статьи!")

    def build_dossier_tab(self):
        title = ctk.CTkLabel(self.frame_dossier, text="📝 Быстрый генератор протокола", font=ctk.CTkFont(size=16, weight="bold"))
        title.pack(anchor="w", padx=15, pady=10)

        form = ctk.CTkFrame(self.frame_dossier, fg_color="transparent")
        form.pack(fill="x", padx=15, pady=5)

        self.e_name = ctk.CTkEntry(form, placeholder_text="Имя Фамилия задержанного", height=35)
        self.e_name.pack(fill="x", pady=4)

        self.e_pass = ctk.CTkEntry(form, placeholder_text="Номер паспорта / CID", height=35)
        self.e_pass.pack(fill="x", pady=4)

        self.e_arts = ctk.CTkEntry(form, placeholder_text="Статьи (1.1, 2.1 УК)", height=35)
        self.e_arts.pack(fill="x", pady=4)

        self.e_conf = ctk.CTkEntry(form, placeholder_text="Изъятые предметы", height=35)
        self.e_conf.pack(fill="x", pady=4)

        btn = ctk.CTkButton(self.frame_dossier, text="🚀 Сформировать и скопировать протокол", height=40, fg_color="#27AE60", command=self.generate_dossier)
        btn.pack(fill="x", padx=15, pady=15)

    def generate_dossier(self):
        report = (
            "```\n"
            "--- [ ПРОТОКОЛ ЗАДЕРЖАНИЯ УФСБ RMRP ] ---\n"
            f"• Гражданин: {self.e_name.get() or 'Не установлено'}\n"
            f"• Паспорт/CID: {self.e_pass.get() or 'Не установлен'}\n"
            f"• Статьи: {self.e_arts.get() or 'Не указано'}\n"
            f"• Изъято: {self.e_conf.get() or 'Отсутствует'}\n"
            "• Статус: Передан в КПЗ\n"
            "-----------------------------------------\n"
            "```"
        )
        self.copy_to_clipboard(report)

    def build_codes_tab(self):
        title = ctk.CTkLabel(self.frame_codes, text="📻 Тен-коды и радиосообщения", font=ctk.CTkFont(size=16, weight="bold"))
        title.pack(anchor="w", padx=10, pady=10)

        codes = [
            ("10-4", "Принято / Выполняю", "/f [УФСБ] 10-4, принял."),
            ("10-20", "Текущее местоположение", "/f [УФСБ] 10-20: [Локация]."),
            ("10-34", "Требуется подкрепление (SOS)", "/f [УФСБ] 10-34! Нападение в районе [Локация], срочно группу!"),
            ("10-99", "Ситуация урегулирована", "/f [УФСБ] 10-99 по последнему вызову, отбой.")
        ]

        for code, desc, radio_text in codes:
            card = ctk.CTkFrame(self.frame_codes, fg_color="#212631", corner_radius=8)
            card.pack(fill="x", padx=10, pady=5)

            lbl = ctk.CTkLabel(card, text=f"{code} — {desc}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#E67E22")
            lbl.pack(anchor="w", padx=10, pady=(6, 2))

            btn = ctk.CTkButton(card, text="📢 Скопировать в рацию", width=120, height=26, command=lambda t=radio_text: self.copy_to_clipboard(t))
            btn.pack(anchor="e", padx=10, pady=(0, 6))

if __name__ == "__main__":
    app = FSBHelperApp()
    app.mainloop()
