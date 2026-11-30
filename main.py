import json
import os
from datetime import datetime

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty, ListProperty
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle

APP_BLUE = (0.12, 0.59, 0.91, 1)
DARK_TEXT = (0.12, 0.16, 0.20, 1)
MUTED = (0.45, 0.50, 0.55, 1)
BG = (0.96, 0.97, 0.98, 1)

KV = r"""
<BlueButton@Button>:
    background_normal: ''
    background_color: app.blue
    color: 1,1,1,1
    bold: True
    size_hint_y: None
    height: dp(48)

<TitleLabel@Label>:
    color: 0.12,0.16,0.20,1
    bold: True
    font_size: '22sp'
    size_hint_y: None
    height: dp(42)
    halign: 'left'
    valign: 'middle'
    text_size: self.size

<BodyLabel@Label>:
    color: 0.45,0.50,0.55,1
    font_size: '14sp'
    halign: 'left'
    valign: 'middle'
    text_size: self.size

<LoginScreen>:
    name: 'login'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(24)
        spacing: dp(14)
        canvas.before:
            Color:
                rgba: 0.96,0.97,0.98,1
            Rectangle:
                pos: self.pos
                size: self.size
        Widget:
            size_hint_y: 0.6
        Label:
            text: 'TelegramJ'
            color: 0.12,0.59,0.91,1
            bold: True
            font_size: '34sp'
            size_hint_y: None
            height: dp(54)
        BodyLabel:
            text: 'Твой мессенджер'
            halign: 'center'
            size_hint_y: None
            height: dp(28)
        TextInput:
            id: phone
            hint_text: 'Номер телефона, например +1 555 000 0000'
            multiline: False
            size_hint_y: None
            height: dp(50)
            padding: dp(12), dp(14)
        BlueButton:
            text: 'Продолжить'
            on_release: app.start_demo(phone.text)
        BodyLabel:
            text: 'Демо-вход: номер сохраняется только на этом устройстве. SMS-код пока не отправляется.'
            size_hint_y: None
            height: dp(52)
        Widget:
            size_hint_y: 1

<HomeScreen>:
    name: 'home'
    BoxLayout:
        orientation: 'vertical'
        canvas.before:
            Color:
                rgba: 0.96,0.97,0.98,1
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(58)
            padding: dp(16), 0
            canvas.before:
                Color:
                    rgba: 0.12,0.59,0.91,1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Label:
                text: 'TelegramJ'
                color: 1,1,1,1
                bold: True
                font_size: '22sp'
                halign: 'left'
                valign: 'middle'
                text_size: self.size
            Button:
                text: 'Профиль'
                size_hint_x: None
                width: dp(100)
                background_normal: ''
                background_color: 0.08,0.48,0.78,1
                on_release: app.open_profile()
        BoxLayout:
            orientation: 'vertical'
            padding: dp(16)
            spacing: dp(10)
            TitleLabel:
                text: 'Сообщения'
            BodyLabel:
                text: 'Это локальный прототип. Чаты появятся после подключения сервера.'
                size_hint_y: None
                height: dp(44)
            ScrollView:
                do_scroll_x: False
                GridLayout:
                    id: chat_list
                    cols: 1
                    size_hint_y: None
                    height: self.minimum_height
                    spacing: dp(8)
            Widget:
            BlueButton:
                text: '＋ Создать тестовый чат'
                on_release: app.add_demo_chat()

<ProfileScreen>:
    name: 'profile'
    BoxLayout:
        orientation: 'vertical'
        canvas.before:
            Color:
                rgba: 0.96,0.97,0.98,1
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(58)
            padding: dp(8), 0
            canvas.before:
                Color:
                    rgba: 0.12,0.59,0.91,1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: '‹ Назад'
                size_hint_x: None
                width: dp(90)
                background_normal: ''
                background_color: 0.08,0.48,0.78,1
                on_release: app.go_home()
            Label:
                text: 'Профиль'
                color: 1,1,1,1
                bold: True
                font_size: '20sp'
        BoxLayout:
            orientation: 'vertical'
            padding: dp(22)
            spacing: dp(12)
            Widget:
                size_hint_y: 0.2
            Label:
                id: avatar
                text: 'TJ'
                color: 1,1,1,1
                bold: True
                font_size: '30sp'
                size_hint: None, None
                size: dp(92), dp(92)
                pos_hint: {'center_x': .5}
                canvas.before:
                    Color:
                        rgba: 0.12,0.59,0.91,1
                    Ellipse:
                        pos: self.pos
                        size: self.size
            TitleLabel:
                id: profile_name
                text: 'Пользователь TelegramJ'
                halign: 'center'
            BodyLabel:
                id: profile_username
                text: '@username'
                halign: 'center'
                size_hint_y: None
                height: dp(26)
            BodyLabel:
                id: profile_bio
                text: 'Описание пока не добавлено'
                halign: 'center'
                size_hint_y: None
                height: dp(42)
            BodyLabel:
                id: profile_status
                text: 'Статус: Не указан'
                halign: 'center'
                size_hint_y: None
                height: dp(30)
            BlueButton:
                text: 'Редактировать профиль'
                on_release: app.edit_profile()
            Widget:
                size_hint_y: 0.6

<EditProfileScreen>:
    name: 'edit'
    BoxLayout:
        orientation: 'vertical'
        canvas.before:
            Color:
                rgba: 0.96,0.97,0.98,1
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(58)
            padding: dp(8), 0
            canvas.before:
                Color:
                    rgba: 0.12,0.59,0.91,1
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: '‹ Назад'
                size_hint_x: None
                width: dp(90)
                background_normal: ''
                background_color: 0.08,0.48,0.78,1
                on_release: app.open_profile()
            Label:
                text: 'Изменить профиль'
                color: 1,1,1,1
                bold: True
                font_size: '19sp'
        BoxLayout:
            orientation: 'vertical'
            padding: dp(20)
            spacing: dp(10)
            Label:
                text: 'Имя'
                color: 0.12,0.16,0.20,1
                size_hint_y: None
                height: dp(24)
                halign: 'left'
                text_size: self.size
            TextInput:
                id: name_input
                hint_text: 'Твоё имя'
                multiline: False
                size_hint_y: None
                height: dp(48)
            Label:
                text: 'Username'
                color: 0.12,0.16,0.20,1
                size_hint_y: None
                height: dp(24)
                halign: 'left'
                text_size: self.size
            TextInput:
                id: username_input
                hint_text: '@username'
                multiline: False
                size_hint_y: None
                height: dp(48)
            Label:
                text: 'О себе'
                color: 0.12,0.16,0.20,1
                size_hint_y: None
                height: dp(24)
                halign: 'left'
                text_size: self.size
            TextInput:
                id: bio_input
                hint_text: 'Напиши пару слов о себе'
                size_hint_y: None
                height: dp(90)
            Label:
                text: 'Статус'
                color: 0.12,0.16,0.20,1
                size_hint_y: None
                height: dp(24)
                halign: 'left'
                text_size: self.size
            TextInput:
                id: status_input
                hint_text: 'Например: В сети'
                multiline: False
                size_hint_y: None
                height: dp(48)
            BlueButton:
                text: 'Сохранить'
                on_release: app.save_profile(name_input.text, username_input.text, bio_input.text, status_input.text)
            Widget:
"""

class LoginScreen(Screen):
    pass

class HomeScreen(Screen):
    pass

class ProfileScreen(Screen):
    pass

class EditProfileScreen(Screen):
    pass

class TelegramJApp(App):
    blue = ListProperty(APP_BLUE)

    def build(self):
        self.title = "TelegramJ"
        self.data_path = os.path.join(self.user_data_dir, "telegramj_data.json")
        self.data = self.load_data()
        Builder.load_string(KV)
        sm = ScreenManager()
        sm.add_widget(LoginScreen())
        sm.add_widget(HomeScreen())
        sm.add_widget(ProfileScreen())
        sm.add_widget(EditProfileScreen())
        self.sm = sm
        Window.clearcolor = BG
        if self.data.get("phone"):
            sm.current = "home"
        return sm

    def load_data(self):
        defaults = {
            "phone": "",
            "profile": {
                "name": "Пользователь TelegramJ",
                "username": "username",
                "bio": "",
                "status": "Не указан"
            },
            "chats": []
        }
        try:
            with open(self.data_path, "r", encoding="utf-8") as f:
                saved = json.load(f)
            defaults.update(saved)
            defaults["profile"] = {**defaults["profile"], **saved.get("profile", {})}
            return defaults
        except (OSError, ValueError):
            return defaults

    def save_data(self):
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
        with open(self.data_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def popup(self, title, message):
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        content.add_widget(Label(text=message, color=DARK_TEXT))
        close = Button(text="OK", size_hint_y=None, height=dp(44),
                       background_normal="", background_color=APP_BLUE)
        content.add_widget(close)
        pop = Popup(title=title, content=content, size_hint=(.86, .34))
        close.bind(on_release=pop.dismiss)
        pop.open()

    def start_demo(self, phone):
        phone = phone.strip()
        if len(phone) < 7 or not phone.startswith("+"):
            self.popup("Проверь номер", "Введи номер в международном формате, начиная с +.")
            return
        self.data["phone"] = phone
        self.save_data()
        self.sm.current = "home"
        self.refresh_chats()

    def add_demo_chat(self):
        self.data["chats"].append({
            "title": f"Тестовый чат {len(self.data['chats']) + 1}",
            "preview": "Чат создан на этом устройстве"
        })
        self.save_data()
        self.refresh_chats()

    def refresh_chats(self):
        grid = self.sm.get_screen("home").ids.chat_list
        grid.clear_widgets()
        if not self.data["chats"]:
            grid.add_widget(Label(
                text="Пока нет чатов. Нажми «Создать тестовый чат».",
                color=MUTED, size_hint_y=None, height=dp(60)
            ))
        for chat in self.data["chats"]:
            item = BoxLayout(orientation="vertical", padding=dp(12),
                            size_hint_y=None, height=dp(72))
            with item.canvas.before:
                Color(1, 1, 1, 1)
                bg_rect = Rectangle(pos=item.pos, size=item.size)
            item.bind(pos=lambda w, p, rect=bg_rect: setattr(rect, "pos", p))
            item.bind(size=lambda w, s, rect=bg_rect: setattr(rect, "size", s))
            item.add_widget(Label(text=chat["title"], color=DARK_TEXT,
                                  bold=True, halign="left", valign="middle"))
            item.add_widget(Label(text=chat["preview"], color=MUTED,
                                  halign="left", valign="middle"))
            grid.add_widget(item)

    def open_profile(self):
        self.refresh_profile()
        self.sm.current = "profile"

    def refresh_profile(self):
        s = self.sm.get_screen("profile")
        p = self.data["profile"]
        s.ids.profile_name.text = p.get("name") or "Пользователь TelegramJ"
        username = p.get("username", "username").lstrip("@")
        s.ids.profile_username.text = "@" + username
        s.ids.profile_bio.text = p.get("bio") or "Описание пока не добавлено"
        s.ids.profile_status.text = "Статус: " + (p.get("status") or "Не указан")
        initials = "".join(part[:1] for part in p.get("name", "TJ").split()[:2]).upper()
        s.ids.avatar.text = initials or "TJ"

    def edit_profile(self):
        s = self.sm.get_screen("edit")
        p = self.data["profile"]
        s.ids.name_input.text = p.get("name", "")
        s.ids.username_input.text = "@" + p.get("username", "").lstrip("@")
        s.ids.bio_input.text = p.get("bio", "")
        s.ids.status_input.text = p.get("status", "")
        self.sm.current = "edit"

    def save_profile(self, name, username, bio, status):
        username = username.strip().lstrip("@")
        if username and not all(c.isalnum() or c == "_" for c in username):
            self.popup("Username", "Используй только латинские буквы, цифры и _.")
            return
        self.data["profile"] = {
            "name": name.strip() or "Пользователь TelegramJ",
            "username": username or "username",
            "bio": bio.strip(),
            "status": status.strip() or "Не указан"
        }
        self.save_data()
        self.open_profile()

    def go_home(self):
        self.sm.current = "home"
        self.refresh_chats()

if __name__ == "__main__":
    TelegramJApp().run()
