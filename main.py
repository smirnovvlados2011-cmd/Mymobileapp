# -*- coding: utf-8 -*-
import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.metrics import sp, dp

Window.clearcolor = (0, 0, 0, 1)

class CountdownApp(App):
    def build(self):
        root = AnchorLayout(anchor_x='center', anchor_y='center')
        self.main_layout = BoxLayout(orientation='vertical', size_hint=(0.8, 0.8))
        root.add_widget(self.main_layout)
        
        self.title_label = Label(
            text="T I M E   L E F T", font_size=sp(24),
            color=get_color_from_hex('#444444'), size_hint_y=None, height=dp(80)
        )
        self.main_layout.add_widget(self.title_label)
        
        self.years, self.days = random.randint(0, 5), random.randint(1, 365)
        self.hours, self.minutes = random.randint(0, 23), random.randint(0, 59)
        self.seconds = random.randint(0, 59)
        
        self.time_units = [("YEARS", self.years), ("DAYS", self.days), ("HOURS", self.hours), ("MINUTES", self.minutes), ("SECONDS", self.seconds)]
        self.unit_labels = []
        
        for unit_name, value in self.time_units:
            unit_layout = BoxLayout(orientation='vertical', spacing=dp(5), size_hint_y=None, height=dp(100))
            value_label = Label(text=f"{value:02d}", font_size=sp(50), color=get_color_from_hex('#E50914'))
            name_label = Label(text=unit_name, font_size=sp(14), color=get_color_from_hex('#888888'))
            unit_layout.add_widget(value_label)
            unit_layout.add_widget(name_label)
            self.unit_labels.append(value_label)
            self.main_layout.add_widget(unit_layout)

        self.blink_interval, self.is_glowing = 0.5, True
        Clock.schedule_interval(self.update_timer, 1.0)
        Clock.schedule_interval(self.update_blink, self.blink_interval)
        return root

    def update_timer(self, dt):
        self.seconds -= 1
        if self.seconds < 0:
            self.seconds = 59; self.minutes -= 1
            if self.minutes < 0:
                self.minutes = 59; self.hours -= 1
                if self.hours < 0:
                    self.hours = 23; self.days -= 1
                    if self.days < 0:
                        self.days = 365; self.years -= 1

        if self.years < 0:
            Clock.unschedule(self.update_timer)
            Clock.unschedule(self.update_blink)
            for label in self.unit_labels: label.text = "00"; label.color = get_color_from_hex('#00FF00')
            self.title_label.text = "TIME'S UP"; self.title_label.color = get_color_from_hex('#00FF00')
            return

        self.unit_labels[0].text = f"{self.years:02d}"
        self.unit_labels[1].text = f"{self.days:03d}"
        self.unit_labels[2].text = f"{self.hours:02d}"
        self.unit_labels[3].text = f"{self.minutes:02d}"
        self.unit_labels[4].text = f"{self.seconds:02d}"

    def update_blink(self, dt):
        if self.years >= 0:
            new_color = get_color_from_hex('#AA0000') if self.is_glowing else get_color_from_hex('#FF0000')
            for label in self.unit_labels: label.color = new_color
            self.is_glowing = not self.is_glowing

if __name__ == '__main__':
    CountdownApp().run()
